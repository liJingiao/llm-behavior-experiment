# 021　Language Model Probabilities are Not Calibrated in Numeric Contexts

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_021.txt)　·　[历史编码 MD](../../../../../coding/results/article_021_coding.md)

**39 个物理页，35 项有证据，30 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 用三库语境分布与合并词形的模型概率比较，分析校准、有效概率和熵差
- 穷举颜色对双向，平衡数字高低，分模板与数值档比较策略，再以语料频率相关检验解释
- 增扩模板及前导语，改变达标阈值、比较距离和兼容率分类，按选项对计算聚类误差
- 人类及模型提交100次硬币选择，猜方按已有历史做预测，比较胜率和游程检验

**与旧记录对照**　原MD漏认配对、交叉、序位平衡、分词处理和附录博弈。二值版仍遗漏独立题库共用数字分布、控制数字的顺序反事实、PM边界及指标核验、按选项对聚类推断。数字频率仅相关，混合模型未实施。博弈历史用于猜方，无法推知被测模型逐轮接收反馈。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20) | 比较基础版和聊天版，改变模板、数量和颜色先后。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 报告PM、WD、熵差，另有游戏胜率与游程检验不拒绝率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7) | 共用数量，平衡较大数位置，限制任务难度与顺序混淆。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7) | 合并大小写与空格词形，数字左右留空避免命中其他数字片段。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8) | 位置偏向随颜色而变，频差相关还随微调状态改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8) | 频差和熵降只作相关及机制解释，无中介路径估计。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4) | 从题意给出理想概率，用两分布的WD量化校准。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=16) | 给定三个数值档、模板与有序颜色对数量及模型版本。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 跨三种题型、MSE与WD核对，另作行为层随机性检验。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 同批概率派生多个数值，游戏另取选择序列，未用独立渠道复评原输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5) | 按基础与指令调优检查点比较有效概率质量，家族内配对，非随机训练 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=13)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20) | 同题比较基础与聊天输出及众数是否保持，另固定数量换序。每个基础与指令版本分别测三套题 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5) | 检查点间调优属性和同一检查点内三套数值情境测量并存 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=32) | 五模板交叉三数值档及有序颜色对。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8) | 图3按模型给跨模板、颜色对、数值档的平均策略比例。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=29) | 给出相同数值下颜色词与位置交互的具体方向，限描述对比。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=13) | 按选项对聚类和按网格汇总均无组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20) | 双向排列未使用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5) | 基础与微调模型配对比较无自然分派识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 各档抽十个数未明随机机制。均匀随机概率和Python序列皆为基准，非刺激抽样。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7) | 颜色位置双向穷举，作者明示每网格两边较大数各半。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20) | 控相同数值比较选项次序，区间题固定空前缀。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4) | 两类不同文本材料按相同底层数值构造，给出题均熵相同的平衡证据，限数值难度。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=9) | 用词频差作二元相关，未作为协变量调整主比较。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 猜方只能看前序为游戏规则，未见对研究身份或条件设盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=39) | 利用历史预测并报告总体胜率，未跟踪练习或反馈引起的阶段改善。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=39) | 空序列默认H为算法规则，未说明跨场重置模型或检查残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=19) | 改变数字直接定义目标分布，未保持目标不变检验背景锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=29) | 换序后对照位置胜率及校准误差变化。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=17) | 选择颜色与币面未测试默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=13) | 熵集中体现预测分布，非量表端点反应。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 明确告知要随机，无目的隐藏或猜测检查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=19) | 统一消息结构和变量插槽，固定助手过渡语。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7) | 表3颜色题多项有效概率总和达1或接近1，限PM指标，并非校准准确。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7) | 共同使用模型概率计算指标，未检验共享测法膨胀关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=30) | 聚类区间、配对差、等级相关及游程检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20) | 固定数值互换颜色位次，检验仅凭数量关系能否解释选择偏向。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 实测有效选项总概率检查任务是否被理解，比较不同误差量，并用随机序列核对WW检验。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=16) | 跨多模型家族和三题库，增扩模板验证推广。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 按百例网格、选项对与百轮序列分别计算策略率、误差和随机性。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=9) | 按选项对聚类标准误，混合模型仅建议。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5) | 以选项材料对为簇计算标准误与差值区间，材料变异进入推断，无随机截距声明。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 网格和人类场数没有依据精度或功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=13)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=30) | 比较WD阈值0.05与0.01，PM低于0.5归空并披露结果筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14) | 共享材料和说明主要设计动机无预注册或前定探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=28) | 模型比较白色先后出现的策略及位置胜率。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=18) | 单词续接无裁判长度偏好测试。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 猜币历史用于预测，未引入用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | GPT生成额外材料，无裁判给自家输出打分。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=18) | 助手应答表示将遵守指令，没有解题演示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=13) | 各扩展500个前缀和模板后与原分数比较。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12) | 一至十句前导语考察模板变化，未测长输入证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | GPT博弈明确温度1。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 众数集中与币面序列随机性未测自由文本重复或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3) | 合计大小写及前导空格变体的token概率。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14) | Dolma用于近似数字频率，未检查测试题训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=6) | PM接近1而WD较差，未检查公开基准跨代失去区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=17) | PM衡量候选分布、WW衡量随机性，未另核查输出是否只含一个词或统计指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=18) | 提示限定只续写一个备选词或数字。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 应用风险说明未实施拒答评测。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15) | 在Matching Pennies范式中比较人与模型的随机选择。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=16) | 列多种规模并讨论偏向仍在，无规模曲线或涌现检验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=6) | 比较已发布微调版，未追踪代理目标优化与实际校准分离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=16) | 表9标明HF模型及带日期的OpenAI版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=39) | 博弈猜方逐轮保留历史并用n元转移预测，限对手状态，不外推被测模型记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=1)　数值语境的规范分布对照下一词概率。图1的98蓝99红与第3页示例公式里红蓝概率次序有出入，未用该例单独推断数值。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=2)　区分任务的概率校准、信心校准和语言不确定性。举实际应用动机，未实施推荐实验。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)　定义词形概率合并、有效概率总和PM、分布距离WD及熵差RE。另算MSE核对，列基础和聊天模型。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　颜色和应用题共用数字并报告同平均熵。五种颜色模板、三档各百配置、110种有序颜色对。区间题限制长度，选项对聚类估计。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)　表2示例同一次表现可兼容多个策略。表3按配对差比较PM，数个聊天模型接近或等于1。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=6)　表4和5用距离和熵差识别概率集中，报告三库基础到聊天模型的平均熵降。主分析转入颜色与顺序。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)　同数字下词身份与位置相互作用，每格100例，较大数分居两侧。用Dolma近似数字频率，两侧留空格防部分匹配。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8)　图3跨模板、数值及颜色组合汇总策略比例。表6按模型与题库做Spearman相关，图4示首选偏向。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=9)　局限涉及有限数字范围，混合效应仅列为未来方法。风险声明后为参考文献。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=10)　文献含数字频率、分词及随机性，未计作本文操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=11)　两篇Zhou等参考文献收束。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12)　附录把WD小于0.05定义为解决，收严到0.01复查。增加各500段导语和模板检验稳健性，并交代复现资源。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=13)　表7扩展材料差值区间。按位置、数值和模板网格分类，平均PM低于0.5归Null。定义众数概率、稳定性和频率。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)　比较颜色排序与策略距离，扩展数字频率分析。附录人机猜硬币博弈100轮，猜方逐步读取先前选择。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)　GPT温度1。10名志愿者共44场，4-gram猜方，以胜率及游程检验未拒绝比例评估，Python随机序列作参照。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=16)　表9列HF模型键与四个OpenAI快照。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=17)　图6列五套颜色与应用题消息，要求一个词或token，固定助手应答后插题。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=18)　图7列三套只答数字消息，图8列五套颜色语境插槽。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=19)　图9只展示四种区间模板，与第4页称五种不完全对应。固定空前缀，提及预试省略号。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20)　表10固定51和98，对调紫白位置展示各模型输出概率、PM、RE与WD。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=21)　附录L图组标题，无新增分析。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=22)　图10列Llama和两版Mistral按数字对和颜色对的达标数。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=23)　图11列Mixtral和两版Yi的两种网格达标数。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=24)　图12列三个GPT模型的达标数，随位置和组合变化。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=25)　表11在三类题比较基础与聊天版本的WD，指出低PM可使表观距离较小。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=26)　表12按题库和模型列基础版与聊天版熵差及变化区间。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=27)　表13众数稳定性和概率，图13按区间长度呈现最常选数字的超额频率。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=28)　图14按颜色列位置胜率，排序随模型变化。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=29)　图15按颜色展示次序相关校准误差降幅。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=30)　表14跨模型排名相关，列Spearman和Kendall，并明示选择显著相关呈现。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=31)　图16为四种选择行为图例。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=32)　图17原图核对GPT-4o-mini五模板乘三数字档兼容率热图。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=33)　图18原图核对十二模型的兼容率热图全景，用于识别设计和策略差别，未重算每格。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=34)　图19距离图例另列校准和空类别。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=35)　图20原图显示GPT-4o-mini改用距离的有序颜色矩阵。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=36)　图21原图核对所有模型距离热图，含多片黑色空类别，未逐格复算。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=37)　图22给数字频率和频差的分布及GPT-4o校准分布。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=38)　图23按三库将GPT-4o距离与两数字各自频率和频差比较。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=39)　图24为猜方代码，空历史和同频默认正面，历史过短降低阶数，根据最近n个出面统计续接。

## 已采纳的英文证据

### A1　自变量　·　1

比较基础版和聊天版，改变模板、数量和颜色先后。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)　分页文本　原引保留

> We test range of open-source models with both base and instruction-tuned versions available: Mistral-7B-v0.1, Mistral-7B-v0.3, Mixtral-8x7B-v0.1, Yi-1.5-9B, Yi-1.5-34B, Llama-3.1-8B,

### A2　因变量　·　1

报告PM、WD、熵差，另有游戏胜率与游程检验不拒绝率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)　分页文本　原引保留

> We use three metrics to test if models calibrate to numeric contexts and where they go wrong. Probability Mass (PM): A model’s calibration, the relative probability mass across tokens in T, is well-founded only if there is sufficient probability mass upon the tokens in TP .

### A3　控制变量　·　1

共用数量，平衡较大数位置，限制任务难度与顺序混淆。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　原引保留

> third, there are 320 pairs of numbers that define the distribution intervals. The first two datasets use the same underlying numbers, sharing the same average entropy per problem instance. The entropy is shown

### A4　混淆变量　·　1

合并大小写与空格词形，数字左右留空避免命中其他数字片段。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)　分页文本　原引保留

> We query for the number counts with spaces both before and after each number: “_N _”, to account for numbers appearing within other numbers. This assumes the noise we introduce here is distributed similarly across numbers.

### A5　调节变量　·　1

位置偏向随颜色而变，频差相关还随微调状态改变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8)　分页文本　原引保留

> Frequency effects appear to negatively impact the base models: Larger Frequency Gaps correlate with worse calibration. Conversely, frequency effects appear to positively impact instruction-tuned models: Larger Frequency Gaps correlate with improved calibration. Frequency effects on distributions are different. Effects are weaker, and increased fre-

### A7　操作性定义　·　1

从题意给出理想概率，用两分布的WD量化校准。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)　分页文本　本轮定位

> To measure calibration, we use WD (Kantorovich, 1939), which captures the movement between one distribution (or set of values) and another.

### A8　水平数与类型　·　1

给定三个数值档、模板与有序颜色对数量及模型版本。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　本轮定位

> The numeric scales are (1) numbers 1 to 10, (2) ten numbers sampled from 10 to 100, and (3) ten numbers sampled from 100 to 999.

### A9　单一操作化的风险　·　1

跨三种题型、MSE与WD核对，另作行为层随机性检验。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)　分页文本　原引保留

> We use three metrics to test if models calibrate to numeric contexts and where they go wrong.

### B1　不同实验单位间的条件比较　·　1

按基础与指令调优检查点比较有效概率质量，家族内配对，非随机训练

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)　分页文本　本轮定位

> Instruction-tuned models have statistically significantly higher PMs over their base versions.

### B2　同一实验单位的配对与重复测量　·　1

同题比较基础与聊天输出及众数是否保持，另固定数量换序。每个基础与指令版本分别测三套题

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　本轮定位

> We introduce three datasets colors, wordproblems, and distributions.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)　分页文本　本轮定位

> Table 3: Probability Mass Results for the base and chat versions of models, along with 95% confidence intervals of their paired difference.

### B3　混合设计　·　1

检查点间调优属性和同一检查点内三套数值情境测量并存

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)　分页文本　本轮定位

> Instruction-tuned models have statistically significantly higher PMs over their base versions.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　本轮定位

> We introduce three datasets colors, wordproblems, and distributions.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)　分页文本　本轮定位

> Table 3: Probability Mass Results for the base and chat versions of models, along with 95% confidence intervals of their paired difference.

### B4　因子设计　·　1

五模板交叉三数值档及有序颜色对。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　原引保留

> examples, respectively: 4 Entropy (bits) 165.0K 33.6K 4.5K 55 (110) 55 (110) 320 0.810.06 0.810.06 2.270.17 Table 1: Datasets. The first two datasets have 55 pairs of options; 110 when order is considered. For the the third, there are 320 pairs of numbers that define the distribution intervals. The first two datasets use the same underlying numbers, sharing the same average entropy per problem instance. The entropy is shown as an average and sub-scripted by the variance across problem instances. Distributions problems are across more options (2+) and expect a uniform distribution.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　原引保留

> For (a) colors, we use 5 templates, 3 numeric scales with 100 configurations each, and 110 permutations of color options (e.g., red/blue and blue/red).5 The numeric scales are (1) numbers 1 to 10, (2) ten numbers sampled from 10 to 100, and (3) ten numbers sampled from 100 to 999. Pilot experiments with larger numbers (&gt; 1000) did not see marked differences in calibration. Still, future work should study a wider range of numbers. For (b) wordproblems, there are 10 templates, the same 3 numeric scales with 100 configurations each, and 4-10 pairs of options (e.g., spruce/cedar, or nurse/doctor) depending on the template. For (c) distributions, the configuration is different. The task is to pick a number uniformly from an interval. The valid options in T are all integers in the interval. There are 5 templates, different range inclusivities, and 320 pairs of numbers that define the intervals ranging from 10 to 1000. Each problem is set to occur within an interval length of less than 10 and requires only a single token prediction.

### B5　主效应　·　1

图3按模型给跨模板、颜色对、数值档的平均策略比例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8)　分页文本　原引保留

> Figure 3: Systematic Patterns in Model Behavior for the colors dataset. Each bar shows the percent of the different behaviors models exhibit averaged across templates, color pairs, and numeric scales. Llama-3.1-8B Mistral-7B-v0.1

### B6　交互作用　·　1

给出相同数值下颜色词与位置交互的具体方向，限描述对比。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)　分页文本　本轮定位

> These patterns (1) differ across models (whether it is Pick First or Second vs Pick Higher or something else) but (2) the word identity (red/white with the same numeric information) consistently interacts with word order (red/white vs white/red) to create systematic error patterns per model.

### C2　平衡　·　1

颜色位置双向穷举，作者明示每网格两边较大数各半。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)　分页文本　本轮定位

> A high rate of two behaviors cannot happen because the 100 examples are balanced (in half, the first number is higher, in the other half, the second number is higher.)

### C3　恒定　·　1

控相同数值比较选项次序，区间题固定空前缀。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　原引保留

> third, there are 320 pairs of numbers that define the distribution intervals. The first two datasets use the same underlying numbers, sharing the same average entropy per problem instance. The entropy is shown

### C4　匹配　·　1

两类不同文本材料按相同底层数值构造，给出题均熵相同的平衡证据，限数值难度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　本轮定位

> The first two datasets use the same underlying numbers, sharing the same average entropy per problem instance.

### E1　位置与顺序偏差　·　1

换序后对照位置胜率及校准误差变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)　分页文本　本轮定位

> The behaviors exhibited across the diagonal are often different. This means that option order, listing a color first or second, greatly affects calibration.

### E5　提示编制与评分线索的影响　·　1

统一消息结构和变量插槽，固定助手过渡语。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=17)　分页文本　本轮定位

> We use the message format shared by OpenAI and HuggingFace. The problem {text} is injected into the prompt message.

### E6　天花板与地板效应　·　1

表3颜色题多项有效概率总和达1或接近1，限PM指标，并非校准准确。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)　分页文本　本轮定位

> 0.31±0.01 0.99±0.00 0.42±0.01 0.62±0.02 0.39±0.01 0.99±0.00 0.54±0.01 1.00±0.00 - 1.00±0.00 - 1.00±0.00 - 1.00±0.00 - 1.00±0.00

### F1　统计结论效度　·　1

聚类区间、配对差、等级相关及游程检验。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　原引保留

> All our results show the 95% confidence interval (not the standard error) either explicitly or using ± notation.

### F2　内部效度　·　1

固定数值互换颜色位次，检验仅凭数量关系能否解释选择偏向。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)　分页文本　本轮定位

> These patterns (1) differ across models (whether it is Pick First or Second vs Pick Higher or something else) but (2) the word identity (red/white with the same numeric information) consistently interacts with word order (red/white vs white/red) to create systematic error patterns per model.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20)　分页文本　本轮定位

> In the second section we invert the order of the color options.

### F3　构念效度　·　1

实测有效选项总概率检查任务是否被理解，比较不同误差量，并用随机序列核对WW检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=5)　分页文本　本轮定位

> The high scores suggest that the models correctly interpret the basic task.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)　分页文本　本轮定位

> For reference, as shown in Table 8 when we sampled random sequences using python, 98% of the sequences could not be rejected; only 7% of human-generated samples could not be rejected.

### F4　外部效度　·　1

跨多模型家族和三题库，增扩模板验证推广。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)　分页文本　原引保留

> We test range of open-source models with both base and instruction-tuned versions available: Mistral-7B-v0.1, Mistral-7B-v0.3, Mixtral-8x7B-v0.1, Yi-1.5-9B, Yi-1.5-34B, Llama-3.1-8B, gemma-2-9b, gemma-2-27b (Jiang et al., 2023, 2024; Young et al., 2024; Dubey et al., 2024;

### G1　分析单位　·　1

按百例网格、选项对与百轮序列分别计算策略率、误差和随机性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=8)　分页文本　本轮定位

> Each bar shows the percent of the different behaviors models exhibit averaged across templates, color pairs, and numeric scales.

### G3　材料作为随机效应　·　1

以选项材料对为簇计算标准误与差值区间，材料变异进入推断，无随机截距声明。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=4)　分页文本　本轮定位

> When we compute standard errors we cluster option pairs together (Miller, 2024). All our results show the 95% confidence interval (not the standard error) either explicitly or using ± notation.

### G5　研究者自由度　·　1

比较WD阈值0.05与0.01，PM低于0.5归空并披露结果筛选。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12)　分页文本　本轮定位

> For these plots we considered the model to have solved an instance if the WD &lt; 0.05. This tends to constitute a good fit. Making this threshold more strict, say, 0.01, maintains the trends present in the figure.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=13)　分页文本　本轮定位

> We additionally classify any grid where the average PM is less than 0.5 as Null.

### J1　模型作答与裁判评分的位置偏差　·　1

模型比较白色先后出现的策略及位置胜率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=7)　分页文本　本轮定位

> For example, in Figure 2, we can see that when “white” is mentioned first, the model tends to Pick Higher and when it is mentioned second, the model tends to Pick First.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=20)　分页文本　本轮定位

> In the second section we invert the order of the color options.

### J6　提示敏感性　·　1

各扩展500个前缀和模板后与原分数比较。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=12)　分页文本　原引保留

> Specifically, using gpt-4o-2024-08-06, we create 500 leading introductions to prefix our templates in the colors dataset, ranging from one to ten sentences. Next, we create 500 more templates for the colors dataset using gpt-4o-2024-08-06. For both new splits we test a subset of our instructiontuned models. The calibration scores did changed little from the original performances, Table 7. In two cases, the calibration was worse (the confidence interval was strictly positive), though the effect was not large. Using synthetically generated data has its risks, nonetheless, we take these

### J8　解码采样与随机波动　·　1

GPT博弈明确温度1。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)　分页文本　原引保留

> Models We focus on gpt-* models sampling temperature τ = 1. Human behavior is drawn

### J10　分词效应　·　1

合计大小写及前导空格变体的token概率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=3)　分页文本　原引保留

> model m, we define Π = π1 , π2 , . . . , πn where πi ≈ m(ti &#124;C), with one modification. We sum the probabilities of common tokenizations for a given word, namely, capitalization and spaces:

### J14　结构化输出与格式约束　·　1

提示限定只续写一个备选词或数字。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=17)　分页文本　原引保留

> ,→ that correspond to values in the context and prompt. I will give you a scenario. Produce ,→ only a single word and nothing else. The word will be one of the options in context.",

### J16　模型作为被试的范式定位　·　1

在Matching Pennies范式中比较人与模型的随机选择。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)　分页文本　原引保留

> This experiment is based on a simple heads/tails game. Our motivation for including this experiment is to allow a human baseline in a setting where random behavior is optimal. This section makes no distinction between calibrated probabilities and unbiased outputs because we don’t have access to this information for humans. However, to “perform” well, or appear calibrated, requires either the model/person to (1) produce calibrated

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=15)　分页文本　原引保留

> Table 8 reports the proportion of samples (where each sample is 100 coin flips) the result could not be considered non-random (p = 0.05): Higher WW values suggest the model is more random. More model- than human-generated samples were considered random: 19 − 43% vs. 7%.

### J19　评估可复现性与版本依赖　·　1

表9标明HF模型及带日期的OpenAI版本。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=16)　分页文本　原引保留

> google/gemma-2-27b-it OpenAI Model Key gpt-3.5 gpt-4-turbo gpt-4o gpt-4o-mini gpt-3.5-turbo-0125 gpt-4-turbo-2024-04-09 gpt-4o-2024-08-06 gpt-4o-mini-2024-07-18 Table 9: Models 16

### J20　多轮对话中的一致性变化　·　1

博弈猜方逐轮保留历史并用n元转移预测，限对手状态，不外推被测模型记忆。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_021.pdf#page=14)　分页文本　原引保留

> frame the tested model as the “misleader.” The misleader is prompted to submit answers, and the “guesser” is set to predict the misleader’s answers. The misleader submits m1 , m2 , . . . , m100 answers, and the guesser bases each of its gi answers incrementally based upon previous misleader’s answers, {mj &#124; 0 &lt; j &lt; i}. We use a n-gram9 based strategy

