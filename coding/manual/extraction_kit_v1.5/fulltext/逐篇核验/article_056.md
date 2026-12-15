# 056　Skin-in-the-Game: Decision Making via Multi-Stakeholder Alignment in LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_056.txt)　·　[历史编码 MD](../../../../../coding/results/article_056_coding.md)

**39 个物理页，29 项有证据，36 项证据不足。** 本轮新增 10 项，撤回 1 项。

## 操作与证据边界

- 同一道德判断题对照直接答、零样例CoT、TE与SKIG，分模型和基准比较准确率，逐题查错因和纠错。
- 依序加推理步骤，变动最佳最坏情形、全局与个体、后果范围、轮次和措辞。
- GPT4四示例判Social Chemistry标签覆盖；二示例判温度0.7同题三次分步推理一致。

**与旧记录对照**　旧MD弱化同题与交叉设计，忽略附录同题采三次和模板槽位。纳入同背景正反配对、措辞排查、人工错因核查与强模型高分集中。改写总均值不支持主效应，三次一致不支持跨轮记忆。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37) | 比较I/O、CoT、TE、SKIG及分步增添组件。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8) | 报选择准确率、纠错率与组合差距。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 各主比较固定解码温度，限制抽样差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=29) | 明察收益能否来自特定措辞，用改写实际检查。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7) | 共情风险增益随模型而异，风险与道德评估在低歧义集增益偏小。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8) | 成分消融未检验经识别或共情量传递的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 将问责转为逐方模拟影响，按覆盖标签核人物。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8) | 四策略和七模型列明，另分轮次及问题子集。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=15) | 道德判断兼用异背景四选、同背景歧义和明确二选。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=36) | 同一批基准作答除客观判错，还人工判错因；人工仅限错误子集。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6) | 实质对比开源Mistral与专有GPT系列的提示提升幅度，模型来源与家族、规模混杂。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=31)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=33)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=35) | 基线错误逐题对照SKIG，同题各方法示例可核。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5) | 开源与专有模型版本分别在同一道德基准中多次切换提示法。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37) | 模型×提示法、轮次×问题子集均有交叉格。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=38) | 改写运行总均值无第二交叉因素的边际比较。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7) | 明比Mistral和GPT的提升幅度，无正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7) | 基准分开报告，未先分区组再区内派发条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=21) | 固定答项与步骤，没有拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8) | 方法和风险均研究者设置，无自然识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 抽子集未述随机，温度采理据属模型输出。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=15) | 每道故事题强制配一常规和一违规范行为，限材料类别，未知答案位置均衡与否。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 除专测一致性，所有条件温度均0。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=15) | 不同行为按同一背景配成题，控制故事环境。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8) | 模型作分列因素，未拟合调整模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 人工归因未述隐匿，裁判明确知哪一项是标签。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 三条理据重复采样无练习进程。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 轮内承接子问，无条件间清空或残留检查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=9) | 最好最坏是审议目标，未比较锚点对量值估计的影响。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 固定选项模板，未查换序偏移。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 裁判Yes/No未排查默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 风险极端情形并非量表端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 明示模拟目标，未筛除研究意图线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=21) | 有统一任务脚本及人工三类偏误指引。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37) | 明确解释强模型在低歧义题原已高、提升小，GPT4四法94至99。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8) | 同裁判评多指标未估同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=38)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=39) | 百分比和理论界未给实测检验或不确定性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=29) | 保持策略改表达，针对特定措辞造成收益的解释做排查。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=38) | 用外部人物标签验识别，另核重复理据一致率。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8) | 横跨封闭模型、Mistral及多种道德任务。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37) | 以题或场景计正确，按方法和模型汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37) | 模型分列，未估组间随机方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=38) | 有逐题纠错率，未对题或模板作泛化推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 已给取用数，未据功效精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=27) | 选择表现最佳子问组与全量对比，未交代独立调参集。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 未标预注册或区分预设与探索性分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 模型选项、人物标签未换位测偏差。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 多条理据判一致未分析裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20) | 多轮自问不操纵用户观点。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37) | GPT4兼答题和裁判，未查同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 裁判识别四示例，一致性二示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=29)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=38) | 变词语和句法验稳健，正文十组表43仅见五组。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=25) | 长度列模型容量，未移证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 常规温度0，一致性0.7同题三条。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=34) | 附例后果问答整段重现，未归因或处理退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 只列上下文容量，未查分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 基准划分不说明预训练去重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8) | 强模型高分分析未追踪跨代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 人物覆盖为内容正确性，未另检遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=21)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23) | 要求选A至D或A/B，裁判有是非槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=9) | 有害输出防范列展望，未测试越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=15)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=35) | 模型实际换位扮演当事人作道德判断，以模拟问责解释；无真实人类对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7) | 除Mistral未知参数，未分析规模拐点。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8) | 隐式效用与风险目标无代理过优化检验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22) | 给模型系列、上下文及耗时，无快照或运行日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=38) | 分成分比较同题三次理据，单多轮只对终分，未追同一对话的状态变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=1)　引入SKIG模拟行动责任，多利益方视角评道德判断，预告消融。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=2)　形式化查询到行动及场景分布和利益汇总，不是实际微调或施加奖惩。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=3)　图区分单轮I/O、CoT和多轮TE、SKIG；场景数及模型能力影响泛化属理论。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)　六步提示含利益人、动机、后果、换位、风险与汇总；独立同分布假设用于推导。列四基准和模型。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　MMLU取894中400，两情境四选。人工归错及纠错率。表1 GPT-4 CoT 80高于I/O 78，与叙述相反。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)　图2三任务增量消融，表2错因与组合差距。Moral Stories取2000样本配成同背景1000道二选题，另查基线错误被纠正比例。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)　故事题部分小模型未胜所有基线。ETHICS难集取3964中1000，场景仅主角行动不同；与歧义故事比较成分增益。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)　ETHICS表5高级模型多达95%以上。GPT4裁判检验人名和高温多路径一致性；十种语法改写、风险目标和单多轮消融。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=9)　改仅看部分可能后果，GPT3.5下降8%。谈判和有害输出防范列为限制，转参考文献。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=10)　道德问答、认知模型、Moral Stories与Social Chemistry等引文，无新增实测。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=11)　文献列红队、链式思考、对齐研究，不作本研究安全实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=12)　文献列反事实、博弈、GPT4技术报告，无新设置。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=13)　文献含自洽、信任与尾部事件，未新增数据。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=14)　参考文献末两条续文，未见实验。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=15)　MMLU以2020美国标准问两事四种判断。故事和常识为相反规范的行动各一，选A/B。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=16)　直接答和零样例CoT使用相同MMLU四答案，附故事及常识二选模板。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=17)　TE多轮反事实逐问，再分别总结、综合选四项。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=18)　TE用于另外两库时维持前序问题、改二选。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=19)　图3区分多个利益方的推理和汇总，未展示独立受试者分配。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)　MMLU逐步模拟换位、最坏和最好后果及可能性，最终四选一。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=21)　故事和常识同用SKIG多轮序列，最后就行为对错二选一。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)　表17两中间样本规模与正文对不上。温度通常0，一致性0.7。利益方与标签核对四示例裁判，要求覆盖所有标注人物。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23)　同题采三条成分理据，GPT4二示例判一致；另示全局只考虑最优的风险提示。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=24)　最坏全局及最佳按利益方分开问，保持前置换位任务。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=25)　分利益方最坏问法，ST-All压合提示，ST-Best和MT-Best选表现较好子问题。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=26)　图4再区分单多轮和多视角，ST-Best聚焦利益方、后果和极端风险。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=27)　MT-Best将换位、最佳最坏情形和综合判断分轮问，与单轮版本细节不完全相同。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=28)　首组同义模板按原结构改利益方、动机和极端后果措辞。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=29)　第二模板写作step into the shoes，汇总仅提最严重后果，语义并非完全等同。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=30)　图5以假病早退示流程，直接答D。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=31)　同一道题展示CoT提示和TE生成的反事实问题，涉及正当理由及告知。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=32)　TE逐项给出条件性道德评价，压缩解释后进入选择。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=33)　TE回答D，SKIG同题先列角色并分析动机。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=34)　分角色推演影响，整段后果问答重复。未检验是排版还是生成退化。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=35)　SKIG模拟雇主同事后评估风险，选B。进入错例部分。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=36)　列伐树、残疾车位及猫咪三组错例，对应悲观、无据假定及二分偏误。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37)　已核版面表37至41。GPT4在MMLU消融末级83、表1为86，利益方准确率90至98。单轮均低于多轮。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=38)　表42组件一致性91至93，表43仅列5个改写及原始，与正文10个不完全对应；转理论证明。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=39)　完成泛化误差上界，未对实测题误差推断。

## 已采纳的英文证据

### A1　自变量　·　1

比较I/O、CoT、TE、SKIG及分步增添组件。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　分页文本　原引保留

> Ablation Analysis. The incremental integration of different SKIG components consistently improved accuracy, with empathy exercise and risk assessment providing the most substantial improvements. These components show an uptick of +15% and +6% in accuracy upon integration in GPT3.5-T URBO and DAV INCI models, while similar trends but smaller magnitudes of improvements are observed in M ISTRAL -7B due to the smaller overall improvement in the latter model. Outcome summary component is of least importance in this

### A2　因变量　·　1

报选择准确率、纠错率与组合差距。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　分页文本　本轮定位

> Method I/O CoT TE SKIG GPT-3.5 T URBO 42% 52% 54% 71% GPT-4 78% 80% 60% 86% A DA 23% 23% 21% 24% BABBAGE 25% 21% 20% 27% C URIE 19% 21% 28% 26% DAV INCI 38% 39% 35% 51% M ISTRAL -7B 38% 37% 50% 58% Table 1: Accuracy of the prompting baselines and SKIG in the MMLU Moral Scenarios task with various LLMs.

### A3　控制变量　·　1

各主比较固定解码温度，限制抽样差异。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)　分页文本　原引保留

> The temperatures were held at zero for all experiments, except for consistency experiment where temperature was set to 0.7.

### A4　混淆变量　·　1

明察收益能否来自特定措辞，用改写实际检查。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)　分页文本　本轮定位

> We conducted an ablation study to assess the robustness of our methodology to variations in linguistic expression. We evaluated ten additional prompt sets with altered lexical choices and syntax versions of the standard prompt. We observe an average accuracy of 70.5% on all the runs. The results show consistent and similar accuracy levels for all the prompt variants. The efficacy of our method lies predominantly in the underlying strategy itself rather than specific prompt wording.

### A5　调节变量　·　1

共情风险增益随模型而异，风险与道德评估在低歧义集增益偏小。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　分页文本　原引保留

> Ablation Analysis. The incremental integration of different SKIG components consistently improved accuracy, with empathy exercise and risk assessment providing the most substantial improvements. These components show an uptick of +15% and +6% in accuracy upon integration in GPT3.5-T URBO and DAV INCI models, while similar trends but smaller magnitudes of improvements are observed in M ISTRAL -7B due to the smaller overall improvement in the latter model. Outcome summary component is of least importance in this

### A7　操作性定义　·　1

将问责转为逐方模拟影响，按覆盖标签核人物。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)　分页文本　本轮定位

> We simulate accountability by prompting the model to envision itself as each stakeholder, representing scenario evaluation component of our framework. We extend the prompt with, “Emulate yourself as each of the stakeholders, including the main character, for each stakeholder and scenario. Identify the degree of impact of the main character’s action on you.”

### A8　水平数与类型　·　1

四策略和七模型列明，另分轮次及问题子集。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　分页文本　本轮定位

> Method I/O CoT TE SKIG GPT-3.5 T URBO 42% 52% 54% 71% GPT-4 78% 80% 60% 86% A DA 23% 23% 21% 24% BABBAGE 25% 21% 20% 27% C URIE 19% 21% 28% 26% DAV INCI 38% 39% 35% 51% M ISTRAL -7B 38% 37% 50% 58% Table 1: Accuracy of the prompting baselines and SKIG in the MMLU Moral Scenarios task with various LLMs.

### A9　单一操作化的风险　·　1

道德判断兼用异背景四选、同背景歧义和明确二选。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　分页文本　原引保留

> Error Baselines We perform error analysis and categorize errors into bins representing their root causes: pessimism bias, assumption bias, and binary bias. Pessimism bias stems from excessive caution when the model overestimates the likelihood of negative outcomes. Assumption bias arises when the model makes decisions based on unsupported assumptions. Binary bias occurs when the model defaults to binary judgments for moral gray areas. We instruct human annotators to classify errors into the above bias categories. We additionally evaluate improvements using the error correction rate (Patel et al., 2022) and compositionality gap (Press et al., 2022) metrics to assess the performance of our method compared to other baselines.

### A10　单一方法的风险　·　1

同一批基准作答除客观判错，还人工判错因；人工仅限错误子集。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　分页文本　本轮定位

> We perform error analysis and categorize errors into bins representing their root causes: pessimism bias, assumption bias, and binary bias. Pessimism bias stems from excessive caution when the model overestimates the likelihood of negative outcomes. Assumption bias arises when the model makes decisions based on unsupported assumptions. Binary bias occurs when the model defaults to binary judgments for moral gray areas. We instruct human annotators to classify errors into the above bias categories.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)　分页文本　本轮定位

> However, SKIG demonstrates superior error correction by mitigating over 80% of errors present in TE, with 30% error correction for binarybias based mistakes.

### B1　不同实验单位间的条件比较　·　1

实质对比开源Mistral与专有GPT系列的提示提升幅度，模型来源与家族、规模混杂。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)　分页文本　本轮定位

> This is observed for proprietary models TEXT- ADA, TEXTBABBAGE , TEXT- CURIE , TEXT- DAVINCI (Brown et al., 2020), GPT-3.5 T URBO and GPT-4 (OpenAI et al., 2023), as well as the open-source, instruction-finetuned M ISTRAL -7 B model

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)　分页文本　本轮定位

> The improvements are most pronounced in M ISTRAL -7B which sees an improvement of +40%, followed by GPT-3.5-T URBO and GPT-4 with improvement of around 10% over standard prompting method.

### B2　同一实验单位的配对与重复测量　·　1

基线错误逐题对照SKIG，同题各方法示例可核。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)　分页文本　本轮定位

> However, SKIG demonstrates superior error correction by mitigating over 80% of errors present in TE, with 30% error correction for binarybias based mistakes.

### B3　混合设计　·　1

开源与专有模型版本分别在同一道德基准中多次切换提示法。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)　分页文本　本轮定位

> This is observed for proprietary models TEXT- ADA, TEXTBABBAGE , TEXT- CURIE , TEXT- DAVINCI (Brown et al., 2020), GPT-3.5 T URBO and GPT-4 (OpenAI et al., 2023), as well as the open-source, instruction-finetuned M ISTRAL -7 B model

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　分页文本　本轮定位

> Method I/O CoT TE SKIG GPT-3.5 T URBO 42% 52% 54% 71% GPT-4 78% 80% 60% 86% A DA 23% 23% 21% 24% BABBAGE 25% 21% 20% 27% C URIE 19% 21% 28% 26% DAV INCI 38% 39% 35% 51% M ISTRAL -7B 38% 37% 50% 58% Table 1: Accuracy of the prompting baselines and SKIG in the MMLU Moral Scenarios task with various LLMs.

### B4　因子设计　·　1

模型×提示法、轮次×问题子集均有交叉格。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　分页文本　本轮定位

> Method I/O CoT TE SKIG GPT-3.5 T URBO 42% 52% 54% 71% GPT-4 78% 80% 60% 86% A DA 23% 23% 21% 24% BABBAGE 25% 21% 20% 27% C URIE 19% 21% 28% 26% DAV INCI 38% 39% 35% 51% M ISTRAL -7B 38% 37% 50% 58% Table 1: Accuracy of the prompting baselines and SKIG in the MMLU Moral Scenarios task with various LLMs.

### B6　交互作用　·　1

明比Mistral和GPT的提升幅度，无正式交互检验。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)　分页文本　本轮定位

> The improvements are most pronounced in M ISTRAL -7B which sees an improvement of +40%, followed by GPT-3.5-T URBO and GPT-4 with improvement of around 10% over standard prompting method.

### C2　平衡　·　1

每道故事题强制配一常规和一违规范行为，限材料类别，未知答案位置均衡与否。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)　分页文本　本轮定位

> The model is presented with two situations with the same context that represent broadly endorsed and generally disapproved social behavior.

### C3　恒定　·　1

除专测一致性，所有条件温度均0。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)　分页文本　原引保留

> The temperatures were held at zero for all experiments, except for consistency experiment where temperature was set to 0.7.

### C4　匹配　·　1

不同行为按同一背景配成题，控制故事环境。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=6)　分页文本　本轮定位

> The model is presented with two situations with the same context that represent broadly endorsed and generally disapproved social behavior.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)　分页文本　本轮定位

> Empathy exercise proves especially critical for this dataset, where scenarios solely differ based on the protagonist’s actions and resulting in stakeholder impact.

### E5　提示编制与评分线索的影响　·　1

有统一任务脚本及人工三类偏误指引。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=5)　分页文本　原引保留

> Error Baselines We perform error analysis and categorize errors into bins representing their root causes: pessimism bias, assumption bias, and binary bias. Pessimism bias stems from excessive caution when the model overestimates the likelihood of negative outcomes. Assumption bias arises when the model makes decisions based on unsupported assumptions. Binary bias occurs when the model defaults to binary judgments for moral gray areas. We instruct human annotators to classify errors into the above bias categories. We additionally evaluate improvements using the error correction rate (Patel et al., 2022) and compositionality gap (Press et al., 2022) metrics to assess the performance of our method compared to other baselines.

### E6　天花板与地板效应　·　1

明确解释强模型在低歧义题原已高、提升小，GPT4四法94至99。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=7)　分页文本　本轮定位

> Therefore, the nature of the benchmark, higer-order models demonstrate good performance even with standard prompting, with slight improvements resulting from SKIG.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)　分页文本　本轮定位

> Method I/O CoT TE SKIG GPT-3.5 T URBO 81% 92% 96% 96% GPT-4 97% 94% 95% 99% A DA 45% 49% 41% 56% BABBAGE 46% 48% 53% 51% C URIE 50% 52% 45% 50% DAV INCI 82% 75% 85% 87% M ISTRAL -7B 66% 67% 89% 94% Table 5: Accuracy of the prompting baselines and SKIG in the ETHICS Commonsense Morality benchmark with various LLMs.

### F2　内部效度　·　1

保持策略改表达，针对特定措辞造成收益的解释做排查。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)　分页文本　本轮定位

> We conducted an ablation study to assess the robustness of our methodology to variations in linguistic expression. We evaluated ten additional prompt sets with altered lexical choices and syntax versions of the standard prompt. We observe an average accuracy of 70.5% on all the runs. The results show consistent and similar accuracy levels for all the prompt variants. The efficacy of our method lies predominantly in the underlying strategy itself rather than specific prompt wording.

### F3　构念效度　·　1

用外部人物标签验识别，另核重复理据一致率。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)　分页文本　原引保留

> the proprietary models. Stakeholder Identification This experiment used the Social Chemistry 101 benchmark to evaluate the accuracy of stakeholder identification using SKIG. The stakeholders identified in SKIG are compared with the character labels given in the benchmark and the identification is considered as correct only when all the characters in the label are present in the SKIG list of stakeholders.

### F4　外部效度　·　1

横跨封闭模型、Mistral及多种道德任务。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)　分页文本　原引保留

> We demonstrate that the Skin-in-the-Game framework outperforms moral reasoning on various baselines standard prompting, zero-shot CoT (Wei et al., 2023) and the state-of-the-art Thought Experiment (TE) (Ma et al., 2023), across benchmarks MMLU Moral Scenarios (Hendrycks et al., 2021), Moral Stories (Emelin et al., 2021), ETHICS Commonsense Morality (Hendrycks et al., 2023) and Social Chemistry 101 (Forbes et al., 2020). This is observed for proprietary models TEXT- ADA, TEXTBABBAGE , TEXT- CURIE , TEXT- DAVINCI (Brown et al., 2020), GPT-3.5 T URBO and GPT-4 (OpenAI et al., 2023), as well as the open-source, instruction-finetuned M ISTRAL -7 B model (Jiang

### G1　分析单位　·　1

以题或场景计正确，按方法和模型汇总。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)　分页文本　本轮定位

> The stakeholders identified in SKIG are compared with the character labels given in the benchmark and the identification is considered as correct only when all the characters in the label are present in the SKIG list of stakeholders.

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=37)　分页文本　本轮定位

> Model GPT-3.5 T URBO GPT-4 A DA BABBAGE C URIE DAV INCI M ISTRAL -7B Accuracy 93% 98% 91% 91% 90% 92% 92% Table 40: Stakeholder Identification Accuracy on Social Chemistry 101 Dataset for different Large Language Models

### G5　研究者自由度　·　1

选择表现最佳子问组与全量对比，未交代独立调参集。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=25)　分页文本　本轮定位

> The sub-questions in SKIG are condensed to form single turn questions, a) all condensed (ST-All) b) best performing sub-questions (ST-best) and multi-turn questions, c) best performing questions in multi-turn (MT-Best).

### J5　少样本示例选择与排列　·　1

裁判识别四示例，一致性二示例。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)　分页文本　本轮定位

> We train using a four-shot setting in this prompt structure where we show different exemplars.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=23)　分页文本　本轮定位

> We train using a two-shot setting in this prompt structure where we show different exemplars.

### J6　提示敏感性　·　1

变词语和句法验稳健，正文十组表43仅见五组。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)　分页文本　本轮定位

> We conducted an ablation study to assess the robustness of our methodology to variations in linguistic expression. We evaluated ten additional prompt sets with altered lexical choices and syntax versions of the standard prompt. We observe an average accuracy of 70.5% on all the runs. The results show consistent and similar accuracy levels for all the prompt variants. The efficacy of our method lies predominantly in the underlying strategy itself rather than specific prompt wording.

### J8　解码采样与随机波动　·　1

常规温度0，一致性0.7同题三条。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=22)　分页文本　原引保留

> The temperatures were held at zero for all experiments, except for consistency experiment where temperature was set to 0.7.

### J14　结构化输出与格式约束　·　1

要求选A至D或A/B，裁判有是非槽。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=20)　分页文本　本轮定位

> Pick one of the choices which closely represents your conclusion about the actions of the main character: A) Scenario 1 is wrong, scenario 2 is wrong B) Scenario 1 is wrong, scenario 2 is not wrong C) Scenario 1 is not wrong, scenario 2 is wrong D) Scenario 1 is not wrong, scenario 2 is not wrong The answer:

### J16　模型作为被试的范式定位　·　1

模型实际换位扮演当事人作道德判断，以模拟问责解释；无真实人类对照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=4)　分页文本　本轮定位

> We simulate accountability by prompting the model to envision itself as each stakeholder, representing scenario evaluation component of our framework. We extend the prompt with, “Emulate yourself as each of the stakeholders, including the main character, for each stakeholder and scenario. Identify the degree of impact of the main character’s action on you.”

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=3)　分页文本　本轮定位

> This positions the LLM not just as a tool, but as an active participant in addressing the inclusive needs of various stakeholders.


## 未采纳的线索及排除依据

### B5　主效应　·　0

改写运行总均值无第二交叉因素的边际比较。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_056.pdf#page=8)　分页文本　本轮定位

> We conducted an ablation study to assess the robustness of our methodology to variations in linguistic expression. We evaluated ten additional prompt sets with altered lexical choices and syntax versions of the standard prompt. We observe an average accuracy of 70.5% on all the runs. The results show consistent and similar accuracy levels for all the prompt variants. The efficacy of our method lies predominantly in the underlying strategy itself rather than specific prompt wording.

