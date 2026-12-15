# 138　Phenomenal Yet Puzzling: Testing Inductive Reasoning Capabilities of Language Models with Hypothesis Refinement

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_138.txt)　·　[历史编码 MD](../../../../../coding/results/article_138_coding.md)

**30 个物理页，38 项有证据，27 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- ACRE、MiniSCAN、List Functions及MiniARC分已见/未见。GPT-4提候选，按已见执行准确率择优，上一轮失误反馈改写，交叉轮数与候选数。
- 对同一规则改解释器，对照输入输出直答、多数票和自我修订。固定演示测域外，测替换示例噪声、熟悉度、视觉格式、提示策略及直接生成代码。
- 多模型复核。众包各50题写规则，再以无来源编号对照人机规则，查清晰和支持性、提示与噪声、评价一致性。

**与旧记录对照**　旧MD未计同规则复测和逐轮反馈，忽略双渠道评价、实际截断及视觉格式预试。依界面认定局部来源遮蔽，未确认题序平衡。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7) | 迭代与基线、候选数及噪声。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22) | 逐任务准确率均值、全对率及人评偏好。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7) | 域外测试固定已见例，熟悉度保持文法。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=18) | 伪词限制记忆和词汇暴露；直写代码排翻译误差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=23) | 比较噪声效应在人机间的相对跌幅。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=6) | 显式规则是流程中间产物，无中介路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21) | 执行规则测未见泛化，清晰与匹配另定义。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3) | 迭代1/3，候选1/5。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5) | 四种归纳任务，逐例及任务全对标准。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22) | 规则由解释器执行并在抽样子集另取人工支持性。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5) | 固定示例，另抽长列表和大网格，比较常规与域外两类测试材料。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=17) | 对同一归纳规则用两种解释器。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5) | 单条未见输入属于常规或域外组，题内比较直接答与基于同一规则作答。未把噪声提示分配给人的情况作为证据。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5) | 迭代上限交叉候选数。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=17) | 各组合分列，无跨另一因子汇总效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22) | 域外下降因方法而异，另比较人机噪声跌幅。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21) | 逐库抽50无区组内条件分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=30) | 规则对未示拉丁安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21) | ACRE为因果题，研究无自然分配。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16) | 两库随机抽任务，随机抽伪词。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21) | 两库各50且每任务三人写、每对三人评。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5) | 域外长度改变时固定示例。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7) | 不同词汇版本以相同文法再生成，限规则匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=23) | 噪声相对差无协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=30) | 人机比较实际表单仅列规则1/2，限界面隐去来源，未验盲效。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=20) | 追踪每轮反馈后改进及追加例外。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3) | 解释器不见此前诱导样例以隔离历史，未称全对话重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7) | 加噪、换词未改变数值参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=29) | 未见示例及规则对次序控制。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=30) | 四项偏好未查默许性。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=30) | 可同优同差，无选端偏好诊断。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=30) | 机器故事与匿名来源未说明为遮掩目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=23)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=30) | 统一模板并告知评者索引惯例、颜色数字等价。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=18) | MiniSCAN三基线及四模型IO任务分均零，正文另指出应用跌至近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22) | 独立评者未检验同源对关系的影响。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=23) | 仅点比例、相对跌幅及评者κ，未报告主比较推断或离散。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=19) | 固定规则改解释器，另直写代码排除转译失真。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=4)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22) | 质检译码，人工评价报κ，清晰性仅0.13。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=17) | 长列表及大网格域外、跨模型，受合成任务限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3) | 先任务内未见例计分，再算任务均值及全对率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22) | 未设任务或评者随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22) | 任务平均与随机抽题未作材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21) | 试测示例充分性未规划功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21) | 已见全对早停，筛网格并限众包资历。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16) | 有预试与调参说明，无预注册及事先计划区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21) | 成对为人工评，机器未测位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21) | 提到模型冗长，无长度偏好检验。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3) | 解释器提供错误反馈，非用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=6) | 自修订与应用非裁判自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16) | 列表取首16例中8个演示，余作测试。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=18) | ACRE同题材用文字及整数表征对比，网格改变图像排法亦有初测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16) | 限示例数避超窗，未操纵证据位置或测截断效应。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3) | 单候选贪心，多候选0.7。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16) | 明报两模型多次实际输出截断，无比例。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16) | 伪词针对熟悉度，未查分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16) | 为防污染随机伪词，未核实训练语料。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=17) | 有单条件高分未查代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=24) | 提到规则格式失败，无实质约束遵循检查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=19)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=24)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=26) | 规则优先级、标签与网格格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=4) | 不含拒答或安全试验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21) | 模拟人类假说修订，配同任务人写规则。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=17) | 跨模型对比无规模转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5) | 以已见分择优，扩大候选后MiniSCAN未见下降，作者查过拟合但未报代理涨幅。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=17) | GPT4与3.5用0613，另有视觉预览版。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=23) | 前轮规则与误差再输入，分析逐轮补例外及准确率。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=1)　按人类提出、检验和修订假说过程考察语言模型归纳。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=2)　生成多个文本规则，符号解释器验证，以覆盖最高者继续迭代。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　区分已见与未见，解释器不可见示例。逐任务均值与全对率，迭代1/3交叉候选1/5，贪心或温度0.7。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=4)　四类任务分别用确定函数、语法分析或转Python执行；质查译码。基线直接、多数和自反馈。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)　表1 MiniSCAN三种基线任务分皆零。保持示例改长列表和大网格，指出MiniSCAN扩大候选或过拟合。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=6)　同批规则换解释器，MiniSCAN任务全对从85至0。用3轮5候选测干扰。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)　列表八例中扰1/2/4个和告知噪声；MiniSCAN同语法换输出伪词，两库各随机50题收人写规则。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)　规则修订多补例外，合成任务减少训练重叠风险，无法核训练库。轮数受上下文限制。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=9)　示例集固定，动态选择属将来；讨论直接答混淆归纳与应用。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=10)　致谢及文献含代码提示与概念学习。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=11)　文献续含人类内容效应与因果归纳。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=12)　续列组合性、少样本和提示工作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=13)　续列自我修订、污染、程序生成工作。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=14)　续列贝叶斯假说学习与模型技术报告。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=15)　续列一致性、生成理解差距、ACRE等背景。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)　四库100/100/250/130任务。伪词防词汇污染；列表先试后8+8，网格筛题。部分输出截断。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=17)　跨模型比IO与规则，三种额外模型测解释器，换噪声和词表；GPT4V标明预览版。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=18)　GPT4V颜色和数字输入，GPT4译码；投票和分步提示未弥合差距；直接写程序排翻译。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=19)　人类可读提示加颜色映射和六类变换线索但准确率未涨；表10比较两种规则表述。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=20)　例示加启发后有益和无益情形，逐轮追踪正确率及调用成本。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21)　每库抽50，每任务三人写、另三人评对，清晰性与支持性四档；试测后不加泛化量表。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22)　报告Kappa清晰0.13支持0.53，有噪时0.15、0.54；比12.5%噪声有无提示。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=23)　表14比较相对降幅，表15统一生成、修订、译码和应用提示。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=24)　ACRE对象分类模板、MiniSCAN非终结符优先级约束及反馈样本。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=25)　列表和网格的译码与规则应用，列表修订时可选噪声提醒。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=26)　视觉颜色及数字对照图，整型二维网格输出，区分期望与实际。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=27)　列表人写规则界面示范保留首个和求和，鼓励猜测及难题奖励。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=28)　MiniARC人写界面示范换色和下落，各配三图例。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=29)　人评界面仅列规则1/2，演示容许一致使用零或一起始索引，双维度四档。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=30)　网格人评也以匿名编号展示，要求颜色数字一视同仁，给不同正确性示范。

## 已采纳的英文证据

### A1　自变量　·　1

迭代与基线、候选数及噪声。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=4)　分页文本　原引保留

> Main Results. We compare hypothesis refinement with standard input-output (IO) prompting, self-consistency prompting (SC; Wang et al., 2023b), and self-refine (SR; Madaan et al., 2023).6 SC samples multiple outputs and selects the most consistent one by taking a majority vote. SR uses the same LM as an interpreter and provides feedback to itself, and is a “pure LM” baseline that does not utilize a symbolic interpreter. The results are shown in Table 1 (see Appendix C for existing human performance). Iterative hypothesis refinement achieves the strongest performance on 3 out of 4 datasets, demonstrating the effectiveness of this approach. However, it lags behind the baselines on raw accuracy of MiniARC, potentially because some tasks in MiniARC are heavily dependent

### A2　因变量　·　1

逐任务准确率均值、全对率及人评偏好。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> While raw accuracy is the standard metric used in prior work, task accuracy could better estimate an LM’s induction capability: a model should ideally consistently solve examples within a task.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> We evaluate the quality of a rule h using accuracy. More formally, for a task τ containing a set of unseen examples

### A3　控制变量　·　1

域外测试固定已见例，熟悉度保持文法。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)　分页文本　本轮定位

> We evaluate performance on these OOD examples while fixing the seen examples.

### A4　混淆变量　·　1

伪词限制记忆和词汇暴露；直写代码排翻译误差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)　分页文本　原引保留

> whether LMs truly induce rules from observed examples or simply recall the fact from their prior knowledge. Therefore, we chose more synthetic and symbolic tasks, as we hypothesize that they are less likely to be present in the pre-training data, thus making inducing rules from observations

### A5　调节变量　·　1

比较噪声效应在人机间的相对跌幅。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22)　分页文本　原引保留

> Impacts of Noisy Exemplars. We conduct similar human experiments using the data with 12.5% noise from §4.2. We consider two setups: one with a hint indicating some examples might be incorrect (comparable to the dashed line in Figure 4a) and one without any hint (comparable to the bar in Figure 4a). We measure the percentage of rules that are preferred or equally good for either the LM or humans, and show the relative performance difference in Table 14. We also show the original human preferences in Figure 7. While both the LM and humans perform worse on tasks with noisy examples, the relative performance drop of the LM is generally more significant. The

### A7　操作性定义　·　1

执行规则测未见泛化，清晰与匹配另定义。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> The quality of rules is evaluated based on their performance on unseen examples. Given an induced rule h and n unseen examples Dτu = {(x1 , y1 ), ..., (xn , yn )}, we derive outputs yi′ by applying Iτ (h) to input xi , yi′ = Iτ (h)(xi ). (1) Although it is ideal to have interpreters that can correctly apply h, such perfect interpreters might not always be available. Importantly, interpreters have no access to Dτs , and thus, the rule must contain sufficient information for interpreters to achieve strong performance when applying the rule.

### A8　水平数与类型　·　1

迭代1/3，候选1/5。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> In all experiments, we consider a combination of maximum number of iterations T ∈ {1, 3} and number of hypotheses per iteration N ∈ {1, 5}.

### A9　单一操作化的风险　·　1

四种归纳任务，逐例及任务全对标准。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)　分页文本　本轮定位

> We also observe a significant discrepancy between raw accuracy and task accuracy, especially for IO prompting and SC prompting. Since these evaluations directly predict output for each individual example, there is no guarantee that the LM is solving the task following the underlying rules.

### A10　单一方法的风险　·　1

规则由解释器执行并在抽样子集另取人工支持性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> The quality of rules is evaluated based on their performance on unseen examples. Given an induced rule h and n unseen examples Dτu = {(x1 , y1 ), ..., (xn , yn )}, we derive outputs yi′ by applying Iτ (h) to input xi , yi′ = Iτ (h)(xi ). (1) Although it is ideal to have interpreters that can correctly apply h, such perfect interpreters might not always be available. Importantly, interpreters have no access to Dτs , and thus, the rule must contain sufficient information for interpreters to achieve strong performance when applying the rule.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21)　分页文本　本轮定位

> For each task, we ask 3 annotators to write the rule, and for each rule pair, we ask another 3 annotators to evaluate them. For rule evaluation, following prior work (Saha et al., 2022; Chen et al., 2023b), we consider two metrics: clarity and supportiveness. Clarity evaluates whether the rule provides a clear explanation of the transformation from input to output. Supportivenss measures how well the rule align with examples.18 We use pairwise comparison with 4 labels: LM-induced rule is better, human-induced rule is better, equally good, and equally bad.

### B1　不同实验单位间的条件比较　·　1

固定示例，另抽长列表和大网格，比较常规与域外两类测试材料。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)　分页文本　本轮定位

> For OOD evaluations, we sample longer examples from the ground-truth programs for List Functions,9 and annotate examples with a larger grid for MiniARC. We evaluate performance on these OOD examples while fixing the seen examples.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)　分页文本　本轮定位

> We observe a significant performance drop for OOD examples when using IO prompting. However, the degradation is less severe for rule prompting except task accuracy on MiniARC, suggesting the LM likely solves the task using generalizable operations.

### B2　同一实验单位的配对与重复测量　·　1

对同一归纳规则用两种解释器。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=6)　分页文本　本轮定位

> Specifically, given the rules induced from previous experiments, we test whether LMs can apply these rules to novel examples. We should expect comparable performance if LMs understand their own proposed rules. Results are shown in Figure 3. We observe a consistent performance drop when using the LM interpreter as opposed to the symbolic interpreter.

### B3　混合设计　·　1

单条未见输入属于常规或域外组，题内比较直接答与基于同一规则作答。未把噪声提示分配给人的情况作为证据。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)　分页文本　本轮定位

> For OOD evaluations, we sample longer examples from the ground-truth programs for List Functions,9 and annotate examples with a larger grid for MiniARC. We evaluate performance on these OOD examples while fixing the seen examples.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)　分页文本　本轮定位

> We observe a significant performance drop for OOD examples when using IO prompting. However, the degradation is less severe for rule prompting except task accuracy on MiniARC, suggesting the LM likely solves the task using generalizable operations.

### B4　因子设计　·　1

迭代上限交叉候选数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> In all experiments, we consider a combination of maximum number of iterations T ∈ {1, 3} and number of hypotheses per iteration N ∈ {1, 5}.

### B6　交互作用　·　1

域外下降因方法而异，另比较人机噪声跌幅。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22)　分页文本　原引保留

> Impacts of Noisy Exemplars. We conduct similar human experiments using the data with 12.5% noise from §4.2. We consider two setups: one with a hint indicating some examples might be incorrect (comparable to the dashed line in Figure 4a) and one without any hint (comparable to the bar in Figure 4a). We measure the percentage of rules that are preferred or equally good for either the LM or humans, and show the relative performance difference in Table 14. We also show the original human preferences in Figure 7. While both the LM and humans perform worse on tasks with noisy examples, the relative performance drop of the LM is generally more significant. The

### C1　随机化　·　1

两库随机抽任务，随机抽伪词。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)　分页文本　原引保留

> We randomly sample 50 tasks per dataset and conduct similar human studies by asking crowdworkers to write the rules.

### C2　平衡　·　1

两库各50且每任务三人写、每对三人评。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)　分页文本　原引保留

> concepts and represent tasks where the LM succeeds and fails, respectively. We randomly sample 50 tasks per dataset and conduct similar human studies by asking crowdworkers to write the rules.

### C3　恒定　·　1

域外长度改变时固定示例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)　分页文本　本轮定位

> We evaluate performance on these OOD examples while fixing the seen examples.

### C4　匹配　·　1

不同词汇版本以相同文法再生成，限规则匹配。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)　分页文本　本轮定位

> We use MiniSCAN dataset and re-generate new examples using the same grammar rules but with varied output vocabularies.

### C6　盲法　·　1

人机比较实际表单仅列规则1/2，限界面隐去来源，未验盲效。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=21)　分页文本　本轮定位

> For each task, we ask 3 annotators to write the rule, and for each rule pair, we ask another 3 annotators to evaluate them. For rule evaluation, following prior work (Saha et al., 2022; Chen et al., 2023b), we consider two metrics: clarity and supportiveness. Clarity evaluates whether the rule provides a clear explanation of the transformation from input to output. Supportivenss measures how well the rule align with examples.18 We use pairwise comparison with 4 labels: LM-induced rule is better, human-induced rule is better, equally good, and equally bad.

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=29)　分页文本　本轮定位

> Task Examples: ${examples} Rule 1: ${rule_1} Rule 2: ${rule_2} Q1. Clarity: Which one is better?

### D1　重复试次与反馈下的表现变化　·　1

追踪每轮反馈后改进及追加例外。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)　分页文本　原引保留

> While we observe performance improvement over iterations (see Figure 5), we also notice that they tend to make minor modifications, typically by adding exceptions for a specific example, rather than starting from entirely new hypotheses.

### D3　延滞与迁移效应　·　1

解释器不见此前诱导样例以隔离历史，未称全对话重置。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> Importantly, interpreters have no access to Dτs , and thus, the rule must contain sufficient information for interpreters to achieve strong performance when applying the rule.

### E5　提示编制与评分线索的影响　·　1

统一模板并告知评者索引惯例、颜色数字等价。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=30)　分页文本　本轮定位

> Both the color and the number should be treated equally. You should not have a preference for either.

### E6　天花板与地板效应　·　1

MiniSCAN三基线及四模型IO任务分均零，正文另指出应用跌至近零。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=6)　分页文本　本轮定位

> However, the gaps are often so large (e.g., task accuracy dropping from more than 80% to almost-zero in MiniSCAN) that they are still nonetheless strong indicators of LMs’ puzzling behaviors.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=18)　分页文本　本轮定位

> Standard 0-CoT SC (N=5) 77.8 73.2 77.0 67.6 65.5 67.5 65.8 61.2 66.3 10.8 12.1 9.7 47.0 25.0 46.0 0.0 0.0 0.0

### F2　内部效度　·　1

固定规则改解释器，另直写代码排除转译失真。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=18)　分页文本　本轮定位

> Directly using programming language hypotheses also eliminates the potential issue of mistranslation between natural language and code. As shown in Table 10, both programming language and natural language hypotheses achieve comparable performance, suggesting programming language can be a powerful alternative for these tasks.

### F3　构念效度　·　1

质检译码，人工评价报κ，清晰性仅0.13。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=22)　分页文本　原引保留

> The average inner-annotator agreement, measured by Cohen’s Kappa, is 0.13 for clarity and 0.53 for supportiveness.

### F4　外部效度　·　1

长列表及大网格域外、跨模型，受合成任务限制。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)　分页文本　本轮定位

> We evaluate GPT-4, GPT-3.5, Claude-2, and LLaMA2-70B using IO prompting and iterative hypothesis refinement, as they are best representatives of two different evaluations.

### G1　分析单位　·　1

先任务内未见例计分，再算任务均值及全对率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> While raw accuracy is the standard metric used in prior work, task accuracy could better estimate an LM’s induction capability: a model should ideally consistently solve examples within a task.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> We evaluate the quality of a rule h using accuracy. More formally, for a task τ containing a set of unseen examples

### G5　研究者自由度　·　1

已见全对早停，筛网格并限众包资历。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　本轮定位

> The iteration stops if the interpreter produces correct outputs for all exemplars using the current hypothesis or if the maximum iteration T is reached.

### J5　少样本示例选择与排列　·　1

列表取首16例中8个演示，余作测试。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)　分页文本　原引保留

> Due to the limited context lengths of LMs, we only use the first 16 examples from BIG-Bench (bench authors, 2023): 8 for seen examples and 8 for unseen examples.

### J6　提示敏感性　·　1

ACRE同题材用文字及整数表征对比，网格改变图像排法亦有初测。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)　分页文本　本轮定位

> We also experiDataset # Tasks # Seen # Unseen mented with a symbolic representation in which each object is represented as an integer, but obACRE 100 6 4 served similar performance.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=18)　分页文本　本轮定位

> We also experimented with using a single image for all exemplars and using an image for each inputoutput pair, but found that neither approach achieved good results, similar to findings in Mitchell et al. (2023).

### J8　解码采样与随机波动　·　1

单候选贪心，多候选0.7。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　原引保留

> We use greedy decoding when generating a single hypothesis and set the temperature to 0.7 when generating multiple hypotheses following Wang et al.

### J9　生成重复与文本退化　·　1

明报两模型多次实际输出截断，无比例。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)　分页文本　原引保留

> LLaMA2-70B, we only observe improvement using rule prompting on ACRE. For tasks where we constrain hypothesis representations, some models’ rules appear ill-formed. Many responses from GPT-3.5 and LLaMA2-70B are also truncated due to their limited context length. This suggests

### J11　测试集污染与数据泄漏　·　1

为防污染随机伪词，未核实训练语料。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=16)　分页文本　原引保留

> MiniSCAN We use examples from Lake et al. (2019), but randomly sample pseudowords for the inputs. We did not consider English words because of potential issues of data contamination (Dodge et al., 2021; Magar & Schwartz, 2022, i.a.) and uncontrolled lexical exposure (Kim et al., 2022a).

### J14　结构化输出与格式约束　·　1

规则优先级、标签与网格格式。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=19)　分页文本　原引保留

> Please format your rule as follows: Rule: &lt;Your rule&gt;

### J16　模型作为被试的范式定位　·　1

模拟人类假说修订，配同任务人写规则。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=7)　分页文本　本轮定位

> Given the limited number of exemplars, it is possible that our perturbation results in the task being illdefined. Humans are not necessarily robust to noisy observations either. Therefore, we conduct human study using the same setup and compare the performance between the LM and humans.

### J18　代理指标的过度优化　·　1

以已见分择优，扩大候选后MiniSCAN未见下降，作者查过拟合但未报代理涨幅。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=5)　分页文本　本轮定位

> We observe T=3, N=1 performs better than T=3, N=5 on MiniSCAN, potentially because the dataset is designed to evaluate compositional generalization, and thus high accuracy over seen examples does not necessarily translate to high accuracy on unseen examples. Since iterative refinement only uses accuracy over exemplars as the scoring function, it might overfit to exemplars and select hypotheses that are less generalizable.

### J19　评估可复现性与版本依赖　·　1

GPT4与3.5用0613，另有视觉预览版。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=3)　分页文本　原引保留

> We use GPT-4 (gpt-4-0613; OpenAI, 2023) for all experiments and analyses.

### J20　多轮对话中的一致性变化　·　1

前轮规则与误差再输入，分析逐轮补例外及准确率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=8)　分页文本　本轮定位

> While we observe performance improvement over iterations (see Figure 5), we also notice that they tend to make minor modifications, typically by adding exceptions for a specific example, rather than starting from entirely new hypotheses.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_138.pdf#page=23)　分页文本　本轮定位

> Your rule: {Rule} This rule does not work for the following examples. Hypothesis Refinement {Feedback} Generate a new rule that maps the given inputs to their corresponding outputs. {Feedback description}

