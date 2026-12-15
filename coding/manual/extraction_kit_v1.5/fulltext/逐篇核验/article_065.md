# 065　Prompting Language Models for Linguistic Structure

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_065.txt)　·　[历史编码 MD](../../../../../coding/results/article_065_coding.md)

**15 个物理页，35 项有证据，30 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 三类英语序列标注，逐词限制解码，控制测试句和示例抽样
- 跨规模、示例、标签形式和约束重测，统计混淆矩阵及跨次ρ
- 对Pile自动检索及人工复查，改用类名检验标签先验

**与旧记录对照**　旧MD忽略了固定题集外另重抽材料估计标准误、同规模匹配与多词元归一。自动与人工双渠道限污染核验。词元按真实类别分组并重复施测，句内词元相关。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6) | 改变模型、示例数和标签形式。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 词性准确率、另两项F1。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 五次运行使用固定评测子集，控制运行之间的评测材料差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=9) | 替换任务标签以隔离预训练先验。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5) | 示例数增益随任务和类别变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=8) | 测相关和消融，未检验中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2) | 语言结构以三类词或片段标签恢复测量。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6) | 七模型，真、错位和整数标签等。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=8) | 三任务并用，跨标签类别相关。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7) | 同一批CCONJ命中由自动与人工两法核实，仅限污染子研究。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6) | 按真实标签对不同词元分组，单词元单一类别，句内可能相关。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 同一任务固定千句及每次示例跨模型测试。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6) | 固定测试词元的真实类在词元间，标签改写在词元内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4) | 模型规模跨任务，示例数另与任务交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5) | 示例中见与未见标签的表现跨k-shot运行平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5) | 明说NER随示例增益比另两任务大。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 抽示例尽量覆盖标签，无区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6) | 标签打乱未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 固定模型测试，无自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12) | 训练示例、测试千句随机抽。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 尽量覆盖标签未配平频次。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 每任务固定跨模型数据选择。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4) | Curie与J特意选相近参数量和同示例数。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=8) | 仅秩相关，未校正协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7) | 人工核标签无盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4) | 静态示例数差异非逐次练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 回填当前句，未检验跨句残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6) | 整数标签非判断锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 随机抽示例未测位置偏好。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2) | 受限分类非肯定偏向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4) | 多数标签基线无等级反应。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6) | 换标签隔离先验，未隐瞒评测目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 共用精简模板及同批示例。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6) | 分别指出未见标签两类近零和打乱后ADJ近零，局部地板。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5) | 混淆相关非同源偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=8) | 跨运行标准误，ρ与p。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7) | 以英语词保留含义去原标记，尝试隔离记忆。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=8) | 人工核验检索，替换标签跨类相关。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=9) | 跨模型与三任务，英语边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5) | 五次平均及误差，按词和类别聚合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 只估跨次标准误。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12) | 另做五次材料重抽对比均值和误差。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12) | 为计算成本定量，未作功效估计。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=13) | 排格式失败、改抽样及排单字符检索。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=14) | 预试和检查清单非预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6) | 换标签语义映射未测顺序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2) | 归一标签长度不涉及裁判。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2) | 无用户反馈。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 对照语料标签，无模型裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 每次随机抽示例且尽量覆盖类别。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2) | 分隔符、词复现与否实际比较。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4) | 长句格式问题无位置操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 贪心最高似然，Davinci无限制。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5) | 格式失误无截断或退化证据。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2) | 多词元取平均对数似然。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=9) | Pile全文逐行与标签检索，无法覆盖GPT-3。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4) | 多数基线比较不测跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12) | 硬约束BIO与格式错误切分未测自然语言指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 限定标签集及合法BIO序列。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3) | 无安全测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=15) | 称行为探针但无对应真人实验范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=13) | 五规模曲线，另对照OPT未随规模变好的初试。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5) | 未优化代理得分。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12) | 给出GPT-NeoX-20B、GPT-J-6B等，未固定API日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=13) | 标签顺次回填为单句解码，无对话一致性追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=1)　结构提示逐词回填标签，比较记忆与泛化。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2)　有限格式试验，移除标注句中的原词致下降。多词元标签按平均对数似然。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　三任务七模型。主实验五次、每次十例、固定千句，示例在模型间固定，Davinci不约束。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)　多数标签基线。示例增加对NER增益更大。同规模GPT-J与Curie配对，GPT-3三次。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)　长句格式出错前另评分，跨次比较混淆矩阵ρ及显著性；示例内见与未见标签分开。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)　换错位标签和整数标签，核原标签回退。搜索Pile中UD、逐文档及逐行核测试重叠。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7)　对CCONJ人工逐项核自动过滤，并按BIO查100例。用英语类名替换以控制先验。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=8)　表3对照四种标签，跨类Spearman强相关，词性受真标签影响较大。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=9)　预训练泄漏无法完全排除，GPT-3训练语料不可查，限英语。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=10)　模型和提示研究文献，无本篇新增参数。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=11)　文献至附录，说明进一步消融。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12)　五次重抽测试材料排查固定样本噪声；BIO约束差在标准误内。给设备耗时。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=13)　表6不同规模与示例数；表7单字符标签不检索，列API成本。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=14)　责任清单涉及语料、计算，非新实验。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=15)　清单未答描述统计不抹除正文标准误，无受招募的人类评员。

## 已采纳的英文证据

### A1　自变量　·　1

改变模型、示例数和标签形式。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> Figure 2: Results of the structured prompting evaluation. POS is evaluated on accuracy; the other tasks are evaluated with F1. (a) Results of GPT-NeoX (20B parameters) compared to task baselines. (b) Performance across different model sizes. (c) Performance of GPT-NeoX across different quantities of k demonstrations.

### A2　因变量　·　1

词性准确率、另两项F1。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> Figure 2: Results of the structured prompting evaluation. POS is evaluated on accuracy; the other tasks are evaluated with F1. (a) Results of GPT-NeoX (20B parameters) compared to task baselines. (b) Performance across different model sizes. (c) Performance of GPT-NeoX across different quantities of k demonstrations.

### A3　控制变量　·　1

五次运行使用固定评测子集，控制运行之间的评测材料差异。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> The evaluation subset is held fixed across all five runs, and the evaluation data and selection of demonstrations for each run are fixed across models for each task.

### A4　混淆变量　·　1

替换任务标签以隔离预训练先验。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)　分页文本　本轮定位

> Given these findings, we evaluate the model in a new setting that substitutes an English description of each class (e.g., “adjective”, “person”) for the label in order to control for label leakage while still providing meaningful labels (Section 6.3).

### A5　调节变量　·　1

示例数增益随任务和类别变化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)　分页文本　原引保留

> † : evaluated with greedy unconstrained decoding. sistent with prior prompting results (e.g., Black et al., 2022). However, the extent to which additional demonstrations help varies: NER improves more with larger sizes of k than POS and chunking, likely because labeled spans are more sparse in NER. Notably, in the zero-shot case the model

### A7　操作性定义　·　1

语言结构以三类词或片段标签恢复测量。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> 4 Structured Prompting Results We measure the performance of structured prompting on three sequence tagging tasks.

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=1)　分页文本　原引保留

> We evaluate this approach on part-of-speech tagging, named entity recognition, and sentence chunking, demonstrating strong few-shot performance in all cases.

### A8　水平数与类型　·　1

七模型，真、错位和整数标签等。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> 3.3 Models We report performance on seven language models, ranging from 125 million to 175 billion parameters.

### A9　单一操作化的风险　·　1

三任务并用，跨标签类别相关。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> 4 Structured Prompting Results We measure the performance of structured prompting on three sequence tagging tasks.

### A10　单一方法的风险　·　1

同一批CCONJ命中由自动与人工两法核实，仅限污染子研究。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7)　分页文本　本轮定位

> We also perform a closer analysis of the CCONJ label: we compare each occurrence against all nine English treebanks in UD and manually examine it.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7)　分页文本　本轮定位

> We also observe that every tab-separated instance of CCONJ occurs in the UD treebank format, indicating that this automatic filter is a reasonable estimate of UD data leakage across labels.

### B1　不同实验单位间的条件比较　·　1

按真实标签对不同词元分组，单词元单一类别，句内可能相关。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)　分页文本　本轮定位

> To analyze this, we compare the model’s performance when the label is and is not seen in the demonstration, averaged across k-shot runs. Model performance on unseen tags, and the gain in performance after observing the tag, varies greatly by label class (Figure 4).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)　分页文本　本轮定位

> Some classes are more robust to the shuffled labels than others: the AUX and DET parts-of-speech score within the standard error of the original class performance, whereas ADJ accuracy drops by 96.2% to near zero.

### B2　同一实验单位的配对与重复测量　·　1

同一任务固定千句及每次示例跨模型测试。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　本轮定位

> The evaluation subset is held fixed across all five runs, and the evaluation data and selection of demonstrations for each run are fixed across models for each task.

### B3　混合设计　·　1

固定测试词元的真实类在词元间，标签改写在词元内。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　本轮定位

> The evaluation subset is held fixed across all five runs, and the evaluation data and selection of demonstrations for each run are fixed across models for each task.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)　分页文本　本轮定位

> Some classes are more robust to the shuffled labels than others: the AUX and DET parts-of-speech score within the standard error of the original class performance, whereas ADJ accuracy drops by 96.2% to near zero.

### B4　因子设计　·　1

模型规模跨任务，示例数另与任务交叉。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　本轮定位

> Figure 2: Results of the structured prompting evaluation. POS is evaluated on accuracy; the other tasks are evaluated with F1. (a) Results of GPT-NeoX (20B parameters) compared to task baselines. (b) Performance across different model sizes. (c) Performance of GPT-NeoX across different quantities of k demonstrations.

### B5　主效应　·　1

示例中见与未见标签的表现跨k-shot运行平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)　分页文本　本轮定位

> To analyze this, we compare the model’s performance when the label is and is not seen in the demonstration, averaged across k-shot runs. Model performance on unseen tags, and the gain in performance after observing the tag, varies greatly by label class (Figure 4).

### B6　交互作用　·　1

明说NER随示例增益比另两任务大。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)　分页文本　原引保留

> † : evaluated with greedy unconstrained decoding. sistent with prior prompting results (e.g., Black et al., 2022). However, the extent to which additional demonstrations help varies: NER improves more with larger sizes of k than POS and chunking, likely because labeled spans are more sparse in NER. Notably, in the zero-shot case the model

### C1　随机化　·　1

训练示例、测试千句随机抽。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> Each model is evaluated on 1000 examples randomly sampled from the task test set (see Appendix A.1 for a discussion on how this choice affects performance estimates).

### C3　恒定　·　1

每任务固定跨模型数据选择。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> The evaluation subset is held fixed across all five runs, and the evaluation data and selection of demonstrations for each run are fixed across models for each task.

### C4　匹配　·　1

Curie与J特意选相近参数量和同示例数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)　分页文本　原引保留

> Structured prompting with GPT-3 Table 1 compares two GPT-3 models to the GPT-Neo series on POS tagging.2 We first compare the 6B parameter GPT-Curie (Gao, 2021) to the similarly sized GPT-J model in a 5-shot setting. We find that GPTCurie underperforms GPT-J by 12.7 points; both models also underperform the per-word majority baseline in this setting.

### E5　提示编制与评分线索的影响　·　1

共用精简模板及同批示例。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2)　分页文本　原引保留

> We use a lightweight prompt format with limited natural language guidance about the task provided to the model as shown in Figure 1; the letters “C” and “T” in the figure represent the inputs “Context” and “Tagged” respectively. For each task, we represent each tag with the token or sequence of tokens corresponding to the surface form of the label provided by the dataset.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2)　分页文本　原引保留

> We propose a sequential method for performing sequence tagging with PLMs via in-context learning, which we refer to as structured prompting (Figure 1). The model is given k (context, tagged sequence) pairs as the task demonstration and the example sentence to be labeled. The model then iteratively tags the words in the example with constrained decoding over a fixed set of labels. More specifically, given a set of labels L and an

### E6　天花板与地板效应　·　1

分别指出未见标签两类近零和打乱后ADJ近零，局部地板。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)　分页文本　本轮定位

> However, unseen performance on AUX in POS tagging and MISC in NER is close to 0%.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)　分页文本　本轮定位

> Some classes are more robust to the shuffled labels than others: the AUX and DET parts-of-speech score within the standard error of the original class performance, whereas ADJ accuracy drops by 96.2% to near zero.

### F1　统计结论效度　·　1

跨运行标准误，ρ与p。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> 3.4 Additional Experimental Details We report the mean and standard error across m runs for each experiment.

### F2　内部效度　·　1

以英语词保留含义去原标记，尝试隔离记忆。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)　分页文本　本轮定位

> Given these findings, we evaluate the model in a new setting that substitutes an English description of each class (e.g., “adjective”, “person”) for the label in order to control for label leakage while still providing meaningful labels (Section 6.3).

### F3　构念效度　·　1

人工核验检索，替换标签跨类相关。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7)　分页文本　本轮定位

> We also perform a closer analysis of the CCONJ label: we compare each occurrence against all nine English treebanks in UD and manually examine it.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=7)　分页文本　本轮定位

> We also observe that every tab-separated instance of CCONJ occurs in the UD treebank format, indicating that this automatic filter is a reasonable estimate of UD data leakage across labels.

### F4　外部效度　·　1

跨模型与三任务，英语边界。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=9)　分页文本　本轮定位

> The experiments in this paper focus on English sequence tagging tasks, and it is unclear how well the proposed method generalizes to other languages.

### G1　分析单位　·　1

五次平均及误差，按词和类别聚合。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> We report the mean and standard error across m runs for each experiment. For each of these runs, k demonstrations are sampled from the training dataset at random, with the condition that the k demonstrations cover the label space of the task if possible. We use k = 10 sentences as demonstrations and perform m = 5 runs per experiment unless otherwise stated. Each model is evaluated on 1000 examples randomly sampled from the task test set (see Appendix

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12)　分页文本　原引保留

> For computational reasons, the models are evaluated on a fixed subset of 1000 randomly sampled test examples for each task. As using a smaller evaluation set can introduce noise into our performance estimates, we run a similar experiment on a number of the smaller models but resample the evaluation examples across five runs in addition to varying the demonstrations (Table 4). We find that varying the evaluation examples has a minimal effect on both the average performance and standard error on both POS tagging and NER. A.2 Ablating BIO Constraints

### G3　材料作为随机效应　·　1

另做五次材料重抽对比均值和误差。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> We report the mean and standard error across m runs for each experiment. For each of these runs, k demonstrations are sampled from the training dataset at random, with the condition that the k demonstrations cover the label space of the task if possible. We use k = 10 sentences as demonstrations and perform m = 5 runs per experiment unless otherwise stated. Each model is evaluated on 1000 examples randomly sampled from the task test set (see Appendix

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12)　分页文本　原引保留

> For computational reasons, the models are evaluated on a fixed subset of 1000 randomly sampled test examples for each task. As using a smaller evaluation set can introduce noise into our performance estimates, we run a similar experiment on a number of the smaller models but resample the evaluation examples across five runs in addition to varying the demonstrations (Table 4). We find that varying the evaluation examples has a minimal effect on both the average performance and standard error on both POS tagging and NER. A.2 Ablating BIO Constraints

### G5　研究者自由度　·　1

排格式失败、改抽样及排单字符检索。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=4)　分页文本　原引保留

> setting; many errors arise from format errors in the generated output for longer sentences. If we only 2

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=5)　分页文本　原引保留

> evaluate examples that occur prior to these format errors, performance on that subset of the evaluation data is 72.85 ± 1.3 at k=5 and 78.04 ± 0.8 at k=10.

### J5　少样本示例选择与排列　·　1

每次随机抽示例且尽量覆盖类别。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> We use k = 10 sentences as demonstrations and perform m = 5 runs per experiment unless otherwise stated.

### J6　提示敏感性　·　1

分隔符、词复现与否实际比较。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2)　分页文本　原引保留

> In general, our preliminary experiments with varied prompt formats had little effect on performance. Specifically, performance was stable across the choice of delimiter and other minor formatting differences. However, we note that including the word in the “Tagged” sequence is important; on GPT-J, performance degrades by 84% on POS and 79% on NER when decoding the label sequence

### J8　解码采样与随机波动　·　1

贪心最高似然，Davinci无限制。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> To obtain the tag sequence for each example, we greedily take the top-1 label (with the highest log likelihood) for each word. We also enforce hard constraints for the span-labeling tasks involving BIO tagging (chunking, NER) to ensure a valid

### J10　分词效应　·　1

多词元取平均对数似然。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=2)　分页文本　原引保留

> quence by appending the current word st and the predicted label ℓ̂t to the end of c. Multi-token labels are scored with the average log-likelihood over all 1 P&#124;ℓ&#124; tokens PM (ℓ&#124;c) = &#124;ℓ&#124; i=0 PM (yi &#124;c, y0 , ..., yi−1 ), where yj is the jth subword token in ℓ.

### J11　测试集污染与数据泄漏　·　1

Pile全文逐行与标签检索，无法覆盖GPT-3。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)　分页文本　原引保留

> A likely location for task labels to occur is leaked task examples from pretraining data sources. To test this, we search the Pile for instances of labeled POS and NER data (Table 2, the full results are given in Appendix A.4).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=6)　分页文本　原引保留

> Our analysis shows that task information occurs in the pretraining data, both as labeled examples (Section 6.1) and in other related contexts (Section 6.2). However, we find no evidence of test data leakage. Given these findings, we evaluate

### J14　结构化输出与格式约束　·　1

限定标签集及合法BIO序列。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> To obtain the tag sequence for each example, we greedily take the top-1 label (with the highest log likelihood) for each word. We also enforce hard constraints for the span-labeling tasks involving BIO tagging (chunking, NER) to ensure a valid

### J17　能力变化与指标阈值　·　1

五规模曲线，另对照OPT未随规模变好的初试。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> Figure 2: Results of the structured prompting evaluation. POS is evaluated on accuracy; the other tasks are evaluated with F1. (a) Results of GPT-NeoX (20B parameters) compared to task baselines. (b) Performance across different model sizes. (c) Performance of GPT-NeoX across different quantities of k demonstrations.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　原引保留

> In preliminary experiments, we also tested structured prompting on several OPT models (Zhang et al., 2022). We found their performance was significantly worse and did not scale with model size (up to 66B parameters) on POS tagging and NER. We leave a more thorough examination of this behavior discrepancy for future work.

### J19　评估可复现性与版本依赖　·　1

给出GPT-NeoX-20B、GPT-J-6B等，未固定API日期。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=3)　分页文本　本轮定位

> We use the base GPT-Curie (∼6B parameters) and GPT-Davinci (∼175B parameters) models that have undergone no additional instruction finetuning on POS tagging.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_065.pdf#page=12)　分页文本　本轮定位

> GPT-Neo-125M GPT-J-6B GPT-NeoX-20B

