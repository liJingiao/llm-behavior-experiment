#!/usr/bin/env python3
"""Read-only release integrity check. No content parsing for benchmark materials."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


RELEASE = "6881993f2e10ba53d1a60841294bfe84773001bc"
SELECTION = "f9c1ebef1a1f6e49b2cb7979c9ddf4a9aae0cee9"
BASELINE = "d8c635c06997d1a8f630ffb66113fbec663f619f"
LOCK_SHA256 = "ad57251e033ad882ce346ba4861637ac57459b005ce9e3081d40222091ce4da8"
ZH = "coding/manual/实验组件_v1.5.md"
EN = "coding/manual/Experimental_Design_Components_v1.5_EN.md"
EN_SHA256 = "25d5888b32e32b4b00a9cb13637852853cfe9daaa557a1282b699c2f638f8d9b"
GIT_BLOBS = {ZH: "96879fc0c9040641ac5734695adacda3f70824be",
             EN: "a6e8d121375c3180bb348fc70d23324db3371cf9"}


def digest(base, rel):
    """Stream bytes directly to SHA-256. Never decode or print payloads."""
    path = base / rel
    try:
        if path.is_symlink() or not path.is_file() or base not in path.resolve().parents:
            return None
        h = hashlib.sha256()
        with path.open("rb") as fp:
            for block in iter(lambda: fp.read(1024 * 1024), b""):
                h.update(block)
        return h.hexdigest()
    except OSError:
        return None


def git_history(root):
    """Compare only commit parents, changed-file counts and manual object IDs."""
    if not (root / ".git").exists():
        return "skipped_no_git"

    def git(*args):
        proc = subprocess.run(
            ["git", "--no-optional-locks", "-C", str(root), *args],
            env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1",
                     GIT_TERMINAL_PROMPT="0"),
            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, check=True,
        )
        return proc.stdout

    try:
        for commit in (BASELINE, SELECTION, RELEASE):
            git("cat-file", "-e", commit + "^{commit}")
        for previous, current, n in [(BASELINE, SELECTION, 5), (SELECTION, RELEASE, 17)]:
            if git("rev-parse", "--verify", current + "^").strip().decode("ascii") != previous:
                return "unexpected_parent"
            changed = git("diff-tree", "--no-renames", "--no-commit-id", "--name-only",
                          "-r", "-z", previous, current)
            if changed.count(b"\0") != n:
                return "unexpected_change_count"
        for rel, blob in GIT_BLOBS.items():
            for at in (BASELINE, SELECTION, RELEASE):
                if git("rev-parse", "--verify", at + ":" + rel).strip().decode("ascii") != blob:
                    return "unexpected_manual_blob"
        return "verified"
    except (OSError, subprocess.CalledProcessError):
        return "skipped_history_unavailable"


def check(root):
    root = Path(root).resolve(strict=True)
    directory = root / "analysis/component_evaluation"
    lock = "BENCHMARK_LOCKS.json"
    if root not in directory.resolve().parents or digest(directory, lock) != LOCK_SHA256:
        raise ValueError("发布清单缺失、路径异常或与基准提交的 SHA-256 不一致")
    # Only the pinned manifest is parsed. Stored source-document digests refer
    # to pre-publication versions and must not replace the released files map.
    manifest = json.loads((directory / lock).read_text(encoding="utf-8-sig"))
    if manifest["algorithm"] != "SHA-256" or len(manifest["files"]) != 16:
        raise ValueError("清单算法或发布文件数量与基准不符")
    source = manifest["source_documents"]
    expected = manifest["files"]
    bad = [i for i, (rel, sha) in enumerate(expected.items(), 1)
           if digest(directory, rel) != sha]
    zh, en = digest(root, ZH), digest(root, EN)
    zh_ok = zh == source["组件库/实验组件_v1.5.md"]
    en_ok = en == EN_SHA256
    history = git_history(root)
    return {
        "file_check_passed": not bad and zh_ok and en_ok,
        "release_commit": RELEASE, "previous_update": SELECTION,
        "requirements": manifest["requirements"], "routes": manifest["routes"],
        "manifest_sha256": LOCK_SHA256, "files_matched": len(expected) - len(bad),
        "files_total": len(expected), "failed_manifest_positions_1_based": bad,
        "zh_manual_matches_source_documents": zh_ok, "zh_manual_sha256": zh,
        "en_manual_matches_release_copy": en_ok, "en_manual_sha256": en,
        "published_method_docs_with_distinct_original_digests": sum(
            source[doc] != expected[doc] for doc in ("评估方案.md", "执行手册.md")),
        "unverified_source_manifests": len(manifest["source_manifests"]),
        "git_history": history,
    }


def main():
    parser = argparse.ArgumentParser(description="仅比对冻结文件摘要与协作提交元数据")
    parser.add_argument("repo", type=Path, help="仓库根目录的绝对路径")
    args = parser.parse_args()
    if not args.repo.is_absolute():
        parser.error("请提供仓库绝对路径")
    try:
        result = check(args.repo)
    except (OSError, ValueError, KeyError) as exc:
        print(f"校验未完成。{exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if not result["file_check_passed"] or result["git_history"].startswith("unexpected_"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
