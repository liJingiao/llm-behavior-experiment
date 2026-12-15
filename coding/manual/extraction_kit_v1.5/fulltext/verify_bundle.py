#!/usr/bin/env python3
"""训练集核验数据包的只读一致性检查，依赖 Python 3 标准库。

放在数据包中运行 python3 verify_bundle.py，或将数据包目录作为第一个参数。
默认要求全量交付。仅在编制期间，可用 --allow-partial 检查阶段性数据。
不读取原始论文，不访问链接，不评判引文对研究结论的支持力度。
"""

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path


PAPERS = {f"article_{i:03}" for i in range(1, 244)}
KEYS = tuple(
    f"{letter}{i}"
    for letter, count in zip("ABCDEFGJ", (10, 9, 6, 5, 7, 4, 6, 20))
    for i in range(1, count + 1)
    if letter != "D" or i in (1, 3, 5)
)
ALLOWED_IMAGES = {
    (f"article_{i}", p) for i, start in ((166, 22), (175, 12))
    for p in range(start, start + 3)
}
SPLITS = {f"article_{i:03}" for i in (37, 58, 71, 75, 124, 147, 181)}
COMMON = "paper_id title component_id component previous present change"
CELLS = (COMMON + " checked_pages reason source_evidence rejected_or_context "
         "criterion in_previous_12098 in_old_9914_zeros url")
HEADERS = {
    1: ("id title pdf_pages plain_pages layout_pages previous_pages words short_pages "
        "pdf_sha256 plain_sha256 layout_sha256 md_sha256 previous_plain previous_layout pdf_title state"),
    2: "paper_id title pages present insufficient new withdrawn operations legacy",
    3: "id physical_page chars words sha256 kind note url",
    4: "paper_id title " + " ".join(KEYS),
    5: CELLS, 6: CELLS, 7: CELLS,
    8: COMMON + " page quote interpretation criterion quote_origin source url",
    9: "paper_id component former physical_page quote source url",
    10: "id legacy_page physical_page",
    11: "id pdf_title catalog_title",
    12: CELLS,
    13: "component_id name english criterion papers previous present new withdrawn",
}


def require(ok, message):
    # 不用 assert，避免 python3 -O 取消检查。
    if not ok:
        raise ValueError(message)


def text_ok(s):
    return isinstance(s, str) and bool(s.strip())


def same_keys(actual, expected, where):
    a, b = set(actual), set(expected)
    if a != b:
        def sample(xs):
            return ", ".join(sorted(str(x)[:85] for x in xs)[:3]) or "无"
        raise ValueError(f"{where} 缺少 {len(b-a)} 项（{sample(b-a)}），"
                         f"多出 {len(a-b)} 项（{sample(a-b)}）")


def verify_fields(row, expected, where):
    for field, value in expected.items():
        if row.get(field) != str(value):
            raise ValueError(f"{where} 的 {field} 不一致，"
                             f"应为 {str(value)[:90]!r}，实际为 {str(row.get(field))[:90]!r}")


def unique_json(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"JSON 含重复字段 {key}")
        obj[key] = value
    return obj


def read_json(value, where):
    try:
        obj = json.loads(value, object_pairs_hook=unique_json)
    except ValueError as exc:
        raise ValueError(f"{where} 解析失败，{exc}") from exc
    require(isinstance(obj, dict), f"{where} 应为 JSON 对象")
    return obj


def rows(root, n):
    paths = list(root.glob(f"{n:02}_*.csv"))
    require(len(paths) == 1, f"目录中应恰有一份 {n:02}_*.csv，实际有 {len(paths)} 份")
    with paths[0].open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        fields = reader.fieldnames or []
        require(len(fields) == len(set(fields)), f"表 {n:02} 存在重复列名")
        same_keys(fields, HEADERS[n].split(), f"表 {n:02} 表头")
        for row in reader:
            require(None not in row and None not in row.values(),
                    f"表 {n:02} 第 {reader.line_num} 行列数异常")
            yield row


def index(root, n, *columns):
    result = {}
    for row in rows(root, n):
        values = tuple(row[k] for k in columns)
        key = values[0] if len(values) == 1 else values
        require(key not in result, f"表 {n:02} 出现重复记录 {str(key)[:110]}")
        result[key] = row
    return result


def read_archive(root):
    docs = {}
    with (root / "核验档案.jsonl").open("r", encoding="utf-8-sig") as stream:
        for lineno, line in enumerate(stream, 1):
            record = read_json(line, f"核验档案第 {lineno} 行")
            pid = record["id"]
            require(pid in PAPERS and pid not in docs, f"核验档案编号重复或越界 {pid}")
            docs[pid] = record
    require(docs, "核验档案为空")
    return docs


def number(value, where):
    require(re.fullmatch(r"0|[1-9][0-9]*", value), f"{where} 应为非负整数")
    return int(value)


def check_metadata(root, docs):
    source = index(root, 1, "id")
    same_keys(source, PAPERS, "表 01 训练编号")
    require(len({s["pdf_sha256"] for s in source.values()}) == 243, "表 01 有重复的 PDF 指纹")
    aliases, sizes, fragments = {}, {}, {}
    for pid, s in source.items():
        size = sizes[pid] = number(s["pdf_pages"], pid)
        count = fragments[pid] = number(s["plain_pages"], pid)
        require(0 < size <= count and ((count > size) == (pid in SPLITS)),
                f"表 01 {pid} 物理页数与旧分段数异常")
        require(text_ok(s["title"]) and text_ok(s["pdf_title"]), f"表 01 {pid} 题名为空")
        for column in ("pdf_sha256", "plain_sha256", "layout_sha256", "md_sha256"):
            require(re.fullmatch("[a-f0-9]{64}", s[column]), f"表 01 {pid} 的 {column} 格式有误")
        verify_fields(s, dict(previous_pages=count,
                              layout_pages=1 if pid in {"article_014", "article_046"} else count,
                              previous_plain=True, previous_layout=True,
                              state="已逐篇核验" if pid in docs else "待读全文"), f"表 01 {pid}")
        short = [number(x, pid) for x in s["short_pages"].split()]
        require(short == sorted(set(short)) and all(1 <= j <= count for j in short),
                f"表 01 {pid} 短分段编号重复或越界")
        if pid not in docs:
            continue
        doc = docs[pid]
        verify_fields(s, {"title": doc["catalog_title"], "pdf_title": doc["title"]}, f"表 01 {pid}")
        require(doc["pdf"].endswith(f"/{pid}.pdf") and doc["old_md"].endswith(f"/{pid}_coding.md"),
                f"{pid} 论文或旧编码链接与编号不符")
        if s["title"] != s["pdf_title"]:
            aliases[pid] = dict(id=pid, pdf_title=s["pdf_title"], catalog_title=s["title"])
    require(sum(sizes.values()) == 6697 and sum(fragments.values()) == 6833,
            "表 01 应有 6697 个物理页和 6833 个旧分段")
    require(index(root, 11, "id") == aliases, "表 11 与表 01、核验档案的题名差异不符")

    mapped = index(root, 10, "id", "legacy_page")
    same_keys(mapped, ((pid, str(j)) for pid in PAPERS for j in range(1, fragments[pid] + 1)),
              "表 10 旧分段")
    mapping = {}
    for pid in PAPERS:
        seq = [number(mapped[pid, str(j)]["physical_page"], pid)
               for j in range(1, fragments[pid] + 1)]
        require(seq == sorted(seq) and set(seq) == set(range(1, sizes[pid] + 1)),
                f"表 10 {pid} 映射倒序、缺页或越界")
        mapping[pid] = dict(enumerate(seq, 1))

    corrections = set()
    for row in rows(root, 9):
        pid, key = row["paper_id"], row["component"]
        before, after = number(row["former"], pid), number(row["physical_page"], pid)
        require(key in KEYS and pid in SPLITS and mapping[pid].get(before) == after and before != after,
                f"表 09 {pid} {key} 更正页与表 10 不符")
        require(text_ok(row["quote"]) and row["source"] in ("pdf_text", "layout_text"),
                f"表 09 {pid} {key} 英文原句或来源异常")
        token = (pid, key, before, after, row["quote"], row["source"])
        require(token not in corrections, f"表 09 {pid} {key} 重复更正")
        corrections.add(token)
        if pid in docs:
            verify_fields(row, {"url": docs[pid]["pdf"] + f"#page={after}"}, f"表 09 {pid} {key}")
        else:
            require(row["url"].endswith(f"/{pid}.pdf#page={after}"), f"表 09 {pid} 链接页不符")
    require(len(corrections) == 107, "表 09 应列出原库 107 条页码更正")
    return source, sizes, mapping, corrections


def check_pages(root, docs, source, sizes):
    pages = index(root, 3, "id", "physical_page")
    same_keys(pages, ((pid, str(j)) for pid in docs for j in range(1, sizes[pid] + 1)), "表 03 物理页")
    for pid, doc in docs.items():
        notes = doc["pages"]
        same_keys(notes, map(str, range(1, sizes[pid] + 1)), f"{pid} 页记")
        words, short = 0, []
        for page in range(1, sizes[pid] + 1):
            loc = f"表 03 {pid} 第 {page} 页"
            note, row = notes[str(page)], pages[pid, str(page)]
            require(text_ok(note), loc + " 页记为空")
            chars, nw = number(row["chars"], loc), number(row["words"], loc)
            words += nw
            if chars < 350:
                short.append(str(page))
            require(nw <= chars and (nw == 0) == (chars == 0) == ((pid, page) in ALLOWED_IMAGES),
                    loc + " 字符数、词数或图像页标识异常")
            require(re.fullmatch("[a-f0-9]{64}", row["sha256"]), loc + " 指纹格式异常")
            verify_fields(row, dict(note=note, url=doc["pdf"] + f"#page={page}",
                                    kind="分页全文" if chars else "图像页直接查看"), loc)
        verify_fields(source[pid], {"words": words}, f"表 01 {pid}")
        if pid not in SPLITS:
            verify_fields(source[pid], {"short_pages": " ".join(short)}, f"表 01 {pid}")
    return len(pages)


def render(evidence):
    return " ｜ ".join(f"p.{item['page']} {item['quote']}" for item in evidence)


def check_quotes(pid, key, vote, size, mapping, corrections):
    loc = f"{pid} {key}"
    ev, rejected = vote["evidence"], vote["boundary"]
    positive = bool(vote["present"])
    require(isinstance(ev, list) and isinstance(rejected, list), loc + " 引文栏应为列表")
    require(bool(ev) == positive and not (positive and rejected), loc + " 阳性证据与阴性线索混用或缺失")
    require(vote["action"] != "撤回" or rejected, loc + " 缺少撤回依据")
    seen = set()
    for item in ev + rejected:
        page, quote = item["page"], item["quote"]
        require(type(page) is int and 1 <= page <= size and text_ok(quote), loc + " 引文为空或页码越界")
        require((page, quote) not in seen, loc + " 重复引文")
        seen.add((page, quote))
        require(item["source"] in ("pdf_text", "layout_text", "image_transcription"),
                loc + " 引文来源未知")
        require((item["source"] == "image_transcription") == ((pid, page) in ALLOWED_IMAGES),
                loc + " 图像抄录页异常")
        if positive and vote["action"] == "保留":
            before = item.get("legacy_page")
            require(item["origin"] == "原引保留" and type(before) is int
                    and mapping[pid].get(before) == page, loc + " 原引页映射错误")
            if before != page:
                require((pid, key, before, page, quote, item["source"]) in corrections,
                        loc + " 原引更正未列入表 09")
        else:
            require(item["origin"] == "本轮定位" and "legacy_page" not in item, loc + " 引文出处标记错误")


def check_subset(root, n, cells, predicate):
    expected = {key for key, row in cells.items() if predicate(row)}
    seen = set()
    for row in rows(root, n):
        key = row["paper_id"], row["component_id"]
        require(key not in seen, f"表 {n:02} 出现重复项 {key}")
        require(key in expected and cells[key] == row, f"表 {n:02} 的 {key} 与表 05 不符")
        seen.add(key)
    same_keys(seen, expected, f"表 {n:02} 应收录的判定")


def verify(root, partial=False):
    require(root.is_dir(), f"数据包目录不存在 {root}")
    stats = read_json((root / "统计.json").read_text("utf-8-sig"), "统计.json")
    docs = read_archive(root)
    if not partial:
        same_keys(docs, PAPERS, "全量核验档案")
    source, sizes, mapping, corrections = check_metadata(root, docs)
    page_count = check_pages(root, docs, source, sizes)
    summaries = index(root, 2, "paper_id")
    matrix = index(root, 4, "paper_id")
    cells = index(root, 5, "paper_id", "component_id")
    quotes = index(root, 8, "paper_id", "component_id", "page", "quote")
    freq = index(root, 13, "component_id")
    same_keys(summaries, docs, "表 02 论文")
    same_keys(matrix, docs, "表 04 论文")
    same_keys(cells, ((pid, key) for pid in docs for key in KEYS), "表 05 判定")
    same_keys(freq, KEYS, "表 13 组件")
    for token, row in quotes.items():
        require(row["present"] == "1" and token[:2] in cells and cells[token[:2]]["present"] == "1",
                f"表 08 混入阴性或未知项 {token[:2]}")

    totals, by_key = Counter(), defaultdict(Counter)
    pending = sorted(int(pid[-3:]) for pid in PAPERS - docs.keys())
    n, count = len(docs), len(cells)
    for pid, doc in docs.items():
        require(isinstance(doc["operations"], list) and doc["operations"] and
                all(map(text_ok, doc["operations"])) and text_ok(doc["legacy"]),
                f"{pid} 缺少研究操作或旧编码对照")
        same_keys(doc["votes"], KEYS, f"{pid} 组件")
        verify_fields(matrix[pid], {"title": doc["title"]}, f"表 04 {pid}")
        added, removed, ones = [], [], 0
        for key in KEYS:
            loc = f"{pid} {key}"
            row, vote, rule = cells[pid, key], doc["votes"][key], freq[key]
            prev, now = vote["previous"], vote["present"]
            require(all(type(i) is int and i in (0, 1) for i in (prev, now)), loc + " 判定值必须为整数 0 或 1")
            action = vote["action"]
            allowed = {(0, 0): ("保留",), (1, 1): ("保留", "更新引文"),
                       (0, 1): ("新增",), (1, 0): ("撤回",)}
            require(action in allowed[prev, now], loc + " 改判方向错误")
            if action == "新增":
                added.append(key)
            if action == "撤回":
                removed.append(key)
            ones += now
            focus = vote["checked_pages"]
            require(isinstance(focus, list) and focus and all(type(j) is int and 1 <= j <= sizes[pid]
                    for j in focus) and focus == sorted(set(focus)), loc + " 核查页缺失、重复、乱序或越界")
            require(text_ok(vote["reason"]), loc + " 缺少理由")
            check_quotes(pid, key, vote, sizes[pid], mapping, corrections)
            ev, boundary = vote["evidence"], vote["boundary"]
            common = dict(title=doc["title"], component=rule["name"], previous=prev, present=now,
                          change=action, criterion=rule["criterion"])
            first = (ev or boundary)[0]["page"] if ev or boundary else focus[0]
            verify_fields(row, dict(common, checked_pages=",".join(map(str, focus)), reason=vote["reason"],
                                    source_evidence=render(ev), rejected_or_context=render(boundary),
                                    url=doc["pdf"] + f"#page={first}"), "表 05 " + loc)
            verify_fields(matrix[pid], {key: now}, f"表 04 {pid}")
            for item in ev:
                page = item["page"]
                token = (pid, key, str(page), item["quote"])
                require(token in quotes, f"表 08 漏收 {loc} 第 {page} 页阳性引文")
                verify_fields(quotes.pop(token), dict(common, interpretation=vote["reason"],
                              quote_origin=item["origin"], source=item["source"],
                              url=doc["pdf"] + f"#page={page}"), "表 08 " + loc)
            in_set, was_zero = row["in_previous_12098"], row["in_old_9914_zeros"]
            require((in_set, was_zero) in (("0", "0"), ("1", "0"), ("1", "1")),
                    loc + " 历史范围标记或子集关系异常")
            totals.update(original_12098=int(in_set), old_zero=int(was_zero),
                          updated_evidence=int(action == "更新引文"), evidence=len(ev))
            by_key[key].update(previous=prev, present=now, new=int(action == "新增"),
                               withdrawn=int(action == "撤回"))
        require(type(doc["ones"]) is int and doc["ones"] == ones and doc["added"] == added
                and doc["removed"] == removed, f"{pid} JSONL 小计或改判清单不符")
        verify_fields(summaries[pid], dict(title=doc["title"], pages=sizes[pid], present=ones,
                      insufficient=len(KEYS)-ones, new=" ".join(added), withdrawn=" ".join(removed),
                      operations=" ".join(doc["operations"]), legacy=doc["legacy"]), f"表 02 {pid}")
    require(not quotes, f"表 08 存在 {len(quotes)} 条未与档案对应的额外引文")
    check_subset(root, 6, cells, lambda r: r["previous"] != r["present"])
    check_subset(root, 7, cells, lambda r: r["previous"] == "0")
    check_subset(root, 12, cells, lambda r: r["in_previous_12098"] == "1")
    for key, counts in by_key.items():
        require(all(text_ok(freq[key][col]) for col in ("name", "english", "criterion")),
                f"表 13 的 {key} 名称或判据为空")
        verify_fields(freq[key], dict(counts, papers=n), f"表 13 {key}")
        totals.update(counts)
    require(totals["present"] == totals["previous"] + totals["new"] - totals["withdrawn"],
            "前后阳性总数与增撤数量不符")
    for key, size in (("original_12098", 12098), ("old_zero", 9914)):
        require(totals[key] <= size <= totals[key] + 65 * len(pending), f"历史 {size} 项范围计数不符")
    expected = dict(articles=n, total_articles=243, pages=page_count, total_pages=6697, cells=count,
                    original_12098=totals["original_12098"], previous_ones=totals["previous"],
                    previous_zeros=count-totals["previous"], new=totals["new"], withdrawn=totals["withdrawn"],
                    updated_evidence=totals["updated_evidence"], present=totals["present"],
                    insufficient=count-totals["present"], evidence=totals["evidence"],
                    previous_page_corrections=len(corrections), pending=pending)
    for field, value in expected.items():
        require(type(stats.get(field)) is type(value) and stats[field] == value,
                f"统计.json 的 {field} 与复算值 {value} 不一致")
    for field in ("old_9914_zeros", "original_9914", "in_old_9914_zeros"):
        if field in stats:
            require(stats[field] == totals["old_zero"], f"统计.json 的 {field} 不符")
    if pending:
        print(f"阶段检查通过，尚缺 {len(pending)} 篇，不能作为全量结果。")
    else:
        print("全量一致性检查通过。已交叉核对表 01 至 13、核验档案和统计。")
    print(f"共 {n} 篇、{page_count:,} 页、{count:,} 项。"
          f"原 12,098 项已核 {totals['original_12098']:,} 项，早期 9,914 个 0 已核 {totals['old_zero']:,} 项。")
    print(f"上一版有 {expected['previous_zeros']:,} 个 0。新增 {totals['new']:,}，撤回 {totals['withdrawn']:,}，"
          f"更新引文 {totals['updated_evidence']:,}。")
    print(f"本轮判 1 共 {totals['present']:,} 项，判 0 共 {expected['insufficient']:,} 项。"
          f"阳性索引有 {totals['evidence']:,} 条引文，覆盖全部正项，未混入负项。")
    print("检查仅验证包内一致性，未读取原论文或重判证据。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?", default=Path(__file__).resolve().parent,
                        help="数据包目录，默认使用脚本所在目录")
    parser.add_argument("--allow-partial", action="store_true", help="仅用于检查尚在编制的部分数据")
    args = parser.parse_args()
    try:
        verify(args.directory, args.allow_partial)
    except (ValueError, KeyError, AttributeError, TypeError, OSError, csv.Error) as exc:
        print(f"核验失败，{exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
