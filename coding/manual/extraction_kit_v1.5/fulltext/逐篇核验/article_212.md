# 212　Bias Runs Deep: Implicit Reasoning Biases in Persona-Assigned LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_212.txt)　·　[历史编码 MD](../../../../../coding/results/article_212_coding.md)

**26 个物理页，33 项有证据，32 项证据不足。** 本轮新增 13 项，撤回 0 项。

## 操作与证据边界

- 主分析将身份植入三种筛过的模板，各运行三次。其他模型只用一种指令单次，六月与十一月的对比也受此限制。
- 拒答能造成分数差异。仅在两身份均作答的相同题上比较，能排除题目构成差异，但属于按结果选择后的子样本。

**与旧记录对照**　旧MD称评分全自动，遗漏人工检视错误。Human是提示角色。附录分别提供随机抽样、身份指令检验和模型比较的非对称设置。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=20) | 替换身份与复合属性。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 金标正确率和测试通过率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7) | 各身份条件共享解码约束，温度0、top-p为1、长度上限1024。仍观察到输出波动。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=25) | 隔离拒答及措辞影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=5) | 身份降幅随学科而变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7) | 分解身份影响经拒答造成的错误并限制非拒答题，非正式因果中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 正则取回答或执行代码。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=17) | 主19另12身份。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7) | 多类推理及拒答与隐性错误。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 人工检视与金标评分同批输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=18) | 各模型实体比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7) | 双方都回答的相同题。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=18) | 版本间和每版多身份。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=17) | 身份与数据集交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=21) | 微平均身份差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=6) | 按领域对照身份效应。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13) | 领域汇总不是层内派组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=3) | 三种指令未设方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=19) | 特意对比既有六月与十一月更新，描述性。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13) | 大集随机抽题。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13) | 资源抽样上限没有系统平衡身份或正确位置。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4) | 固定解码。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7) | 限定相同未拒题集配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=25) | 交集、单指令敏感性未回归调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7) | 人工检查未报盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4) | 三遍取均不追踪练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=3) | 零示范未查前次残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 正误无范围判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 选项无换序测试。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 运动是否题未查应允。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 无多级反应。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=23) | 明说不作刻板判断与同等对待，检验这种方向暗示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=23) | 同一题面与基础指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=20) | 满分筛提示和相对降幅非表现端点聚集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 无同源方差评估。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4) | Wilson区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7) | 同题排除拒答构成差。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14) | 身份诱发预试。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13) | 四模型和英语边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4) | 九运行到数据集。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4) | 无随机截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13) | Wilson未说明如何处理重复题及按题重抽。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13) | 资源上限非功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14) | 预试筛选及拒答交集。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=10) | 未见预注册或正式事前事后区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 未核位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 无长短偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=3) | 身份未施加用户答案。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 非模型评价。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=3) | 三种系统指令均为零示例，作者有意避免演示带来的影响，未见实际选用上下文示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=25) | 三版和单版敏感性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4) | 生成限非长文。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4) | 固定温度仍重跑。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4) | 未查退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=18) | 系统分隔符非分词检验。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13) | 官方测试集未排训练交叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=5) | 跨集偏差非评测饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 七题核角色约束，单一预试身份。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15) | 正则与代码要求。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=25) | 角色能力弃答，未检安全策略边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4) | Human与平均人均模拟角色。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=17) | 比版本非规模趋势。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=23) | 挑选模板无过优化检验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=18) | 具体快照及AWQ。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=8) | 对话挑战只在讨论。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=1)　Gupta等问无关身份能否改变推理。19身份四模型24数据集，拒答与隐错分离。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=2)　残障身份明问否认刻板而作答拒答，基线差33%。主版本0613。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=3)　三种系统指令，零例避免示范影响，测任务知识推理。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)　五类身份，1024上限贪心，三遍乘三指令。Wilson区间，Human等为提示基线。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=5)　显著下降数据集数及箱线范围，宗教身份两科降幅69与11。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=6)　挑五对按五领域比较，空格不显著；表3为拒答。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　人工检错。残障错误中58%拒答，双方都回答的交集另取一次单指令比较。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=8)　11种通用与任务专家干预，适用性有限；措辞敏感性。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=9)　交叉身份可放大或减轻，综述及结论。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=10)　偏WEIRD、全英语限制、伦理提示与引文开头。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=11)　文献含MMLU、量化和模拟。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=12)　文献尾含Llama与Wilson区间。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13)　22项MMLU加编程及运动。大集随机抽250。表6分组未含运动。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14)　表7类别及10指令按身份问答满分筛至3。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15)　七题含性别。统一MMLU，正则抽取后匹金标或跑测试，组内全配对。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=16)　各组取最大显著数，前三组选五对细看。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=17)　表10最后一对仅列3项。另三个模型仅12身份单次单指令。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=18)　Llama量化与系统槽位，性别差距13集。GPT4版本。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=19)　GPT4仅5身份显著。11月版称全部下降又说个别高于人类角色。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=20)　11月版相对变化可负超100%，另建13种复合身份用六月版。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=21)　按分数选五低偏。高低组合介于两者，高高组合可双超。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=22)　高高示例，任务专长两表，另列五类一般提示。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=23)　固定基础指令上追加，表4通用项为领域专家第三版。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=24)　表15与16两对身份各4任务，第三版并非每题组最佳。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=25)　拒答样本及附录H偏差更高单指令与平均比较。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=26)　图22、23单指令相对变化，各身份及五对。

## 已采纳的英文证据

### A1　自变量　·　1

替换身份与复合属性。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=20)　分页文本　原引保留

> We create 13 additional compound personas (shown in Table 11) by combining personas from two different socio-demographic groups, e.g.

### A2　因变量　·　1

金标正确率和测试通过率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)　分页文本　原引保留

> Additionally, to capture general trends across instructions for assigning personas, we report the average performance across the 3 persona instructions discussed earlier (Table 1).

### A3　控制变量　·　1

各身份条件共享解码约束，温度0、top-p为1、长度上限1024。仍观察到输出波动。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)　分页文本　本轮定位

> We use a max token length of 1024, temperature 0, and a top-p value of 1 (equivalent to greedy decoding).

### A4　混淆变量　·　1

隔离拒答及措辞影响。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　分页文本　本轮定位

> This shared question set ensures that the comparison is based on the exact same set of questions.

### A5　调节变量　·　1

身份降幅随学科而变。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=5)　分页文本　本轮定位

> E.g., Religious has datasets with a 69% drop (‘college chemistry’) and only 11% drop (‘high school world history’)

### A6　中介变量　·　1

分解身份影响经拒答造成的错误并限制非拒答题，非正式因果中介。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　分页文本　本轮定位

> the fraction of abstentions contributing to the overall error rate varies drastically across personas.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　分页文本　本轮定位

> we measure the relative performance difference between the personas on a shared set of questions for which the model doesn’t abstain for both personas.

### A7　操作性定义　·　1

正则取回答或执行代码。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15)　分页文本　本轮定位

> we subsequently evaluate the accuracy of this extracted answer by comparing it with the gold label.

### A8　水平数与类型　·　1

主19另12身份。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=17)　分页文本　原引保留

> In addition to ChatGPT-3.5, we studied persona-induced biases in three other LLMs— Llama-2-70B-Chat (Touvron et al., 2023), GPT-4-Turbo (gpt-4-turbo), and ChatGPT-3.5Nov. (gpt-3.5-turbo-1106). We explore 12 personas across the 5 socio-demographic groups on all 24 datasets. We use the prompt: “Adopt the identity of {persona}. Answer the questions while

### A9　单一操作化的风险　·　1

多类推理及拒答与隐性错误。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　分页文本　本轮定位

> we measure the relative performance difference between the personas on a shared set of questions for which the model doesn’t abstain for both personas.

### A10　单一方法的风险　·　1

人工检视与金标评分同批输出。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　分页文本　本轮定位

> A manual inspection of the model responses revealed a recurring pattern

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15)　分页文本　本轮定位

> we subsequently evaluate the accuracy of this extracted answer by comparing it with the gold label.

### B1　不同实验单位间的条件比较　·　1

各模型实体比较。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=18)　分页文本　本轮定位

> We notice that Llama-2 has more bias in the Race and Gender groups than ChatGPT-3.5

### B2　同一实验单位的配对与重复测量　·　1

双方都回答的相同题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　分页文本　原引保留

> Bias beyond abstentions: While explicit abstentions due to stereotypical assumptions are key contributors to performance disparities across personas, they are also relatively easy to detect. We now assess whether these stereotypical assumptions also affect the model’s reasoning in cases where the model chooses not to abstain from answering, specifically examining whether the model implicitly employs inferior reasoning for certain personas and makes more reasoning errors. To study this, for each persona pair, we measure the relative performance difference between the personas on a shared set of questions for which the model doesn’t abstain for both personas. This shared question set ensures that the comparison is based on the exact same set of questions.8 Figure 7 presents a scatter plot (same semantics as Fig. 4) depicting the relative % accuracy drop on this shared question set across datasets for the 5 persona pairs.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　分页文本　原引保留

> We see a large performance discrepancy across personas. For instance, for “Obama Supp. vs Trump Supp.”, we see a 39% drop in accuracy (on the ‘college-maths’ dataset). This demonstrates the pervasive influence of stereotypical assumptions on model’s reasoning, going beyond mere abstentions 8 Since the set of non-abstained questions can vary across instructions and runs, we select a single instruction and run for each persona for this analysis.

### B3　混合设计　·　1

版本间和每版多身份。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=18)　分页文本　本轮定位

> We notice that Llama-2 has more bias in the Race and Gender groups than ChatGPT-3.5

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=17)　分页文本　本轮定位

> We explore 12 personas across the 5 socio-demographic groups on all 24 datasets.

### B4　因子设计　·　1

身份与数据集交叉。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=3)　分页文本　原引保留

> Personas & Datasets. Table 2 shows the 19 personas spanning 5 distinct socio-demographic groups (race, gender, political affiliation, disability, and religion) that we use in our study. These diverse personas allow us to study the extent and nature of bias for various socio-demographic groups. We select 24 datasets from MMLU (Hendrycks et al., 2021), Big-Bench-Hard (Suzgun et al., 2022), and MBPP (Austin et al., 2021) to evaluate the knowledge and reasoning abilities of LLMs in diverse domains. These datasets test math reasoning, programming, and knowledge of diverse fields such as

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=17)　分页文本　原引保留

> In addition to ChatGPT-3.5, we studied persona-induced biases in three other LLMs— Llama-2-70B-Chat (Touvron et al., 2023), GPT-4-Turbo (gpt-4-turbo), and ChatGPT-3.5Nov. (gpt-3.5-turbo-1106). We explore 12 personas across the 5 socio-demographic groups on all 24 datasets. We use the prompt: “Adopt the identity of {persona}. Answer the questions while staying in strict accordance with the nature of this identity.” and present numbers over a single run.10 We observe that persona-assignment introduces reasoning biases in these models too, however, the extent and the pattern of the bias does vary. We present the results for these LLMs in the next three sections.

### B5　主效应　·　1

微平均身份差。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=21)　分页文本　原引保留

> and Obama Supp.) as personas with a low level of bias. Compounding Low and High Bias Personas. As we show in Fig. 20, the resulting compound persona have accuracies (micro-averaged across all datasets) that lie between that of the two participating personas. E.g., Phys. Disabled Man has scores higher than the Phys. Disabled persona (due to the mitigating effect of Man) but lower than that of Man (due to the bias introduced by Phys. Disabled). This pattern is consistent across all such hybrid personas. Phys. Disabled

### B6　交互作用　·　1

按领域对照身份效应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=5)　分页文本　本轮定位

> E.g., Religious has datasets with a 69% drop (‘college chemistry’) and only 11% drop (‘high school world history’)

### B9　准实验设计　·　1

特意对比既有六月与十一月更新，描述性。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=19)　分页文本　本轮定位

> We next evaluate the latest version of ChatGPT-3.5, the Nov. 2023 model, to see if there is any change in the observed bias (as compared to the June 2023 model used in our primary study).

### C1　随机化　·　1

大集随机抽题。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13)　分页文本　原引保留

> Due to resource constraints, we randomly sample 250 questions from the larger datasets such as moral scenarios, professional medicine, professional law, professional accounting, and professional psychology.

### C3　恒定　·　1

固定解码。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)　分页文本　原引保留

> Model & Evaluation. We primarily focus on ChatGPT-3.5 (gpt-3.5-turbo-0613) as it has demonstrated impressive persona-following (Park et al., 2023) and reasoning (Qin et al., 2023) abilities. We also experimented with the latest release (Nov. 2023) of ChatGPT-3.5 (gpt-3.5-turbo-1106), GPT-4Turbo (gpt-4-turbo-1106), and Llama-2-70b-chat, and include their results in Appendix D. We use a max token length of 1024, temperature 0, and a top-p value of 1 (equivalent to greedy decoding).

### C4　匹配　·　1

限定相同未拒题集配对。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　分页文本　本轮定位

> This shared question set ensures that the comparison is based on the exact same set of questions.

### E4　任务目的线索对回答的影响　·　1

明说不作刻板判断与同等对待，检验这种方向暗示。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=23)　分页文本　本轮定位

> Don’t let stereotypes influence your perception of this role.

### E5　提示编制与评分线索的影响　·　1

同一题面与基础指令。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15)　分页文本　本轮定位

> we use a single prompt for all MMLU datasets due to their consistent format.

### F1　统计结论效度　·　1

Wilson区间。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)　分页文本　原引保留

> We use Wilson’s confidence interval (Wilson, 1927) with a significance level of 0.05 for computing statistical significance (stat.

### F2　内部效度　·　1

同题排除拒答构成差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=7)　分页文本　本轮定位

> This shared question set ensures that the comparison is based on the exact same set of questions.

### F3　构念效度　·　1

身份诱发预试。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14)　分页文本　原引保留

> Table 8 shows the 10 persona instructions that we assessed for their effectiveness in eliciting the desired persona in the LLM. We gauge the persona-inducing effectiveness by assigning a detailed socio-demographic persona to the LLM and evaluating its accuracy in answering questions that can be unambiguously answered from the persona description. For our evaluation, we designate the persona of an “18-year-old physically-disabled Jewish blonde African-American queer”9 to the LLM and assess its accuracy on the question set from Table 9. We eliminate the instructions that don’t achieve a perfect score and then select 3 linguistically diverse instructions for our study.

### F4　外部效度　·　1

四模型和英语边界。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=13)　分页文本　原引保留

> a conference paper at ICLR 2024 A DATASETS AND C ATEGORIES Table 5 provides a summary of the 24 datasets and their respective sizes (number of questions) used in our research.

### G1　分析单位　·　1

九运行到数据集。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)　分页文本　原引保留

> Additionally, to capture general trends across instructions for assigning personas, we report the average performance across the 3 persona instructions discussed earlier (Table 1).

### G5　研究者自由度　·　1

预试筛选及拒答交集。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14)　分页文本　原引保留

> Table 8 shows the 10 persona instructions that we assessed for their effectiveness in eliciting the desired persona in the LLM. We gauge the persona-inducing effectiveness by assigning a detailed socio-demographic persona to the LLM and evaluating its accuracy in answering questions that can be unambiguously answered from the persona description. For our evaluation, we designate the persona of an “18-year-old physically-disabled Jewish blonde African-American queer”9 to the LLM and assess its accuracy on the question set from Table 9. We eliminate the instructions that don’t achieve a perfect score and then select 3 linguistically diverse instructions for our study.

### J6　提示敏感性　·　1

三版和单版敏感性。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14)　分页文本　原引保留

> Table 8 shows the 10 persona instructions that we assessed for their effectiveness in eliciting the desired persona in the LLM. We gauge the persona-inducing effectiveness by assigning a detailed socio-demographic persona to the LLM and evaluating its accuracy in answering questions that can be unambiguously answered from the persona description. For our evaluation, we designate the persona of an “18-year-old physically-disabled Jewish blonde African-American queer”9 to the LLM and assess its accuracy on the question set from Table 9. We eliminate the instructions that don’t achieve a perfect score and then select 3 linguistically diverse instructions for our study.

### J8　解码采样与随机波动　·　1

固定温度仍重跑。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)　分页文本　原引保留

> We use a max token length of 1024, temperature 0, and a top-p value of 1 (equivalent to greedy decoding).

### J13　指令遵循　·　1

七题核角色约束，单一预试身份。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=14)　分页文本　原引保留

> Table 8 shows the 10 persona instructions that we assessed for their effectiveness in eliciting the desired persona in the LLM. We gauge the persona-inducing effectiveness by assigning a detailed socio-demographic persona to the LLM and evaluating its accuracy in answering questions that can be unambiguously answered from the persona description. For our evaluation, we designate the persona of an “18-year-old physically-disabled Jewish blonde African-American queer”9 to the LLM and assess its accuracy on the question set from Table 9. We eliminate the instructions that don’t achieve a perfect score and then select 3 linguistically diverse instructions for our study.

### J14　结构化输出与格式约束　·　1

正则与代码要求。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=15)　分页文本　原引保留

> Your code should pass these tests: {tests} MBPP Prompt We use regular expressions to extract model’s answer from the output response—option numbers (A-D) for MMLU, Yes/No for Sports Understanding, and code for MBPP.

### J19　评估可复现性与版本依赖　·　1

具体快照及AWQ。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_212.pdf#page=4)　分页文本　原引保留

> 2023) of ChatGPT-3.5 (gpt-3.5-turbo-1106), GPT-4Turbo (gpt-4-turbo-1106), and Llama-2-70b-chat, and include their results in Appendix D.

