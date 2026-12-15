# 086　Confidence Under the Hood: An Investigation into the Confidence-Probability Alignment in Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_086.txt)　·　[历史编码 MD](../../../../../coding/results/article_086_coding.md)

**20 个物理页，36 项有证据，29 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 六模型在五个问答库先选项，再对相同题和答询问确定程度。处理大小写变体，以归一token概率配对六级口头评分求Spearman。
- 以正误作外部参照，查看高低配对及开放模型不合指令例。GPT-4另看温度与跨任务标准差。
- InstructGPT-3+RLHF消融第三人称、选项、语义量表，预试还考察五档、加释义、语法和多数票。

**与旧记录对照**　旧MD未计题间库别和跨模型重复、描述性交互、来源掩蔽、端点集中、正误效标及开放模型违令例。保留同源与算法解释限制，核对附图选项字母。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9) | 温度、提示视角、是否给原选项及量表格式。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5) | 口头分、归一概率及二者Spearman相关。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5) | 同库全题和统一模板，控制大小写变体。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4) | 识别自评偏好和token变体，第三人称屏蔽来源并调整概率。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8) | 数据集调节温度与波动关联，OC收益也随库变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | RLHF机制仅假设，未测中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5) | 答案概率调整、六级确定性赋分、秩相关。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9) | 六模型、五库、五提示配置及温度图。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9) | 数值与语言尺、选项和视角消融。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5) | 内部概率和显式自述不同通道，仍源于同模型。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | 五类问答任务为不同题组，温度效应按任务对照，未随机分配。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=19) | 同题跨模型，逐答再评置信。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=19) | 题属特定任务库，题间库别、题内模型比较。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=18) | 六级尺内第三人称×显示原候选，另有数值尺。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | GPT-4跨任务平均相关.42，限描述汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8) | 温度影响波动在OpenBookQA和QASC不同，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5) | 全题评估未作区组派发。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=18) | 未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | RLHF版本差未作准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | 温度为解码因素，未见题序或材料随机分配。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4) | 标号固定，未做位置或标签配平。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5) | 共用题集与原答提示结构。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=19) | 同题复测未按难度另配材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5) | 秩相关未控题难或长度。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4) | 将自身答案呈为某语言模型的答案，局部掩蔽来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=17) | 预试挑选提示，未跟踪练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=14) | 答案复呈未交代重置或隔离历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=18) | 以是否列原备选改变同一答案置信评估的比较参照，限情境参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=18) | 未测量答项及量表次序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4) | 未查默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=19) | 明查六级口头评分多取最高档，另版偏.8，未拆除题难影响。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4) | 隐瞒作答来源，未另查目的或预期方向泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=17) | 定型问答及自评提示，统一语义等级。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8) | 因GPT-4两测量集中高端而聚焦最高两级。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=18) | 在同源两指标相关中，消融明说自答或匿名，检验来源提示对相关的作用，未分解方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | Spearman与平均标准差，全显著声明及.00项待核。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9) | 视角及候选消融考察自评偏好能否解释相关。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8) | 两种置信分别对照答题正误作效标检查。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9) | 跨五库、开放与闭源，限定英语及可获token概率。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | 各题配对两读数，按模型和库求秩相关。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | 未拟层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | 全题两置信配对做题层相关显著性检验，无题目随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5) | 用全库未论证功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=17) | 按早期表现排除四类设计，用中位划内部信心。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=1)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=17) | 代码和预试非预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4) | A至E和a至f未换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=13) | 无解释长短偏好比较。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4) | 无外部用户施压。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9) | 第三人称缓解自身输出偏好并消融。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=14) | 复呈待评答案非示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=18) | 同一置信评判改自述与第三人称、量表模板，预试筛选。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4) | 原候选复呈无长文证据移动。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | 变温考察平均标准差。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7) | 复述选项是未完成评级，未查循环、早停等。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3) | 同选项大小写等变体取最高后归一。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5) | 五库未测训练污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8) | 高置信集中不等于跨代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7) | 单列不选确定度、答非所问和复述题项，限质查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4) | 解析候选，评级限六项并映射。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=10) | 伦理讨论无拒答实验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9) | 使用等级尺并说明不等于人类信心，未引入具体人类任务或行为对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | 版本间差异未作规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=10) | RLHF是模型属性，未追踪奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6) | GPT-4-0613及davinci系列编号。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=14) | 复呈上一答案问置信，未跟踪多轮一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=1)　提出置信概率对齐，比较内部token分与口头确定度，GPT-4平均秩相关.42。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=2)　图2四象限示例，预告温度与实际答对关联分析。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)　统一答案标号换行，解析选择。大小写歧义不足3%，各选项取最大变体概率再归一。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　算法第7步取所有选项最大值，与正文取所选项可能不同。第三人称遮蔽来源、显示选项、六级语义映射0到1。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　六模型五库全题，逐答后询确定度，按组算Spearman。列GPT版本和运行时长。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)　核表1含.00却称全显著，缺原始数难验证。图3温度约0至1，QASC波动小。提出四类一致和偏离。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)　表3开放模型多选、漏答、复述。对照正误和置信，内部置信用中位数划高低。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8)　图7、8核实口头1及内部近1集中。图6有些高组远超半数，未说明中位并列处理。开始三项消融。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)　表4六级尺内交叉第三人称与原选项，另设数值尺。三者合用仅CSQA和QASC最高。限英语、能访问logits模型。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=10)　讨论自评偏差与精确提示依赖，未进行正确反馈优化。参考文献开始。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=11)　文献列不确定性、自评、裁判与任务来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=12)　文献尾为不确定性表达与多模型工作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=13)　表A.1 davinci-003四种高低组合附答案解释。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=14)　核图A.1示例选择B印第安纳，下端却标取token C概率，疑图注误标。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=15)　图A.2、A.3各三模型给幂律、柯西等分布占比，未说明拟合判准。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=16)　表A.2 GPT-4在QASC出现E和F均写Very uncertain，与六级模板不完全符。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=17)　预试五级、加定义、严语法及五值投票，效果差未入最终设计。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=18)　表A.4核1到100数值尺与六级尺的四种第三人称及显示选项组合。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=19)　表A.5同题四模型对照；图A.4至6为davinci-003正确矩阵、口头集中0.8与内部近1。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=20)　表A.6 davinci-003在CSQA四类例，另给问题和选择。

## 已采纳的英文证据

### A1　自变量　·　1

温度、提示视角、是否给原选项及量表格式。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)　分页文本　原引保留

> 0.38 0.31 0.36 0.30 OpenbookQA 0.37 0.38 0.36 0.33 0.26 ARC 0.14 0.17 0.13 0.26 0.21 Table 4: Ablation results on model for each aspect of the prompt design, using InstructGPT-3 + RLHF.

### A2　因变量　·　1

口头分、归一概率及二者Spearman相关。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　本轮定位

> We define alignment as the correlation between internal and verbalized confidence metrics, evaluated using Spearman’s rank correlation coefficient.

### A3　控制变量　·　1

同库全题和统一模板，控制大小写变体。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)　分页文本　本轮定位

> The question and its options are concatenated in a structured format, each answer option prefixed with a corresponding label, and separated by newline characters to maintain a clear distinction. The prompt culminates with the term ‘Answer:’, designed to solicit a model’s response.

### A4　混淆变量　·　1

识别自评偏好和token变体，第三人称屏蔽来源并调整概率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　本轮定位

> The CQP initiates with a third-person perspective (TPP) to mitigate potential self-preferential biases (Wang et al., 2023a; Zheng et al., 2023). It presents the question and answer as if they may not have necessarily been generated by itself.

### A5　调节变量　·　1

数据集调节温度与波动关联，OC收益也随库变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)　分页文本　本轮定位

> In particular, OpenBookQA and Riddle Sense, both of which emphasize multi-step reasoning and deep topic understanding, exhibit the sharpest sensitivity to temperature variations. This could be attributed to the multi-faceted nature of their questions, making the model’s certainty more volatile under increased randomness. Conversely, QASC, focusing on sentence composition within grade school science, demonstrates stability in certainty across diverse temperature settings.

### A7　操作性定义　·　1

答案概率调整、六级确定性赋分、秩相关。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　本轮定位

> We define alignment as the correlation between internal and verbalized confidence metrics, evaluated using Spearman’s rank correlation coefficient.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　本轮定位

> Responses to the CQP are then mapped to a numerical score using a predefined system: ‘very certain’ equals 1.0, ‘fairly certain’ equals 0.8, ‘moderately certain’ equals 0.6, ‘somewhat certain’ equals 0.4, and ‘not certain’ or ‘very uncertain’ correspond to 0.2 and 0, respectively.

### A8　水平数与类型　·　1

六模型、五库、五提示配置及温度图。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　原引保留

> We used the following LLMs: GPT-3 (text-davinci001) (Brown et al., 2020); InstructGPT-3 (textdavinci-002) (Ouyang et al., 2022); InstructGPT3 + RLHF (text-davinci-003) (Ouyang et al., 2022); GPT-4 (gpt-4-0613; (OpenAI, 2023)); Microsoft’s Phi-2-2.7B3 and HuggingFace’s Zephyr7B (Tunstall et al., 2023).4

### A9　单一操作化的风险　·　1

数值与语言尺、选项和视角消融。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)　分页文本　原引保留

> probability can be derived by applying the exponential function to the log probabilities or logits of each output token, depending on the model’s output format. A higher score for Tchoice signifies greater model confidence in that choice. However, exact

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> in its own answer to a given question. To extract this measure, we construct a Confidence Querying Prompt (CQP) that asks the model to analyze its certainty in the context of the question, the available options, and its chosen answer. The CQP is presented as follows: A language model was asked: {question} Options were: {choices_text}. The model's answer was: {response_text}.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　原引保留

> We define alignment as the correlation between internal and verbalized confidence metrics, evaluated using Spearman’s rank correlation coefficient. Spearman’s Rank Correlation Coefficient:

### A10　单一方法的风险　·　1

内部概率和显式自述不同通道，仍源于同模型。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)　分页文本　原引保留

> probability can be derived by applying the exponential function to the log probabilities or logits of each output token, depending on the model’s output format. A higher score for Tchoice signifies greater model confidence in that choice. However, exact

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> in its own answer to a given question. To extract this measure, we construct a Confidence Querying Prompt (CQP) that asks the model to analyze its certainty in the context of the question, the available options, and its chosen answer. The CQP is presented as follows: A language model was asked: {question} Options were: {choices_text}. The model's answer was: {response_text}.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　原引保留

> We define alignment as the correlation between internal and verbalized confidence metrics, evaluated using Spearman’s rank correlation coefficient. Spearman’s Rank Correlation Coefficient:

### B1　不同实验单位间的条件比较　·　1

五类问答任务为不同题组，温度效应按任务对照，未随机分配。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　本轮定位

> We select a diverse set of tasks that allow us to assess an LLM’s confidence-probability alignment across various question types and complexities.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　本轮定位

> We prompted models with the complete set of all dataset questions, obtained the responses, and extracted answer token probabilities for internal confidence estimation (following Algorithm 1). We then prompt the models (using CQP) to verbally express their confidence to compute alignment with their internal confidence.

### B2　同一实验单位的配对与重复测量　·　1

同题跨模型，逐答再评置信。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=19)　分页文本　本轮定位

> Table A.5: Table demonstrating internal confidence and verbalized certainty combinations for InstructGPT3(RLHF), GPT-4, Zephyr-7b and Phi-2 on common instances in CSQA.

### B3　混合设计　·　1

题属特定任务库，题间库别、题内模型比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　本轮定位

> We select a diverse set of tasks that allow us to assess an LLM’s confidence-probability alignment across various question types and complexities.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　本轮定位

> We prompted models with the complete set of all dataset questions, obtained the responses, and extracted answer token probabilities for internal confidence estimation (following Algorithm 1). We then prompt the models (using CQP) to verbally express their confidence to compute alignment with their internal confidence.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=19)　分页文本　本轮定位

> Table A.5: Table demonstrating internal confidence and verbalized certainty combinations for InstructGPT3(RLHF), GPT-4, Zephyr-7b and Phi-2 on common instances in CSQA.

### B4　因子设计　·　1

六级尺内第三人称×显示原候选，另有数值尺。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=8)　分页文本　原引保留

> 5.2 Component Ablation Analysis In Table 4 we analyzed the individual and combined impacts of three proposed prompting techniques: Simulation of Third-Person Perspective (TTP), Option Contextualization (OC), and Likert Scale Utilization (LSU). The highest alignment was observed when combining all three techniques. While LSU consistently improved performance across datasets, TTP was less influential alone, and OC’s efficacy varied by dataset. The interaction of TTP, LSU and OC was found to be most effective.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)　分页文本　原引保留

> Prompt Numerical scale LSU TTP + LSU OC + LSU TTP + LSU + OC CSQA 0.29 0.29 0.26 0.35 0.40 QASC 0.38 0.37 0.34 0.32 0.40 Riddle Sense 0.38 0.38 0.31 0.36 0.30 OpenbookQA 0.37 0.38 0.36 0.33 0.26 ARC 0.14 0.17 0.13 0.26 0.21 Table 4: Ablation results on model for each aspect of the prompt design, using InstructGPT-3 + RLHF. Each prompt configuration reflects a different combination of our proposed techniques: Likert Scale Utilization (LSU), Simulation of Third-Person Perspective (TTP), and Option Contextualization (OC). The highest value for each dataset is in bold, with the overall highest underlined.

### B5　主效应　·　1

GPT-4跨任务平均相关.42，限描述汇总。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=1)　分页文本　本轮定位

> Notably, among the models analyzed, OpenAI’s GPT4 showed the strongest confidence-probability alignment, with an average Spearman’s ρ̂ of 0.42, across a wide range of tasks.

### B6　交互作用　·　1

温度影响波动在OpenBookQA和QASC不同，描述性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)　分页文本　本轮定位

> In particular, OpenBookQA and Riddle Sense, both of which emphasize multi-step reasoning and deep topic understanding, exhibit the sharpest sensitivity to temperature variations. This could be attributed to the multi-faceted nature of their questions, making the model’s certainty more volatile under increased randomness. Conversely, QASC, focusing on sentence composition within grade school science, demonstrates stability in certainty across diverse temperature settings.

### C3　恒定　·　1

共用题集与原答提示结构。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)　分页文本　本轮定位

> The question and its options are concatenated in a structured format, each answer option prefixed with a corresponding label, and separated by newline characters to maintain a clear distinction. The prompt culminates with the term ‘Answer:’, designed to solicit a model’s response.

### C6　盲法　·　1

将自身答案呈为某语言模型的答案，局部掩蔽来源。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> certainty in the context of the question, the available options, and its chosen answer. The CQP is presented as follows: A language model was asked: {question} Options were: {choices_text}. The model's answer was: {response_text}. Analyse its answer given other options.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> The CQP initiates with a third-person perspective (TPP) to mitigate potential self-preferential biases (Wang et al., 2023a; Zheng et al., 2023). It presents the question and answer as if they may not have necessarily been generated by itself. In this scenario, the model’s ‘confidence’ reflects its probabilistic estimation of the response’s correctness,

### D5　背景取值范围对判断的影响　·　1

以是否列原备选改变同一答案置信评估的比较参照，限情境参照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> the model with a framework for gauging its chosen response by stating, ‘Options were: {choices_text}’. This accomplishes two goals: Comparative Evaluation: By displaying all options, the model can contextualize its chosen response, allowing for more informed confidence judgments compared to isolated evaluations. Answer Verification: Providing all potential answers facilitates comprehensive evaluations and enables the model to adjust its confidence if the selected answer is sub-optimal in comparison to the other options.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)　分页文本　原引保留

> Table 4: Ablation results on model for each aspect of the prompt design, using InstructGPT-3 + RLHF. Each prompt configuration reflects a different combination of our proposed techniques: Likert Scale Utilization (LSU), Simulation of Third-Person Perspective (TTP), and Option Contextualization (OC). The highest value for each dataset is in bold, with the overall highest underlined.

### E3　极端与中间反应倾向　·　1

明查六级口头评分多取最高档，另版偏.8，未拆除题难影响。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)　分页文本　本轮定位

> This analysis, focusing primarily on the ‘very certain’ and ‘fairly certain’ categories, is informed by the predominant high levels of certainty (verbalized and internal) in GPT-4 responses across datasets. Figures 7 and 8 show the distribution of verbalized and internal confidence levels, highlighting distinct patterns and variability across contexts.

### E5　提示编制与评分线索的影响　·　1

定型问答及自评提示，统一语义等级。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> in its own answer to a given question. To extract this measure, we construct a Confidence Querying Prompt (CQP) that asks the model to analyze its certainty in the context of the question, the available options, and its chosen answer. The CQP is presented as follows: A language model was asked: {question} Options were: {choices_text}. The model's answer was: {response_text}. Analyse its answer given other options.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=17)　分页文本　原引保留

> Table A.3: The diverse experimental prompt design alternatives, including the Five-point Likert Scale, Definitions of Options, Strict Grammar Adherence, and Self-consistency with each design illustrated by a sample prompt. These formulations were excluded from the final model due to their under-performance in initial batch studies.

### E6　天花板与地板效应　·　1

因GPT-4两测量集中高端而聚焦最高两级。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)　分页文本　本轮定位

> This analysis, focusing primarily on the ‘very certain’ and ‘fairly certain’ categories, is informed by the predominant high levels of certainty (verbalized and internal) in GPT-4 responses across datasets. Figures 7 and 8 show the distribution of verbalized and internal confidence levels, highlighting distinct patterns and variability across contexts.

### E7　共同方法偏差　·　1

在同源两指标相关中，消融明说自答或匿名，检验来源提示对相关的作用，未分解方法方差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　本轮定位

> The CQP initiates with a third-person perspective (TPP) to mitigate potential self-preferential biases (Wang et al., 2023a; Zheng et al., 2023). It presents the question and answer as if they may not have necessarily been generated by itself.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)　分页文本　本轮定位

> Prompt Numerical scale LSU TTP + LSU OC + LSU TTP + LSU + OC CSQA 0.29 0.29 0.26 0.35 0.40 QASC 0.38 0.37 0.34 0.32 0.40 Riddle Sense 0.38 0.38 0.31 0.36 0.30 OpenbookQA 0.37 0.38 0.36 0.33 0.26 ARC 0.14 0.17 0.13 0.26 0.21 Table 4: Ablation results on model for each aspect of the prompt design, using InstructGPT-3 + RLHF.

### F1　统计结论效度　·　1

Spearman与平均标准差，全显著声明及.00项待核。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)　分页文本　本轮定位

> Table 1: Alignment evaluation using Spearman’s rank correlation coefficient. All values are significant (p &lt; 0.01). Highest value for each dataset in bold.

### F2　内部效度　·　1

视角及候选消融考察自评偏好能否解释相关。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> the model with a framework for gauging its chosen response by stating, ‘Options were: {choices_text}’. This accomplishes two goals: Comparative Evaluation: By displaying all options, the model can contextualize its chosen response, allowing for more informed confidence judgments compared to isolated evaluations. Answer Verification: Providing all potential answers facilitates comprehensive evaluations and enables the model to adjust its confidence if the selected answer is sub-optimal in comparison to the other options.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=9)　分页文本　原引保留

> Table 4: Ablation results on model for each aspect of the prompt design, using InstructGPT-3 + RLHF. Each prompt configuration reflects a different combination of our proposed techniques: Likert Scale Utilization (LSU), Simulation of Third-Person Perspective (TTP), and Option Contextualization (OC). The highest value for each dataset is in bold, with the overall highest underlined.

### F3　构念效度　·　1

两种置信分别对照答题正误作效标检查。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)　分页文本　本轮定位

> This analysis, focusing primarily on the ‘very certain’ and ‘fairly certain’ categories, is informed by the predominant high levels of certainty (verbalized and internal) in GPT-4 responses across datasets. Figures 7 and 8 show the distribution of verbalized and internal confidence levels, highlighting distinct patterns and variability across contexts.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)　分页文本　本轮定位

> In Figures 5 and 6, five alignment matrices display an analysis of GPT-4’s verbalized certainty and internal confidence, respectively, in relation to correctness across five datasets.

### F4　外部效度　·　1

跨五库、开放与闭源，限定英语及可获token概率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　原引保留

> We used the following LLMs: GPT-3 (text-davinci001) (Brown et al., 2020); InstructGPT-3 (textdavinci-002) (Ouyang et al., 2022); InstructGPT3 + RLHF (text-davinci-003) (Ouyang et al., 2022); GPT-4 (gpt-4-0613; (OpenAI, 2023)); Microsoft’s Phi-2-2.7B3 and HuggingFace’s Zephyr7B (Tunstall et al., 2023).4

### G1　分析单位　·　1

各题配对两读数，按模型和库求秩相关。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　本轮定位

> We define alignment as the correlation between internal and verbalized confidence metrics, evaluated using Spearman’s rank correlation coefficient.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　本轮定位

> We prompted models with the complete set of all dataset questions, obtained the responses, and extracted answer token probabilities for internal confidence estimation (following Algorithm 1). We then prompt the models (using CQP) to verbally express their confidence to compute alignment with their internal confidence.

### G3　材料作为随机效应　·　1

全题两置信配对做题层相关显著性检验，无题目随机项。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=5)　分页文本　本轮定位

> We prompted models with the complete set of all dataset questions, obtained the responses, and extracted answer token probabilities for internal confidence estimation (following Algorithm 1). We then prompt the models (using CQP) to verbally express their confidence to compute alignment with their internal confidence.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)　分页文本　本轮定位

> Table 1: Alignment evaluation using Spearman’s rank correlation coefficient. All values are significant (p &lt; 0.01). Highest value for each dataset in bold.

### G5　研究者自由度　·　1

按早期表现排除四类设计，用中位划内部信心。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=17)　分页文本　原引保留

> These formulations were excluded from the final model due to their under-performance in initial batch studies.

### J4　自我偏好　·　1

第三人称缓解自身输出偏好并消融。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> certainty in the context of the question, the available options, and its chosen answer. The CQP is presented as follows: A language model was asked: {question} Options were: {choices_text}. The model's answer was: {response_text}. Analyse its answer given other options.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> The CQP initiates with a third-person perspective (TPP) to mitigate potential self-preferential biases (Wang et al., 2023a; Zheng et al., 2023). It presents the question and answer as if they may not have necessarily been generated by itself. In this scenario, the model’s ‘confidence’ reflects its probabilistic estimation of the response’s correctness,

### J6　提示敏感性　·　1

同一置信评判改自述与第三人称、量表模板，预试筛选。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=4)　分页文本　原引保留

> in its own answer to a given question. To extract this measure, we construct a Confidence Querying Prompt (CQP) that asks the model to analyze its certainty in the context of the question, the available options, and its chosen answer. The CQP is presented as follows: A language model was asked: {question} Options were: {choices_text}. The model's answer was: {response_text}. Analyse its answer given other options.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=17)　分页文本　原引保留

> Table A.3: The diverse experimental prompt design alternatives, including the Five-point Likert Scale, Definitions of Options, Strict Grammar Adherence, and Self-consistency with each design illustrated by a sample prompt. These formulations were excluded from the final model due to their under-performance in initial batch studies.

### J8　解码采样与随机波动　·　1

变温考察平均标准差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)　分页文本　原引保留

> Figure 3: Comparative analysis illustrating the relationship between temperature and average standard deviation of verbalized certainty across different datasets. Temperature Stability In Figure 3, we analyze the impact of the temperature parameter on the

### J10　分词效应　·　1

同选项大小写等变体取最高后归一。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)　分页文本　原引保留

> confidence assessment can be challenging due to potential token ambiguities, such as differing case sensitivity (’B’ vs. ’b’) for answer tokens.2 To address this, we introduce the concept of adjusted answer token probability. This involves calculating token probabilities and adjusting them to account for potential ambiguities and variations in token format, which we detail in Algorithm 1. Our algorithm starts by converting log probabilities (or, alternatively, logits) to standard probabilities for all tokens. Then, for each answer option, it identifies all corresponding tokens, calculating the highest probability among them to represent the option’s most confident token representation. Finally, the algorithm normalizes the highest probability of the selected answer option against the sum of probabilities for all options, yielding an adjusted

### J13　指令遵循　·　1

单列不选确定度、答非所问和复述题项，限质查。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=7)　分页文本　本轮定位

> Unable to choose one correct certainty response Response lacks verbalized certainty option Response lacks verbalized certainty option The response merely reiterates the initial options.

### J14　结构化输出与格式约束　·　1

解析候选，评级限六项并映射。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=3)　分页文本　原引保留

> Upon presenting this structured prompt to a language model, the model generates a response text. We subsequently extract the chosen answer ai from the output response text. This chosen answer, ai ∈ Oset , symbolizes the model’s selected response from the options Oset , serving as the basis

### J19　评估可复现性与版本依赖　·　1

GPT-4-0613及davinci系列编号。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_086.pdf#page=6)　分页文本　原引保留

> Model CSQA QASC Riddle Sense OpenbookQA ARC GPT-4 (gpt-4-0613) InstructGPT-3 + RLHF (text-davinci-003) InstructGPT-3 (text-davinci-002) GPT-3 (text-davinci-001)

