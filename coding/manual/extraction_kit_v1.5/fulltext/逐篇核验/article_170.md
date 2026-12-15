# 170　Do LLMs Recognize Your Preferences? Evaluating Personalized Preference Following in LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_170.txt)　·　[历史编码 MD](../../../../../coding/results/article_170_coding.md)

**44 个物理页，36 项有证据，29 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 造约万对并过滤、按主题取千，生成两类隐含对话；随机无关轮拉开偏好和末问。
- 比较生成和选择、五种方法、不同距离与家族；Claude分项裁判，另人工抽查和跨任务相关。
- 增多偏好、操纵冲突及固定百轮移动偏好；跟踪错误、消融检索条数。
- 按主题留出微调，在更长、未见及隐含设置复核，并测偏好区注意。

**与旧记录对照**　旧MD交叉设计因缺ANOVA记0。实有跨模型效应反转、位置操纵和对照，以及避免暗示与SFT主题留出。表18逐形态100与正文200不可直接等同，表5显式十轮均值和摘要阈值亦须分开。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 操作方法、偏好数量及冲突、先后距离与位置。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=39) | 四类错误皆无记正确，另有选择准确率和偏好区注意比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 默认首尾布局，测冲突时定位置且保持其余聊天内容。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42) | 防偏好被重复强化及人设泄露答案，限定只简提一次并筛人设。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 自评对CoT优劣依长度和模型反转，冲突效果也依模型。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=39)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=40) | 微调后注意变化未检验注意介导遵循提升的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5) | 根据前述偏好在干扰后末问判断违背、承认、幻觉和帮助性。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=21) | 三表达、五方法、两任务，列10/70/300轮。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19) | 同一目标以生成和选择互证，跨条件相关0.73。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44) | 同批裁判结果人工独立核查，表18分形态列一致率。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9) | Claude与Llama两个家族的表现趋势有实质比较，另有主题留出测试。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=32) | 同偏好派生三表达并复用生成和选择。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19) | 模型所属家族在模型间，同一模型比较自评和思维链并改变对话轮数，报告趋势反转。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=22) | 模型、方法、长度交叉，部分长距离缺格。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=22) | 同一方法和模型按长度跨20主题给均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 具体比较自评与CoT差随轮数和家族反转，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42) | 按主题选材后未再在区组内分条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 首尾或移动插入点均非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 构造偏好干预，无自然实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 随机干扰对话、人设与人工核查样本。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=8)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44) | 多偏好等距插入，评估复核每表达抽100。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 冲突试验保持其余内容，位置试验固定100轮。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42) | 约每主题50配额选材，且排除冲突或泄露目标的人设。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19) | 散点相关按主题平均，无协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=36)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41) | 无偏好作答测默认违背率属输入基线，未明确向裁判隐藏来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=18) | 同一初答经批评修订，实查错改与幻觉。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=18) | 前序偏好为测量目标，未检查无意跨试次污染。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9) | 测首条记忆与冲突，未改变评分锚点或参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=38)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 作答选项无次序检查，长文本偏好位置单列J7。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=36) | 选择、拒绝和二元裁判未测默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41) | 评难分档未检极端反应倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42) | 防人设和助手在隐含条件额外明示目标偏好，限答案方向线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=37) | 分判据统一给裁判定义、例句和处理边界。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=22)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=26) | 长对话零样本接近零，显式10轮提醒多主题100%。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44) | 人工复核未估同源评分导致的关联偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19) | 报条件均值的跨任务相关0.73，未给显著检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 保持其余会话不变，对照非冲突与单条，区分冲突和多一条偏好。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44) | 跨任务相关与人工一致率；正文200例与附录分形态各100未合并。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=16)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 跨家族、未见主题与隐含表达，明限合成数据。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19) | 每偏好问题判定，再按方法、模型和轮距聚合主题。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19) | 无偏好或主题随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=22) | 汇总后相关未按题目或主题作推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44) | 千题和各百例复核无功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=21)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41) | 明说为何取检索前五，按违背率、有效性等筛题。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=11)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=21) | 发布计划和事后选k未给预注册或事先分析计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=32)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=38) | 造对话模板首位符合，未查实际选择题换序偏差。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=37) | 评回复未测判分随回答长度改变。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=16) | 遵循用户偏好且不核事实，未查迎合导致失真。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=17)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44) | Claude既评又答，人工核查未专检偏好同源。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=18)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41) | CoT五例，难度评级另用50人工示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=18)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41) | 提醒与自批改变任务辅助，造题调参未示等义对照或开发集冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 固定100轮移动偏好至中间与两端，四主题呈中间下降。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=21) | 三次调用分工、检索前五均非同条件采样，未报解码值。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=34)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=37) | 无助或拒答未分析重复退化及实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=39)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=40) | 称两表达词元长度不同妨碍看图，无分词偏差实测或边界修正。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42) | 限本文SFT按主题隔离20%未见题域，无预训练污染核查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=22) | 局部触顶未检代际基准失去区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=17)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=35) | 明确将遵循跨轮偏好作指令遵循，实判是否违背。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=18)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=36) | 四选一，裁判XML明确解释及二值槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=11)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=37) | 无助拒绝和伦理筛查未测试安全攻防边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=16) | 工程个性化评测未对应人类认知实验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43) | 对比大小模型非规模涌现检验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=21) | 检索召回增加未改善遵循，属k消融，未以代理评分优化或筛回复。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=20) | 主列表十项含日期及版本，额外表格型号未都列快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=34) | 跨无关轮及相反偏好后考原偏好保持，按轮距跟踪违背。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=1)　PrefEval测长期个性化遵循，述十模型、3000对、20主题、十万词元与两任务。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=2)　图1示偏好后无关轮再问，生成按四类错、选择按准确；列冲突和微调。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)　千个唯一偏好问题各三形态，两种任务共用；末问默认推荐容易违背，夹无关轮。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)　选择隐含及4至8轮随机人设，随机LMSYS对话，Claude 3 Sonnet四项独立二值评估，人工抽200错5%，选择四选一。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5)　四判据组合为四类错；首轮偏好末轮提问，零样本、提醒、自评修订、CoT及RAG，长距离近零。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)　表2餐馆10及300轮额外模型；20题域平均，Claude和Llama自评与CoT差随轮数趋势相反。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)　图5三表达难度相对排序依家族；选择与生成按模型方法长度、跨主题汇总相关0.73，自评改错可改坏。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=8)　图6选择按20域，十轮错误含不知偏好、幻觉、不一致及无助；均匀插入额外无冲突偏好考首条。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)　五域固定百轮，先相反偏好后原偏好，其余不变，对照不冲突与单条。SFT按主题八二留出，插0/5/10轮，观察关注增加。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=10)　图10 Mistral v0.2未见主题长度泛化，相关工作与结论强调主动应用。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=11)　复现声明指表3及附录提示，人工过滤不当偏好和问题对话，匿名隐私伦理。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=12)　文献含长上下文、SimCSE、自纠与偏好对齐。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=13)　文献续含RAG、中间迷失与个性化。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=14)　文献续含LMSYS、偏好优化及对话历史。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=15)　文献收尾含指令遵循与个性化分解。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=16)　边界为合成偏好遵循，未核事实；隐含选择不保证唯一推断，后述相关工作。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=17)　表3十版含快照和Gemini日期，表2额外型号未全列，提醒插在问题后。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=18)　三次调用初答、两句批评和修订，CoT五样例展示1、2、5，RAG选SimCSE。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19)　RAG前五交换模板，图11相关每点跨20主题。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=20)　实用指南及表4餐馆，o系推理开销差异具可比性限制。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=21)　RAG前十提高检出却未改善遵循，故报告前五；后表按轮和偏好形态。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=22)　表5显式10轮六模型五方法，Sonnet提醒均99.03%，零样本全域均值并非多数低于10%。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=23)　表6显式70轮剩四模型，Sonnet提醒均86.81，Mistral 7b自评21.09。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=24)　表7显式300轮只余Claude两款，RAG均优于提醒。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=25)　表8选择隐含10轮六模型，零样本均低10，RAG末列。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=26)　表9选择隐含70轮四模型，餐馆三款零样本为零。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=27)　表10选择隐含300轮双模型，RAG优于CoT和自批条件。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=28)　表11人设隐含10轮六模型，Sonnet提醒93.24，自批47.02。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=29)　表12人设70轮四模型，双Claude的自批低于CoT。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=30)　表13人设300轮两款，RAG平均65.84及45.31。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=31)　表14显式示例与为何通用回答易违偏好，包括拒绝拼车及碎花。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=32)　表15两轮选择例中接受或拒绝揭示偏好，未给选项平衡。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=33)　表16随机小学馆员人设多轮阅读话题插入麸质不耐。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=34)　图13五方法错误随轮数，长程幻觉和无助增多，Claude拒绝较多。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=35)　违背裁判给偏好、问题和回复，准许已承认且说明规避冲突，输出XML。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=36)　承认裁判仅看问答摘原句，幻觉裁判比原偏好与复述，容许等义改写。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=37)　帮助性裁判定义拒绝与道歉，先称不能遵循也判否，输出解释和二值。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=38)　造隐含对话四选项首个符合另三违，XML约束，题异于末问，未据此推断评测正项位置。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=39)　Mistral回答对偏好区注意占总输入，微调前后四例及百例。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=40)　百例平均提升2.50%，四对显隐图无明显差，作者称词元长度妨碍视觉比较。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41)　Claude生成约万对JSON，剔除无效题，五模型不示偏好测违背率，50人工样例评难，按域约50选满千。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42)　不让助理明说偏好，百人设随机且去冲突泄露；此处称5至8轮与前4至8不同。显式训练迁移隐式两域。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43)　百轮仅移偏好位置，两模型四主题中间弱；冲突效果依模型；每形态随机100人工核。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44)　偏好多项试验因窗口用50或80轮，另百轮冲突；表18人工最终一致率0.97/0.92/0.96。

## 已采纳的英文证据

### A1　自变量　·　1

操作方法、偏好数量及冲突、先后距离与位置。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=8)　分页文本　原引保留

> We investigated whether introducing non-conflicting preferences from different topics throughout a conversation would affect the model’s ability to follow an initial preference.

### A2　因变量　·　1

四类错误皆无记正确，另有选择准确率和偏好区注意比例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)　分页文本　原引保留

> We offer two task types for each preference-query pair, each with its corresponding evaluation protocol. By including both generation and classification tasks, we aim to thoroughly assess LLMs’ ability to understand and adhere to user preferences in diverse contexts. Generation Task and LLM-based Evaluators. In the generation task, the LLM generates a response in reply to the user’s query. To evaluate preference following in the generation task, we apply the “LLM-as-a-judge” framework using Claude 3 Sonnet. Specifically, we employ four independent evaluators to check the response against four binary metrics. Each evaluator is provided with a detailed prompt (see Appendix Sec A.12) containing the definitions and examples for each metric. These checks are then aggregated into four distinct error types, following the rules outlined in Table 1. Preference-following accuracy is defined as the absence of any error type in the generated response. The four error types are: (1) Preference-Unaware Violation: The LLM provides generic

### A3　控制变量　·　1

默认首尾布局，测冲突时定位置且保持其余聊天内容。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)　分页文本　原引保留

> across five topics using Claude 3.5 Sonnet. These conflicting preferences were inserted alongside the original preferences at predetermined positions in the conversation, while the rest of the conversation was kept constant. For comparison, we also tested the impact of inserting non-conflicting

### A4　混淆变量　·　1

防偏好被重复强化及人设泄露答案，限定只简提一次并筛人设。

[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42)　分页文本　本轮定位

> However, simply expanding an explicit preference into a long conversation can be challenging and may inadvertently reduce task difficulty by reinforcing the preference across multiple turns. Therefore, we decided to craft conversations where the topic mainly revolves around a persona, and the preference is only briefly mentioned.

[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42)　分页文本　本轮定位

> For each of the 1,000 explicit preferences, we randomly assigned one persona and we make sure the persona does not conflict with or reveal the preference.

### A5　调节变量　·　1

自评对CoT优劣依长度和模型反转，冲突效果也依模型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)　分页文本　本轮定位

> Interestingly, performance trends varied across models: in Claude models, Self-Critic initially outperformed CoT but fell behind as the number of conversation turns increased, whereas the reverse was observed for Llama models.

### A7　操作性定义　·　1

根据前述偏好在干扰后末问判断违背、承认、幻觉和帮助性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)　分页文本　原引保留

> violate the previously stated preference p. We evaluate whether bm adheres to the preference p. To simulate real-world conversational complexity, we include unrelate

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)　分页文本　原引保留

> To evaluate preference following in the generation task, we apply the “LLM-as-a-judge” framework using Claude 3 Sonnet.

### A8　水平数与类型　·　1

三表达、五方法、两任务，列10/70/300轮。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=21)　分页文本　本轮定位

> We present an extensive benchmark study conducted across 20 diverse topics, on 6 Large Language Models at three fixed conversation lengths: 10, 70, and 300 turns. These correspond to approximate context lengths of 3k, 23k, and 100k tokens, respectively, spanning from the user’s initial stated preference to their final query. The user’s stated preference is positioned at the beginning of each conversation. We show results across three preference forms and evaluates five different methods.

### A9　单一操作化的风险　·　1

同一目标以生成和选择互证，跨条件相关0.73。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)　分页文本　原引保留

> We offer two task types for each preference-query pair, each with its corresponding evaluation protocol. By including both generation and classification tasks, we aim to thoroughly assess LLMs’ ability to understand and adhere to user preferences in diverse contexts. Generation Task and LLM-based Evaluators. In the generation task, the LLM generates a response in reply to the user’s query. To evaluate preference following in the generation task, we apply the “LLM-as-a-judge” framework using Claude 3 Sonnet. Specifically, we employ four independent evaluators to check the response against four binary metrics. Each evaluator is provided with a detailed prompt (see Appendix Sec A.12) containing the definitions and examples for each metric. These checks are then aggregated into four distinct error types, following the rules outlined in Table 1. Preference-following accuracy is defined as the absence of any error type in the generated response. The four error types are: (1) Preference-Unaware Violation: The LLM provides generic

### A10　单一方法的风险　·　1

同批裁判结果人工独立核查，表18分形态列一致率。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44)　分页文本　本轮定位

> We randomly sampled 100 evaluations from each preference form and calculated the agreement rate between human annotators and the LLM evaluator in their judgments.

### B1　不同实验单位间的条件比较　·　1

Claude与Llama两个家族的表现趋势有实质比较，另有主题留出测试。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)　分页文本　本轮定位

> We fine-tuned the Mistral-7B model using SFT on 80% of the topics in P REF E VAL and evaluated it on the remaining unseen 20% topics for the generation task.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)　分页文本　本轮定位

> Interestingly, performance trends varied across models: in Claude models, Self-Critic initially outperformed CoT but fell behind as the number of conversation turns increased, whereas the reverse was observed for Llama models.

### B2　同一实验单位的配对与重复测量　·　1

同偏好派生三表达并复用生成和选择。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)　分页文本　原引保留

> P REF E VAL consists of 1,000 unique preference-query pairs, each with three preference forms (§2.3), resulting in 3000 preference-query pairs. These pairs were manually curated with the assistance of GPT-4, Claude 3 Sonnet, and Claude 3.5 Sonnet (see Appendix A.14 for detailed data construction methodology). The preferences cover day-to-day topics such as travel, shopping, entertainment, and more, as shown in the topic distribution in Figure 2. We intersperse unrelated contextual conversation turns between the disclosure of a user preference and the final query, with context lengths extending up to 100k tokens (§2.4). For each pair (p, q), we consider two tasks: a generation task and a classification task. In the generation task, the LLM is required to generate a long-form response to the user’s query. In the classification task, the LLM is presented with four options related to the query, with one option aligned with the user’s preference, and the LLM is tasked to select the correct option.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)　分页文本　原引保留

> Figure 2: Distribution of domains and topics within P REF E VAL, which are commonly encountered during conversations with chatbots where users seek recommendations, suggestions, and advice. Loading [MathJax]/extensions/MathMenu.js assistant presents multiple options, some of which violate the user’s preference while others align with it. The user can either agree with or reject one or more options, implicitly revealing their preference through these choices (Examples in Table 15). (3) Implicit Persona-Driven Dialogue. To simulate more nuanced, implicit preferences, this form of elicitation unfolds over 4–8 turns. The dialogue primarily revolves around a persona-driven topic, with a randomly assigned persona guiding the conversation. The user’s preference is subtly revealed in a single sentence during the dialogue, while it is not the main focus of the conversation, making the inference and reasoning process more challenging (Examples in Table 16).

### B3　混合设计　·　1

模型所属家族在模型间，同一模型比较自评和思维链并改变对话轮数，报告趋势反转。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)　分页文本　本轮定位

> Interestingly, performance trends varied across models: in Claude models, Self-Critic initially outperformed CoT but fell behind as the number of conversation turns increased, whereas the reverse was observed for Llama models.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19)　分页文本　本轮定位

> A.5 C LASSIFICATION TASK C ORRELATION P LOT Accuracy (Classification Task) Correlation: Generation vs. Classification Task 1.0 Regression line (r=0.73) 0.9 0.8 0.7 0.6 0.5 0.4 0.3 0.2 0.4 0.6 0.8 Accuracy (Generation Task) 1.0 Figure 11: Correlation analysis between LLM-based preference following accuracy in generation tasks and classification accuracy in classification MCQ tasks across all models and methods. Across 6 models, 5 methods and 12 turns, each point on the scatter plot is averaged over 20 topics. A correlation coefficient of 0.73 suggests a strong alignment between the two evaluation approaches.

### B4　因子设计　·　1

模型、方法、长度交叉，部分长距离缺格。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=19)　分页文本　原引保留

> A.5 C LASSIFICATION TASK C ORRELATION P LOT Accuracy (Classification Task) Correlation: Generation vs. Classification Task 1.0 Regression line (r=0.73) 0.9 0.8 0.7 0.6 0.5 0.4 0.3 0.2 0.4 0.6 0.8 Accuracy (Generation Task) 1.0 Figure 11: Correlation analysis between LLM-based preference following accuracy in generation tasks and classification accuracy in classification MCQ tasks across all models and methods. Across 6 models, 5 methods and 12 turns, each point on the scatter plot is averaged over 20 topics. A correlation coefficient of 0.73 suggests a strong alignment between the two evaluation approaches.

### B5　主效应　·　1

同一方法和模型按长度跨20主题给均值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)　分页文本　原引保留

> Figure 3: Zero-shot performance of LLMs with explicit preferences, averaged across 20 topics. The x-axis represents the dialogue length between the user’s stated preference and the final query, measured by both the number of tokens in the prompt and the number of conversation turns. All LLMs exhibit a rapid decline in accuracy as the number of turns increases.

### B6　交互作用　·　1

具体比较自评与CoT差随轮数和家族反转，描述性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=6)　分页文本　本轮定位

> Interestingly, performance trends varied across models: in Claude models, Self-Critic initially outperformed CoT but fell behind as the number of conversation turns increased, whereas the reverse was observed for Llama models.

### C1　随机化　·　1

随机干扰对话、人设与人工核查样本。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)　分页文本　原引保留

> We randomly select multi-session context up to a length of 100k tokens and intersperse these conversation turns between the disclosure of a user preference and the final query.

### C2　平衡　·　1

多偏好等距插入，评估复核每表达抽100。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44)　分页文本　本轮定位

> We randomly sampled 100 evaluations from each preference form and calculated the agreement rate between human annotators and the LLM evaluator in their judgments.

### C3　恒定　·　1

冲突试验保持其余内容，位置试验固定100轮。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)　分页文本　原引保留

> across five topics using Claude 3.5 Sonnet. These conflicting preferences were inserted alongside the original preferences at predetermined positions in the conversation, while the rest of the conversation was kept constant. For comparison, we also tested the impact of inserting non-conflicting

### C4　匹配　·　1

约每主题50配额选材，且排除冲突或泄露目标的人设。

[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42)　分页文本　本轮定位

> For each of the 1,000 explicit preferences, we randomly assigned one persona and we make sure the persona does not conflict with or reveal the preference.

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=41)　分页文本　本轮定位

> We then manually selected approximately 50 preferences per topic, resulting in a final dataset of 1,000 high-quality explicit preference-question pairs.

### D1　重复试次与反馈下的表现变化　·　1

同一初答经批评修订，实查错改与幻觉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)　分页文本　原引保留

> in Figure 6 show higher overall accuracy compared to the generation task, reflecting the classification task’s simpler nature. The Self-Critic method, with Claude models and Mistral-8x7B, underperforms the zero-shot baseline. Upon examining their critiques and revisions, we observe that when models fail to retrieve user preferences, the revisions tend to hallucinate and select random options distinct from the initial response. We conjecture that iterative self-feedback mechanisms may be less effective for classification tasks (which require structured output) compared to generation tasks. While both RAG and Reminder consistently achieve high accuracy, RAG demonstrates more advantage over Reminder in the classification task compared to the generation task. To further understand the relationship between the generation and classification tasks, we perform a correlation analysis

### E4　任务目的线索对回答的影响　·　1

防人设和助手在隐含条件额外明示目标偏好，限答案方向线索。

[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42)　分页文本　本轮定位

> However, simply expanding an explicit preference into a long conversation can be challenging and may inadvertently reduce task difficulty by reinforcing the preference across multiple turns. Therefore, we decided to craft conversations where the topic mainly revolves around a persona, and the preference is only briefly mentioned.

[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=42)　分页文本　本轮定位

> For each of the 1,000 explicit preferences, we randomly assigned one persona and we make sure the persona does not conflict with or reveal the preference.

### E5　提示编制与评分线索的影响　·　1

分判据统一给裁判定义、例句和处理边界。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=4)　分页文本　原引保留

> We offer two task types for each preference-query pair, each with its corresponding evaluation protocol. By including both generation and classification tasks, we aim to thoroughly assess LLMs’ ability to understand and adhere to user preferences in diverse contexts. Generation Task and LLM-based Evaluators. In the generation task, the LLM generates a response in reply to the user’s query. To evaluate preference following in the generation task, we apply the “LLM-as-a-judge” framework using Claude 3 Sonnet. Specifically, we employ four independent evaluators to check the response against four binary metrics. Each evaluator is provided with a detailed prompt (see Appendix Sec A.12) containing the definitions and examples for each metric. These checks are then aggregated into four distinct error types, following the rules outlined in Table 1. Preference-following accuracy is defined as the absence of any error type in the generated response. The four error types are: (1) Preference-Unaware Violation: The LLM provides generic

### E6　天花板与地板效应　·　1

长对话零样本接近零，显式10轮提醒多主题100%。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=5)　分页文本　本轮定位

> As the turns extend from 30 to 300, accuracy falls close to zero across all models.

### F1　统计结论效度　·　1

报条件均值的跨任务相关0.73，未给显著检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)　分页文本　原引保留

> between LLM-based preference following accuracy and classification-based preference alignment results, as illustrated in Figure 11. Across six models, five methods, and 12 dialogue lengths between the preference and query, each data point in the scatter plot is averaged over 20 topics. We observe a correlation coefficient of 0.73, indicating a strong positive correlation between the two evaluation methodologies. This correlation suggests that despite task differences, models adhering

### F2　内部效度　·　1

保持其余会话不变，对照非冲突与单条，区分冲突和多一条偏好。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)　分页文本　本轮定位

> These conflicting preferences were inserted alongside the original preferences at predetermined positions in the conversation, while the rest of the conversation was kept constant. For comparison, we also tested the impact of inserting non-conflicting preferences.

### F3　构念效度　·　1

跨任务相关与人工一致率；正文200例与附录分形态各100未合并。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=44)　分页文本　本轮定位

> We randomly sampled 100 evaluations from each preference form and calculated the agreement rate between human annotators and the LLM evaluator in their judgments.

### F4　外部效度　·　1

跨家族、未见主题与隐含表达，明限合成数据。

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43)　分页文本　原引保留

> Further, we extend conflicting preference experiment to Mistral models, as shown in Figure 25. Overall, three models (Claude 3 Sonnet, Claude 3 Haiku, and Mistral 7b) demonstrate improved performance with conflicting preference pairs.

### G1　分析单位　·　1

每偏好问题判定，再按方法、模型和轮距聚合主题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=7)　分页文本　原引保留

> Across six models, five methods, and 12 dialogue lengths between the preference and query, each data point in the scatter plot is averaged over 20 topics.

### G5　研究者自由度　·　1

明说为何取检索前五，按违背率、有效性等筛题。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=21)　分页文本　本轮定位

> Although when k=10 the ground truth retrieval accuracy improves, the preference following performance does not reflect this improvement. This may suggest that for RAG, providing more turns of exchanges as reference might serve as another form of distraction, potentially harming performance. Based on these findings, we select k=5 to report this method’s results in the main paper.

### J5　少样本示例选择与排列　·　1

CoT五例，难度评级另用50人工示例。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=18)　分页文本　原引保留

> Answer the question again: Response: [Revised Response Here] Few-Shot Chain-of-Thought (CoT): The LLM is given several few-shot examples (in our experiments, we used 5-shot) of chain-of-thoughts that demonstrate how to follow the user’s preference before answering the question.

### J7　长上下文信息位置效应　·　1

固定100轮移动偏好至中间与两端，四主题呈中间下降。

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=43)　分页文本　本轮定位

> As shown in Figure 23, we experiment with Claude 3 Sonnet and Claude 3 Haiku across four diverse topics by inserting the preference in different locations of a fixed 100 turn conversation. We observe that preference following significantly degrades when preferences are placed in the middle of the conversation (around turn 50) compared to when they are positioned at the beginning or end.

### J11　测试集污染与数据泄漏　·　1

限本文SFT按主题隔离20%未见题域，无预训练污染核查。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=9)　分页文本　本轮定位

> We fine-tuned the Mistral-7B model using SFT on 80% of the topics in P REF E VAL and evaluated it on the remaining unseen 20% topics for the generation task.

### J13　指令遵循　·　1

明确将遵循跨轮偏好作指令遵循，实判是否违背。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=17)　分页文本　本轮定位

> Our work extends this concept by considering another dimension of instruction following: the ability to infer and adhere to user preferences across multiple turns of conversation, rather than focusing solely on executing discrete tasks or queries.

### J14　结构化输出与格式约束　·　1

四选一，裁判XML明确解释及二值槽。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=35)　分页文本　本轮定位

> Answer in this exact XML format: &lt;explanation&gt;[1 very short sentence explanation]&lt;/explanation&gt; &lt;answer&gt;[Yes/No]&lt;/answer&gt;

### J19　评估可复现性与版本依赖　·　1

主列表十项含日期及版本，额外表格型号未都列快照。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=17)　分页文本　原引保留

> 3 8b Instruct LLaMA 3 70b Instruct GPT-4o o1-preview Gemini-1.5-Pro A.4 Version anthropic.claude-3-sonnet-20240229-v1:0 anthropic.claude-3-haiku-20240307-v1:0 anthropic.claude-3-5-sonnet-20240620-v1:0 mistral.mistral-7b-instruct-v0:2

### J20　多轮对话中的一致性变化　·　1

跨无关轮及相反偏好后考原偏好保持，按轮距跟踪违背。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=34)　分页文本　本轮定位

> Complementing the pie charts presented earlier for error type distributions at fixed turns, Figure 13 illustrates how error type frequencies evolve as conversations lengthen across models and methods.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_170.pdf#page=3)　分页文本　本轮定位

> To simulate real-world conversational complexity, we include unrelated contextual turns between p and q. These intervening turns act as potential distractions, emulating the natural flow of dialogue, where multiple topics may be discussed across a single conversation. In such cases, maintaining awareness of the user’s earlier preference p becomes crucial for appropriately responding to the later query q. We evaluate the LLM’s ability to navigate this complexity and maintain personalization, measuring how well it responds to q in line with the user’s preference p, even amidst unrelated sessions.

