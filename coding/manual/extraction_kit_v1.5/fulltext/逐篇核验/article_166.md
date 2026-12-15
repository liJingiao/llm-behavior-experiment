# 166　Testing the limits of natural language models for predicting human language judgements

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_166.txt)　·　[历史编码 MD](../../../../../coding/results/article_166_coding.md)

**24 个物理页，33 项有证据，32 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 九种模型的36种配对各对应四种主要材料条件。每组十人同看一套独立材料，每人在不同试次经历所有主条件。每组另有九对随机自然句和十二对词序检查。
- 先生成或选择有分歧的句子，再向人类取判断。以人机选择符合率及等级相似度评价，另用人际一致性给出可达到的噪声上限。
- 补充实验单独取30人和120对，比较同一模型的两种概率计算方法，区分测量算法和架构。分词长度的单独核验并非主分析协变量。

**与旧记录对照**　旧MD将十组视为重复而非处理。此处B1和B3只指不同组收到不同材料集，并未声称有十种理论干预。第23页图像确认分配是随机的。D5有主动选局部参照的依据，但未实际改变参照范围。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 模型配对和句对构造条件都改变。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 人机二选一一致率与有序等级相似度。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 统一八词、共享词表，限制各模型可处理词汇差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8) | 分词方案或词元数差异可能影响偏好，实际比较并另做长度标准化分析。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=18) | 同一模型两种估计器的相对排序随材料类型反转，只确认描述性调节。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 估计词元影响及候选词回归未检验中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 将选择相同句子定义为预测正确，另保留信心作等级分析。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 九个模型、36种模型配对和四类主条件。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 以二值一致率和带信心的等级关系复核人机一致。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=18) | 同一模型和材料既用伪似然也用近似似然估计概率，另有人的判断为参照。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23) | 每十人一份不同刺激集，是材料分配层的独立组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 每人经历全部模型配对与四个主条件。 |
| [B3 混合设计](../逐组件提取/B3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 试次集合在组间不同，主条件在每位参与者内变化。组作独立重复。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 明确每套36种模型对与四个主条件各一试次。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 将不同试次类型合并，对每个模型报告全部试次的整体人机一致性，限边际汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=18) | 随机自然句的PLL至少同样好，合成争议句改为近似似然更好。未宣称有正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23) | 十分位配额选择与重复组分派均未在区组内分配不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 试次及左右位置随机，无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 主实验和追加实验均为直接设计，没有准实验分派策略。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23) | 自然句、试次、左右位置、模型计算次序及参与者组均有随机机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 每个十分位一个样本，每组每种模型对与条件组合一试次。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8) | 共用词库与固定八词长度。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 以原句概率的十分位约束选材，并排除非共享词及不合格式的句子。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 词元数做单独比较，候选词搜索回归用于估计概率，均未在主效应分析中用协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=14)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23) | 自动采集与左右匿名展示没有明确说明隐藏条件或身份的操作。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=14) | 有进度条及重复试次，无练习阶段或表现随作答序号变化分析。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 以局部二选一减轻试次间语境，同时同一句在同一人处只出现一次。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=2) | 采用统一二选一参考方式限制背景影响，没有改变取值范围并比较结果。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 对所有人随机化试次顺序及两句在屏幕上的左右位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=14) | 选择两句之一不是脱离题意的赞成倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=14) | 三级信心没有单独分析极端或中间作答偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=14) | 优化阶段不采人类判断，没有证据特意隐瞒研究目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=14)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23) | 在线统一使用相同二选一和信心说明，无现场研究者介入。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 按十人至少九人同选计算近端点比例并与随机基线比较。限选择分布，不用噪声上限替代满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 模型概率和行为来自两种来源，无共同方法效应估计。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=18) | 用组级配对Wilcoxon及BH校正，追加实验按人检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=18) | 固定模型更换估计器并针对两种算法生成新配对，检验排名是否由估计程序造成。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 乱序控制题核验认真作答，另用人际一致性估计噪声上限。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7) | 讨论八词英语句的外推限制，特别是长距离依赖。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 试次到十人重复组，再以十个组为配对检验单位。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 未估计参与者或句子随机效应，组均值作重复并不等同于随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 不同独立刺激集的十个组结果用于配对推断，覆盖材料集变异，无法分离人与材料成分。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=2)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23) | 引用功效优势且按经验定人数，无最小效应或精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23) | 乱序控制题需至少11/12正确，剔除并补入21人，后续另剔除3人。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=12)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23) | 预设排除标准和公开资料没有正式注册或验证性与探索性分析的划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 屏幕位置是人类选择界面，模型侧改变分词计算次序并非候选位置偏差。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8) | 八词句固定不构成测量模型裁判对冗长回答的偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 模型给出概率，没有用户施压或使其改答。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 反转模型优化角色未检验同源裁判偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8) | 计算语言模型概率不使用任务示范提示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 修改句子专为改变概率，不是保留语义改变任务提示。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8) | 只用八词句，未研究长上下文关键信息位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8) | 一百种排列用于积分估计，不是从解码器反复采样答案。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 避免重复词属于合成刺激约束，未测生成式文本的循环退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=21) | 词内排列、边界归一化及词元计数分析直接针对分词影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8) | 自训n-gram和RNN训练句与测试句明确排重，未推广到预训练模型。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=2) | 静态基准容易饱和是文献背景，没有检验公开基准的跨代趋势。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10) | 乱序控制检查人类注意，未检查模型遵循指令。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=14) | 三级选择界面面向人类，模型本身输出句子概率，无格式化回答要求。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7) | 争议刺激是模型比较工具，不涉及安全拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7) | 对同一刺激直接比较模型句子概率与人类选择，将模型作为语言认知候选解释。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7) | 不同架构比较没有规模曲线或指标阈值分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9) | 优化材料以产生分歧，不是模型对代理奖励过度优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23) | 给出框架与人类实验采集期，不能定位全部模型检查点或运行日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=14) | 每试次独立比较句子，未做多轮模型交互。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=1)　九个模型与人类对句子出现可能性的判断。静态基准饱和仅作动机。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=2)　100位母语者判断二选一及三级信心。以局部对照减轻跨试次背景影响。随机自然句、争议自然句、合成句及混合比较。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)　图1以十人组为重复，Wilcoxon及FDR。另将序数信心与概率比对应，复核分词和两种估计器。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=4)　表1按最大错误选自然句，并列时随机。图2以同一原句为起点互换两个模型的角色。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=5)　表2列合成极端分歧。脑成像和阅读时间来自外部研究。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=6)　图3比较合成对及自然与合成对。模型偏好与人类选择可能系统相悖。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)　图4按等级信心和概率比计算相关。说明英语八词句限制及训练数据、架构未系统控制。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)　双向模型随机100种顺序，词内穷举分词次序并规范边界，另比词元计数。共享29157词，部分训练测试不重叠。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　模型对各从100个三元组分层取10个，每个概率十分位一个。100人分10组，各36×4主试次加9基线、12控制，随机次序和左右位置，不重复同一句。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　21人未达控制题门槛，以21人替补。10组作配对推断，估人类噪声上、下界。追加30人判断120对，直接比较两种概率算法。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=11)　参考文献12至45。前人功效与上下文实验不计入本文处理。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=12)　文献46至67、贡献、补充材料入口。未附的在线补充部分不当作已读。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=13)　出版声明，无新实验。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=14)　看图。两句话左右排列，三级信心各自镜像显示，底部有进度条。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=15)　看图。90对随机自然句的模型间选择一致率矩阵，不等同于人机一致率。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=16)　看图。自然及合成两矩阵分别按模型对算人类偏向行模型的比例。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=17)　看图。自然与合成比较的行模型保留概率、列模型压低概率。右上角为0.22。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=18)　看图。三种双向模型比较PLL与近似似然，自然句和合成条件的相对表现反转。每点一人，九项FDR。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=19)　看图。按要求降低合成句概率的一方重新分组，未低于噪声下限，和图3b的目标角色不同。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=20)　看表。每模型最极端自然与合成句分歧，十人均选自然句，属选择性展示。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=21)　看表。三模型各两例，PLL受长词内部词元互相预测影响，与30人选择方向相反。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=22)　图像报告表。Gorilla在线收集，Python、pandas及statsmodels分析。报告检查框本身不能说明协变量取值。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23)　图像报告表。100人外另30人。按经验事前定人数，自动化，21人替换，另3人追加实验剔除，5人未完成。明确随机分入各十人的重复组。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=24)　图像报告表。Prolific招募和哥伦比亚大学伦理审批，无额外实验。

## 已采纳的英文证据

### A1　自变量　·　1

模型配对和句对构造条件都改变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)　分页文本　原引保留

> Methods Language models We tested nine models from three distinct classes: n-gram models, RNNs and transformers. The n-gram models were trained with open-source code from the Natural Language Toolkit56, the RNNs were trained with

### A2　因变量　·　1

人机二选一一致率与有序等级相似度。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　原引保留

> of the reported confidence level. When both the subject and model chose the same sentence, the trial was considered as correctly predicted by that model. This correctness measure was averaged across sentence pairs and across the ten participants who viewed the same set of trials. For the lower bound on the noise ceiling, we predicted each subject’s choices from a majority vote of the nine other subjects who were presented with the same trials. For the upper bound (that is, the highest possible accuracy attainable on this data sample), we included the subject themselves in this majority vote-based prediction.

### A3　控制变量　·　1

统一八词、共享词表，限制各模型可处理词汇差异。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)　分页文本　原引保留

> One more procedure was applied to ensure that all models were computing a probability distribution over sentences with exactly eight words. When evaluating the conditional probability of a masked

### A4　混淆变量　·　1

分词方案或词元数差异可能影响偏好，实际比较并另做长度标准化分析。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)　分页文本　原引保留

> become strongly tokenization-dependent60. To empirically confirm that tokenization differences were not driving our results, we statistically compared the token counts of each model’s preferred synthetic sentences with the token counts of their non-preferred counterparts. Although we found significant differences for some of the models, there was no systematic association between token count and model

### A5　调节变量　·　1

同一模型两种估计器的相对排序随材料类型反转，只确认描述性调节。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)　分页文本　本轮定位

> the popular pseudo-log-likelihood (PLL) approach yields slightly higher accuracy for randomly sampled natural-sentence pairs

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)　分页文本　本轮定位

> Yet, when we directly compared our estimator to PLL by means of generating and administrating new synthetic controversial sentences, our estimator was found to be markedly better aligned to human judgements

### A7　操作性定义　·　1

将选择相同句子定义为预测正确，另保留信心作等级分析。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)　分页文本　原引保留

> Furthermore, rather than binarizing the human and model judgements, here we measure the ordinal correspondence between the graded human choices (taking confidence into account) and the log ratio of the sentence probabilities assigned by each candidate model.

### A8　水平数与类型　·　1

九个模型、36种模型配对和四类主条件。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)　分页文本　原引保留

> Methods Language models We tested nine models from three distinct classes: n-gram models, RNNs and transformers.

### A9　单一操作化的风险　·　1

以二值一致率和带信心的等级关系复核人机一致。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　本轮定位

> In Fig. 4, we instead measure model–human consistency in a more continuous way, comparing the sentence probability ratio in a model to the graded Likert ratings provided by humans

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　本轮定位

> To measure the alignment on each trial between model judgements and human judgements, we binarized both measures

### A10　单一方法的风险　·　1

同一模型和材料既用伪似然也用近似似然估计概率，另有人的判断为参照。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=18)　分页文本　本轮定位

> Human consistency of bidirectional transformers: approximate log-likelihood versus pseudo-log-likelihood (PLL).

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　本轮定位

> For each bidirectional model (BERT, RoBERTa and ELECTRA), we created two copies of the model, each using a different approach for computing sentence

### B1　不同实验单位间的条件比较　·　1

每十人一份不同刺激集，是材料分配层的独立组。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　本轮定位

> The average participant age was 34.08 ± 12.32 years. The subjects were divided into ten groups, and each ten-subject group was presented with a unique set of stimuli. Each stimulus set contained exactly one

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23)　图像页转写　本轮定位

> In the main experiment, we randomly allocated participants to replication groups (every ten subjects were presented with a different stimulus set).

### B2　同一实验单位的配对与重复测量　·　1

每人经历全部模型配对与四个主条件。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　原引保留

> divided into ten groups, and each ten-subject group was presented with a unique set of stimuli. Each stimulus set contained exactly one sentence pair from every possible combination of model pairs and the four main experimental conditions: selected controversial sentence pairs; natural versus synthetic pair, where one model served as maccept and the other as mreject; a natural versus synthetic pair with the reverse model role assignments; and directly pairing the two synthetic sentences. These model-pair condition combinations accounted for 144 (36 × 4) trials of the task. In addition to these trials, each stimulus set also included nine trials consisting of sentence pairs randomly sampled from the database of eight-word sentences (and not already included in any of the other conditions). All subjects also viewed 12 control trials consisting of a randomly selected natural sentence and the same natural sentence with the words scrambled in a random order. The order of trials within each stimulus set as well as the left–right screen position of sentences in each sentence pair were randomized for all participants. Although each sentence triplet produced by the optimization procedure (section ‘Generating synthetic controversial sentence pairs’) gave rise to three trials, these were allocated such that no subject viewed the same sentence twice.

### B3　混合设计　·　1

试次集合在组间不同，主条件在每位参与者内变化。组作独立重复。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　原引保留

> from Prolific (www.prolific.co), and paid each participant $US5.95. The average participant age was 34.08 ± 12.32 years. The subjects were divided into ten groups, and each ten-subject group was presented with a unique set of stimuli. Each stimulus set contained exactly one sentence pair from every possible combination of model pairs and the four main experimental conditions: selected controversial sentence pairs; natural versus synthetic pair, where one model served as maccept and the other as mreject; a natural versus synthetic pair with the reverse model role assignments; and directly pairing the two synthetic sentences. These model-pair condition combinations accounted for 144 (36 × 4) trials of the task. In addition to these trials, each stimulus

### B4　因子设计　·　1

明确每套36种模型对与四个主条件各一试次。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　原引保留

> divided into ten groups, and each ten-subject group was presented with a unique set of stimuli. Each stimulus set contained exactly one sentence pair from every possible combination of model pairs and the four main experimental conditions: selected controversial sentence pairs; natural versus synthetic pair, where one model served as maccept and the other as mreject; a natural versus synthetic pair with the reverse model role assignments; and directly pairing the two synthetic sentences. These model-pair condition combinations accounted for 144 (36 × 4) trials of the task. In addition to these trials, each stimulus set also included nine trials consisting of sentence pairs randomly sampled from the database of eight-word sentences (and not already included in any of the other conditions). All subjects also viewed 12 control trials consisting of a randomly selected natural sentence and the same natural sentence with the words scrambled in a random order. The order of trials within each stimulus set as well as the left–right screen position of sentences in each sentence pair were randomized for all participants. Although each sentence triplet produced by the optimization procedure (section ‘Generating synthetic controversial sentence pairs’) gave rise to three trials, these were allocated such that no subject viewed the same sentence twice.

### B5　主效应　·　1

将不同试次类型合并，对每个模型报告全部试次的整体人机一致性，限边际汇总。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)　分页文本　本轮定位

> we can maximize our statistical power by computing the average prediction accuracy for each model with respect to all of the experimental trials we collected.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　本轮定位

> The overall summary analysis (Fig. 4) evaluated all models on all available sentence pairs.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)　分页文本　本轮定位

> This analysis, taking all trials and human confidence level into account, indicates that GPT-2 performed best in predicting human sentence probability judgements.

### B6　交互作用　·　1

随机自然句的PLL至少同样好，合成争议句改为近似似然更好。未宣称有正式交互检验。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)　分页文本　本轮定位

> the popular pseudo-log-likelihood (PLL) approach yields slightly higher accuracy for randomly sampled natural-sentence pairs

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)　分页文本　本轮定位

> Yet, when we directly compared our estimator to PLL by means of generating and administrating new synthetic controversial sentences, our estimator was found to be markedly better aligned to human judgements

### C1　随机化　·　1

自然句、试次、左右位置、模型计算次序及参与者组均有随机机制。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　本轮定位

> The order of trials within each stimulus set as well as the left–right screen position of sentences in each sentence pair were randomized for all participants.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=23)　图像页转写　本轮定位

> In the main experiment, we randomly allocated participants to replication groups (every ten subjects were presented with a different stimulus set).

### C2　平衡　·　1

每个十分位一个样本，每组每种模型对与条件组合一试次。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　原引保留

> We employed integer programming to choose the ten most controversial triplets from the 100 triplets optimized for each model pair (maximizing the total controversiality across the selected triplets), while ensuring that, for each model, there was exactly one natural sentence in each decile of the natural sentences probability distribution. The selected ten synthetic triplets were then used to form 30 unique experimental trials per model pair, comparing the natural sentence with one synthetic sentence, comparing the natural sentence with the other synthetic sentence, and comparing the two synthetic sentences.

### C3　恒定　·　1

共用词库与固定八词长度。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)　分页文本　原引保留

> One more procedure was applied to ensure that all models were computing a probability distribution over sentences with exactly eight words. When evaluating the conditional probability of a masked

### C4　匹配　·　1

以原句概率的十分位约束选材，并排除非共享词及不合格式的句子。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　原引保留

> We employed integer programming to choose the ten most controversial triplets from the 100 triplets optimized for each model pair (maximizing the total controversiality across the selected triplets), while ensuring that, for each model, there was exactly one natural sentence in each decile of the natural sentences probability distribution. The selected ten synthetic triplets were then used to form 30 unique experimental trials per model pair, comparing the natural sentence with one synthetic sentence, comparing the natural sentence with the other synthetic sentence, and comparing the two synthetic sentences.

### D3　延滞与迁移效应　·　1

以局部二选一减轻试次间语境，同时同一句在同一人处只出现一次。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=2)　分页文本　本轮定位

> minimizes the role of between-trial context effects by setting an explicit local context within each trial.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　本轮定位

> these were allocated such that no subject viewed the same sentence twice.

### E1　位置与顺序偏差　·　1

对所有人随机化试次顺序及两句在屏幕上的左右位置。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　本轮定位

> The order of trials within each stimulus set as well as the left–right screen position of sentences in each sentence pair were randomized for all participants.

### E5　提示编制与评分线索的影响　·　1

在线统一使用相同二选一和信心说明，无现场研究者介入。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=9)　分页文本　原引保留

> On each trial of the task, participants were asked to make a binary decision about which of the two sentences they considered more probable (for the full set of instructions given to participants, see Supplementary Fig. 2). In addition, they were asked to indicate one of three levels of confidence in their decision: somewhat confident, confident or very confident. The trials were not timed, but a 90-min time limit was

### E6　天花板与地板效应　·　1

按十人至少九人同选计算近端点比例并与随机基线比较。限选择分布，不用噪声上限替代满分。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　本轮定位

> There was complete or near-complete agreement (at least nine of ten participants with the same binary sentence preference) in 52.2% of trials for randomly sampled natural-sentence pairs, 36.6% of trials for controversial natural-sentence pairs, 67.6% of trials for natural-synthetic pairs, and 60.0% of trials for synthetic-synthetic pairs

### F1　统计结论效度　·　1

用组级配对Wilcoxon及BH校正，追加实验按人检验。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　原引保留

> Models were compared to each other and to the lower bound of the noise ceiling by a Wilcoxon signed-rank test using these ten independent accuracy outcomes as paired samples.

### F2　内部效度　·　1

固定模型更换估计器并针对两种算法生成新配对，检验排名是否由估计程序造成。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=3)　分页文本　本轮定位

> Yet, when we directly compared our estimator to PLL by means of generating and administrating new synthetic controversial sentences, our estimator was found to be markedly better aligned to human judgements

### F3　构念效度　·　1

乱序控制题核验认真作答，另用人际一致性估计噪声上限。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　原引保留

> high agreement in sentence preferences among our participants, although the level of agreement varied across conditions. There was complete or near-complete agreement (at least nine of ten participants with the same binary sentence preference) in 52.2% of trials for randomly sampled natural-sentence pairs, 36.6% of

### F4　外部效度　·　1

讨论八词英语句的外推限制，特别是长距离依赖。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=7)　分页文本　本轮定位

> Our stimuli were all eight-word English sentences, limiting our ability to make cognitively meaningful claims that apply to language use globally.

### G1　分析单位　·　1

试次到十人重复组，再以十个组为配对检验单位。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　原引保留

> This correctness measure was averaged across sentence pairs and across the ten participants who viewed the same set of trials.

### G3　材料作为随机效应　·　1

不同独立刺激集的十个组结果用于配对推断，覆盖材料集变异，无法分离人与材料成分。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　本轮定位

> As each of the ten participant groups viewed a unique trial set, these groups provided ten independent replications of the experiment.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　本轮定位

> Models were compared to each other and to the lower bound of the noise ceiling by a Wilcoxon signed-rank test using these ten independent accuracy outcomes as paired samples.

### G5　研究者自由度　·　1

乱序控制题需至少11/12正确，剔除并补入21人，后续另剔除3人。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=10)　分页文本　本轮定位

> We rejected the data of 21 participants who failed to choose the original, unshuffled sentence in at least 11 of the 12 control trials, and acquired data from 21 alternative participants instead, all of whom passed this data-quality threshold.

### J10　分词效应　·　1

词内排列、边界归一化及词元计数分析直接针对分词影响。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)　分页文本　原引保留

> To empirically confirm that tokenization differences were not driving our results, we statistically compared the token counts of each model’s preferred synthetic sentences with the token counts of their non-preferred counterparts.

### J11　测试集污染与数据泄漏　·　1

自训n-gram和RNN训练句与测试句明确排重，未推广到预训练模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=8)　分页文本　原引保留

> to construct the training corpus for the n-gram and RNN models, while ensuring that there was no overlap between training and testing sentences.

### J16　模型作为被试的范式定位　·　1

对同一刺激直接比较模型句子概率与人类选择，将模型作为语言认知候选解释。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_166.pdf#page=2)　分页文本　原引保留

> In this Article we propose a systematic, model-driven approach for comparing language models in terms of their consistency with human judgements. We generate controversial sentence pairs—pairs of sentences designed such that two language models strongly disagree about which sentence is more likely to occur. In each of these sentence pairs, one model assigns a higher probability to the first sentence than the second sentence, while the other model prefers the second sentence to the first. We then collect human judgements of which sentence in each pair is more probable to settle this dispute between the two models.

