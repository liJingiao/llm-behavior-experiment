# 217　Advancing Spatial Reasoning in Large Language Models: An In-Depth Evaluation and Enhancement Using the StepGame Benchmark

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_217.txt)　·　[历史编码 MD](../../../../../coding/results/article_217_coding.md)

**8 个物理页，30 项有证据，35 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 本地八页会议版，正文提及的arXiv附录未附。表2核的是干扰版和干净版模板错误率，图4模型比较在干净集。100%跨跳解是规则引擎；Davinci加ASP有两处解析错误。ToT建链统一用GPT4，后续推理才换模型。
- 图4样本量比较固定10示例，表4基线与CoT用分跳五示例。涉及GPT4和ToT的20题与其他100题要分开，不能推断逐题配对或规模因果。图4有随机水平参考线，不是随机分派。

**与旧记录对照**　纠正噪声条件范围。补模板混淆、跨跳间差、子步骤读出和搜索状态。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 提示与模型。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 固定10示例及建链者。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 模板错误随跳数增多，修正过滤。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 不同跳数模型差。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 解析器替换并测解析错误追踪下游错误，非正式中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 候选宽度与示例。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 样本三档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 明示只测StepGame。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 不同求解法非多法评同答。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 按跳数分开的题组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 同一Turbo测不同示例。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 各跳材料组间与同一模型跨提示，未证逐题对齐。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 提示与跳数交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 分格无边际平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 模型差随跳数缩小。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 各跳取定额未述块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 未见方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 主动构造测试。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 随机生成推理候选非随机抽题或分派。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 每跳100题与10示例各跳一题。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | CoT温度0。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 同跳示例为策略本身，未配平题外属性。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 无调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 无盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 跳数非练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 搜索状态非任务间残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=4) | 坐标非判断范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3) | 方向反转举例非序位测试。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 非同意判断。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 三类状态未查中点风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 未检线索泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 按步统一提示。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 逻辑结合方法跨跳满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 自评候选未验证同源偏误。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 作者说可能波动，未报告方差量或检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 排除标签模板错配。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 逐模板检验语义及样本量稳定性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 明确限单基准。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 每跳题与准确率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 改题数未做跨题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 样本敏感性非精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=4) | 不能确定原意的剔除。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 未注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 未测候选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 长提示猜测非回答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 未测迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 检验链接非来源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 三组。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 换示例和算法非等义改述。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 跳数非窗口深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 温度和候选数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 死路非重复文本。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 成本非切分诊断。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=4) | 模板错配非污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 现有基准被专用解攻克，提出更难版，非通用模型普遍满分。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 实检候选延链是否合法。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 可行性三标签转分。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 搜索失败非拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 人会觉得难仅猜测。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 型号间差非规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7) | 规则解泛化限制非代理优化对照。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6) | 具体型号。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5) | 多次调用更新未用关系与链状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=1)　修正StepGame区分映射和推理。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=2)　模板加ASP无需LLM，另做CoT和ToT。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)　图1与2单跳和十跳，214模板14错。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=4)　错误率随跳数上升，四种无法复原，坐标偏移与推理分解。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)　每态两候选，验证延链，BFS留三，附录仅指向另一版本。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　温度、三种示例、样本数敏感性和语义解析错误。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7)　表4建链统一GPT4，样本20与100不同，横线缺测。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=8)　致谢分工文献。

## 已采纳的英文证据

### A1　自变量　·　1

提示与模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7)　分页文本　原引保留

> The middle section illustrates the performance of the Turbo model under three distinct prompting settings: 5shot(1,3,5,7,10), 10shot, and 5shot separate.

### A2　因变量　·　1

准确率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　本轮定位

> The numbers in the table indicate accuracy scores, with higher values indicating better performance.

### A3　控制变量　·　1

固定10示例及建链者。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7)　分页文本　本轮定位

> The right portion showcases the performance of two models - Davinci and Turbo - using 10shot prompting.

### A4　混淆变量　·　1

模板错误随跳数增多，修正过滤。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)　分页文本　本轮定位

> Table 2 displays the percentage of examples containing sentences derived from incorrect templates, which hints at a rising trend in inaccuracies as k increases, suggesting a potential cumulative impact.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=4)　分页文本　本轮定位

> For such templates, a unique correction could not be chosen, necessitating the removal of the sentences that use these template from the dataset.

### A5　调节变量　·　1

不同跳数模型差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　原引保留

> size. The StepGame spatial reasoning task requires the comprehension of sequential spatial connections and the ability to draw deductions from them. According to the right subplot of Figure 4, the Davinci model generally outperforms the Turbo model across varying levels of task complexity (number of hops). The differences in performance between the two models are more significant at lower complexity levels, but they appear to converge as the complexity increases.

### A6　中介变量　·　1

解析器替换并测解析错误追踪下游错误，非正式中介。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=2)　分页文本　本轮定位

> Remarkably, we achieved 100% accuracy for almost all hops, with only 2 errors among 1000 test examples, which were due to GPT-3’s incorrect semantic parsing.

### A7　操作性定义　·　1

候选宽度与示例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　原引保留

> Resolution for the Benchmark The results of our resolution (sentence-to-relation mapping + ASP-based reasoning) are displayed in the ‘Map+ASP’ row of Table 4. The numbers in the table indicate accuracy scores, with higher values indicating better performance. This demonstrates the proficiency achieved in spatial relation mapping and multi-hop spatial reasoning, all without encountering any errors. GPT for Relation Extraction + ASP for Reasoning We

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　原引保留

> achieve approximately 90% accuracy for lower hops and 88.3% accuracy for 10-hop reasoning. They attribute 10.7% of the inaccuracies to data-related concerns. We provide an evaluation of their approach onthe corrected dataset, with the results displayed in the “Curie+ASP” and “Davinci+ASP” rows. Among the 1000 test examples (100 for each k), only 2 errors were encountered with Davinci. caused by semantic parsing: the sentence “If E is the center of a clock face, H is located between

### A8　水平数与类型　·　1

样本三档。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　原引保留

> According to the right subplot of Figure 4, the Davinci model generally outperforms the Turbo model across varying levels of task complexity (number of hops).

### A9　单一操作化的风险　·　1

明示只测StepGame。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7)　分页文本　本轮定位

> This paper focuses on StepGame; future studies could extend our findings to other benchmarks.

### B1　不同实验单位间的条件比较　·　1

按跳数分开的题组。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)　分页文本　本轮定位

> For each k value, the StepGame dataset includes 10,000 test samples.

### B2　同一实验单位的配对与重复测量　·　1

同一Turbo测不同示例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7)　分页文本　本轮定位

> The middle section illustrates the performance of the Turbo model under three distinct prompting settings: 5shot(1,3,5,7,10), 10shot, and 5shot separate.

### B3　混合设计　·　1

各跳材料组间与同一模型跨提示，未证逐题对齐。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)　分页文本　本轮定位

> For each k value, the StepGame dataset includes 10,000 test samples.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7)　分页文本　本轮定位

> The middle section illustrates the performance of the Turbo model under three distinct prompting settings: 5shot(1,3,5,7,10), 10shot, and 5shot separate.

### B4　因子设计　·　1

提示与跳数交叉。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　原引保留

> We examine the effect of the number of test examples. Specifically, we wanted to determine whether evaluating on a limited number of test examples could introduce inaccuracies. To achieve this, we conducted tests on a clean, filtered test set for k-hop reasoning (k ∈ [1, 10]), thereby covering a range of task complexities. Tests were carried out on 30, 100, and 1000 test examples to assess the impact of the number of test examples on the evaluation.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　原引保留

> size. The StepGame spatial reasoning task requires the comprehension of sequential spatial connections and the ability to draw deductions from them. According to the right subplot of Figure 4, the Davinci model generally outperforms the Turbo model across varying levels of task complexity (number of hops). The differences in performance between the two models are more significant at lower complexity levels, but they appear to converge as the complexity increases.

### B6　交互作用　·　1

模型差随跳数缩小。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　原引保留

> size. The StepGame spatial reasoning task requires the comprehension of sequential spatial connections and the ability to draw deductions from them. According to the right subplot of Figure 4, the Davinci model generally outperforms the Turbo model across varying levels of task complexity (number of hops). The differences in performance between the two models are more significant at lower complexity levels, but they appear to converge as the complexity increases.

### C2　平衡　·　1

每跳100题与10示例各跳一题。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　本轮定位

> Among the 1000 test examples (100 for each k), only 2 errors were encountered with Davinci.

### C3　恒定　·　1

CoT温度0。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)　分页文本　原引保留

> We use the Azure OpenAI Service for ChatGPT (3.5-Turbo) and GPT-3 (Davinci), and GPT-4 API access. To yield more concentrated and deterministic results, we set the temperature to 0 in CoT experiments. In ToT experiments, we follow

### E5　提示编制与评分线索的影响　·　1

按步统一提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)　分页文本　本轮定位

> For the start object (i = 0), we use the prompt “Start with o0 . According to” and for the middle objects (i ≥ 1), we use the prompt “Then search for oi . According to”.

### E6　天花板与地板效应　·　1

逻辑结合方法跨跳满分。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=2)　分页文本　本轮定位

> Remarkably, we achieved 100% accuracy for almost all hops, with only 2 errors among 1000 test examples, which were due to GPT-3’s incorrect semantic parsing.

### F2　内部效度　·　1

排除标签模板错配。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)　分页文本　本轮定位

> Table 2 displays the percentage of examples containing sentences derived from incorrect templates, which hints at a rising trend in inaccuracies as k increases, suggesting a potential cumulative impact.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=4)　分页文本　本轮定位

> For such templates, a unique correction could not be chosen, necessitating the removal of the sentences that use these template from the dataset.

### F3　构念效度　·　1

逐模板检验语义及样本量稳定性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=3)　分页文本　原引保留

> Table 1 presents a detailed enumeration of errors in the relation-to-sentence mappings identified in StepGame. Out of the 214 templates examined, 14 were found to contain errors. Of the eight different relationship mappings available, only o1 above o2 and o1 lef t o2 are devoid of mistakes.

### F4　外部效度　·　1

明确限单基准。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7)　分页文本　本轮定位

> This paper focuses on StepGame; future studies could extend our findings to other benchmarks.

### G1　分析单位　·　1

每跳题与准确率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　原引保留

> test set for k-hop reasoning (k ∈ [1, 10]), thereby covering a range of task complexities. Tests were carried out on 30, 100, and 1000 test examples to assess the impact of the number of test examples on the evaluation.

### G5　研究者自由度　·　1

不能确定原意的剔除。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=4)　分页文本　原引保留

> For such templates, a unique correction could not be chosen, necessitating the removal of the sentences that use these template from the dataset.

### J5　少样本示例选择与排列　·　1

三组。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　原引保留

> Experimental Results Evaluation Results Results of the Improved Methods Influence of Scale of Test Examples We employ the clean 10shot prompting setting.

### J8　解码采样与随机波动　·　1

温度和候选数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)　分页文本　原引保留

> To yield more concentrated and deterministic results, we set the temperature to 0 in CoT experiments.

### J12　基准饱和　·　1

现有基准被专用解攻克，提出更难版，非通用模型普遍满分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=7)　分页文本　本轮定位

> The effective resolution of the StepGame benchmark prompts a need for more challenging versions.

### J13　指令遵循　·　1

实检候选延链是否合法。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)　分页文本　本轮定位

> A check is made (CheckExtn(c))) to see if the proposal made is a real candidate extension.

### J14　结构化输出与格式约束　·　1

可行性三标签转分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)　分页文本　本轮定位

> The three types of outputs - ‘sure’, ‘likely’, and ‘impossible’ - are converted into numerical scores

### J19　评估可复现性与版本依赖　·　1

具体型号。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=6)　分页文本　本轮定位

> text-davinci-003

### J20　多轮对话中的一致性变化　·　1

多次调用更新未用关系与链状态。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_217.pdf#page=5)　分页文本　本轮定位

> the LLM considers the tree state Si−1 built up to that step.

