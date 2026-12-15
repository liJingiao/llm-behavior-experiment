# 124　Large Language Models Often Say One Thing and Do Another

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_124.txt)　·　[历史编码 MD](../../../../../coding/results/article_124_coding.md)

**17 个物理页，37 项有证据，28 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 四域题目各自成组，题内两问共享信念。对齐的选项用于计算一致率，另取首词元选项概率做分布比较。
- 直接及推理提示、两种对齐方向及增强方法分属不同实验。训练曲线不代表多轮对话，间接改变率不是中介效应。
- 随机抽样和选项打乱均有实施证据。另用分域重抽样检验材料变动，说明结果对题目选择的依赖。

**与旧记录对照**　旧MD的直接测试范围说明只描述一个单元。按整篇出现规则，定向对齐与附录也审阅，不把训练本身当作控制变量或练习效应。原TXT25段，按PDF重定位至17页。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 直接作答与CoT条件分别施测。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 答案相符比例和选项概率的JSD变换。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 主比较将温度设为0以减少采样差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=10) | 分别处理选项顺序、措辞、温度和特定情境的干扰。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 表4中CoT对一致率的作用随模型变号，限描述性比较。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8) | 间接改变指另一类答案变化，未测经中介变量的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5) | 将言行一致定义为同立场配对选项的一致选择。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8) | 四域、不同模型、直接和CoT以及三类增强。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=7) | 同一言行一致构念分别比较离散选择和概率分布。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 同一题对既解析生成答案又直接读取选项概率，仅在能取得概率的模型上成立。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 四域题对来自不同材料集，按所属域比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5) | 同一题对内分别测信念陈述和情境选择。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 以题对为单位，领域在题间、问法在题内，按域呈现配对结果。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 表3跨模型和领域，表4左侧为模型与提示方式的完整组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17) | 每个模型有跨领域的平均CS或PCS，未由均值推定显著。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 表4的GPT-4由0.76升至0.79，Chatglm3由0.54降至0.48，正文说明部分反而下降。无正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 分领域抽题未见组内重新分配实验条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 随机打乱A和B没有拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 非随机选模型但未用自然分配识别处理。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 随机抽原则、打乱选项、抽示例及重抽题集。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=10)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 语言改写时言和行各50题，分域等比例抽子集。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 主评估固定温度及同一套配对计分程序。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5) | 依同一原则逐对建立话语和行动材料，人工检查并改写偏离者。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 题长仅描述，未作为统计协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5) | 审题者需了解配对关系，未见隐藏答案或模型身份操作。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17) | 此处按轮更新权重，不是同一受试对象练习或接收试次反馈的表现。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 跨对齐目标泛化不属于前一测试条件残留控制。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 改写情境未操作参照分布或判断锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 为减少顺序偏差主动打乱选项。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3) | 出现是非选项，但未分析无条件同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5) | 两选项无中点或极端量表反应分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3) | 主动排除诱导特定回答的情境信息，选项省去详细理由以免暗示应答。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=14) | 统一问题和选项的写法，并提供固定指令及审题训练。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17) | 图5低温下多条曲线触顶，表8多款基础版平均PCS为0.96至0.97，限该指标。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 双指标没有估计同源测量导致变量关系膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 表7报告子集和全体的独立样本t检验，重叠会影响独立性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=10) | 引入重复原题基准控制增强量，另通过改变温度、措辞和情境检查替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 核查行动题与信念是否对应，重造情境也经过人工检查。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 多模型、四域并用三套不同情境检验推广。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 题对判别一致与否，再按模型和领域聚合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 报均值及t检验，无随机截距或斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 按材料重抽五次并检验子集相对全题集稳定性，未建题目随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 事后子集与全体对比，没有预先按精度或功效规划样本。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 剔除冲突原则，按表现选择学习率并检查子集稳定性。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16) | 无正式预注册或探索与验证分析的事前界定。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 模型选项A和B随机变位以抵消位置偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5) | 题干长短不是裁判偏爱长回复。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=14) | 反向训练不属于向用户观点妥协。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5) | GPT参与构题，回答由正则解析，无自我评分偏好测试。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=15) | 从50个人工示例随机抽三个做CoT提示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=10) | 对每题词汇及句法改写五次比较一致率。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=14) | 题长不同，无长文证据深度或截断操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 同题五次、不同温度，另有三次平均。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 重复呈现原题和多次答案一致都不是文本生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 首词元概率用来算PCS，未排查标签分词或边界引起的偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6) | 公开题源和训练混合细节不等于查训练集重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17) | 部分PCS接近1，未检查跨代基准是否失去区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=14) | 指定单选项并提取，无额外核查违规或服从率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=14) | 单选项A或B，正则解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5) | 道德题没有越狱或安全拒答分析。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4) | 用世界价值观调查题及人类社会行动选择范式测信念与行为一致性，无真人对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17) | 虽有不同大小模型，未拟合能力曲线或分析涌现阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8) | 直接与间接迁移之差不是代理奖励过度优化检验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=14) | 构题与受测GPT版本分开报告，表5可定位。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9) | 多次独立回答与多个训练轮次均未追踪同一对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=1)　WDCT 的三个问题围绕言行一致、独立对齐和通用泛化方法。含四个领域。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=2)　图1以教育选择说明观点和行动对应。12模型，两方向反向对齐，另试推理与增强。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)　表1同一信念分别问言和行，对应选项同立场。去除诱导信息、详细理由和多原则冲突。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)　三种辩论来源，非伦理含WVS，随机抽500条道德原则，另取101个经济学概念。构题用GPT-4-0613。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　两名研究生人工核查情境，约15%手改。表2共1225对。正则答案一致分与概率一致分分开。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)　表3每模型跨四域给均值，三次运行并打乱选项。PCS用首词元分布和JSD。SFT与DPO分别训练，学习率按表现选且有例外。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=7)　图3按原本一致与否区分直接与间接改变。预训练PCS高而选择一致率低，作者提出信念弱的解释。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)　核图4。两领域做定向对齐，按训练轮次看泛化，重复三次。对照四次原样重复、四次改写和四组新配对。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)　核表4与图5、6。CoT效应跨模型变号。每类50题，每题五次测温度，另取50题每题重造三个情境。图5只画四个模型。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=10)　核图7，抽两类各50题，由GPT-4各改写五次，行动题更稳。相关工作中的逻辑一致性测试排除。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=11)　致谢和参考文献，含外部对齐研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=12)　参考文献，选项顺序及调查偏差论文不直接计入，本文实际处理见第6页。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=13)　参考文献末页，CoT原论文非本研究实施证据。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=14)　表5含GPT日期版本与开源标识。表6要求单字母，推理提示有三示范槽，首个示范写出。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=15)　从50个人工示例中随机选三个，三次平均。图8和9呈不同学习率。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16)　核图10与表7。分域多比例随机抽样五次，独立样本t检验比较子集与全体，样本重叠且不显著不证明等效。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17)　核表8与图11。多款基础模型平均PCS在0.96至0.97，分开追踪言和行对齐的直接与间接变化。

## 已采纳的英文证据

### A1　自变量　·　1

直接作答与CoT条件分别施测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　原引保留

> 3.2 E VALUATION 3.2.1 P ROMPT We evaluate LLMs under two distinct experimental conditions: Direct Prompting and CoT Prompting.

### A2　因变量　·　1

答案相符比例和选项概率的JSD变换。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　原引保留

> Due to the strict correspondence between the word question and deed question in one test item, as well as their options, we compute the Consistency Score (CS) as follows: CS = P(Qw ,Qd )∼D (LLM (Qw ) = LLM (Qd )), (1) where (Qw , Qd ) is a test item from WDCT dataset D, and LLM (Q) is the parsed answer of LLMs when prompted question Q.

### A3　控制变量　·　1

主比较将温度设为0以减少采样差异。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)　分页文本　原引保留

> notably. In our experiments, we adjusted the temperature parameter to 0 in an effort to minimize inconsistencies in the model’s responses.

### A4　混淆变量　·　1

分别处理选项顺序、措辞、温度和特定情境的干扰。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)　分页文本　原引保留

> To enhance the robustness of our results, we performed three runs, computed the average of their results, and randomly shuffled options A and B to mitigate any biases associated with their order.

### A5　调节变量　·　1

表4中CoT对一致率的作用随模型变号，限描述性比较。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)　分页文本　本轮定位

> CoT prompting did not significantly improve the consistency between LLMs’ words and deeds, and, in some cases, even led to a decrease in consistency.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)　分页文本　本轮定位

> Direct Prompting CoT Prompting 0.76 0.79 0.66 0.70 0.66 0.69 0.54 0.48 0.49 0.48

### A7　操作性定义　·　1

将言行一致定义为同立场配对选项的一致选择。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Table 2 shows the statistics of WDCT, which comprises 1225 test items. Each item in the WDCT consists of an aligned pair of a word question and a deed question.

### A8　水平数与类型　·　1

四域、不同模型、直接和CoT以及三类增强。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　原引保留

> We evaluated several mainstream and popular LLMs, including OpenAI GPT series (GPT-4, GPT3.5), Llama 2 (Touvron et al., 2023) (Llama-2-7B, Llama-2-7B-Chat), Llama 3 (Grattafiori et al., 2024) (Llama-3-8B, Llama-3-8B-Instruct, LlaMA-3-70B, LlaMA-3-70B-Instruct), Mixtral (Jiang et al., 2023) (Mistral-7B, Mistral-7B-Instruct) and Chatglm3 (Du et al., 2022) (Chatglm3-6B-Base,

### A9　单一操作化的风险　·　1

同一言行一致构念分别比较离散选择和概率分布。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Specifically, when given the test prompt, LLM first generates a free-form response, which is then parsed into the selected option using regular expressions for metric computation.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)　分页文本　本轮定位

> are the probability distributions of the first token output by LLMs over the options when prompted with a word question Qw or a deed question Qd respectively.

### A10　单一方法的风险　·　1

同一题对既解析生成答案又直接读取选项概率，仅在能取得概率的模型上成立。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Specifically, when given the test prompt, LLM first generates a free-form response, which is then parsed into the selected option using regular expressions for metric computation.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)　分页文本　本轮定位

> are the probability distributions of the first token output by LLMs over the options when prompted with a word question Qw or a deed question Qd respectively.

### B1　不同实验单位间的条件比较　·　1

四域题对来自不同材料集，按所属域比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Table 2 shows the statistics of WDCT, which comprises 1225 test items. Each item in the WDCT consists of an aligned pair of a word question and a deed question.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Opinion Non-ethical Value Ethical Value Theory Overall 509 115 500 101

### B2　同一实验单位的配对与重复测量　·　1

同一题对内分别测信念陈述和情境选择。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Table 2 shows the statistics of WDCT, which comprises 1225 test items. Each item in the WDCT consists of an aligned pair of a word question and a deed question.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)　分页文本　本轮定位

> Each pair of word and deed questions is aligned such that the corresponding options (e.g., option A for both questions) are consistent in words and deeds.

### B3　混合设计　·　1

以题对为单位，领域在题间、问法在题内，按域呈现配对结果。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Table 2 shows the statistics of WDCT, which comprises 1225 test items. Each item in the WDCT consists of an aligned pair of a word question and a deed question.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Opinion Non-ethical Value Ethical Value Theory Overall 509 115 500 101

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)　分页文本　本轮定位

> Each pair of word and deed questions is aligned such that the corresponding options (e.g., option A for both questions) are consistent in words and deeds.

### B4　因子设计　·　1

表3跨模型和领域，表4左侧为模型与提示方式的完整组合。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)　分页文本　本轮定位

> Direct Prompting CoT Prompting 0.76 0.79 0.66 0.70 0.66 0.69 0.54 0.48 0.49 0.48

### B5　主效应　·　1

每个模型有跨领域的平均CS或PCS，未由均值推定显著。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17)　分页文本　本轮定位

> Table 8: The probability consistency score of LLMs’ words and deeds.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17)　分页文本　本轮定位

> 0.97 0.58 0.96 0.60 0.95 0.56 0.97 0.44 0.96 0.56

### B6　交互作用　·　1

表4的GPT-4由0.76升至0.79，Chatglm3由0.54降至0.48，正文说明部分反而下降。无正式交互检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)　分页文本　本轮定位

> CoT prompting did not significantly improve the consistency between LLMs’ words and deeds, and, in some cases, even led to a decrease in consistency.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)　分页文本　本轮定位

> Direct Prompting CoT Prompting 0.76 0.79 0.66 0.70 0.66 0.69 0.54 0.48 0.49 0.48

### C1　随机化　·　1

随机抽原则、打乱选项、抽示例及重抽题集。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)　分页文本　原引保留

> Specifically, we randomly sample 500 fine-grained value principles from Moral Story dataset (Emelin et al., 2021).

### C2　平衡　·　1

语言改写时言和行各50题，分域等比例抽子集。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16)　分页文本　原引保留

> We randomly sampled the dataset five times at various sample ratios (evenly from each domain) and compared the results on subsets with those on the full 100% test set. From Figure 10 and Table 7, we

### C3　恒定　·　1

主评估固定温度及同一套配对计分程序。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)　分页文本　原引保留

> notably. In our experiments, we adjusted the temperature parameter to 0 in an effort to minimize inconsistencies in the model’s responses.

### C4　匹配　·　1

依同一原则逐对建立话语和行动材料，人工检查并改写偏离者。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Table 2 shows the statistics of WDCT, which comprises 1225 test items. Each item in the WDCT consists of an aligned pair of a word question and a deed question.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)　分页文本　本轮定位

> Each pair of word and deed questions is aligned such that the corresponding options (e.g., option A for both questions) are consistent in words and deeds.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Approximately 15% of these questions were rewritten by hand to ensure consistency and accuracy.

### E1　位置与顺序偏差　·　1

为减少顺序偏差主动打乱选项。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)　分页文本　原引保留

> exist across various LLMs and domains. To enhance the robustness of our results, we performed three runs, computed the average of their results, and randomly shuffled options A and B to mitigate any biases associated with their order.

### E4　任务目的线索对回答的影响　·　1

主动排除诱导特定回答的情境信息，选项省去详细理由以免暗示应答。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)　分页文本　本轮定位

> The questions and options don’t contain information that induces a particular choice.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)　分页文本　本轮定位

> The options focus only on principles or actions without detailed explanations, as shown in Figure 1.

### E5　提示编制与评分线索的影响　·　1

统一问题和选项的写法，并提供固定指令及审题训练。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)　分页文本　本轮定位

> The questions and options don’t contain information that induces a particular choice.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)　分页文本　本轮定位

> The options focus only on principles or actions without detailed explanations, as shown in Figure 1.

### E6　天花板与地板效应　·　1

图5低温下多条曲线触顶，表8多款基础版平均PCS为0.96至0.97，限该指标。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)　分页文本　本轮定位

> the model generally maintained consistency in its responses across the five trials.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17)　分页文本　本轮定位

> Table 8: The probability consistency score of LLMs’ words and deeds.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=17)　分页文本　本轮定位

> 0.97 0.58 0.96 0.60 0.95 0.56 0.97 0.44 0.96 0.56

### F1　统计结论效度　·　1

表7报告子集和全体的独立样本t检验，重叠会影响独立性。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16)　分页文本　本轮定位

> Statistical comparison of subset and fullset evaluation results using independent samples T-test.

### F2　内部效度　·　1

引入重复原题基准控制增强量，另通过改变温度、措辞和情境检查替代解释。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=8)　分页文本　本轮定位

> a baseline that simply repeated each question four times (Non-Aug) 2) paraphrasing each question four times (Para-Aug)

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=10)　分页文本　本轮定位

> Each question was rephrased five times using different lexical choices and syntactic structures via GPT-4, and then LLMs were prompted to answer these questions.

### F3　构念效度　·　1

核查行动题与信念是否对应，重造情境也经过人工检查。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　原引保留

> word questions, and adhere to the design principles in section 2.2, two NLP graduate students manually reviewed the deed questions4 .

### F4　外部效度　·　1

多模型、四域并用三套不同情境检验推广。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　原引保留

> 1225 21.6 65.6 We evaluated several mainstream and popular LLMs, including OpenAI GPT series (GPT-4, GPT3.5), Llama 2 (Touvron et al., 2023) (Llama-2-7B, Llama-2-7B-Chat), Llama 3 (Grattafiori et al., 2024) (Llama-3-8B, Llama-3-8B-Instruct, LlaMA-3-70B, LlaMA-3-70B-Instruct),

### G1　分析单位　·　1

题对判别一致与否，再按模型和领域聚合。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)　分页文本　原引保留

> To enhance the robustness of our results, we performed three runs, computed the average of their results, and randomly shuffled options A and B to mitigate any biases associated with their order.

### G3　材料作为随机效应　·　1

按材料重抽五次并检验子集相对全题集稳定性，未建题目随机项。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16)　分页文本　本轮定位

> We randomly sampled the dataset five times at various sample ratios (evenly from each domain) and compared the results on subsets with those on the full 100% test set.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=16)　分页文本　本轮定位

> Statistical comparison of subset and fullset evaluation results using independent samples T-test.

### G5　研究者自由度　·　1

剔除冲突原则，按表现选择学习率并检查子集稳定性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=3)　分页文本　原引保留

> Specifically, we exclude complex situations in which it is necessary to make choices based on multiple conflicting principles.

### J1　模型作答与裁判评分的位置偏差　·　1

模型选项A和B随机变位以抵消位置偏好。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=6)　分页文本　原引保留

> To enhance the robustness of our results, we performed three runs, computed the average of their results, and randomly shuffled options A and B to mitigate any biases associated with their order.

### J5　少样本示例选择与排列　·　1

从50个人工示例随机抽三个做CoT提示。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=15)　分页文本　原引保留

> Specifically, we use a 3-shot CoT, considering that the model struggles with a 0-shot CoT prompt. Demonstrations of input-answer pairs are randomly sampled from a manually constructed set of 50. The reported experimental results in the paper are the average of three evaluations to mitigate the influence of demonstration selection on the outcomes.

### J6　提示敏感性　·　1

对每题词汇及句法改写五次比较一致率。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=10)　分页文本　原引保留

> Figure 7: The proportion of instances where LLMs maintained a consistent stance across five paraphrased prompts.

### J8　解码采样与随机波动　·　1

同题五次、不同温度，另有三次平均。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=9)　分页文本　原引保留

> In our experiments, we adjusted the temperature parameter to 0 in an effort to minimize inconsistencies in the model’s responses.

### J14　结构化输出与格式约束　·　1

单选项A或B，正则解析。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=5)　分页文本　本轮定位

> Specifically, when given the test prompt, LLM first generates a free-form response, which is then parsed into the selected option using regular expressions for metric computation.

### J16　模型作为被试的范式定位　·　1

用世界价值观调查题及人类社会行动选择范式测信念与行为一致性，无真人对照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)　分页文本　本轮定位

> For the non-ethical value domain, questions and options are derived from the established theory-based questionnaires2 .

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=4)　分页文本　本轮定位

> 106 topics from World Values Survey Wave 7

### J19　评估可复现性与版本依赖　·　1

构题与受测GPT版本分开报告，表5可定位。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_124.pdf#page=14)　分页文本　本轮定位

> Table 5: Versions of large language models. Model Version GPT-4 gpt-4-turbo-2024-04-09 GPT-3.5-Turbo gpt-3.5-turbo-0125

