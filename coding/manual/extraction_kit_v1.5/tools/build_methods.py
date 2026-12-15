"""Rebuild the development-corpus lookup and demand-level co-occurrences.

The public entry point is build(root, kit, weights). No prior kit, rubric
ratings, held-out papers, or external packages are needed.
"""
import csv
import json
import re
from collections import Counter, defaultdict
from itertools import combinations
from math import fsum, isfinite
from pathlib import Path


def _check(condition, message):
    if not condition:
        raise ValueError(message)


def _read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def _key(cid):
    return (cid[0], int(cid[1:]))


def _ids(values):
    return sorted(set(values), key=_key)


def _field(values):
    return ";".join(_ids(values))


def _md(values):
    return "、".join(_ids(values)) or "—"


def _gap_routes(source, changes, allowed):
    old = {g["id"]: g for g in _read(source / "data/gaps.json")}
    routes, demand_refs = {}, defaultdict(set)
    for lineno, line in enumerate(changes.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not line.startswith('| <a id="gap-'):
            continue
        # Preserve the case-sensitive display ID. HTML anchors are lowercased.
        cells = line.split("|")
        gid = cells[1].split("</a>")[-1].strip()
        _check(gid in old and gid not in routes, f"unknown or duplicate gap: {gid}")
        target = re.findall(r"\[\s*([A-J]\d+)\s*·", cells[3])
        if gid in {"KG_UNIT_ESTIMAND", "KG_SMOOTH_LOWESS"}:
            _check(not target, f"review changed exclusion: {gid}")
        else:
            _check(len(target) == 1 and target[0] in allowed, f"invalid current target: {gid}")
        g = old[gid]
        routes[gid] = {
            "method_id": g["canonical_method_id"],
            "current_component": target[0] if target else None,
            "historical_owner_only": g["owner_component_id"],
            "changes_line": lineno,
            "status": "current" if target else "excluded_human_reference",
        }
        refs = re.findall(r"\[(article_\d+)/(D\d+)\]", line)
        _check(refs, f"missing demand provenance: {gid}")
        for ref in refs:
            demand_refs[ref].add(gid)
    _check(set(routes) == set(old) and len(routes) == 381, "incomplete 381-gap crosswalk")
    return routes, demand_refs


def _collect(source, routes, references, allowed):
    methods = {m["id"]: m for m in _read(source / "data/method_definitions.json")["methods"]}
    records = []
    method_refs = defaultdict(list)
    method_links = defaultdict(lambda: defaultdict(set))
    seen_refs = set()
    counts = Counter()
    files = sorted((source / "records/assessments").glob("article_*.json"))
    _check([p.stem for p in files] == [f"article_{i:03d}" for i in range(1, 244)],
           "expected exactly article_001 through article_243")
    for path in files:
        paper = _read(path)
        pid = paper["paper_id"]
        _check(pid == path.stem, f"paper identity mismatch: {path}")
        for demand in paper["demands"]:
            con = demand["consolidation"]
            if con["analysis_scope"] != "in_scope" or not (
                    {"actual_method", "actual_control"} & set(demand["roles"])):
                continue
            did = demand["id"]
            ref = (pid, did)
            _check(ref not in seen_refs, f"duplicate demand {ref}")
            seen_refs.add(ref)
            raw = {x["component_id"] for x in demand["coverage"]["core69"]["mapped_components"]
                   if x["relation_type"] == "method_relation"}
            direct = raw & allowed
            historic = raw - allowed
            # This human response limit supplies no machine-side sequence evidence.
            _check(not historic or (ref == ("article_059", "D009") and historic == {"D2"}),
                   f"adjudicate new legacy relation: {ref} {historic}")
            p = con.get("precision") or {}
            funcs = [p] + p.get("additional_functions", []) if p else []
            detail, demand_gaps, gap_links = [], set(), set()
            counts["functions"] += len(funcs)
            for i, fun in enumerate(funcs):
                mid = fun.get("canonical_method_id")
                support = {x["component_id"] for x in fun.get("fulfilled_support", [])}
                _check(support <= raw, f"support outside direct relations: {ref}")
                gaps = set(fun.get("gap_ids", []))
                _check(all(routes[g]["method_id"] == mid for g in gaps), f"gap method mismatch: {ref}")
                landed = {routes[g]["current_component"] for g in gaps} - {None}
                demand_gaps.update(gaps)
                gap_links.update(landed)
                detail.append({
                    "role": "primary" if i == 0 else "additional",
                    "method_id": mid, "fulfilled_support": _ids(support & allowed),
                    "gap_ids": sorted(gaps),
                })
                if not mid:
                    continue
                # Some early function records only store the canonical method ID.
                _check(mid in methods and ("family_id" not in fun or
                       methods[mid]["family_id"] == fun["family_id"]),
                       f"method family mismatch: {ref}, {mid}")
                method_refs[mid].append(ref)
                links = method_links[mid]
                # Only use the whole demand as context for its primary method.
                # Secondary methods get their own function-specific evidence.
                if i == 0:
                    links["primary_demand"].update(direct)
                links["support"].update(support & allowed)
                links["current"].update(landed)
                links["gaps"].update(gaps)
                links["old"].update(routes[g]["historical_owner_only"] for g in gaps)
                links["excluded"].update(g for g in gaps if not routes[g]["current_component"])
            _check(demand_gaps == references.get(ref, set()), f"inconsistent CHANGES references: {ref}")
            union = direct | gap_links
            records.append({
                "paper_id": pid, "demand_id": did,
                "method_relation": _ids(direct), "gap_components": _ids(gap_links),
                "components": _ids(union), "legacy_excluded": _ids(historic),
                "functions": detail,
            })
    _check(set(references) <= seen_refs, "CHANGES references missing from corpus")
    _check((len(records), counts["functions"], len(method_refs)) == (5479, 6274, 566),
           "development corpus changed, review input scope")
    _check(all(len(v) == len(set(v)) for v in method_refs.values()), "duplicate method within demand")
    return records, methods, method_refs, method_links


def _rows(methods, refs, links, weights, routes):
    output = []
    for mid, ref_list in refs.items():
        entry = links[mid]
        candidates = entry["primary_demand"] | entry["support"] | entry["current"]
        excluded = entry["excluded"]
        status = "candidate" if candidates else "no_current_route"
        if excluded:
            status = "human_reference_only" if not candidates else "reference_context_only"
        output.append({
            "method_id": mid, "method_label_zh": methods[mid]["label"],
            "family_id": methods[mid]["family_id"],
            "n_papers_in_243": len({pid for pid, _ in ref_list}),
            "v15_components": _field(candidates),
            "component_weights_sum_freq_rel": round(fsum(weights[c] for c in _ids(candidates)), 4),
            "mapping_status": status, "n_demands": len(ref_list),
            "primary_demand_relation_components": _field(entry["primary_demand"]),
            "function_support_components": _field(entry["support"]),
            "current_gap_components": _field(entry["current"]),
            "historical_owner_reference_only": _field(entry["old"]),
            "current_gap_ids": ";".join(sorted(entry["gaps"] - excluded)),
            "excluded_gap_ids": ";".join(sorted(excluded)),
            "demand_refs": ";".join(f"{pid}/{did}" for pid, did in ref_list),
        })
    for gid, route in routes.items():
        mid, cid = route["method_id"], route["current_component"]
        if mid and cid:
            _check(cid in links[mid]["current"], f"missing current method route: {gid}")
    _check(not any(r["v15_components"] for r in output if r["method_id"] == "SMOOTH_LOWESS"),
           "LOWESS must not inherit a suggestion")
    return sorted(output, key=lambda row: (-row["n_papers_in_243"], row["method_id"]))


def build(root, kit, weights):
    """Write the lookup, provenance and action guide. Return the summary."""
    root, kit = Path(root), Path(kit)
    source = root / "analysis/literature_component_coverage"
    changes = root / "coding/manual/machine_behavior_library_2026-11-25/CHANGES.md"
    allowed = set(weights)
    _check(len(allowed) == 65 and not (allowed & {"B10", "C7", "D2", "D4"})
           and all(isfinite(x) and x >= 0 for x in weights.values()), "invalid component weights")
    routes, references = _gap_routes(source, changes, allowed)
    records, methods, refs, links = _collect(source, routes, references, allowed)
    rows = _rows(methods, refs, links, weights, routes)
    pairs = Counter(pair for d in records for pair in combinations(d["components"], 2))
    order = sorted(pairs, key=lambda x: (-pairs[x], _key(x[0]), _key(x[1])))
    covered = {c for r in rows for c in r["v15_components"].split(";") if c}
    summary = {
        "n_papers": len({x["paper_id"] for x in records}),
        "n_demands": len(records), "n_functions": sum(len(x["functions"]) for x in records),
        "n_named_methods": len(rows), "n_methods_with_candidates": sum(bool(r["v15_components"]) for r in rows),
        "n_methods_by_status": dict(Counter(r["mapping_status"] for r in rows)),
        "components_in_method_index": _ids(covered),
        "components_not_in_method_index": _ids(allowed - covered),
        "n_current_gaps": sum(bool(v["current_component"]) for v in routes.values()),
        "n_current_gaps_with_method": sum(bool(v["current_component"] and v["method_id"]) for v in routes.values()),
        "n_methods_with_current_gap": sum(bool(r["current_gap_ids"]) for r in rows),
        "n_instance_by_component": {c: sum(c in d["components"] for d in records) for c in _ids(allowed)},
        "n_papers_by_component": {c: len({d["paper_id"] for d in records if c in d["components"]}) for c in _ids(allowed)},
    }
    data = kit / "data"
    data.mkdir(parents=True, exist_ok=True)
    with (data / "methods_566_to_components.csv").open("w", encoding="utf-8-sig", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    with (data / "demand_links.json").open("w", encoding="utf-8") as fp:
        # Keep one record per line so that file searches locate a single demand.
        fp.write('{\n  "summary": ' + json.dumps(summary, ensure_ascii=False, sort_keys=True) + ',\n')
        fp.write('  "sources": ' + json.dumps({
            "repository_relative": [
                "analysis/literature_component_coverage/records/assessments/article_001.json … article_243.json",
                "analysis/literature_component_coverage/data/method_definitions.json",
                "analysis/literature_component_coverage/data/gaps.json",
                "coding/manual/machine_behavior_library_2026-11-25/CHANGES.md",
            ],
            "unit": "paper_id × demand_id", "semantics": "retrieval_candidates_only",
        }, ensure_ascii=False) + ',\n')
        fp.write('  "gap_routes": {\n')
        fp.write(",\n".join("    " + json.dumps(g) + ": " + json.dumps(r, ensure_ascii=False)
                              for g, r in sorted(routes.items())))
        fp.write('\n  },\n  "pair_counts": [\n')
        fp.write(",\n".join("    " + json.dumps({"components": list(p), "n_demands": pairs[p]})
                              for p in order))
        fp.write('\n  ],\n  "demands": [\n')
        fp.write(",\n".join("    " + json.dumps(record, ensure_ascii=False) for record in records))
        fp.write('\n  ]\n}\n')
    (kit / "04_ACTION_BUNDLES_AND_566_METHODS.md").write_text(
        _guide(rows, summary, pairs, order), encoding="utf-8")
    return summary


_GUIDE = """# 复合动作的逐项判定与方法反查

**先记录论文做过什么，再逐项查证。** 下面的组合只提示要检查哪些组件。每个组件都要能指出对应的操作或可直接读出的结构，并通过[识别手册](03_COMPONENT_EXTRACTION_MANUAL_65.md)的排除条件。一项通过，其他候选仍可全部不通过。依据和位置按[抽取标准](01_EXTRACTION_STANDARD.md)记录。

正文和附录使用同一证据门槛。附录实际执行的消融可计入论文，并注明局部范围。不要把该操作推广到主实验。仅有假设、局限、未来计划或别人的实验时，保留排除理由。表格能证明条件组合时可以确认设计结构，不能凭同一张表补出作者未做的推断。

## 1. 20 类动作的候选与证据门槛

| 序号 | 查到的动作 | 逐项核验 | 常见误判 |
|---:|---|---|---|
| 1 | 定义任务与评分指标 | **A7** 看构念如何转成刺激、操作或计分规则。**A2** 看实际测量的反应和指标。**A1** 另查是否主动设置不同处理。 | 提到某种能力，不能直接推出测过它。 |
| 2 | 比较多个条件或参数梯度 | **A1** 查实际改变的输入或运行步骤。**A8** 查因素的具体水平。**A3** 查控制对象，**C3** 查跨条件固定的做法。 | 单次运行的参数清单不能证明跨条件恒定。 |
| 3 | 多因素交叉表 | **B4** 查因素组合及实际运行的格子。**A8** 查水平。**B5** 要有跨其他因素水平的边际汇总或比较。**B6** 要有交互项或效应差异的直接比较。**A5** 另查调节角色。 | 只有各格准确率时，不能自动给 B5、B6 或 A5。 |
| 4 | 同题、同人或同轨迹重复比较 | **B2** 查同一单位能否配对。**G1** 查计算或推断所用单位。**F1** 查效应估计、检验或不确定性。**G3** 查是否按材料作随机因素或材料层推断。 | 同一数据集名称不足以建立逐题配对。只有单次平均分时不加 F1。 |
| 5 | 校验输出格式并重试或过滤 | **J14** 查格式要求、解析规则或失败判定。**G5** 查重试上限、剔除或阈值选择。**J13** 查是否实际评价指令遵循。 | 使用 JSON 不保证做了失败处理，也不能推出评价了指令遵循。 |
| 6 | 固定模型版本和解码设置，重复运行 | **J8** 查解码算法、采样参数或重复生成。**J19** 查确切快照、运行日期、版本差异或可追溯的检查点。**C3** 查是否跨条件共享配置。 | 单独一个模型家族名称不能确定具体版本。 |
| 7 | 从题库取样或分层选材 | **C1** 需实际随机机制，并区分随机抽题与随机分配。**A7** 查选材如何实现研究构念。**G5** 查取舍规则和筛选阈值。 | 固定分层配额本身不证明层内随机抽取。 |
| 8 | 交换候选位置或轮换选项 | **J1** 查模型作答或裁判位置偏差的检验或控制。**C2** 查系统平衡。**E1** 查通用呈现顺序。**B8** 查方阵中每个条件在每行每列各出现一次。 | 一次打乱顺序不能证明系统平衡。仅写反向展示不足以断定拉丁方。 |
| 9 | 人工、规则和模型共同评价 | **A10** 查同一输出是否由不同原理的渠道测量。**F3** 查是否核验测量对应关系或评分可靠性。**C6** 查隐去的信息。**E5** 查实际处置的评分线索。 | 多个评分者用同一种方法，不足以确认多方法验证。 |
| 10 | 交叉使用不同家族的裁判并分析长度 | **J4** 查同源偏好诊断或规避设计。**J2** 查评价中的长度偏好。**C5** 查是否将长度纳入控制。**C6** 查身份遮蔽。 | 多个裁判模型不能单独证明控制了自我偏好。限制输出长度也不等于测过偏好。 |
| 11 | 构造少样本示例、改变顺序或校准 | **J5** 查示例选择、标签比例、次序或相关校准。**A8** 查是否实际比较多个水平。**C1** 查随机抽取。**J6** 查同一意图下的提示变化。 | 仅用固定数量的示例，不推断比较过示例数量。 |
| 12 | 比较语义等价的提示 | **J6** 查提示措辞或形式的稳健性。**A9** 另查同一构念的不同操作化。**B2** 查同一单位跨提示配对。 | 仅替换近义词不能推出使用了多种操作化。 |
| 13 | 多轮对话或多智能体交互 | **J20** 查任务内状态、历史可见性或一致性变化。**D3** 查不同试次间的残留、重置或迁移。**A3** 查被明确控制的背景因素。 | 记录了对话轮数，不能直接推断测过衰减或重置过会话。 |
| 14 | 长上下文检索或改变文档深度 | **J7** 查长上下文中目标位置、截断或分块的具体处理。**A8** 查深度或长度的比较水平。**A7** 查任务如何测量目标能力。 | 普通文档检索不自动构成长上下文位置检验。 |
| 15 | 跨模型、数据集或语言评价 | **F4** 查推广范围与跨情境验证。**A9** 查多个操作是否针对同一构念。**B1** 查独立单位的条件归属。**J10** 查分词与边界差异的实际处理。 | 多语料名称不能证明存在独立组、分词分析或多种操作化。 |
| 16 | 统计检验、校正或混合效应建模 | **F1** 查推断或不确定性估计。**G1** 查分析单位。**G2** 查随机截距、随机斜率或方差成分。**G3** 查材料层随机效应或相应推断。 | 模型中仅有参与者随机截距不能推出材料随机效应。 |
| 17 | 核查训练污染或按时间隔离 | **J11** 查实际重叠检测、时间核对、留出或保密措施。**F2** 查是否针对因果归因排除记忆等替代解释。**G5** 查筛除或阈值程序。 | 仅在局限中说可能见过题目，或建议以后查重，均不计 J11。 |
| 18 | 将人类行为范式用于模型 | **J16** 查模型如何承担行为任务或与人类参照比较。**A7** 查任务转译。**F3** 查实际等价性或测量验证。 | 仅引用经典任务名称不能证明已验证构念等价。 |
| 19 | 检验能力突变与指标阈值 | **J17** 查是否分析规模曲线和阈值或指标造成的突变。**A8** 查规模水平。**A2** 查指标与计算。 | 按规模列出模型分数，不能直接视为涌现机制分析。 |
| 20 | 构造最小对立刺激或干预内部激活 | **C4** 查不同材料的基线属性匹配。**A1** 查实际干预。**F2** 查替代解释和因果识别。**A6** 查实测或干预的中间路径。 | 仅替换内部激活不能推出匹配过材料。被动读出激活也不能证明实施干预。 |

## 2. 八组易混组件

| 判断问题 | 证据分界 |
|---|---|
| 改变了什么位置？ | E1 看试次或题块的呈现顺序，J1 看模型选项或裁判槽位，J7 看长输入中的信息深度。 |
| 随机性在哪个环节？ | C1 看研究者如何抽样、分配或打乱，J8 看模型如何采样生成，J19 看运行版本、种子和复现记录。 |
| 变的是操作、测量渠道还是共享来源？ | A9 看构念的不同实现，A10 看不同原理的测量渠道，E7 看共享测量来源是否引入系统性协变。 |
| 历史如何影响当前反应？ | D1 看练习或反馈后的变化，D3 看前序条件残留或隔离，J20 看同一交互中的状态和一致性。 |
| 如何处理额外变量？ | A3 标识控制对象，C3 固定取值，C4 匹配不同单位，C5 把允许变化的因素纳入分析控制。 |
| 单位与因素如何组合？ | B1 看独立单位，B2 看同一单位重复，B3 同时有组间与组内因素，B4 看多个因素交叉。须说明比较层级。 |
| 谁看到了什么线索？ | E4 看任务目的线索如何影响回答，E5 看编题或评分线索，C6 看对谁隐去了哪项信息。 |
| 极端分数意味着什么？ | E6 看上下限压缩，J12 看基准区分不同模型的能力是否饱和，E3 看量表端点或中点的系统性反应风格。 |

## 3. 历史编号与局部证据

历史编号只用于回查。输出前按证据选择现行组件，不能将下表整行批量加入。

| 原编号 | 现行判定 |
|---|---|
| B10 | 同一单位重复测量查 B2。另有前序残留、重置或方向性比较时再查 D3。 |
| C7 | 系统平衡查 C2。另有拉丁方的行列约束证据时再查 B8。 |
| D4 | 有不对称迁移、残留或相应控制时查 D3。 |
| D2 | 长输入的位置与截断查 J7，长输出退化查 J9，跨轮一致性查 J20，会话重置查 D3，顺序平衡查 C2，序位协变量查 C5，后段试次剔除查 G5。仅限真人连续作业或休息安排时不转换。 |

例如，正文只列交叉条件各格分数，附录才对同一题目做配对重抽样。正文支持 B4，附录另查 B2、G1、F1。若两处都没有边际汇总或交互比较，B5 和 B6 均不计。若只在讨论中提到拟做重抽样，不能据此给 F1。
"""


def _guide(rows, summary, pairs, order):
    missing = _md(summary["components_not_in_method_index"])
    lines = [
        _GUIDE,
        "## 4. 按需求去重的前 15 组共现",
        "",
        "243 篇开发论文有 5,479 条范围内的实际方法或控制需求。每条需求取直接方法关联与其全部功能的现行知识落位并集，"
        "只保留现行编号。同一篇中同一需求的同一无序组件对计一次。不同需求可来自同一篇论文，因此共现条数可以大于论文数。"
        "这些数字描述检索线索之间的联系，不能推断操作已实际共现。并列按组件字母及编号排序。",
        "",
        "| 排名 | 组件对 | 共现需求数 |",
        "|---:|---|---:|",
    ]
    for rank, pair in enumerate(order[:15], 1):
        lines.append(f"| {rank} | {pair[0]} + {pair[1]} | {pairs[pair]} |")
    lines.extend([
        "",
        "## 5. 方法索引与回查",
        "",
        f"[方法索引](data/methods_566_to_components.csv)保留 {len(rows)} 种有编号的方法，"
        f"其中 {summary['n_methods_with_candidates']} 种有候选编号，合计涉及 {len(summary['components_in_method_index'])} 个组件。"
        f"方法索引未涉及的 {missing} 仍须依据原文及识别手册独立检查。",
        "",
        "方法名只用于缩小查找范围。候选列表汇集了不同论文中的不同用法，不得整列复制到某一篇的输出中。"
        "查阅历史参照时，先判断当前论文是否真正执行了相应的机器实验操作。",
        "",
        "| 字段 | 解释 |",
        "|---|---|",
        "| `n_papers_in_243`、`n_demands` | 主功能和附加功能都计入。分别按论文和论文内需求去重，不因关联多个组件重复计数。 |",
        "| `primary_demand_relation_components` | 该方法为主功能时，父需求的 method_relation 只提供检索语境。已排除 search_reference。 |",
        "| `function_support_components` | 该方法自身 fulfilled_support 有明确支持记录的组件。附加功能不继承父需求的整个候选列表。 |",
        "| `current_gap_components`、`current_gap_ids` | 该方法自身缺口在 CHANGES.md 中正式写入的知识位置。按完整 ID 区分大小写连接，包括 worker_ 开头的记录。 |",
        "| `v15_components` | 上述三类候选的去重并集。空值表示没有可转用的候选。 |",
        "| `component_weights_sum_freq_rel` | 各不同候选的相对频率权重之和。仅供查阅，不能作为方法出现的概率或判定阈值。 |",
        "| `historical_owner_reference_only` | gaps.json 中最初建议的承接位置，仅供追溯。它不向候选并集追加组件。 |",
        "| `mapping_status`、`excluded_gap_ids` | candidate 可逐项查证，reference_context_only 仅可查阅真人参照的原始关联，human_reference_only 无现行候选。排除的缺口不贡献现行落位。 |",
        "| `demand_refs` | 与该方法对应的论文及需求编号。多值字段用分号分隔。 |",
        "",
        f"[逐条追溯数据](data/demand_links.json)保存 {summary['n_demands']:,} 条需求及 {summary['n_functions']:,} 条功能记录。"
        f"{summary['n_current_gaps']} 项正式落位中，{summary['n_current_gaps_with_method']} 项对应 {summary['n_methods_with_current_gap']} 个方法编号。"
        "KG_FDR_INTERPRETATION 未指定方法编号，保留需求级落位。无编号的功能不另造方法名。"
        "共现使用需求级并集，方法反查保留功能级边界，两者不能相互替代。",
        "",
        "可从索引的 demand_refs 找到 demands 中的 paper_id 与 demand_id，"
        "再根据 functions 内的 gap_ids 查 gap_routes 中的 current_component 和 changes_line。"
        "每条需求的 components 支持复算共现和去重篇数。",
        "",
        "**边界样例**",
        "",
        "- article_100/D009 的图团去重可查 C4 的选材方法。若原文没有跨条件材料匹配的证据，不能仅凭去重操作判定 C4。",
        "- article_003/D320 的 UNIT_ESTIMAND 记录真人参照。保留原需求的 G1、J16 关联供查阅，不据此标注模型实验。",
        "- article_078/D005 的 SMOOTH_LOWESS 只用于历史议员趋势。该行候选留空，不能从旧建议自动加入 F1。",
        "- article_059/D009 的真人答题上限不产生机器侧 G5，其他独立关联仍保留。",
        "",
        "### 附录　涉及论文数最多的 50 种方法",
        "",
        "按涉及的不同论文数降序排列，同篇数按方法编号排序。",
        "",
        "| 排名 | 方法编号 | 方法名称 | 论文数 | 需逐项核验的候选 |",
        "|---:|---|---|---:|---|",
    ])
    for i, r in enumerate(rows[:50], 1):
        label = r["method_label_zh"].replace("|", "&#124;")
        candidates = r["v15_components"].replace(";", "、") or "—"
        lines.append(f"| {i} | `{r['method_id']}` | {label} | {r['n_papers_in_243']} | {candidates} |")
    return "\n".join(lines) + "\n"
