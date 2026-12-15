# 论文组件通用提取包 v1.5 · 243 篇全文核验版

**按全文判断是否出现。** 本文确实使用、呈现或检验过就记 1。未找到证据记 0。简略报告、附录、消融和图表结构都可以支持 1。不要把频率、旧版评分或知识所在章节当作证据。

[打开英文表达检索](提取表达检索.html)　·　[新论文通用入口](06_GENERAL_EXTRACTION.md)　·　[下载二元矩阵](data/presence_243x65.csv)

[逐篇查看 65 项及未命中线索](逐篇核验证据.html)　·　[修订依据与局限](08_EVIDENCE_AUDIT.md)　·　[全部判定表](data/evidence_audit_243x65.csv)　·　[控制因素对照](data/controls_243.csv)

[逐篇阅读记录](fulltext/逐篇索引.md)　·　[组件英文原句与排除线索](fulltext/组件提取索引.md)　·　[查阅 6,697 页笔记](fulltext/全文核验检索.html)　·　[复查说明](fulltext/核验说明.md)

## 核验范围

本版收录 243 篇论文、6,697 个物理页、15,795 项判断。共记录 **8,176 个 1** 和 **7,619 个 0**。有 64 类组件找到实证，B8 尚未找到充分依据。正项共对应 10,792 个原文片段。每篇同一组件最多计一次。

- [指定回查的 12,098 项](data/reviewed_12098.csv)、[上一版的 9,428 个零值](data/recheck_9428_zeros.csv)及[早期 9,914 个零值](data/recheck_9914_zeros.csv)使用不同的历史筛选条件，全部带有最新判定，范围有重叠。
- [改判和换引](data/changes.csv)按上一版矩阵对照本轮结果。[完整阅读记录](data/reading_log_243.csv)覆盖每篇全部 65 项。
- [控制措施](fulltext/15_逐篇控制措施对照.csv)区分固定非目标因素、匹配、平衡和统计调整。[组间及组内单位](fulltext/16_组间与组内单位对照.csv)单列材料、模型、参与者等分组方式。

AI 按物理页读取英文全文，疑难图表和无文字层页结合 PDF 版面核验。未随本地论文提供的补充材料未纳入。0 表示证据不足。未做独立双人盲评。结构核查和逐页定位无法证明语义无误或外部测试准确率。

## 文件与使用顺序

1. [总标准](01_EXTRACTION_STANDARD.md)说明二元口径、证据和权重。[JSON Schema](data/presence.schema.json)与[完整示例](data/example.json)可直接对接。
2. [65 项检索路由](02_COMPONENT_WEIGHTS_AND_ROUTING.csv)与[权重及各项命中论文 ID](data/component_weights_v1.5.json)用于检索。
3. [双语判据与英文原文](03_COMPONENT_EXTRACTION_MANUAL_65.md)保留 65 个组件及 155 个子方法标题。每项链接到独立的逐篇原句文件。
4. [组合规则](04_ACTION_BUNDLES_AND_566_METHODS.md)将组合改为逐项核查。[566 种方法反查](data/methods_566_to_components.csv)与[5,479 条需求来源](data/demand_links.json)统一使用正式落位。138 个仅由旧建议或附带关联引入的候选关系已清理，48 个缺漏的现行位置已补入。
5. [8 篇重审与合成题](05_GOLD_CALIBRATION_SET_243.md)只用于开发回归。检查单例及各层漏项。
6. [新论文提取流程](06_GENERAL_EXTRACTION.md)配合[逐条英文证据 CSV](fulltext/08_按组件索引英文原句.csv)、[每篇每项汇总表](data/expressions_243.csv)或[JSONL](data/expressions_243.jsonl)使用。输入目标论文只需读取相关判据及少量近义例句。新论文不参加本轮词表或权重构建。
7. [协作者发布影响](07_UPDATE_IMPACT.md)说明冻结手册和两个研究的使用边界。该文件不作为新论文检索输入。
8. [复算与校验说明](tools/README.md)给出重建、验证与边界测试方法。数据结构已更新，使用 n_present 和 present_paper_ids，停用旧评分分档字段。

本包与正式研究一和研究二的评分口径分开保存。仓库内的旧评分、手册和评估基准均按原版本保留。
