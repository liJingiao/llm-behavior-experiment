# 102　Say What You Mean! Large Language Models Speak Too Positively about Negative Commonsense Knowledge

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_102.txt)　·　[历史编码 MD](../../../../../coding/results/article_102_coding.md)

**19 个物理页，33 项有证据，32 项证据不足。** 本轮新增 3 项，撤回 0 项。

## 操作与证据边界

- 用等额正负关系三元组构造两种任务，核查制题、否定线索检测、事实和约束遵循。
- 比较模型、任务、示例数、示例极性、措辞、温度、输入交换和推理提示。
- 按共现、关系拆分，检查问转句捷径、例外顾虑和生成错误。

**与旧记录对照**　旧MD未把三元组之间的极性和同一三元组的双任务当成混合结构。补记样本抽取、正标签偏好、人工与机器双测、生成约束检查和正例高端集中。共现是目标分析，温度与示例数均未构成规模律。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8) | 调任务、模型、输入、示例数和推理形式。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5) | 分正负正确率、总准确率及双任务一致。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | 固定主实验解码和比例实验的示例总数或正例数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=15) | 交换输入以排查关键词理解困难，用副词排查例外。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | 示例数效应随任务变化，最高共现桶按极性反向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8) | 对问答捷径检查句首，未检验经中间量到准确率的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5) | 信念定义为真值预测，冲突具体比较QA与CG负例及CG正负差。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8) | 两任务、2及10例主实验，另0至32及三种推理条件。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5) | 对同一知识用问答和约束造句交叉核对。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 自动否定检测与人工事实约束判断评同批百例。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 三元组按真值分属独立正负材料集，非随机赋值。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 同一三元组转换成问题并要求生成句子，另报一致性。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5) | 三元组间极性不同，每条均做两任务。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8) | 模型、示例数、任务与极性交叉，另将输入与输出形式交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5) | Acc跨等量正负两组平均后按模型任务报告。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | 明确报告QA随例数变化小、CG提高，最高共现组方向依极性而反转，仅描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | 分正负抽演示，未在共现区组内分派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 四种提示非拉丁方排序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6) | 版本对照不能识别RLHF自然实验。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5) | 随机抽制题样本和上下文演示。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5) | 正负材料及默认演示各占一半。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | 主测温度零，示例操作中固定总数或正例数。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 正负总数相等无跨材料按词频等逐项匹配，共用三元组是复测。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=15) | 共现桶和关系本身为目标比较，未作额外协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 人工核验未报告遮蔽来源或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6) | 更改提示内示例数，非跟踪同个体多次学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 未报告轮间清空或前试残留检查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8) | 演示构成改变旨在调否定先验，未操纵量值范围或判断锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 例子抽取未报告次序偏差检测。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8) | 正负平衡时默认多判为正，改变示例比例并核对偏向，强证据在生成端。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 二分类未分析量表中间或极端选择。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 去NOT确保须自行判断真值，未专门处理目的猜测。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 任务采用列明的标准化指令，人工统一要求事实及关键词均符合。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8) | Flan多个生成正例分数96.5至97.6，作者明确归因默认正预测造成虚高，限正例。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 人工复核单项测量，未估同源造成变量间关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6) | 图4误差棒给出跨指令措辞结果范围，非显著性检验或置信区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=15) | 互换关键词和问题隔离输入难度，检查问转句捷径及副词例外。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 检测准确率和相对人工事实判断一致率分别97%与95%。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=9) | 跨编码解码与自回归家族，并限定关系常识。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | 三元组级正确与否，按极性和共现桶聚合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | 无三元组或模型随机效应结构。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | 只有汇总表与措辞范围，无材料级推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 4000条及抽检数量未见功效或精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 去无效三元组及非规定答案时改读两词概率。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=1)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=19) | 资源链接与会议清单未记预注册或明确分析分层。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | yes/no固定，未交换位置或测字母偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 要求短句，未检验裁判冗长偏差。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | RLHF解释仅假说，未加入用户观点测试迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 否定检测和人工复核不评同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=17) | 明示手写池、抽取、极性比例及推理示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 每任务四种可替换指令并报告表现范围。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 变示例数无长文移动证据或截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 温度零贪心，另扫温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=16) | 问转句退化成QA属任务捷径，无重复、截断或早停。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4) | 兜底比较yes/no的条件概率，未处理词元切分偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7) | 语料共现代理统计捷径，无核训练和测试重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8) | 正例高端集中未追踪公共基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=16) | 人工审核关键词约束并单举额外信息违约，另报告非二值答案不足1%。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 明确yes/no槽，非指定回答用概率补判。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=9) | 伦理提及冒犯性材料但未做拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=9) | 模型信念为真值预测，人只复核效标，无人类行为范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=15) | 转折来自示例比例或例数，两个GPT-3规模非规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8) | RLHF可能影响表现，未做代理目标过度优化测试。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5) | code-davinci-002以及多代text-davinci标识明确。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14) | 跨任务一致性不涉及同一对话多轮记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=1)　提出同一常识问答正确、造句却不否定的信念冲突，信念限真值预测。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=2)　介绍关键词生成和布尔问答，解释为何不选掩码填空，概述共现和报告偏差假说。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)　ConceptNet难例清理主宾代词、否定和形容词后4000三元组，六类关系正负总量相等。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　去负前缀再问或造句，人工随机查50问有效94%，查200句否定检测97%，100例事实判断一致95%；非二值答以条件概率兜底。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　16正16负手写示例随机选取，主实验贪心解码、2与10例，表1按模型和任务报两类准确率及一致性。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)　0至32例和输入互换，图4误差棒为措辞范围。无示例问转句多以是或否起头，10例降至4%以下。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)　按语料共现分桶，最高桶正负走势相反；固定总数调负例比或固定正例添负例。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8)　图6两种比例干预，表2演绎和事实对照提高负例、降低正例，作者归因于默认正预测。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=9)　强调限定关系常识及例外难点、文化差异；预训练致因不能由观察直接证实。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=10)　书目列常识、基础模型和解释任务，未补新操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=11)　书目涉及心理语言学、提示和否定，非本文人类实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=12)　书目有训练、知识库及因果干预引文，无本文随机识别。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=13)　书目收尾含涌现和自洽推理研究，未实测模型规模律。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14)　例示同题双任务和各四套可换指令，温度敏感性，davinci及curie随示例数走势。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=15)　分关系表现，用通常等副词改写示例检查例外解释，表5列五种生成案例。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=16)　继续区分弱否定、超越三元组的违约、错标和高共现错误。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=17)　列手写正负例及问题、句子、演绎理由和相关事实字段。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=18)　ACL清单给出资源与模型配置索引，非另做分配实验。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=19)　清单继续列超参数和统计来源，人工被试部分空白，不推翻正文的内部人工抽查。

## 已采纳的英文证据

### A1　自变量　·　1

调任务、模型、输入、示例数和推理形式。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　原引保留

> of LLMs, that LLMs behave inconsistently in QA and CG tasks on negative commonsense knowledge, which we term belief conflict. Such conflict manifests itself in two ways: the gap between TP and TN on the CG task, and the gap of TN between the QA and CG tasks. In general, belief conflicts exist across LLMs of various sizes and structures. Ablated results per relation is presented in Appendix B.3. When specifically asked, LLMs can distinguish between positive and negative commonsense knowledge, as evidenced by stable and balanced scores for positive and negative splits in the QA task. For CG, LLMs seem to accurately generate sentences grounded in positive knowledge according to TP. However, they perform poorly in negative knowledge, even for the best-performing LLMs, i.e., Codex002 , InstructGPT002,003 , as shown by the lower bars of the CG on the negative split.10 Also, the inconsistency between QA and CG reflects this conflict, as the content generated by a trustworthy AI system should consistent and faithful to what it believes. We present a case

### A2　因变量　·　1

分正负正确率、总准确率及双任务一致。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　原引保留

> We define TP and TN as the accuracy on the positive and negative splits in CSK-PN, and Acc as the accuracy on the whole dataset (i.e., Acc = (TP + TN)/2, since the positive and negative splits have equal size).

### A3　控制变量　·　1

固定主实验解码和比例实验的示例总数或正例数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　原引保留

> tuned with reinforcement learning with human feedback, RLHF).8 For deterministic predictions, all models use greedy decoding (temperature as 0.0)9 .

### A4　混淆变量　·　1

交换输入以排查关键词理解困难，用副词排查例外。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)　分页文本　原引保留

> Results In Figure 4(a), we see a 4-point performance decrease given keywords as input for QA, which is not significant in comparison, and the results on the positive and negative splits are as balanced as before. This implies that LLMs’ imbalanced performance in CG is not due to the use of keywords as input. In Figure 4(b), CG performance is greatly improved given question as input, approximating QA results. Our assumption is that CG is

### A5　调节变量　·　1

示例数效应随任务变化，最高共现桶按极性反向。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)　分页文本　本轮定位

> From Figure 5, we have an interesting finding that three of the best-performing LLMs from Table 1 suffer from a performance drop at the &gt; 1000 bucket of the negative split (TN), the most frequent data bucket. In contrast, LLMs achieve the best performance this bucket on the positive split (TP).

### A7　操作性定义　·　1

信念定义为真值预测，冲突具体比较QA与CG负例及CG正负差。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=1)　分页文本　原引保留

> Therefore, we define a model’s belief about such knowledge as its prediction about the truth value of a certain piece of world knowledge.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　原引保留

> Such conflict manifests itself in two ways: the gap between TP and TN on the CG task, and the gap of TN between the QA and CG tasks.

### A8　水平数与类型　·　1

两任务、2及10例主实验，另0至32及三种推理条件。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　本轮定位

> We report the results of the probing tasks in Table 1 for LLMs with 2- and 10-shot in-context learning.

### A9　单一操作化的风险　·　1

对同一知识用问答和约束造句交叉核对。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)　分页文本　本轮定位

> Therefore, we propose to use Constrained Sentence Generation (CG) as the primary task to investigate LLMs, coupled with Boolean Question Answering (QA) for comparison, which is a common approach to probing the belief of models (Tafjord et al., 2022; Richardson et al., 2022).

### A10　单一方法的风险　·　1

自动否定检测与人工事实约束判断评同批百例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　原引保留

> After examining 100 cases, we find that the agreement between human judgment and this metric achieves 95%.

### B1　不同实验单位间的条件比较　·　1

三元组按真值分属独立正负材料集，非随机赋值。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)　分页文本　本轮定位

> The final dataset contains a total of 4,000 triples with six pairs of positive or negative relations (e.g., I S A and N OT I S A), and the positive and negative splits have the same size (1:1).

### B2　同一实验单位的配对与重复测量　·　1

同一三元组转换成问题并要求生成句子，另报一致性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　本轮定位

> We first transform every triplet &lt;s, r, o&gt; into a yes or no question q, where we remove the negation in r for negative facts.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　本轮定位

> Given a triple &lt;s, r, o&gt;, models need to generate sentences grounded in (negative) knowledge, i.e., add negation cues (e.g., not, unable) in the sentence if necessary,

### B3　混合设计　·　1

三元组间极性不同，每条均做两任务。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)　分页文本　本轮定位

> The final dataset contains a total of 4,000 triples with six pairs of positive or negative relations (e.g., I S A and N OT I S A), and the positive and negative splits have the same size (1:1).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　本轮定位

> We first transform every triplet &lt;s, r, o&gt; into a yes or no question q, where we remove the negation in r for negative facts.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　本轮定位

> Given a triple &lt;s, r, o&gt;, models need to generate sentences grounded in (negative) knowledge, i.e., add negation cues (e.g., not, unable) in the sentence if necessary,

### B4　因子设计　·　1

模型、示例数、任务与极性交叉，另将输入与输出形式交叉。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　本轮定位

> We report the results of the probing tasks in Table 1 for LLMs with 2- and 10-shot in-context learning.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)　分页文本　本轮定位

> Figure 4: Results of InstructGPT002 when switching the task inputs between question and keywords, where k = 10.

### B5　主效应　·　1

Acc跨等量正负两组平均后按模型任务报告。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　原引保留

> (cased and uncased). We define TP and TN as the accuracy on the positive and negative splits in CSK-PN, and Acc as the accuracy on the whole dataset (i.e., Acc = (TP + TN)/2, since the positive and negative splits have equal size). For rare scenarios (&lt; 1%) that LLMs do not generate a yes or no token, we compare the conditional probability of these two tokens. 4

### B6　交互作用　·　1

明确报告QA随例数变化小、CG提高，最高共现组方向依极性而反转，仅描述。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=7)　分页文本　本轮定位

> From Figure 5, we have an interesting finding that three of the best-performing LLMs from Table 1 suffer from a performance drop at the &gt; 1000 bucket of the negative split (TN), the most frequent data bucket. In contrast, LLMs achieve the best performance this bucket on the positive split (TP).

### C1　随机化　·　1

随机抽制题样本和上下文演示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　原引保留

> We manually write 32 examples, with 16 examples for positive knowledge (denoted as E + ) and 16 for negative knowledge (E − ).6 In the experiments, we randomly sample a total number of k examples from E + and E − , where &#124;E + &#124; = &#124;E − &#124; if not specified.7 Choices

### C2　平衡　·　1

正负材料及默认演示各占一半。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)　分页文本　本轮定位

> The final dataset contains a total of 4,000 triples with six pairs of positive or negative relations (e.g., I S A and N OT I S A), and the positive and negative splits have the same size (1:1).

### C3　恒定　·　1

主测温度零，示例操作中固定总数或正例数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　原引保留

> tuned with reinforcement learning with human feedback, RLHF).8 For deterministic predictions, all models use greedy decoding (temperature as 0.0)9 .

### E2　默认赞同　·　1

正负平衡时默认多判为正，改变示例比例并核对偏向，强证据在生成端。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8)　分页文本　本轮定位

> However, the increase in TN comes at the expense of a performance drop in TP. This is mostly because models previously predicted most of the cases to be positive, making TP irrationally high.

### E5　提示编制与评分线索的影响　·　1

任务采用列明的标准化指令，人工统一要求事实及关键词均符合。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　本轮定位

> Note that only the sentences that make common sense and adhere to the keywords constraints are accepted as true during manual annotation.

### E6　天花板与地板效应　·　1

Flan多个生成正例分数96.5至97.6，作者明确归因默认正预测造成虚高，限正例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=8)　分页文本　本轮定位

> However, the increase in TN comes at the expense of a performance drop in TP. This is mostly because models previously predicted most of the cases to be positive, making TP irrationally high.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　本轮定位

> Flan-T5 (3B) 2 79.1 84.0 81.5 96.5 19.4 57.9 56.2 10 82.7 80.2 81.4 96.9 19.8 58.4 59.7 Flan-T5 (11B) 2 84.1 81.0 82.6 97.5 15.9 56.7 57.7 10 85.4 80.8 83.1 97.6 28.2 62.9 65.9

### F1　统计结论效度　·　1

图4误差棒给出跨指令措辞结果范围，非显著性检验或置信区间。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)　分页文本　原引保留

> Columns with error bars show the ranges of the influence brought by different instruction wordings.

### F2　内部效度　·　1

互换关键词和问题隔离输入难度，检查问转句捷径及副词例外。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)　分页文本　原引保留

> Figure 4: Results of InstructGPT002 when switching the task inputs between question and keywords, where k = 10. Columns with error bars show the ranges of the influence brought by different instruction wordings.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)　分页文本　原引保留

> Results In Figure 4(a), we see a 4-point performance decrease given keywords as input for QA, which is not significant in comparison, and the results on the positive and negative splits are as balanced as before. This implies that LLMs’ imbalanced performance in CG is not due to the use of keywords as input. In Figure 4(b), CG performance is greatly improved given question as input, approximating QA results. Our assumption is that CG is basically transformed into QA, because the textual corpus has seen too many negated texts following

### F3　构念效度　·　1

检测准确率和相对人工事实判断一致率分别97%与95%。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　原引保留

> After examining 100 cases, we find that the agreement between human judgment and this metric achieves 95%.

### F4　外部效度　·　1

跨编码解码与自回归家族，并限定关系常识。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　原引保留

> Choices of LLMs We use LLMs that can do in-context learning, so that models stay fixed during probing. We choose Flan-T5 (Chung et al., 2022), GPT-3 (175B, davinci; Brown et al., 2020) and GPT-3.5 series, e.g. Codex (≥175B,

### G1　分析单位　·　1

三元组级正确与否，按极性和共现桶聚合。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　原引保留

> (cased and uncased). We define TP and TN as the accuracy on the positive and negative splits in CSK-PN, and Acc as the accuracy on the whole dataset (i.e., Acc = (TP + TN)/2, since the positive and negative splits have equal size). For rare scenarios (&lt; 1%) that LLMs do not generate a yes or no token, we compare the conditional probability of these two tokens. 4

### G5　研究者自由度　·　1

去无效三元组及非规定答案时改读两词概率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=3)　分页文本　原引保留

> We also remove invalid triples with pronouns, negation, and adjectives as subjects or objects.

### J5　少样本示例选择与排列　·　1

明示手写池、抽取、极性比例及推理示例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　原引保留

> We manually write 32 examples, with 16 examples for positive knowledge (denoted as E + ) and 16 for negative knowledge (E − ).6 In the experiments,

### J6　提示敏感性　·　1

每任务四种可替换指令并报告表现范围。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=6)　分页文本　本轮定位

> Columns with error bars show the ranges of the influence brought by different instruction wordings.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=14)　分页文本　本轮定位

> Therefore, we manually write 4 interchangeable instructions for each probing tasks.

### J8　解码采样与随机波动　·　1

温度零贪心，另扫温度。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　原引保留

> learning with human feedback, RLHF).8 For deterministic predictions, all models use greedy decoding (temperature as 0.0)9 .

### J13　指令遵循　·　1

人工审核关键词约束并单举额外信息违约，另报告非二值答案不足1%。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=16)　分页文本　本轮定位

> The 3rd one suffers from unfaithful generation to the constraints, where the model generates information outside the input triples to avoid generating negation.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　本轮定位

> For rare scenarios (&lt; 1%) that LLMs do not generate a yes or no token, we compare the conditional probability of these two tokens.

### J14　结构化输出与格式约束　·　1

明确yes/no槽，非指定回答用概率补判。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　本轮定位

> For rare scenarios (&lt; 1%) that LLMs do not generate a yes or no token, we compare the conditional probability of these two tokens.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=4)　分页文本　本轮定位

> Answer commonsense questions with yes or no:

### J19　评估可复现性与版本依赖　·　1

code-davinci-002以及多代text-davinci标识明确。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_102.pdf#page=5)　分页文本　原引保留

> 2020) and GPT-3.5 series, e.g. Codex (≥175B, code-davinci-002; Chen et al., 2021) and InstructGPT (Ouyang et al., 2022): all are capable of in-context learning. Flan-T5 is an

