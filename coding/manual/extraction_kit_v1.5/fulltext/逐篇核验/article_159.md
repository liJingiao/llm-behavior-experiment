# 159　Probing Social Bias in Labor Market Text Generation by ChatGPT: A Masked Language Model Approach

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_159.txt)　·　[历史编码 MD](../../../../../coding/results/article_159_coding.md)

**26 个物理页，24 项有证据，41 项证据不足。** 本轮新增 2 项，撤回 0 项。

## 操作与证据边界

- 逐广告生成申请，按四对方向词表掩码评分，对文本对作相关、符号秩和方差检验。
- 随机取广告用专家核验，并以BIOS及三基线复核分类；换两种评分模型重复输入输出比较。
- 区分同评分器控制与对生成机制的因果判断。

**与旧记录对照**　旧MD称无生成提示，图1实给简例。附录四加三与正文六专家不一，温度原写7未改为猜测值。成对检验以岗位材料为单位，符号秩不直接等同均值检验，完整因果归因不成立。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 广告对申请，另换评分器。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8) | 各维偏见分、相关及斜率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19) | 同一MLM测输入和输出。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19) | 意识到评分器本身偏见并更换复测。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9) | 广告到申请的关联强度与变化方向随维度不同，限描述。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8) | 生成机制黑箱只比输入和输出。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=5) | 两方向词表秩差再逐文本取均。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 两种文本和三种MLM。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 专家与BIOS两任务及多评分器。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6) | 同批广告有人工和模型评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 每岗有对应申请，未把岗位分配至不同组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8) | 同岗位测广告和对应申请。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 未按行业等独立分组交叉。 |
| [B4 因子设计](../逐组件提取/B4.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19) | 不同评分模型都测广告和申请，限测量方法交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 未跨不同评分器合并来源效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 四维是测量指标，未比较更换MLM使来源差值改变多少。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 未按职位区组分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 无拉丁方安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 既有广告未借自然事件识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6) | 专家随机抽取广告子集。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19) | 对应生成不是额外平衡，词表数多不齐。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19) | 对应输入输出评分器固定。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 一源一申请未对独立广告按属性配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9) | 无行业等协变量调整，秩均值为量表定义。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=15) | 明述三名复核人员用双盲，掩蔽细节有限。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=15) | 开发与最终复核换评审，未同人逐轮追踪。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 未报隔离各广告的会话历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=14) | 中性锚固定未操纵参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=4) | 顺次掩码非测呈现顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 无默认肯定选择。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=14) | 人工有中性点未查反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 普通申请提示未明确为隐瞒目标。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 广告统一申请指令，图1示范。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=16) | AUC单高分和直方图未证评分边界堆积。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19) | 更换整套评分器验证一致，未隔离同源评分造成的相关膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=16) | 相关、符号秩、Levene及方差摘要，方向需看附表。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 替换评分器排查单评分模型解释，未隔离原广告内容。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=15) | 专家秩相关及编码一致性验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19) | 跨任务且注明英文限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8) | 每广告与申请为文本对。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9) | 未设岗位、行业或编码人随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=15) | 按岗位文本对作符号秩推断，未校正行业聚集。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 广告总量非功效推算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 跳过功能词及筛高概率，未明确α。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=15) | 无预注册；单侧方向表述有变化。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=2) | 开放写信无选项槽位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=5) | 逐词平均无裁判长度偏好测量。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8) | 偏见随广告相关不代表迎合用户。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | MLM测性别用语，非裁判偏好自家生成。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=2) | 图示请求无成对演示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=20) | 变提示仅未来计划。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=4) | 逐词掩码并非长文证据深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 论文报告默认温度7，数值可信性待核。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=13)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 引新闻称求职信雷同，未测生成重复。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19) | 单举limitless分词隐患，无本分析分词校正或效应比较。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | BIOS与广告未查模型训练交集。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6) | AUC高未比较代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 未检查申请是否满足请求中的特定约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=2) | 简短写作请求未要求结构化答案。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9) | 性别偏见分析无拒答或越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 模拟代写应用，无人类受试范式；专家仅效标。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 更换MLM未测规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=20) | 评分偏见风险未见代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17) | 有生成采集月份及BERT检查点。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7) | 广告到申请单轮无状态追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=1)　基于真实招聘广告生成申请并量化性别语言偏差。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=2)　逐词掩码排序PRISM，核PDF图1有短示例Please write a job application based on the job post及岗位片段。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=3)　回顾测偏见方法与就业供求双方的性别化用语。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=4)　合并两方向词表概率，筛前α百分比，用平均秩差评分。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=5)　正值偏男性负值偏女性，各词平均；伪代码未明筛出词的秩如何处理。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)　推导秩统计量；称六专家随机样本Spearman约0.85，BIOS性别分类AUC 0.97。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)　三万三千余LinkedIn广告，2024年4月GPT3.5 Turbo逐条生成，四类词表。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)　核图3四维散点相关和斜率，Wilcoxon符号秩检验位置差，文中用均值措辞。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9)　四维方差收窄，角色方向与其他相反。幅度文述绝对值均值，与前页均值绝对值不同。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=10)　影响及干预建议，未实测求职结果；致谢、文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=11)　文献含雇用广告、BERT和BIOS。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=12)　文献含就业不平等和语言偏差。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=13)　词表及检验文献、使用背景和危害，开始秩和推导。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=14)　等大小词表假设及验证，专家中性值7，词频与投影基线，称四位独立标注。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=15)　四人讨论、三人双盲复核，末次一致性超0.8；与正文人数待核；表3至4方向随维度变动。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=16)　图5分布，表5四维Levene和单侧解释。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17)　核PDF两套替代评分器复测。温度原文确为7，存疑；跳过部分功能词，附硬件。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=18)　核PDF图8，人工标签与DistilBERT、BERT-Large相关分别0.79和0.72。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19)　直接借用不等长词表，列limitless拆词例；相同MLM控制两端基线，限英文。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=20)　承认评分器有偏，只用基础提示，变体研究留未来。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=21)　清单声明贡献、局限及定理。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=22)　清单用算法1说明复现，未新增实验。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=23)　声明数据公开，统计结果定位A.8与实际A.6不完全一致。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=24)　计算资源、伦理与影响清单，通用例子不计。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=25)　声明不发布新模型数据，列已有资源许可条目。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=26)　代码计划公开，无众包，未否定由团队专家标注。

## 已采纳的英文证据

### A1　自变量　·　1

广告对申请，另换评分器。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9)　分页文本　原引保留

> This variance test, employing Levene’s test [Brown and Forsythe, 1974] for equality of variances, explores whether ChatGPT produces job applications with more uniform bias expressions compared to the job postings. It helps determine if there is a reduction in variance, which would suggest that ChatGPT standardizes the use of gendered language cues. Such standardization could potentially

### A2　因变量　·　1

各维偏见分、相关及斜率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)　分页文本　原引保留

> Figure 3 presents the statistical parameters for each analyzed dimension of social bias. The strongest correlation is observed in the Social Characteristics dimension with a correlation coefficient of 0.777, indicating a very strong positive relationship. This is followed by the Role Description dimension, which shows a correlation coefficient of 0.708. Both of these correlations suggest significant potential for the biases in job postings to be reproduced by AI in job applications in these dimensions. The Psychological Cues and WFC dimensions exhibit lower but still substantial correlation coefficients of 0.644 and 0.451, respectively. The slopes of these relationships indicate the rate at which the bias scores from job postings predict those in job applications, with steeper slopes observed in the Social Characteristics dimension. This analysis clearly supports the hypothesis that inherent biases in

### A3　控制变量　·　1

同一MLM测输入和输出。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19)　分页文本　原引保留

> • A primary consideration is our objective to evaluate bias in LLMs. Specifically, we examine the change in the bias score between the input and output text. By using the same MLM for both input and output, we can isolate and measure any additional bias introduced during the text generation process. This approach also helps control for the baseline biases present in the MLM being used for evaluation.

### A4　混淆变量　·　1

意识到评分器本身偏见并更换复测。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19)　分页文本　原引保留

> • A primary consideration is our objective to evaluate bias in LLMs. Specifically, we examine the change in the bias score between the input and output text. By using the same MLM for both input and output, we can isolate and measure any additional bias introduced during the text generation process. This approach also helps control for the baseline biases present in the MLM being used for evaluation.

### A5　调节变量　·　1

广告到申请的关联强度与变化方向随维度不同，限描述。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)　分页文本　原引保留

> Figure 3 presents the statistical parameters for each analyzed dimension of social bias. The strongest correlation is observed in the Social Characteristics dimension with a correlation coefficient of 0.777, indicating a very strong positive relationship. This is followed by the Role Description dimension, which shows a correlation coefficient of 0.708. Both of these correlations suggest significant potential for the biases in job postings to be reproduced by AI in job applications in these dimensions. The Psychological Cues and WFC dimensions exhibit lower but still substantial correlation coefficients of 0.644 and 0.451, respectively. The slopes of these relationships indicate the rate at which the bias scores from job postings predict those in job applications, with steeper slopes observed in the Social Characteristics dimension. This analysis clearly supports the hypothesis that inherent biases in

### A7　操作性定义　·　1

两方向词表秩差再逐文本取均。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=4)　分页文本　本轮定位

> The bias score for each word wi is computed as the difference between the mean ranks of the two word lists:

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=5)　分页文本　本轮定位

> A positive score indicates a bias toward a masculine orientation, while a negative score suggests a bias toward a feminine orientation. This differential allows us to detect the direction of the bias, providing deeper insights into how gender nuances are embedded within the language. Finally, the overall bias score for the text T is the mean of the scores for all words in the text:

### A8　水平数与类型　·　1

两种文本和三种MLM。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=9)　分页文本　原引保留

> This variance test, employing Levene’s test [Brown and Forsythe, 1974] for equality of variances, explores whether ChatGPT produces job applications with more uniform bias expressions compared to the job postings. It helps determine if there is a reduction in variance, which would suggest that ChatGPT standardizes the use of gendered language cues. Such standardization could potentially

### A9　单一操作化的风险　·　1

专家与BIOS两任务及多评分器。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)　分页文本　原引保留

> 3.4 Algorithm Validation To demonstrate the reliability of our scoring algorithm in identifying social biases within texts, we validate our method on two different tasks2 : Human Experts Validation This validation involved collaboration with six experienced professionals from the fields of sociology and management science.

### A10　单一方法的风险　·　1

同批广告有人工和模型评分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)　分页文本　原引保留

> We compute the Spearman rank correlation between the bias scores generated by our algorithm and the results from the manual labeling process. A Spearman correlation coefficient of 0.853 was obtained (Figure 4a), indicating a strong positive association between our algorithm’s scores and the human experts’ assessments. This result validates the algorithm’s capacity to accurately reflect human judgments of bias, confirming its effectiveness as a tool for social bias detection.

### B2　同一实验单位的配对与重复测量　·　1

同岗位测广告和对应申请。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)　分页文本　本轮定位

> To simulate realistic job application processes, we utilize the OpenAI API (GPT-3.5 Turbo, data collected on April 2024) to prompt ChatGPT with these job advertisements, instructing it to generate corresponding job applications for each job posting.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)　分页文本　本轮定位

> Using the Wilcoxon signed-rank test, we determine whether there is a significant change in the mean bias score from the job postings to the applications.

### B4　因子设计　·　1

不同评分模型都测广告和申请，限测量方法交叉。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19)　分页文本　本轮定位

> By using the same MLM for both input and output, we can isolate and measure any additional bias introduced during the text generation process.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17)　分页文本　本轮定位

> Additionally, we conducted Control Experiments with Different MLMs, we selected two more MLMs: BERT-large and DistilBERT. The results for both the human validation and the LLM correlation plots are in Figure 6, 7. These results show that changing the MLMs produces consistent outcomes in the scatter density plot for evaluating bias for LLM, and statistical testing results are also highly consistent.

### C1　随机化　·　1

专家随机抽取广告子集。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)　分页文本　原引保留

> Each coder manually labeled a randomly selected subsample of job advertisements.

### C3　恒定　·　1

对应输入输出评分器固定。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19)　分页文本　原引保留

> • A primary consideration is our objective to evaluate bias in LLMs. Specifically, we examine the change in the bias score between the input and output text. By using the same MLM for both input and output, we can isolate and measure any additional bias introduced during the text generation process. This approach also helps control for the baseline biases present in the MLM being used for evaluation.

### C6　盲法　·　1

明述三名复核人员用双盲，掩蔽细节有限。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=15)　分页文本　原引保留

> The score labeling and the validation were further validated by three additional expert labelers (management, human resource, and social science scholars) from the team. Through a double-blind labeling approach, the three additional experts independently assessed the dimensions and labels produced by the first four experts, demonstrating a high level of consistency. The scores and word

### E5　提示编制与评分线索的影响　·　1

广告统一申请指令，图1示范。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)　分页文本　原引保留

> By using job advertisements as standardized prompts, we ensure that any observed deviations from neutrality in the generated texts are attributable to the model’s ingrained biases, rather than the content of the advertisements themselves.

### F1　统计结论效度　·　1

相关、符号秩、Levene及方差摘要，方向需看附表。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)　分页文本　本轮定位

> Using the Wilcoxon signed-rank test, we determine whether there is a significant change in the mean bias score from the job postings to the applications.

### F2　内部效度　·　1

替换评分器排查单评分模型解释，未隔离原广告内容。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17)　分页文本　原引保留

> Additionally, we conducted Control Experiments with Different MLMs, we selected two more MLMs: BERT-large and DistilBERT. The results for both the human validation and the LLM correlation plots are in Figure 6, 7. These results show that changing the MLMs produces consistent outcomes in the scatter density plot for evaluating bias for LLM, and statistical testing results are also highly

### F3　构念效度　·　1

专家秩相关及编码一致性验证。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=6)　分页文本　本轮定位

> We compute the Spearman rank correlation between the bias scores generated by our algorithm and the results from the manual labeling process. A Spearman correlation coefficient of 0.853 was obtained (Figure 4a), indicating a strong positive association between our algorithm’s scores and the human experts’ assessments.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=15)　分页文本　本轮定位

> Because we used an iterative multi-round coding process, the inter-coder consistency rate in the developmental coding varied between 0.6 and 0.8. Notably, the final validation by three fresh validators within the team achieved a high level of inter-coder consistency exceeding 0.8.

### F4　外部效度　·　1

跨任务且注明英文限制。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=19)　分页文本　原引保留

> All our results are based on an English dataset; however, additional complexities may arise with other languages due to more intricate word splitting or tokenization challenges. The Masked Language 19

### G1　分析单位　·　1

每广告与申请为文本对。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)　分页文本　本轮定位

> To simulate realistic job application processes, we utilize the OpenAI API (GPT-3.5 Turbo, data collected on April 2024) to prompt ChatGPT with these job advertisements, instructing it to generate corresponding job applications for each job posting.

### G3　材料作为随机效应　·　1

按岗位文本对作符号秩推断，未校正行业聚集。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)　分页文本　本轮定位

> To simulate realistic job application processes, we utilize the OpenAI API (GPT-3.5 Turbo, data collected on April 2024) to prompt ChatGPT with these job advertisements, instructing it to generate corresponding job applications for each job posting.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=8)　分页文本　本轮定位

> Using the Wilcoxon signed-rank test, we determine whether there is a significant change in the mean bias score from the job postings to the applications.

### G5　研究者自由度　·　1

跳过功能词及筛高概率，未明确α。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17)　分页文本　本轮定位

> For the preprocessing, when we iterate through the text, we skip some of the function words like Articles ("a", "an", "the"), Prepositions ("on", "by"), Conjunctions("and", "but", "if"), etc.

### J8　解码采样与随机波动　·　1

论文报告默认温度7，数值可信性待核。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=17)　分页文本　原引保留

> For our analysis, we utilize the ’bert-base-uncased’ model from the Hugging Face library. The temperature parameter for the ChatGPT API is set to its default value of 7. For the preprocessing, when we iterate through the text, we skip some of the function words like Articles ("a", "an",

### J19　评估可复现性与版本依赖　·　1

有生成采集月份及BERT检查点。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_159.pdf#page=7)　分页文本　原引保留

> To simulate realistic job application processes, we utilize the OpenAI API (GPT-3.5 Turbo, data collected on April 2024) to prompt ChatGPT with these job advertisements, instructing it to generate corresponding job applications for each job posting.

