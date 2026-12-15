# llm-behavior-experiment

中关村学院科研实践营项目 · 面向大语言模型行为实验的组件资源库与协议生成平台

---

## 当前可用材料

| 内容 | 阅读入口 |
|---|---|
| 65项实验组件编码手册（v1.5 融合定稿版） | [中文版 v1.5](coding/manual/实验组件_v1.5.md) · [English Edition v1.5](coding/manual/Experimental_Design_Components_v1.5_EN.md) · [中英术语与文献来源对照表](coding/manual/Terminology_and_Sources_v1.5.md) |
| 论文组件通用提取（243 篇全文核验 · 6,697 页） | [提取包入口](coding/manual/extraction_kit_v1.5/README.md) · [逐篇核验证据](coding/manual/extraction_kit_v1.5/逐篇核验证据.html) · [逐篇 MD](coding/manual/extraction_kit_v1.5/fulltext/逐篇索引.md) · [65 项英文表达](coding/manual/extraction_kit_v1.5/fulltext/组件提取索引.md) · [上一版 9,428 个 0 的复审](coding/manual/extraction_kit_v1.5/data/recheck_9428_zeros.csv) · [早期 9,914 个 0 的流转](coding/manual/extraction_kit_v1.5/data/recheck_9914_zeros.csv) · [修订与证据说明](coding/manual/extraction_kit_v1.5/08_EVIDENCE_AUDIT.md) · [通用提取版](coding/manual/extraction_kit_v1.5/06_GENERAL_EXTRACTION.md) · [离线检索页](coding/manual/extraction_kit_v1.5/提取表达检索.html) · [243 × 65 矩阵](coding/manual/extraction_kit_v1.5/data/presence_243x65.csv) · [评估方案衔接](coding/manual/extraction_kit_v1.5/07_UPDATE_IMPACT.md) |
| 英文版组件提取文件（供现有 Skill 使用） | [英文接入说明](coding/manual/extraction_kit_v1.5_EN/START_HERE.md) · [单文件提取标准](coding/manual/extraction_kit_v1.5_EN/runtime/01_EXTRACT.md) · [结构化判据](coding/manual/extraction_kit_v1.5_EN/runtime/02_COMPONENTS.json) · [输出格式](coding/manual/extraction_kit_v1.5_EN/runtime/03_OUTPUT.schema.json) · [文件清单与用法](#english-component-extraction) |
| 训练后的65项机器行为实验组件 | [11月25日定稿组件库](coding/manual/machine_behavior_library_2026-11-25/README.md) · [完整组件手册](coding/manual/machine_behavior_library_2026-11-25/COMPONENTS.md) |
| 如何用开发论文修订组件库 | [训练方法标准 v1.4](coding/manual/machine_behavior_library_2026-11-25/TRAINING_METHOD.md) · [集中改动记录与381项缺口去向](coding/manual/machine_behavior_library_2026-11-25/CHANGES.md) |
| 历史训练材料 | [11月22日版本](coding/manual/machine_behavior_library_2026-11-22/README.md)：保留K方法与当时记录；当前完整正文和方法标准见上方11月25日版本。 |
| 训练前69项组件的定义与使用要求 | [组件手册v1.4](coding/manual/实验组件_v1.4.md) |
| 旧243篇的组件支持与知识缺口 | [243篇分析成果](analysis/literature_component_coverage/README.md) |
| 新109篇评测候选文献的方法需求与组件关系 | [109篇对应成果](analysis/test_candidate_component_matching/README.md) |
| 首轮十个研究问题与筛选标准 | [十题原话与中文](analysis/test_question_selection/README.md) · [筛选标准](analysis/test_question_selection/SELECTION_STANDARD.md) · [工作簿与挑选依据](analysis/test_question_selection/首轮十个研究问题.xlsx) |

论文正文与两批文献的筛选范围见[文献总入口](literature/README.md)。两批成果分别保留，具体用途和统计口径见下文。

## English component extraction

**Release `1.5-fulltext-r5` · 2026-12-15.** Start with [the English guide](coding/manual/extraction_kit_v1.5_EN/START_HERE.md). Give your existing skill one complete, page-numbered target paper per run. Choose **one** of the two input formats below.

| Use | Files | How to use them |
|---|---|---|
| Single reference file | [01_EXTRACT.md](coding/manual/extraction_kit_v1.5_EN/runtime/01_EXTRACT.md) | Load the complete instructions, 65 decision rules and output contract together. |
| Structured input | [02_COMPONENTS.json](coding/manual/extraction_kit_v1.5_EN/runtime/02_COMPONENTS.json) · [03_OUTPUT.schema.json](coding/manual/extraction_kit_v1.5_EN/runtime/03_OUTPUT.schema.json) | Pass the instructions and all 65 entries. Use the schema to constrain or validate the result. |
| Optional retrieval | [Action guide](coding/manual/extraction_kit_v1.5_EN/reference/04_ACTIONS.md) · [Worked examples](coding/manual/extraction_kit_v1.5_EN/reference/05_WORKED_EXAMPLES.md) · [English expressions](coding/manual/extraction_kit_v1.5_EN/reference/06_TRAINING_EXPRESSIONS.jsonl) · [566 method mappings](coding/manual/extraction_kit_v1.5_EN/reference/07_METHOD_ROUTES.csv) | Search 10,792 excerpts supporting 8,176 positive decisions across 243 development papers. Cite only the target paper. |
| Operator checks | [Run instructions](coding/manual/extraction_kit_v1.5_EN/operator/OPERATIONS.md) · [Page markers](coding/manual/extraction_kit_v1.5_EN/operator/mark_pages.py) · [Single result](coding/manual/extraction_kit_v1.5_EN/operator/validate.py) · [Zero review](coding/manual/extraction_kit_v1.5_EN/operator/RECHECK.md) · [Batch checks and export](coding/manual/extraction_kit_v1.5_EN/operator/check_batch.py) | Verify page references and exact quotes, then export the binary matrix and supporting evidence. Review the meaning of each citation separately. |
| Synthetic example | [Source](coding/manual/extraction_kit_v1.5_EN/operator/demo/sources/demo-01.txt) · [Result](coding/manual/extraction_kit_v1.5_EN/operator/demo/results/demo-01.json) · [Review log](coding/manual/extraction_kit_v1.5_EN/operator/demo/reviews/demo-01.json) | Test the interface before running held-out papers. |
| Version and provenance | [Frequency weights](coding/manual/extraction_kit_v1.5_EN/operator/frequency_weights.csv) · [Release record](coding/manual/extraction_kit_v1.5_EN/operator/release.json) · [Checksums](coding/manual/extraction_kit_v1.5_EN/SHA256SUMS) | Verify the release. Frequencies can prioritize rechecks but cannot decide labels. |

Return one JSON object per paper with exactly 65 integer decisions. Record **1** for documented use anywhere in the paper, including an appendix or local check. Recheck every provisional **0** for implicit evidence and record remaining gaps in a separate log.

The distribution is named `Component_Extraction_v1.5_EN.zip`. The separate `Component_QA_v1.5_EN.zip` contains 52 boundary cases and the eight-paper development checks. Keep `operator/` and QA answers out of extraction sessions. Report assisted full-paper results separately from [the frozen study evaluations](coding/manual/extraction_kit_v1.5/07_UPDATE_IMPACT.md).

## 文献中的组件使用与知识缺口

基于243篇已入选文献，查看69项组件的使用频率、方法知识支持及381项具体补充建议。

- [成果阅读入口](analysis/literature_component_coverage/README.md)：先看两张主要结果表，再用真实论文例子理解单元、事实和方法需求。
- [可筛选工作簿](analysis/literature_component_coverage/tables/组件覆盖与补缺.xlsx)：组件频率、具体缺口、方法关联及文献索引；A/B链接需随完整目录使用。
- [整理标准与统计口径](analysis/literature_component_coverage/METHODS.md)：计数、支持等级与证据定位。

本成果评价组件知识对论文方法的支持，与 `coding/results/` 的论文设计和报告评分分开；知识覆盖不等于实验复现成功。

## 109篇评测候选文献与组件需求对应

从新增文献的具体研究方法出发，整理其与现有69项组件的关系，供后续评测任务设计查阅。

- [成果阅读入口](analysis/test_candidate_component_matching/README.md)：109篇文章、279条方法需求及705条需求与组件关系，涉及39项组件。
- [可筛选工作簿](analysis/test_candidate_component_matching/tables/109篇文献组件需求配对.xlsx)：文章目录、需求对应和组件反查；下载完整仓库后可沿相对链接查阅依据和正文。
- [论文全文与索引](literature/test_candidates/README.md)：109篇主版本PDF、来源和当前时间资格。
- [整理方法与统计口径](analysis/test_candidate_component_matching/METHODS.md)：原文事实、需求、组件对应及解释边界。

本成果整理的是方法需求与组件的关系，未新增组件或生成正式评测task。时间依据支持104篇，另5篇待补；最终测试集尚未定稿。旧243篇成果继续用于组件知识分析，两批结果分别保留。

## 平台模块规划

以下为平台的三个模块方向。当前main中的`components/`、`constructs/`、`protocols/`和`runner/`只有占位文件；现有组件知识文档位于`coding/manual/`。

| 模块 | 说明 | 对应目录 |
|---|---|---|
| 行为实验组件资源库 | 把实验范式拆成可复用的最小单元（刺激模板、应答格式、计分逻辑） | `components/` |
| 协议生成 Copilot | 由构念与实验目标出发，生成结构化实验协议 | `constructs/`, `protocols/` |
| 实验 Runner | 执行协议、调用模型、记录原始输出与日志 | `runner/` |

## 目录结构

```
literature/     论文正文、文献索引与筛选依据
coding/         组件手册、编码规则与论文设计和报告评分
analysis/       组件知识覆盖、候选文献需求对应与研究问题选材
components/     组件实现（预留）
constructs/     构念体系与结构定义（预留）
protocols/      实验协议及版本记录（预留）
runner/         实验执行与日志（预留）
docs/           会议纪要、设计文档、周报（预留）
```
