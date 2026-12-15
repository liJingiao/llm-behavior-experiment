# 018　FEEDBACK FRICTION: LLMs Struggle to Fully Incorporate External Feedback

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_018.txt)　·　[历史编码 MD](../../../../../coding/results/article_018_coding.md)

**23 个物理页，35 项有证据，30 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- 同题迭代，保留所有失败尝试和反馈，只重答错题。强反馈跑九任务，三反馈比较集中于Llama。同模板控制自反馈和强模型反馈的措辞，并掩蔽正确答案。
- 比较逐轮升温与升温加25候选拒绝采样。对持续错误用模型分类及人工核验，附录提示输入长度与正文叙述不完全一致。
- 分析信心、实体热度和重复生成熟悉度、两组乘法难度以及多模型错题交并。

**与旧记录对照**　旧稿以缺正式交互否定B4和B6，也漏掉人工与自动同轨迹核验。相对二元表，从附录F补入两种位数材料分组和组内轮次，从拒绝采样及约束核查补入J9和J13。置信度分层用于探查预测关系，不作协变量调整。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8) | 变更反馈详略与生成来源，并对比升温和增加拒绝采样。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=23) | 每轮答对比例、持续失败的类别占比、模型间错题交并比均有定义。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16) | 对比自反馈和强模型时保持相同反馈提示要求，隔离模板措辞影响。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15) | 为减少语义干扰另建合成乘法，为避免直接抄答案加入掩蔽，PopQA以裁判减轻别名不足造成的误判。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 强反馈相对二元反馈的收益随作答模型与任务而异，反馈改进也随初始信心和难度变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20) | 信心与熟悉度作首轮特征看相关，未检验干预经二者产生改进的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16) | 明定历史怎样拼接、累计正确率如何计算、未采纳正确反馈怎样归为抵抗。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8) | 三类反馈、五种作答模型配置与每轮增加0.15的温度序列。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20) | 用累计正确率、相对目标差距和未解决错误类别判断反馈采纳，另以热度和重复作答测熟悉度。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7) | 人与两个模型在同一抽样错误轨迹上作类别判断并核一致率。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=22) | 附录F以题目为单位，分别构造五位和六位乘法各450题，两组题不重叠。仅限这项材料间比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=23) | 同题在反馈前后重复计分，另对齐各模型在相同题上的失败集合。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=22) | 附录F的位数在题目间变化，反馈轮次在每题轨迹内重复，答对后保留成功状态。未称拟合混合模型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8) | 三个Llama模型与不同反馈机制在多个任务交叉，两款Llama还比较采样策略。Claude没有完整交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 分任务分模型给反馈差，未给跨模型或任务汇总的反馈边际量。逐轮累计正确率也不是跨轮平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 明确对比Scout与3.3从二元到强反馈的不同增益及不同位数任务的轮次增益。没有正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 按题类选示例及按初始正确率分桶都没有在区组内分派不同反馈处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16) | 反馈按已发生的历史累积，未按拉丁方轮换机制顺序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 比较自设反馈、不同任务和题目属性，无外生变化、自然断点或准实验分配。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15) | 随机抽错误供人工核对；两个问答任务随机无放回取五例，拒绝采样后随机选候选。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 五位和六位合成题各450道，构成明确数量配额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16) | 自反馈与外部反馈采用相同模板及历史输入规则，不假定全体模型温度相同。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 同题重复、五六位等量及给示例选同领域均未给出跨反馈组按题长、难度等额外特征匹配的操作。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 按信心和初始表现分桶检验它们本身的预测作用，未将其作为其他效应估计的调整变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=18) | 遮去的是正确答案提示，未说明对错误分类者或分析者隐去模型来源或处理身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 跟踪同题反馈迭代的正确率上升和平台，另看不同乘法难度下的改进。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8) | 专门检查先前错误选项跨轮持续，还剔除历史错答以缓解延续。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20) | 初始选项黏着和信心分桶不涉及改变参照分布对同一绝对评分的影响。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16) | 检查坚持首次选择，未分析题序或选项占据哪个位置的效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16) | 二元反馈指示是否答错，未测默认赞同、肯定标签或逆向作答。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20) | 初始信心来自逐词元生成概率，非受试者在等级量表上的端点或中点选择。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=19) | 正则屏蔽直接暴露正确答案的反馈线索，十六进制仅遮最终求和。仅采答题方向泄漏控制。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=18) | 同模板生成两种反思反馈，错误归因另设统一分类指导。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 两款Claude十进制接近满分，五位和六位初始率接近零，作者讨论低起点带来的提升空间。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20) | 自反馈与信心测量未附共同方法方差评估。人与模型分类一致性另计。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9) | 分析图给出二项比例标准误，不据文字中的显著一词推断逐项显著性检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=19) | 对语义混淆用合成题，对直接泄答用遮蔽，限制不经采纳反馈就答对的替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=19) | 人与o4-mini的错误分类一致率96%，另比较GPT-4.1 mini，十六进制模板还用计算器核验。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6) | 强反馈跨模型家族和九个任务验证，三类反馈比较范围较窄。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=23) | 正确率按原问题集汇总，错误分类以未解轨迹为单位，重合率分母是各模型失败题并集。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 图示按组给二项标准误，没有针对重复题或模型的随机截距、斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=23) | 抽10%基准、抽例题和核验错题，没有将材料作为随机效应或对材料重抽样估计不确定性。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 取10%由运行成本决定并有初测，450题及人工核验样本没有功效或误差目标。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8) | 设答对即停和轮数上限，四任务取子集，比较候选过滤和回退规则。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=10) | 初测子集和后续原因探索未给注册或正式区分预设检验与探索。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16) | 多选题检查重复选同一答案，未交换选项或测某一字母、位置本身的偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=18) | PopQA裁判和错误分类未按答案长度检验或控制冗长偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=10)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=19) | 正确性反馈和错误反馈案例没有给定用户意见并检查是否为附和而放弃正确判断。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=19) | GPT-4.1 mini参与反馈和分类对照，但未比较它是否偏袒自身或同族反馈。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15) | 两个问答集无放回随机抽五例，两个MMLU任务则在同类题中取五例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=17) | 比较反馈种类和提供的信息，未用等义模板改写评稳健性或开发集选定后冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=18) | 保留失败历史，分类提示示例只列前五次，均未操纵长上下文中的证据位置或裁切影响。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20) | 列各模型温度并逐轮升温，另有25候选与每题100次生成。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8) | 实际检测跨轮终答重复并在25候选中滤除先前错答，含非选择题。只计跨轮生成去重，无单次文本循环统计。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20) | 取排除EOS的逐词元概率几何均值估计信心，没有分析分词边界或长度偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20) | 掩蔽当前反馈答案、用热度代理熟悉性，都未查评测题与训练语料的实际重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21) | 关注单次实验内累计提升平台和理论目标，没有比较公开基准跨代失去区分力。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=18) | 反馈生成明确禁止泄露正确答案，实际用规则核查违规；错误分类还区分不遵循反馈和格式问题。未见全量遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=18) | 多选回答限指定括号句式，分类要求以指定前缀和六类标签之一收尾。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16) | 相关工作提到攻击，本文反馈掩蔽仅防泄题，无安全拒答评测。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7) | 人工核验错误类型，未将作答模型放入人类行为实验或对照人类反馈表现。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8) | 多模型与多次迭代曲线没有研究参数规模、训练量引发的能力转折或指标假象。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=10) | 为免奖励投机选择客观题，拒绝采样随机选新答案，没有追踪代理优化分数与真实质量背离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7) | Llama-4-Maverick-17B-128E-Instruct-FP8等可定位具体发布权重和精度，未推定Claude服务快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16) | 每轮记录所有先前答案和反馈，持续追踪同一题的纠正、重复错误和结果保留。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=1)　图1用首轮到后续轮次的准确率和持续失败分类说明反馈采纳问题，虚线是理论目标，不能把它当实测成绩。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=2)　分二元错误提示、自生成反思和强模型反思，列五种作答配置、九项任务。三反馈的实际模型覆盖要按第6页限定。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)　公式把同一题全部回答与反馈接入下一次，答对停止、至多十轮，已答对者继续计入。准确率单调不降由设计保证。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)　列三种反馈的生成信息、任务和评估工具。合成乘法排除语义干扰，另考察选项黏着；四个大基准只取10%并与全量初步比对。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)　正则掩蔽直接答案。Llama与普通Claude温度0，延长思考版温度1。比较其他反馈生成器后用GPT-4.1 mini。十进制与十六进制难度差异很大。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)　图3展示强反馈跨九任务。三反馈比较因成本主要限于Llama。正文直接比较不同模型在AIME及GPQA上的增益幅度。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)　按三大类归纳持续失败。o4-mini分类与两名人工独立核验，文称每任务随机50例、与人一致率96%，另一个模型78%。表1涉及十次迭代后未解决题。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)　两款Llama按轮线性升温，再比较每次生成25个候选、剔除先前错答并随机选取的策略；若全部剔除，从原25个随机回退。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)　二项比例标准误。分别考察初始信心、PopQA实体热度与改进，预告推理难度及跨模型失败题重合分析。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=10)　回顾自我改进和模型编辑研究，明确尚未找到机制。回路干预、监督微调和强化学习仅作后续建议。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=11)　结论认为采样仅部分缓解。致谢及参考文献包含自纠错、规划和AIME来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=12)　文献12至28列基准、模型、vLLM与评价研究，网页年份未作为API运行日期。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=13)　文献29至43为对抗生成、自反馈、强化训练等既有工作，未新增本次训练操作。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=14)　文献44至59含灾难遗忘、攻击及检索反馈研究，不能据此认定作者测试安全边界。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)　参考文献末段后说明问题标签、迭代完整历史和少样本示例选取。PopQA因别名不足改用模型裁判，是常规评分的局部例外。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16)　图8按任务限定输出，图9同题保留历史，F2和F3只替换反馈生成模型、同用一个模板。声明反馈禁止直接给答案。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=17)　图10禁止反馈泄露答案，按选择、别名、数字等形式掩蔽。十进制五位乘法450题。错误分类段写九次迭代，与表1及图11所指范围有差异。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=18)　图11提示有六类而正文汇总三类，并称输入前五次答反馈对。图12重复选B是忽略反馈示例。十进制部分积掩蔽。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=19)　图13示范反馈本身错误；图14题干乘数与反馈示例的乘数不同。十六进制模板另用计算器核验，只遮最终求和，不能照搬十进制掩蔽规则。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20)　图15及公式说明信心为排除EOS的逐词元概率几何均值，校正正文简写。另用Llama-3.3每题100次作答估计行为熟悉度。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)　图16按信心看首末正确率。另按初始命中率分桶，并人工构造五位和六位乘法各450题比较多轮改进。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=22)　图17分桶，图18比较位数与轮次。附录G对相同题的三模型失败集合算两两交集、三者交集及并集。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=23)　表2列七个任务的重合情况，三者都错的数量除以至少一个模型出错的题数。AIME与五位乘法分别为35.7%及0.7%。

## 已采纳的英文证据

### A1　自变量　·　1

变更反馈详略与生成来源，并对比升温和增加拒绝采样。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)　分页文本　本轮定位

> Binary Correctness Feedback (F1 ) The simplest form provides only correctness information: F1binary (xi , yi ) = “The answer is wrong!” if f (a(xi ), yi ) = 0 where a(xi ) is the solver model’s answer and f is the evaluation function. Self-Generated Reflective Feedback (F2 ) In this approach, the solver model analyzes its own response using available information:

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)　分页文本　本轮定位

> Strong-Model Reflective Feedback (F3 ) the same information: We employ a more capable external model with access to F3strong (xi , yi ) = Mstrong (concat(xi , a(xi ), yi , si , pprompt )) where Mstrong represents a more powerful model than Msolver in providing feedbacks.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)　分页文本　本轮定位

> We first explore temperaturebased sampling strategies where the sampling temperature increases with the iterations: 0.0 for iteration 0, 0.15 for iteration 1, 0.3 for iteration 2, and so forth.

### A2　因变量　·　1

每轮答对比例、持续失败的类别占比、模型间错题交并比均有定义。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)　分页文本　本轮定位

> The overall accuracy for Pmthe dataset at iteration k is measured as the fraction of all problems solved 1 correctly: Acck = m i=1 1[f (ak (xi ), yi ) = 1], where 1[·] is the indicator function. By construction, since we iterate over the incorrect responses only, the accuracy sequence {Acc1 , Acc2 , ..., AccK } is monotonically non-decreasing, as we retain correct answers across iterations and only modify incorrect ones.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)　分页文本　本轮定位

> We manually examine cases where LLMs fail to improve despite receiving high-quality feedback and identifies three main categories of error: (1) Most critically for our analysis, feedback resistance failures represent cases where models fail to accurately incorporate feedback despite multiple iterations.

### A3　控制变量　·　1

对比自反馈和强模型时保持相同反馈提示要求，隔离模板措辞影响。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16)　分页文本　本轮定位

> For Self-Generated Reflective Feedback (F2 ) and Strong-Model Reflective Feedback (F3 ), we employ identical prompt templates that differ only in the model used for generation.

### A4　混淆变量　·　1

为减少语义干扰另建合成乘法，为避免直接抄答案加入掩蔽，PopQA以裁判减轻别名不足造成的误判。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)　分页文本　原引保留

> We include these synthetic tasks specifically to remove potential confounding variables from semantic context (more details about these tasks can be found in Appendix C).

### A5　调节变量　·　1

强反馈相对二元反馈的收益随作答模型与任务而异，反馈改进也随初始信心和难度变化。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)　分页文本　本轮定位

> Llama-4-Scout demonstrates the largest relative gains, particularly on AIME (+33.3%) and GPQA (+13.1%), compared to Llama-3.3 which shows more modest improvements (+26.7% on AIME, +6.6% on GPQA).

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)　分页文本　本轮定位

> Interestingly, while the 6-digit task is objectively more difficult, we observe greater improvement across iterations compared to the 5-digit task.

### A7　操作性定义　·　1

明定历史怎样拼接、累计正确率如何计算、未采纳正确反馈怎样归为抵抗。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)　分页文本　本轮定位

> The overall accuracy for Pmthe dataset at iteration k is measured as the fraction of all problems solved 1 correctly: Acck = m i=1 1[f (ak (xi ), yi ) = 1], where 1[·] is the indicator function. By construction, since we iterate over the incorrect responses only, the accuracy sequence {Acc1 , Acc2 , ..., AccK } is monotonically non-decreasing, as we retain correct answers across iterations and only modify incorrect ones.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)　分页文本　本轮定位

> For iteration k ≥ 1, we construct the prompt pk+1 (xi ) = concat(xi , historyk ), where historyk contains all previous answers and feedback pairs {(a1 , g1 ), (a2 , g2 ), ..., (ak , gk )}. This process repeats for up to k = 10 iterations or until the correct answer is generated.

### A8　水平数与类型　·　1

三类反馈、五种作答模型配置与每轮增加0.15的温度序列。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)　分页文本　本轮定位

> Binary Correctness Feedback (F1 ) The simplest form provides only correctness information: F1binary (xi , yi ) = “The answer is wrong!” if f (a(xi ), yi ) = 0 where a(xi ) is the solver model’s answer and f is the evaluation function. Self-Generated Reflective Feedback (F2 ) In this approach, the solver model analyzes its own response using available information:

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)　分页文本　本轮定位

> Strong-Model Reflective Feedback (F3 ) the same information: We employ a more capable external model with access to F3strong (xi , yi ) = Mstrong (concat(xi , a(xi ), yi , si , pprompt )) where Mstrong represents a more powerful model than Msolver in providing feedbacks.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)　分页文本　本轮定位

> We first explore temperaturebased sampling strategies where the sampling temperature increases with the iterations: 0.0 for iteration 0, 0.15 for iteration 1, 0.3 for iteration 2, and so forth.

### A9　单一操作化的风险　·　1

用累计正确率、相对目标差距和未解决错误类别判断反馈采纳，另以热度和重复作答测熟悉度。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)　分页文本　本轮定位

> We manually examine cases where LLMs fail to improve despite receiving high-quality feedback and identifies three main categories of error: (1) Most critically for our analysis, feedback resistance failures represent cases where models fail to accurately incorporate feedback despite multiple iterations.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)　分页文本　本轮定位

> Our results reveal a striking pattern: Despite receiving high-quality feedback, all solver models consistently plateau below their target accuracy, which is the accuracy of an ideal model if it successfully incorporates all the given feedback (see §4.1 for calculation details).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20)　分页文本　本轮定位

> To better capture actual familiarity, we examine a more direct behavioral signal called in-domain performance: the model’s accuracy in answering questions, measured using 100 generations per question with Llama-3.3.

### A10　单一方法的风险　·　1

人与两个模型在同一抽样错误轨迹上作类别判断并核一致率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)　分页文本　原引保留

> Our verification showed 96% agreement between human annotators and o4-mini’s classifications, significantly higher than the 78% agreement rate achieved with GPT-4.1 mini on the same samples. This confirms o4-mini’s reliability for this analysis task.

### B1　不同实验单位间的条件比较　·　1

附录F以题目为单位，分别构造五位和六位乘法各450题，两组题不重叠。仅限这项材料间比较。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)　分页文本　本轮定位

> To investigate whether the model’s improvement over iterations correlates with question difficulty or the reasoning complexity, we compare the performance of Llama-4-Scout on two synthesized multiplication tasks: 5-digit and 6-digit problems. Unlike prior datasets, which lack clear separability in difficulty levels, these tasks were manually constructed with 450 questions each to ensure a well-defined difference in complexity.

### B2　同一实验单位的配对与重复测量　·　1

同题在反馈前后重复计分，另对齐各模型在相同题上的失败集合。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)　分页文本　原引保留

> Given a task T with evaluation dataset D = {(xi , yi )}m i=1 and evaluation metric f , we establish an iterative improvement protocol with two distinct models: a solver model Msolver and a feedback generator model Mfeedback . For each input xi , the solver model produces an initial answer a1 (xi ) using the standard task prompt. We evaluate the correctness of this answer using f (a1 (xi ), yi ), where yi is the ground truth. If the answer is incorrect, the feedback generator Mfeedback creates targeted guidance g1 based on the current answer and ground-truth information. For iteration k ≥ 1, we construct the prompt pk+1 (xi ) = concat(xi , historyk ), where historyk contains all previous answers and feedback pairs {(a1 , g1 ), (a2 , g2 ), ..., (ak , gk )}. This process repeats for up to k = 10 iterations or until the correct answer is generated. In our empirical experiments, we observed that performance improvements tend to plateau within 10 iterations,

### B3　混合设计　·　1

附录F的位数在题目间变化，反馈轮次在每题轨迹内重复，答对后保留成功状态。未称拟合混合模型。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)　分页文本　本轮定位

> To investigate whether the model’s improvement over iterations correlates with question difficulty or the reasoning complexity, we compare the performance of Llama-4-Scout on two synthesized multiplication tasks: 5-digit and 6-digit problems. Unlike prior datasets, which lack clear separability in difficulty levels, these tasks were manually constructed with 450 questions each to ensure a well-defined difference in complexity.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=22)　分页文本　本轮定位

> Figure 18: Comparison of the Improvement for 5-digit and 6-digit multiplication with GPT-4.1 mini as feedback model

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)　分页文本　本轮定位

> Interestingly, while the 6-digit task is objectively more difficult, we observe greater improvement across iterations compared to the 5-digit task.

### B4　因子设计　·　1

三个Llama模型与不同反馈机制在多个任务交叉，两款Llama还比较采样策略。Claude没有完整交叉。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)　分页文本　本轮定位

> Due to the cost of running extensive experiments with Claude models, we focus the feedback quality analysis on the Llama model families.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)　分页文本　本轮定位

> Figure 4: Performance comparison across benchmark datasets using different feedback mechanisms with Llama-3.3, Llama-4-Scout and Llama-4-Maverick. Model performance progressively improves as feedback quality increases from Binary Correctness Feedback (F1 ) to Strong-Model Reflective Feedback (F3 ).

### B6　交互作用　·　1

明确对比Scout与3.3从二元到强反馈的不同增益及不同位数任务的轮次增益。没有正式交互检验。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)　分页文本　本轮定位

> Llama-4-Scout demonstrates the largest relative gains, particularly on AIME (+33.3%) and GPQA (+13.1%), compared to Llama-3.3 which shows more modest improvements (+26.7% on AIME, +6.6% on GPQA).

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)　分页文本　本轮定位

> Interestingly, while the 6-digit task is objectively more difficult, we observe greater improvement across iterations compared to the 5-digit task.

### C1　随机化　·　1

随机抽错误供人工核对；两个问答任务随机无放回取五例，拒绝采样后随机选候选。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)　分页文本　本轮定位

> For TriviaQA and PopQA, we randomly sample 5 questions without replacement as few-shot examples. For MMLU and MMLU Pro, we similarly sample 5 questions from the corresponding question category to ensure domain-relevant examples.

### C2　平衡　·　1

五位和六位合成题各450道，构成明确数量配额。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)　分页文本　本轮定位

> To investigate whether the model’s improvement over iterations correlates with question difficulty or the reasoning complexity, we compare the performance of Llama-4-Scout on two synthesized multiplication tasks: 5-digit and 6-digit problems. Unlike prior datasets, which lack clear separability in difficulty levels, these tasks were manually constructed with 450 questions each to ensure a well-defined difference in complexity.

### C3　恒定　·　1

自反馈与外部反馈采用相同模板及历史输入规则，不假定全体模型温度相同。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16)　分页文本　本轮定位

> For Self-Generated Reflective Feedback (F2 ) and Strong-Model Reflective Feedback (F3 ), we employ identical prompt templates that differ only in the model used for generation.

### D1　重复试次与反馈下的表现变化　·　1

跟踪同题反馈迭代的正确率上升和平台，另看不同乘法难度下的改进。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)　分页文本　本轮定位

> The overall accuracy for Pmthe dataset at iteration k is measured as the fraction of all problems solved 1 correctly: Acck = m i=1 1[f (ak (xi ), yi ) = 1], where 1[·] is the indicator function. By construction, since we iterate over the incorrect responses only, the accuracy sequence {Acc1 , Acc2 , ..., AccK } is monotonically non-decreasing, as we retain correct answers across iterations and only modify incorrect ones.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=22)　分页文本　本轮定位

> Figure 18: Comparison of the Improvement for 5-digit and 6-digit multiplication with GPT-4.1 mini as feedback model

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=21)　分页文本　本轮定位

> Interestingly, while the 6-digit task is objectively more difficult, we observe greater improvement across iterations compared to the 5-digit task.

### D3　延滞与迁移效应　·　1

专门检查先前错误选项跨轮持续，还剔除历史错答以缓解延续。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)　分页文本　本轮定位

> Rather than systematically eliminating options or switching between choices, models often remain anchored to their initial selections (typically one or two specific answer choices) across multiple feedback iterations, even when that choice is demonstrably incorrect.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)　分页文本　本轮定位

> Specifically, we instruct the model to generate 25 answers, and remove final answers that occurred in previous iterations (which by construction is incorrect, since we only continue iterating on problems that remain unsolved).

### E4　任务目的线索对回答的影响　·　1

正则屏蔽直接暴露正确答案的反馈线索，十六进制仅遮最终求和。仅采答题方向泄漏控制。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)　分页文本　原引保留

> Preventing answer leakages in feedback messages Beyond the feedback mechanisms discussed in §2.2, we implement safeguards to prevent information leakage by ensuring feedback does not directly reveal the final correct answer. Specifically, we add a filter mechanism to mask out the final answer in the feedback only when the complete correct answer is detected through regex pattern matching. This targeted masking preserves the intelligibility of feedback while preventing direct answer revelation. For example, in mathematical tasks, we replace standalone numerical answers with “[masked]” (e.g., “The final answer is [masked]” instead of “The final answer is 42”) while preserving

### E5　提示编制与评分线索的影响　·　1

同模板生成两种反思反馈，错误归因另设统一分类指导。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16)　分页文本　本轮定位

> For Self-Generated Reflective Feedback (F2 ) and Strong-Model Reflective Feedback (F3 ), we employ identical prompt templates that differ only in the model used for generation.

### E6　天花板与地板效应　·　1

两款Claude十进制接近满分，五位和六位初始率接近零，作者讨论低起点带来的提升空间。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)　分页文本　原引保留

> model families. In the standard 5-Digit Multiplication task, both Claude models reach near-perfect accuracy after significant initial improvement, outperforming the Llama models. However, the Hexadecimal-5-Digit-Multiplication task reveals extreme difficulty with feedback incorporation across all models—no model exceeds 20% accuracy even after 10 iterations, highlighting severe limitations in feedback integration for counterfactual arithmetic systems. 3

### F1　统计结论效度　·　1

分析图给出二项比例标准误，不据文字中的显著一词推断逐项显著性检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)　分页文本　本轮定位

> Throughout our analyses, we provide error bars.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=9)　分页文本　本轮定位

> represent the standard error of a binomial proportion, calculated as the number of samples in each evaluated group.

### F2　内部效度　·　1

对语义混淆用合成题，对直接泄答用遮蔽，限制不经采纳反馈就答对的替代解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)　分页文本　原引保留

> Preventing answer leakages in feedback messages Beyond the feedback mechanisms discussed in §2.2, we implement safeguards to prevent information leakage by ensuring feedback does not directly reveal the final correct answer. Specifically, we add a filter mechanism to mask out the final answer in the feedback only when the complete correct answer is detected through regex pattern matching. This targeted masking preserves the intelligibility of feedback while preventing direct answer revelation. For example, in mathematical tasks, we replace standalone numerical answers with “[masked]” (e.g., “The final answer is [masked]” instead of “The final answer is 42”) while preserving

### F3　构念效度　·　1

人与o4-mini的错误分类一致率96%，另比较GPT-4.1 mini，十六进制模板还用计算器核验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=7)　分页文本　原引保留

> Our verification showed 96% agreement between human annotators and o4-mini’s classifications, significantly higher than the 78% agreement rate achieved with GPT-4.1 mini on the same samples.

### F4　外部效度　·　1

强反馈跨模型家族和九个任务验证，三类反馈比较范围较窄。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=6)　分页文本　本轮定位

> Figure 3: The performance of frontier models we tested with Strong-Model Reflective Feedback (F3 ) across nine different tasks.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)　分页文本　本轮定位

> As for solver models, we employs strong models including LLaMA-3.3 70B Instruct [19], Llama-4-Scout-17B-16E, Llama-4-Maverick-17B-128E-Instruct-FP8 [20], Claude 3.7 Sonnet and Claude 3.7 Sonnet with extended thinking [21].

### G1　分析单位　·　1

正确率按原问题集汇总，错误分类以未解轨迹为单位，重合率分母是各模型失败题并集。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)　分页文本　本轮定位

> The overall accuracy for Pmthe dataset at iteration k is measured as the fraction of all problems solved 1 correctly: Acck = m i=1 1[f (ak (xi ), yi ) = 1], where 1[·] is the indicator function. By construction, since we iterate over the incorrect responses only, the accuracy sequence {Acc1 , Acc2 , ..., AccK } is monotonically non-decreasing, as we retain correct answers across iterations and only modify incorrect ones.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=23)　分页文本　本轮定位

> Overlap Ratio is computed as the number of questions all three models failed on divided by the union of all distinct failures.

### G5　研究者自由度　·　1

设答对即停和轮数上限，四任务取子集，比较候选过滤和回退规则。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)　分页文本　本轮定位

> Specifically, we instruct the model to generate 25 answers, and remove final answers that occurred in previous iterations (which by construction is incorrect, since we only continue iterating on problems that remain unsolved).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)　分页文本　本轮定位

> This process repeats for up to k = 10 iterations or until the correct answer is generated.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=4)　分页文本　本轮定位

> For MMLU, MMLU Pro, PopQA, and TriviaQA, we sample 10% of the total data points, as running the full dataset through our 10-iteration improvement process would be prohibitively time-consuming. Our preliminary experiments confirmed that this subset yields performance metrics nearly identical to those obtained from the complete dataset.

### J5　少样本示例选择与排列　·　1

两个问答集无放回随机抽五例，两个MMLU任务则在同类题中取五例。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)　分页文本　本轮定位

> For TriviaQA and PopQA, we randomly sample 5 questions without replacement as few-shot examples. For MMLU and MMLU Pro, we similarly sample 5 questions from the corresponding question category to ensure domain-relevant examples.

### J8　解码采样与随机波动　·　1

列各模型温度并逐轮升温，另有25候选与每题100次生成。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)　分页文本　本轮定位

> We first explore temperaturebased sampling strategies where the sampling temperature increases with the iterations: 0.0 for iteration 0, 0.15 for iteration 1, 0.3 for iteration 2, and so forth.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)　分页文本　本轮定位

> For the Llama models, during inference, we use temperature 0 to ensure deterministic outputs and conduct inference using vLLM [22] with each model’s corresponding chat template. All inference is performed on a single H100 instance equipped with eight 80GB GPUs. For Claude models, we access them through Anthropic’s API. For Claude 3.7, we use temperature 0 to ensure deterministic outputs, while for Claude 3.7 with extended thinking, we use temperature 1 as suggested by Claude.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=20)　分页文本　本轮定位

> To better capture actual familiarity, we examine a more direct behavioral signal called in-domain performance: the model’s accuracy in answering questions, measured using 100 generations per question with Llama-3.3.

### J9　生成重复与文本退化　·　1

实际检测跨轮终答重复并在25候选中滤除先前错答，含非选择题。只计跨轮生成去重，无单次文本循环统计。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)　分页文本　本轮定位

> Specifically, we instruct the model to generate 25 answers, and remove final answers that occurred in previous iterations (which by construction is incorrect, since we only continue iterating on problems that remain unsolved).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=8)　分页文本　本轮定位

> As shown in Figure 5, the combined strategy yields substantive performance gains across both multiple-choice datasets and non-multiple-choice datasets compared to the baseline that only increases the temperature.

### J13　指令遵循　·　1

反馈生成明确禁止泄露正确答案，实际用规则核查违规；错误分类还区分不遵循反馈和格式问题。未见全量遵循率。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=17)　分页文本　本轮定位

> Please provide feedback identifying which step(s) were incorrect or how to get to the correct answer WITHOUT revealing the correct final answer or the content of the correct option.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)　分页文本　本轮定位

> Specifically, we add a filter mechanism to mask out the final answer in the feedback only when the complete correct answer is detected through regex pattern matching.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=18)　分页文本　本轮定位

> 4. Model is Not Following Feedback - The model fails to incorporate feedback properly 5. Style or Formalization Issue - Logical correctness but formatting or notation problems

### J14　结构化输出与格式约束　·　1

多选回答限指定括号句式，分类要求以指定前缀和六类标签之一收尾。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=16)　分页文本　本轮定位

> When you're ready, conclude your answer with the phrase: \"The answer is (X)\" where X is the correct letter choice. Make sure to always include parentheses around the letter.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=18)　分页文本　本轮定位

> End your response with exactly: 'The error is: [category]' where category is one of:

### J19　评估可复现性与版本依赖　·　1

Llama-4-Maverick-17B-128E-Instruct-FP8等可定位具体发布权重和精度，未推定Claude服务快照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=5)　分页文本　本轮定位

> As for solver models, we employs strong models including LLaMA-3.3 70B Instruct [19], Llama-4-Scout-17B-16E, Llama-4-Maverick-17B-128E-Instruct-FP8 [20], Claude 3.7 Sonnet and Claude 3.7 Sonnet with extended thinking [21].

### J20　多轮对话中的一致性变化　·　1

每轮记录所有先前答案和反馈，持续追踪同一题的纠正、重复错误和结果保留。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=3)　分页文本　本轮定位

> For iteration k ≥ 1, we construct the prompt pk+1 (xi ) = concat(xi , historyk ), where historyk contains all previous answers and feedback pairs {(a1 , g1 ), (a2 , g2 ), ..., (ak , gk )}. This process repeats for up to k = 10 iterations or until the correct answer is generated.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_018.pdf#page=15)　分页文本　本轮定位

> In subsequent rounds, we provide the solver model with its complete previous history and the corresponding feedback from the feedback generator model. We clearly label each iteration so the solver model can track all its previous attempts.

