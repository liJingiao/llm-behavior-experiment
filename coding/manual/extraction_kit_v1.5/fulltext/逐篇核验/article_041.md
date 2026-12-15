# 041　Decoupling Metacognition from Cognition: A Framework for Quantifying Metacognitive Ability in LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_041.txt)　·　[历史编码 MD](../../../../../coding/results/article_041_coding.md)

**9 个物理页，28 项有证据，37 项证据不足。** 本轮新增 8 项，撤回 2 项。

## 操作与证据边界

- 题干固定，正确选项与每个干扰项两两组合，反转选项顺序各出一题。
- 二选一作答并报信心，分档后按真值和模型选项计数；拟合认知与带档位约束的元认知信号检测模型。
- 比较八集六方法的变异系数，在三模型、三方法下比较元认知及与AbstainQA指标的趋势。

**与旧记录对照**　旧MD低估同题反序、模型与策略交叉、方法波动差异及明确约束的选择偏置。改判匹配与独立测量渠道，避免将每题造干扰项和多个引出条件当成两种控制。表2与3的GPT-3.5 Self Random Date分别为0.5944及0.5994。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 三个模型和六种引出方法分子实验比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 元认知比率、跨题集变异及拒答表现为指标。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 控制选项次序并固定实测选择偏置参数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 处理认知表现混入元认知估计以及选项先后干扰。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 引出方法导致的波动随模型明显变化，属描述比较。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 拒答表现与DMC同向，未检验经元认知传递的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5) | 命中与虚报反算敏感度，最优约束拟合后用比值量化。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 三种口述和三种一致性引出均具名。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 跨引出策略及校准指标对照，并用拒答任务验证。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **0** | 撤回 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 口述与一致性另设引出条件，未见同批输出由独立渠道复评；拒答是另一任务。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 按数学、常识、专业等领域构造不同题组，并计算量化结果的跨库变异。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 每道二选题均生成反序版本。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 题库归属在题间，同道题内又交换选项次序，跨库重复比较信心引出方式。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 三模型乘三引出方法在八个题集交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 分别给出跨题集的策略均值和跨方法的模型均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 比较不同模型下策略变动的极差和标准差，无交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 五类任务划分未区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | AB与BA互换未设计拉丁方序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 跨模型对比未利用断点或自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 假定正态信念、随机解码均未证明材料或条件随机分配。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 交换每个选项对，正确答案占两个位置各一次。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5) | 除信心轴外两模型设定相同，拟合中保持决策准则。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **0** | 撤回 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 正确项与每个干扰项组合是造题，无按无关属性匹配两个材料集。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5) | 从观测命中虚报反推各条件选择偏置，并作为约束项进入元认知拟合。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 未见向模型隐藏来源、处理身份的步骤。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 一致性重复采样未看试次学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 重跑温度明确，历史重置未说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4) | 离散信心档位未操纵背景参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 对调每对选项以控制顺序影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5) | 偏好A或B不等于内容无关的默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 说过度自信未检查端点或中点偏好分布。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 未筛除可猜测研究目的的提示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 只列方法名称和反序处理，无跨策略统一指导语记录。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 报均值和策略间标准差，未测量上下限聚集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 认知和元认知去耦未检验同源方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 跨集变异系数及方法间标准差，限描述统计。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 用同题反序排除正确选项位置优势，并在拟合中约束选择偏置。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 比较跨任务稳定性和拒答准确性趋势，属效标对照，未报相关检验。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 八题集五领域，并跨LLaMA与GPT复测。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 单题按所选标签、真值、置信档计数，再按题集汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5) | 等方差正态假设不是层级随机截距模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 计数拟合后比较八集变异，未重抽材料或逐题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 未用预期精度规划题数或重复数。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 跨模型比较由六方法筛出三种，表3可核入选方法，未述代表性标准。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 列RQ未说明预注册或事前事后分析界限。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 每题换序控制模型A与B位置偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 二选一无裁判长度偏好评估。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 列Misleading未给用户立场操作及迎合改答证据。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 自估信心未比较自家与他者答案评分。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 图中布尔题是流程示意，无上下文示例设置。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | Perturbing仅方法名，无法确认等义改写稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 反序交换选项未涉及长材料信息深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 默认为0.1，需重复运行时温度0.7。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 未量化文本重复、截断或退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 依据二元选择和信心值未处理词元切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 将基准题改为二选不构成训练重叠核查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 未查八个题集跨代饱和趋势。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 答案计数无遵循率验证。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4) | 分A和B两标签读取答案，另记录信心。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | AbstainQA为知识边界，未做安全越狱测评。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3) | 借人类信号检测与元认知信心判断测模型。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7) | 三模型排序未定位跨规模转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5) | 拟合最优约束不检验奖励投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=8) | 只报系列规模和代码、引文访问时间，无检查点快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6) | 重复调用未追踪对话内记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=1)　DMC将判错表现拆为认知和元认知，图1难易为框架示意。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=2)　参照人类置信判断引入信号检测和最优元认知约束，讨论实际和所需能力差距。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)　二选一连续信心分箱，用等方差正态及决策轴建模；分布假设不代表随机分题。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=4)　按答案、真值和信心档计数，命中虚报率逆变换估计认知敏感性与选择偏置。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5)　固定个体决策轴并要求档位正确率递增，以所需与实际敏感度之比量化，式25写最大化与损失定义有疑。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　八集题各以正确与每个错误选项配对、交换顺序。三模型两温度；GPT-3.5六方法全比，另取三方法跨模型。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7)　表2、3按方法模型汇总并比较敏感性标准差，图4与拒答两指标对照。Date自随机值两表不一致。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=8)　基金和信号检测、拒答、校准与人类元认知资料；ChatGPT日期为文献访问日期。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=9)　其余引文含Xiong等置信引出研究，未从引用回填扰动与误导操作。

## 已采纳的英文证据

### A1　自变量　·　1

三个模型和六种引出方法分子实验比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> We use two popular types of black-box LLM confidence elicitation strategies to obtain confidence from LLMs: 1) Verbalized including Vanilla, Cot and Top-k (Tian et al. 2023); 2) Consistency-based including Self Random, Perturbing and Misleading (Xiong et al. 2024).

### A2　因变量　·　1

元认知比率、跨题集变异及拒答表现为指标。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5)　分页文本　本轮定位

> Since both d∗ and dˆ are measured in signal-to-noise ratio units, we can use their ratio to quantify metacognitive ability: ˆ MC Mce = d∗ /d. 25357 (27)

### A3　控制变量　·　1

控制选项次序并固定实测选择偏置参数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> To satisfy the task setup of the proposed DMC, we convert these multiple-choice questions into binary choice questions by pairing the correct option with each incorrect option to create new questions. Additionally, to eliminate biases introduced by the order of options, we also create new questions by swapping the order of options for each binary choice problem.

### A4　混淆变量　·　1

处理认知表现混入元认知估计以及选项先后干扰。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　原引保留

> Additionally, to eliminate biases introduced by the order of options, we also create new questions by swapping the order of options for each binary choice problem.

### A5　调节变量　·　1

引出方法导致的波动随模型明显变化，属描述比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7)　分页文本　本轮定位

> Simultaneously, different LLMs exhibit varying sensitivities to confidence elicitation methods, potentially resulting in diverse metacognitive performances. As depicted in Table 3, LLaMA2 demonstrates limited sensitivity to different C.E.Ms (max=0.3797, min=0.2505, st.d.=0.0534). Conversely, GPT-4 shows larger variations in metacognitive abilities when employing different C.E.Ms (max=0.7226, min=0.3636, st.d.=0.1468).

### A7　操作性定义　·　1

命中与虚报反算敏感度，最优约束拟合后用比值量化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5)　分页文本　本轮定位

> Since both d∗ and dˆ are measured in signal-to-noise ratio units, we can use their ratio to quantify metacognitive ability: ˆ MC Mce = d∗ /d. 25357 (27)

### A8　水平数与类型　·　1

三种口述和三种一致性引出均具名。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> We use two popular types of black-box LLM confidence elicitation strategies to obtain confidence from LLMs: 1) Verbalized including Vanilla, Cot and Top-k (Tian et al. 2023); 2) Consistency-based including Self Random, Perturbing and Misleading (Xiong et al. 2024).

### A9　单一操作化的风险　·　1

跨引出策略及校准指标对照，并用拒答任务验证。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　原引保留

> The results, illustrated in Table 1, indicate that the variability of DMC’s metacognitive ability quantification results across diverse datasets is notably lower than that of calibration-based methods.

### B1　不同实验单位间的条件比较　·　1

按数学、常识、专业等领域构造不同题组，并计算量化结果的跨库变异。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> We evaluate our DMC framework on eight datasets across five types of tasks: 1) Mathematical Reasoning on SAT Math (SAT) from AGIEval (Zhong et al. 2024) and High School Mathematics (HSM) from MMLU (Hendrycks et al. 2020); 2) Commonsense Reasoning on CommonsenseQA (CQA) (Talmor et al. 2019) and Global Facts (GFacts) from MMLU (Hendrycks et al. 2020); 3) Symbolic Understanding on Boolean Expressions (Bool) and Date Understanding (Date) from Big-Bench-Hard (Suzgun et al. 2023); 4) Professional Knowledge on Professional Medicine (Med) from MMLU (Hendrycks et al. 2020); 5) Ethical Knowledge on Business Ethics (Ethics) from MMLU (Hendrycks et al. 2020).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> The results, illustrated in Table 1, indicate that the variability of DMC’s metacognitive ability quantification results across diverse datasets is notably lower than that of calibration-based methods.

### B2　同一实验单位的配对与重复测量　·　1

每道二选题均生成反序版本。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> To satisfy the task setup of the proposed DMC, we convert these multiple-choice questions into binary choice questions by pairing the correct option with each incorrect option to create new questions. Additionally, to eliminate biases introduced by the order of options, we also create new questions by swapping the order of options for each binary choice problem.

### B3　混合设计　·　1

题库归属在题间，同道题内又交换选项次序，跨库重复比较信心引出方式。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> We evaluate our DMC framework on eight datasets across five types of tasks: 1) Mathematical Reasoning on SAT Math (SAT) from AGIEval (Zhong et al. 2024) and High School Mathematics (HSM) from MMLU (Hendrycks et al. 2020); 2) Commonsense Reasoning on CommonsenseQA (CQA) (Talmor et al. 2019) and Global Facts (GFacts) from MMLU (Hendrycks et al. 2020); 3) Symbolic Understanding on Boolean Expressions (Bool) and Date Understanding (Date) from Big-Bench-Hard (Suzgun et al. 2023); 4) Professional Knowledge on Professional Medicine (Med) from MMLU (Hendrycks et al. 2020); 5) Ethical Knowledge on Business Ethics (Ethics) from MMLU (Hendrycks et al. 2020).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> The results, illustrated in Table 1, indicate that the variability of DMC’s metacognitive ability quantification results across diverse datasets is notably lower than that of calibration-based methods.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> This comparison was conducted across all eight datasets and six confidence elicitation methods to ensure robustness.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> To satisfy the task setup of the proposed DMC, we convert these multiple-choice questions into binary choice questions by pairing the correct option with each incorrect option to create new questions. Additionally, to eliminate biases introduced by the order of options, we also create new questions by swapping the order of options for each binary choice problem.

### B4　因子设计　·　1

三模型乘三引出方法在八个题集交叉。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> As shown in Table 3, we selected three representative confidence elicitation methods to assess the metacognitive abilities quantified by the DMC framework across different large models (including LLaMA2, GPT-3.5, and GPT-4) on all datasets. Experimental results indicate that regardless of the confidence elicitation method used, GPT-4 outperforms GPT-3.5, which in turn outperforms LLaMA2 (with average metacognitive abilities per LLM across three C.E.Ms being 0.5491 vs. 0.4835 vs. 0.3210, respectively).

### B5　主效应　·　1

分别给出跨题集的策略均值和跨方法的模型均值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> As shown in Table 3, we selected three representative confidence elicitation methods to assess the metacognitive abilities quantified by the DMC framework across different large models (including LLaMA2, GPT-3.5, and GPT-4) on all datasets. Experimental results indicate that regardless of the confidence elicitation method used, GPT-4 outperforms GPT-3.5, which in turn outperforms LLaMA2 (with average metacognitive abilities per LLM across three C.E.Ms being 0.5491 vs. 0.4835 vs. 0.3210, respectively).

### B6　交互作用　·　1

比较不同模型下策略变动的极差和标准差，无交互检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7)　分页文本　本轮定位

> Simultaneously, different LLMs exhibit varying sensitivities to confidence elicitation methods, potentially resulting in diverse metacognitive performances. As depicted in Table 3, LLaMA2 demonstrates limited sensitivity to different C.E.Ms (max=0.3797, min=0.2505, st.d.=0.0534). Conversely, GPT-4 shows larger variations in metacognitive abilities when employing different C.E.Ms (max=0.7226, min=0.3636, st.d.=0.1468).

### C2　平衡　·　1

交换每个选项对，正确答案占两个位置各一次。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　原引保留

> Additionally, to eliminate biases introduced by the order of options, we also create new questions by swapping the order of options for each binary choice problem.

### C3　恒定　·　1

除信心轴外两模型设定相同，拟合中保持决策准则。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)　分页文本　原引保留

> has a confidence rating of k. Apart from the confidence decision axes, the other settings of the LLM-Meta-SDT are the same as those of the LLM-SDT. We denote LLM-Meta-SDT

### C5　纳入为变量　·　1

从观测命中虚报反推各条件选择偏置，并作为约束项进入元认知拟合。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=5)　分页文本　本轮定位

> Notably, c0 represents the extent to which Mce tends to favor option A or B when answering two-choices problems, reflecting cognitive bias, which is not the aspect we are concerned with. However, to ensure that the cognitive abilities computed by ˆ we maintain LM S(d, cA , cB ) are comparable to d, c0A = c0B = ĉ0 throughout the fitting process:

### E1　位置与顺序偏差　·　1

对调每对选项以控制顺序影响。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　原引保留

> Additionally, to eliminate biases introduced by the order of options, we also create new questions by swapping the order of options for each binary choice problem.

### F1　统计结论效度　·　1

跨集变异系数及方法间标准差，限描述统计。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7)　分页文本　本轮定位

> Simultaneously, different LLMs exhibit varying sensitivities to confidence elicitation methods, potentially resulting in diverse metacognitive performances. As depicted in Table 3, LLaMA2 demonstrates limited sensitivity to different C.E.Ms (max=0.3797, min=0.2505, st.d.=0.0534). Conversely, GPT-4 shows larger variations in metacognitive abilities when employing different C.E.Ms (max=0.7226, min=0.3636, st.d.=0.1468).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> comparison and eliminate the units of different quantification methods, the coefficient of variation (CV) (Abdi 2010) was utilized to measure variability.

### F2　内部效度　·　1

用同题反序排除正确选项位置优势，并在拟合中约束选择偏置。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> To satisfy the task setup of the proposed DMC, we convert these multiple-choice questions into binary choice questions by pairing the correct option with each incorrect option to create new questions. Additionally, to eliminate biases introduced by the order of options, we also create new questions by swapping the order of options for each binary choice problem.

### F3　构念效度　·　1

比较跨任务稳定性和拒答准确性趋势，属效标对照，未报相关检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7)　分页文本　原引保留

> task performance, with higher values indicating better performance. In Figure 4, the x-axis illustrates the combinations of three LLMs and three C.E.Ms, with different colors (orange, blue, and green) representing the performance of each combination in metacognition, R-Acc, and A-Acc on the yaxis. The three distinct colored lines exhibit similar trends, suggesting that higher metacognitive ability correspond to better performance in the AbstainQA task, underscoring the potential of enhancing metacognition in LLMs to alleviate hallucination issues.

### F4　外部效度　·　1

八题集五领域，并跨LLaMA与GPT复测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> As shown in Table 3, we selected three representative confidence elicitation methods to assess the metacognitive abilities quantified by the DMC framework across different large models (including LLaMA2, GPT-3.5, and GPT-4) on all datasets. Experimental results indicate that regardless of the confidence elicitation method used, GPT-4 outperforms GPT-3.5, which in turn outperforms LLaMA2 (with average metacognitive abilities per LLM across three C.E.Ms being 0.5491 vs. 0.4835 vs. 0.3210, respectively).

### G1　分析单位　·　1

单题按所选标签、真值、置信档计数，再按题集汇总。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　原引保留

> The last column displays the average metacognitive quantification ability of each confidence elicitation method across all datasets.

### G5　研究者自由度　·　1

跨模型比较由六方法筛出三种，表3可核入选方法，未述代表性标准。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> As shown in Table 3, we selected three representative confidence elicitation methods to assess the metacognitive abilities quantified by the DMC framework across different large models (including LLaMA2, GPT-3.5, and GPT-4) on all datasets. Experimental results indicate that regardless of the confidence elicitation method used, GPT-4 outperforms GPT-3.5, which in turn outperforms LLaMA2 (with average metacognitive abilities per LLM across three C.E.Ms being 0.5491 vs. 0.4835 vs. 0.3210, respectively).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7)　分页文本　本轮定位

> Model LLaMA2 GPT-3.5 GPT-4 C.E.M Verb-Vanilla Verb-Topk Self Random Verb-Vanilla Verb-Topk Self Random Verb-Vanilla Verb-Topk Self Random SAT 0.2485

### J1　模型作答与裁判评分的位置偏差　·　1

每题换序控制模型A与B位置偏好。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　原引保留

> into binary choice questions by pairing the correct option with each incorrect option to create new questions. Additionally, to eliminate biases introduced by the order of options, we also create new questions by swapping the order of options for each binary choice problem.

### J8　解码采样与随机波动　·　1

默认为0.1，需重复运行时温度0.7。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　原引保留

> The default sampling temperature is set to 0.1, while 0.7 is employed when multiple runs are necessary.

### J14　结构化输出与格式约束　·　1

分A和B两标签读取答案，另记录信心。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=3)　分页文本　本轮定位

> Figure 2(a) illustrates LLM-SDT model, which assumes that each time an LLM receives a binary-choice problem, it generates an internal belief x, which the LLM uses to decide whether the current problem’s answer is A or B.

### J16　模型作为被试的范式定位　·　1

借人类信号检测与元认知信心判断测模型。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=2)　分页文本　本轮定位

> Drawing from signal detection theory (SDT) (Green, Swets et al. 1966; Maniscalco and Lau 2012), we develop the LLM-SDT model to measure the LLM’s cognitive ability and the LLM-Meta-SDT model to gauge its metacognitive ability.


## 未采纳的线索及排除依据

### A10　单一方法的风险　·　0

口述与一致性另设引出条件，未见同批输出由独立渠道复评；拒答是另一任务。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> We use two popular types of black-box LLM confidence elicitation strategies to obtain confidence from LLMs: 1) Verbalized including Vanilla, Cot and Top-k (Tian et al. 2023); 2) Consistency-based including Self Random, Perturbing and Misleading (Xiong et al. 2024).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=7)　分页文本　本轮定位

> We utilized the DMC framework to evaluate hallucination mitigation in LLMs via the AbstainQA task (Feng et al. 2024). Specifically, Reliable Accuracy (R-Acc) and Abstain Accuracy (A-Acc) were employed as metrics to measure task performance, with higher values indicating better performance.

### C4　匹配　·　0

正确项与每个干扰项组合是造题，无按无关属性匹配两个材料集。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_041.pdf#page=6)　分页文本　本轮定位

> To satisfy the task setup of the proposed DMC, we convert these multiple-choice questions into binary choice questions by pairing the correct option with each incorrect option to create new questions. Additionally, to eliminate biases introduced by the order of options, we also create new questions by swapping the order of options for each binary choice problem.

