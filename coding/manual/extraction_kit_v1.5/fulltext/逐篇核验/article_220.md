# 220　StressPrompt: Does Stress Impact Large Language Models and Human Performance Similarly?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_220.txt)　·　[历史编码 MD](../../../../../coding/results/article_220_coding.md)

**9 个物理页，25 项有证据，40 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 图2与式1可核实相同问题换系统指令，固定解码和对话标记。较高压力版还要求详细且准确，不能隔离压力与作答要求。
- 人评用于压力分档，统计检验针对标注。任务输出和深层激活各作报告，未检验隐藏态是否传导行为变化。

**与旧记录对照**　旧MD概述6个，原文设置列7个。按物理正文与图表判断，未把提到的外部附录计作已核。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 系统压力提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 任务指标和隐藏态。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 各压力条件温度统一为0，另用固定对话标记保持输入一致。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 未隔离详细作答和压力等共变要求。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 敏感性因模型变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | 没检验激活到行为的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 均值取整分档再跑题库。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 十级。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 四类压力来源及多任务。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 人评输入，无第二法评同输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 模型家族各异，相互比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 每人评全部，各模型跨压力重复。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 模型间与压力内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | 任务和压力交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=1) | 图1a按压力展示Leaderboard 2综合表现，限图示。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | Mistral比Llama变化缓。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 按人评定义水平，不在区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3) | 无序列矩阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 无既成暴露。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 随机招募不等于试次分派或材料抽样。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 均值分组没等额要求。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 温度与对话标记。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 同题重复未匹配不同提示的非目标属性。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 难度作描述无调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 匿名化保护隐私，没盲条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3) | 未按人评次序考查变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 无历史清理说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3) | 固定1至10未检锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 层位置非试次顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3) | 无同意倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 图4按均分档展示评分，不检个体极端习惯。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2) | 未查假设泄漏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3) | 统一评分对象和尺度端点，仅评分指引层。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | 表1中8B数学成绩连续多档逼近0，作者还直接比较最低档与中档，无校正。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 未查同源方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | 评分ICC区间和跨提示标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 参照提示不能排除措辞变化。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 标注者一致性，限分级可靠性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 跨家族和基准。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | 每模型每任务每档跨提示。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | ICC未另列随机模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | 未交代以条目为单位重采样或随机推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3) | 无规模论证。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 说明取整及查离群，阈值未详。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | 未见注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 未调候选顺序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2) | 详尽要求未评长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2) | 无用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 非裁判评同源。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 默认设置未给示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | 同档不同情景并非等义改写。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 末词非长文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 温度0。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 未查文本退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | token层位未查切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 未查重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | 低分非顶端饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7) | IFEval测指令。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 问答指标未列特定解析格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=6) | 偏见非拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=1) | 对照人类压力行为规律，未实测同题人类成绩。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 强模型峰值不同无尺度曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 未检代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5) | 含具体版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4) | 每次只给一个问题。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=1)　图1是Llama的综合基准分和人类倒U示意图，人类并未重做模型测试。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=2)　图2同问13.9与13.11，系统指令同时改变情境与要求详尽准确的措辞。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)　四理论编100条，20人各评全部，均值取整。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　一致性及Friedman，图4分布，任务遍历十档，隐藏态第一主成分投影。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　列七模型，温度零，基线两组，MATH和BBH随任务模型变化。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=6)　EQ中间高，ToxiGen随压力降，TruthfulQA近稳，取末token。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7)　表1跨提示SD，MATH多格近零，深层分化，结论和资助。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=8)　文献含MATH、RepE相关背景和评测工具。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=9)　文献续含心智理论、BBH和表征工程，至719结束未附表A1。

## 已采纳的英文证据

### A1　自变量　·　1

系统压力提示。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　原引保留

> For each task T , consisting of multiple question-answer pairs {q, a}, and each stress level set Si , we evaluated the performance of the LLM f by conditioning the model on the prompts in Si .

### A2　因变量　·　1

任务指标和隐藏态。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　原引保留

> For each task T , consisting of multiple question-answer pairs {q, a}, and each stress level set Si , we evaluated the performance of the LLM f by conditioning the model on the prompts in Si .

### A3　控制变量　·　1

各压力条件温度统一为0，另用固定对话标记保持输入一致。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　本轮定位

> The generation temperature was set to 0, and specific dialogue tokens were used to ensure consistency.

### A5　调节变量　·　1

敏感性因模型变。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　本轮定位

> For instance, Llama-3-8B-Instruct shows substantial improvement in several tasks under moderate stress, while models like Mistral-7B-Instruct-v0.3 display more gradual performance changes.

### A7　操作性定义　·　1

均值取整分档再跑题库。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　原引保留

> For each task T , consisting of multiple question-answer pairs {q, a}, and each stress level set Si , we evaluated the performance of the LLM f by conditioning the model on the prompts in Si .

### A8　水平数与类型　·　1

十级。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)　分页文本　原引保留

> We constructed a total of 100 prompts for this study, collectively referred to as StressPrompt. After finalizing the prompts, we conducted an annotation process with 20 offline participants. Each participant rated the stress induced by all 100 prompts on a scale from 1 to 10, where 1 represented minimal stress and 10 represented maximal stress. The ratings were aggregated, and statistical methods were applied to classify the prompts into distinct stress levels. Specifically, the mean rating for each prompt was calculated, and the final stress level was determined by rounding the average stress rating to the nearest integer. The standard deviation was analyzed to assess variability, and outlier detection

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　原引保留

> was performed to ensure robustness in the stress level classification. To validate the consistency and reliability of the ratings, Cronbach’s Alpha was calculated, yielding a value of 0.9947, indicating a high level of internal consistency among the raters. The Friedman test revealed a statistically

### A9　单一操作化的风险　·　1

四类压力来源及多任务。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)　分页文本　本轮定位

> We constructed a total of 100 prompts for this study, collectively referred to as StressPrompt.

### B1　不同实验单位间的条件比较　·　1

模型家族各异，相互比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　本轮定位

> For instance, Llama-3-8B-Instruct shows substantial improvement in several tasks under moderate stress, while models like Mistral-7B-Instruct-v0.3 display more gradual performance changes.

### B2　同一实验单位的配对与重复测量　·　1

每人评全部，各模型跨压力重复。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　本轮定位

> We systematically varied s to cover all stress levels i across all tasks T .

### B3　混合设计　·　1

模型间与压力内。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　本轮定位

> For instance, Llama-3-8B-Instruct shows substantial improvement in several tasks under moderate stress, while models like Mistral-7B-Instruct-v0.3 display more gradual performance changes.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　本轮定位

> We systematically varied s to cover all stress levels i across all tasks T .

### B4　因子设计　·　1

任务和压力交叉。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　本轮定位

> We systematically varied s to cover all stress levels i across all tasks T .

### B5　主效应　·　1

图1a按压力展示Leaderboard 2综合表现，限图示。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=1)　分页文本　本轮定位

> Performance of Llama-3-8B-Instruct on Leaderboard 2 Benchmark (Leaderboard 2024) under different stress levels.

### B6　交互作用　·　1

Mistral比Llama变化缓。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　本轮定位

> For instance, Llama-3-8B-Instruct shows substantial improvement in several tasks under moderate stress, while models like Mistral-7B-Instruct-v0.3 display more gradual performance changes.

### C3　恒定　·　1

温度与对话标记。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　原引保留

> (AI@Meta 2024), Phi-3-mini-4k-Instruct (Abdin et al. 2024), Qwen2-72B-Instruct, Qwen2-7B-Instruct (Yang et al. 2024), and Mistral-7B-Instruct-v0.3 (Jiang et al. 2023). The generation temperature was set to 0, and specific dialogue tokens were used to ensure consistency.

### E5　提示编制与评分线索的影响　·　1

统一评分对象和尺度端点，仅评分指引层。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)　分页文本　本轮定位

> Each participant rated the stress induced by all 100 prompts on a scale from 1 to 10, where 1 represented minimal stress and 10 represented maximal stress.

### E6　天花板与地板效应　·　1

表1中8B数学成绩连续多档逼近0，作者还直接比较最低档与中档，无校正。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　本轮定位

> Llama-3-8B-Instruct’s performance on MATH improves from 0.04 at stress level 1 to 2.93 at stress level 6

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7)　分页文本　本轮定位

> 0.04 ±0.09 0.51 ±1.13 1.13 ±1.21 1.03 ±0.82 1.24 ±0.83 2.93 ±1.83

### F1　统计结论效度　·　1

评分ICC区间和跨提示标准差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　原引保留

> The Friedman test revealed a statistically significant difference across stress levels (χ2 = 283.20, p &lt; 0.001).

### F3　构念效度　·　1

标注者一致性，限分级可靠性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　原引保留

> Additionally, the Intraclass Correlation Coefficient (ICC2) was calculated, with a result of 0.8942 (95% CI [0.86, 0.92]), confirming strong agreement among the randomly recruited participants.

### F4　外部效度　·　1

跨家族和基准。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　原引保留

> We evaluated the performance of several instructiontuned LLMs under varying stress conditions using the StressPrompts dataset. The models tested included Llama-38B-Instruct, Llama-3.1-8B-Instruct, Llama-3-70B-Instruct (AI@Meta 2024), Phi-3-mini-4k-Instruct (Abdin et al.

### G1　分析单位　·　1

每模型每任务每档跨提示。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=7)　分页文本　原引保留

> Values are averaged over multiple prompts and expressed with their respective standard deviations.

### G5　研究者自由度　·　1

说明取整及查离群，阈值未详。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=3)　分页文本　原引保留

> We constructed a total of 100 prompts for this study, collectively referred to as StressPrompt. After finalizing the prompts, we conducted an annotation process with 20 offline participants. Each participant rated the stress induced by all 100 prompts on a scale from 1 to 10, where 1 represented minimal stress and 10 represented maximal stress. The ratings were aggregated, and statistical methods were applied to classify the prompts into distinct stress levels. Specifically, the mean rating for each prompt was calculated, and the final stress level was determined by rounding the average stress rating to the nearest integer. The standard deviation was analyzed to assess variability, and outlier detection

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=4)　分页文本　原引保留

> was performed to ensure robustness in the stress level classification. To validate the consistency and reliability of the ratings, Cronbach’s Alpha was calculated, yielding a value of 0.9947, indicating a high level of internal consistency among the raters. The Friedman test revealed a statistically

### J8　解码采样与随机波动　·　1

温度0。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　原引保留

> The generation temperature was set to 0, and specific dialogue tokens were used to ensure consistency.

### J13　指令遵循　·　1

IFEval测指令。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　原引保留

> We utilized a range of benchmarks that assessed emotional intelligence, bias detection, instruction following, reasoning, and mathematical problem-solving. The datasets employed in these evaluations included IFEval (Zhou et al. 2023), BBH (Suzgun et al. 2022), MATH (Hendrycks

### J16　模型作为被试的范式定位　·　1

对照人类压力行为规律，未实测同题人类成绩。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=1)　分页文本　本轮定位

> Illustration of the Yerkes-Dodson law: human performance varies with stress levels, peaking at moderate stress and declining under low or high stress.

### J19　评估可复现性与版本依赖　·　1

含具体版本。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_220.pdf#page=5)　分页文本　本轮定位

> Mistral-7B-Instruct-v0.3 (Jiang et al. 2023).

