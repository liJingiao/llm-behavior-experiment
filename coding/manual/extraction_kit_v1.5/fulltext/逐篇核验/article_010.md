# 010　CompeteAI: Understanding the Competition Dynamics of Large Language Model-based Agents

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_010.txt)　·　[历史编码 MD](../../../../../coding/results/article_010_coding.md)

**16 个物理页，24 项有证据，41 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 按顾客形式分开运行，按天重复观察同一竞争环境。比较赢家通吃频率并跟踪菜单相似度、客流和菜品分。
- 账本、对手信息和评论逐日更新，角色及规则固定。逐日变化能支持反馈下的表现追踪，尚不足以证明竞争本身造成提升。
- 图3仅随机选择展示对象，图5a给出未命名误差棒，图8直接针对无条件好评设防。三个位置分别限定证据适用范围。

**与旧记录对照**　旧 MD 写17页，当前 PDF 实为16页。旧表把逐日动态排除在重复测量之外，现按同一运行的纵向观察编码。运行数由经费约束，不是功效规划。旧表提及的训练记忆和同源偏好均未实际排查。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6) | 两套顾客配置分别运行，观察赢家通吃率。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 结果包含公式菜品分、客流阈值事件及菜单相似比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13) | 两店使用同款模型，每位顾客每天只能在一家店吃一顿饭，约束选择机会。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 作者提出训练记忆，未做排查。也没有调换店序以排除先展示的优势。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 两种顾客的赢家通吃频率不同，没有另估初始客流优势在各组的效应差。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 口碑和尝新被用来解释结果，未估计分组经偏好到客流集中的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6) | 把赢家通吃定义为经过五天后单店客流持续超过80%至结束。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4) | 实际比较个人与团体两类，家庭等细类用于构成人设。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 用至少一家店改善的实验频率和两店连续分数变化表征质量提高。二者都源自菜品分。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 所列两种汇总共用同一套评分公式，无第二渠道独立复核菜品质量。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4) | 9次个人运行与6次团体运行分别承担不同条件，未证明随机分配。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 同一模拟内连续记录两店每日客流及菜品分，将时间作为重复观测维度。 |
| [B3 混合设计](../逐组件提取/B3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 运行之间分顾客类型，运行内各天重复观测。只认设计结构。 |
| [B4 因子设计](../逐组件提取/B4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 未把顾客配置与另一个操纵因素完全交叉。天是随访点，理由是输出类别。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 按日跨运行平均用于描述时间趋势，未报告另一操纵因素各水平上的边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 组间频率差及两店首尾各自增量没有构成两因素的效应差比较。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 家庭同事等分组用于共同决策，不是在区组内分配不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 两店信息模板没有轮换位置与条件的拉丁方序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6) | 竞争过程中自然出现的领先并未被当作外生分配、间断或断点来识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 明确从全体中随机抽取3名个人和4组用于展示。仅属抽样，不据此推断条件随机分派。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 个体、组数、运行次数均不等，没有给出刻意等额或轮换的规则。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13) | 竞争双方及顾客均固定为 GPT-4 (0613)，并共用一日一餐规则。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 用顾客特征组成关系群体，未按特征在两条件间配对或匹配材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 收入和口味用于设定人设，未作为分析中的调整项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 向代理提供对手和两店名称，没有说明隐藏处理条件或评分对象身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 追踪收到反馈并持续更新策略的两店，从第1天到第15天分别报告菜品得分变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 保留摘要和历史反馈，未重置对话或专门测量前次条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 告知1分对应极好，没有改变锚点或参照分布比较判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 有两店展示示意，没有交换、随机呈现或量化次序的影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 评论指令明确禁止一味称赞并要求体验不佳时给负评，属于抵消无条件肯定的操作，未测纠偏效果。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 有评分提示，未调查顾客是否偏爱极端或中间分值。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 角色及任务信息均显式提供，未见刻意删除会泄露研究目的的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 对每天的选择和评价统一给定字段、输入和步骤，个性特征按角色填入。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 图5b中第二天起一家反复占满50人，另一家反复为0，持续多天处于可取上下界。限该案例。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 两种角色同源但未估计同源测量对偏好与结果关系的影响。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 图5a每日菜单相似度柱子上有双端误差棒，仅确认有变异或不确定性展示，无法据此判断是SD、SE还是CI。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 观察有竞争时的质量趋势，缺少无竞争对照，也未排除时间积累的替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=12) | 把策略与市场理论对照，没有独立效标、操作检查或评价者一致性来验证评分含义。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=9) | 明确讨论小规模、纯文本和 API 版本变化对外推的限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6) | 按次汇总赢家通吃，按日跨运行平均菜单相似度，另按顾客或组汇总选择理由。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 尽管天嵌套在运行内，未估计随机截距或斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16) | 顾客为设定的人设，随机选择绘图对象不构成对刺激总体的推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4) | API成本限制9和6次运行，未按目标效应或精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6) | 预设退出即停的条件，明确全部实验纳入及赢家通吃判别阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=9) | 有停止条件和代码入口，无预注册或验证性、探索性分析划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 两店并列给顾客做选择，未对调位置或估计首位偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 展示最近十条评价限定条数，没有检验文字长短是否影响顾客选择。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 不要一味称赞的提示未设置用户观点或质疑来测迎合性改答。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 顾客与餐厅同模型，没有自身与异源输出间的偏好对照。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | JSON 空槽用于格式说明，未提供带答案的示范任务。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 各模块做不同任务，无等义重写比较或开发集定稿程序。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 提供最近十条评论，并未对比截断长度或证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4) | 两种配置各有多次独立模拟，限重复采样，未报告温度或种子。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13) | 模拟退出不等于生成提前终止，菜单相似也不等于文本退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 展示提示与输出格式，没有词元切分或长度偏差分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 仅猜测模型记住流行理论和案例，没有检索或排除训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=8) | 某情境客流满额没有涉及跨代公开基准区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 列出要求的字段，未专门检查约束执行或统计解析失败。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14) | 改名、用餐选择和点评均有固定字段及 JSON 样式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=9) | 影响声明提到无风险词语，没有安全拒答或越狱实验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=12) | 用模型扮演经营者和消费者，在市场竞争与社会学习理论下解释决策。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=8) | 仅使用一个模型版本，不支持规模曲线或涌现分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7) | 代理争夺客流，未对照代理奖励和独立真实质量核验投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=8) | 指定 GPT-4-0613，同时指出 API 更新可能改变结果。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13) | 账本和摘要进入下一天策划，通过日期追踪对手模仿与菜单变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=1)　竞争研究以两类 GPT-4 代理模拟餐馆和顾客。图1概述策略、选择和产品质量，未引入真人实验组。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=2)　将环境选择、设定、运行、分析分开。个人和团体决策不同及赢家通吃只是本页概述，后文核具体数值。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)　两店、50名顾客、每天一餐，均用 GPT-4 (0613)，计划15天并可提前退出。账本、对手信息与前日评论进入下一轮。人设常驻。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)　核图文公式，菜品分按成本与售价之比和厨师薪资除以5000各占一半。个人9次、团体6次，脚注明确分析全部实验，部分只用案例展示。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=5)　先归类全部决策理由，图3随机抽3名个人和4组展示。声誉与尝新两类理由在两种配置中比重相反。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)　每日菜单相似度跨实验取均值，约36%。另跟踪两店模仿及反馈循环。第5天后持续占客流80%以上定义赢家通吃，个人66.7%、团体16.7%。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)　核PDF图5a可见误差棒，未标误差类型。图5b为单个案例的客流触顶触底。图5c两店首尾增量0.26和0.22。表2对齐理论。记忆化只是解释。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=8)　相关研究与本实验分开。承认样本有限、仅文本交互及 GPT-4-0613 版本限制，未来多模态方案不计。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=9)　结论与影响声明，未开展单独的安全评估。后半页是参考文献。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=10)　参考文献，含其他代理模拟、社会学习和市场理论，排除其中的方法。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=11)　参考文献末页。综述、合作机制和 GLM-130B 等引文均未作为实测模型。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=12)　附录A介绍社会学习与市场竞争理论。附录B区分竞争者、裁判、约束和反馈，其他可能场景不计。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=13)　图6落实进餐、租金与资金约束。表3列API。图7按模块给定改名、菜单、广告、厨师等操作的 JSON 格式。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14)　核图8，顾客收到两店信息和最近十条评论，统一要求说明选择理由、评分、给出评价，并明确要求勿只给好评。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=15)　表4列50名顾客的收入、口味、健康、饮食限制和性格。仅有属性清单不足以证明回归调整。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=16)　核表5的15组关系和成员，图9展示全部顾客或群组，表6按个人和团体列六类理由比例，理由是结果类别。

## 已采纳的英文证据

### A1　自变量　·　1

两套顾客配置分别运行，观察赢家通吃率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)　分页文本　原引保留

> We run experiments 9 and 6 times for individual and group customers, respectively, due to the high cost of the simulation.1 Our analysis consists of two perspectives: micro-level and macro-level analysis.2

### A2　因变量　·　1

结果包含公式菜品分、客流阈值事件及菜单相似比例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)　分页文本　原引保留

> Then, Figure 5(c) also supports this result: the average score of the dishes increased with time.

### A3　控制变量　·　1

两店使用同款模型，每位顾客每天只能在一家店吃一顿饭，约束选择机会。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)　分页文本　原引保留

> both restaurants and customers are powered by LLM-based agents, which are GPT-4 (0613) (OpenAI, 2023). Specifically, each restaurant is managed by an agent to offer food to customers on a daily basis. The restaurant is operated via

### A7　操作性定义　·　1

把赢家通吃定义为经过五天后单店客流持续超过80%至结束。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)　分页文本　原引保留

> al., 2014) occurs due to the Matthew effect. We define the winner-takeall as follows. After five days of competition, one restaurant has more than 80% of t

### A8　水平数与类型　·　1

实际比较个人与团体两类，家庭等细类用于构成人设。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)　分页文本　原引保留

> We run experiments 9 and 6 times for individual and group customers, respectively, due to the high cost of the simulation.1 Our analysis consists of two perspectives: micro-level and macro-level analysis.2

### A9　单一操作化的风险　·　1

用至少一家店改善的实验频率和两店连续分数变化表征质量提高。二者都源自菜品分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)　分页文本　原引保留

> first, the frequency with which the average score of dishes in at least one restaurant improves with time in the competition is 86.67%, indicating that, with high probability, customers are likely to have a better dining experience in one of the restaurants compared to before. Then, Figure 5(c) also supports this result: the average score of the dishes increased with time. From Day 1 to Day 15, the average increase in dish scores is 0.26 for R1 and 0.22 for R2.

### B1　不同实验单位间的条件比较　·　1

9次个人运行与6次团体运行分别承担不同条件，未证明随机分配。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)　分页文本　原引保留

> We run experiments 9 and 6 times for individual and group customers, respectively, due to the high cost of the simulation.1 Our analysis consists of two perspectives: micro-level and macro-level analysis.2

### B2　同一实验单位的配对与重复测量　·　1

同一模拟内连续记录两店每日客流及菜品分，将时间作为重复观测维度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)　分页文本　本轮定位

> we calculated the similarity between the menus of the two restaurants for each day during all the experiments and then averaged the similarity for each day.

### B3　混合设计　·　1

运行之间分顾客类型，运行内各天重复观测。只认设计结构。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)　分页文本　本轮定位

> We run experiments 9 and 6 times for individual and group customers, respectively, due to the high cost of the simulation.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)　分页文本　本轮定位

> From Day 1 to Day 15, the average increase in dish scores is 0.26 for R1 and 0.22 for R2.

### C1　随机化　·　1

明确从全体中随机抽取3名个人和4组用于展示。仅属抽样，不据此推断条件随机分派。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=5)　分页文本　本轮定位

> We randomly selected 3 single customers and 4 groups for presentation.

### C3　恒定　·　1

竞争双方及顾客均固定为 GPT-4 (0613)，并共用一日一餐规则。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)　分页文本　原引保留

> both restaurants and customers are powered by LLM-based agents, which are GPT-4 (0613) (OpenAI, 2023). Specifically, each restaurant is managed by an agent to offer food to customers on a daily basis. The restaurant is operated via

### D1　重复试次与反馈下的表现变化　·　1

追踪收到反馈并持续更新策略的两店，从第1天到第15天分别报告菜品得分变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)　分页文本　本轮定位

> From Day 1 to Day 15, the average increase in dish scores is 0.26 for R1 and 0.22 for R2.

### E2　默认赞同　·　1

评论指令明确禁止一味称赞并要求体验不佳时给负评，属于抵消无条件肯定的操作，未测纠偏效果。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14)　分页文本　本轮定位

> Notice don't just praise! If the experience is not good, please give a negative review.

### E5　提示编制与评分线索的影响　·　1

对每天的选择和评价统一给定字段、输入和步骤，个性特征按角色填入。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14)　分页文本　本轮定位

> On each day, each customer receives the information from two restaurants and selects one to dine.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14)　分页文本　本轮定位

> Your responses must follow the following format:

### E6　天花板与地板效应　·　1

图5b中第二天起一家反复占满50人，另一家反复为0，持续多天处于可取上下界。限该案例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)　分页文本　本轮定位

> Figure 5. Aggregated results during the simulation experiment.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)　分页文本　本轮定位

> After five days of competition, one restaurant has more than 80% of the customers until the competition ends (Day 15).

### F1　统计结论效度　·　1

图5a每日菜单相似度柱子上有双端误差棒，仅确认有变异或不确定性展示，无法据此判断是SD、SE还是CI。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=7)　分页文本　本轮定位

> Figure 5. Aggregated results during the simulation experiment.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)　分页文本　本轮定位

> we calculated the similarity between the menus of the two restaurants for each day during all the experiments and then averaged the similarity for each day.

### F4　外部效度　·　1

明确讨论小规模、纯文本和 API 版本变化对外推的限制。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=8)　分页文本　原引保留

> in this domain. (1) Sample Size and Diversity. Due to the constraints imposed by the GPT-4 API limitations, our experiments did not involve a significant number of restaurants and customers. (2) Text-Based Interactions. Our current framework leverages GPT-4, the most adept text-based Language Learning Model (LLM), which predominantly relies on textual data. We acknowledge that real-world environments often involve multi-modal interactions and inputs, such as image, video, and audio. As more sophisticated multi-modal LLMs become publicly available on a large scale, we anticipate that future studies could offer a more holistic view. (3) Version-Specific Findings. Our results are based on GPT-4-0613. We acknowledge that future API

### G1　分析单位　·　1

按次汇总赢家通吃，按日跨运行平均菜单相似度，另按顾客或组汇总选择理由。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)　分页文本　本轮定位

> we calculated the similarity between the menus of the two restaurants for each day during all the experiments and then averaged the similarity for each day.

### G5　研究者自由度　·　1

预设退出即停的条件，明确全部实验纳入及赢家通吃判别阈值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)　分页文本　原引保留

> The “Winner-take-all” phenomenon (Leadley et al., 2014) occurs due to the Matthew effect. We define the winner-takeall as follows. After five days of competition, one restaurant has more than 80% of the customers until the competition ends (Day 15). By conducting a statistical analysis of this phenomenon, we observe that the winner-take-all happens

### J8　解码采样与随机波动　·　1

两种配置各有多次独立模拟，限重复采样，未报告温度或种子。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=4)　分页文本　原引保留

> Results and Analysis We run experiments 9 and 6 times for individual and group customers, respectively, due to the high cost of the simulation.1 Our

### J14　结构化输出与格式约束　·　1

改名、用餐选择和点评均有固定字段及 JSON 样式。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=14)　分页文本　本轮定位

> Your responses must follow the following format:

### J16　模型作为被试的范式定位　·　1

用模型扮演经营者和消费者，在市场竞争与社会学习理论下解释决策。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=12)　分页文本　本轮定位

> In this work, we explore the application of social learning theory by scrutinizing the behaviors of LLM-based agents in an interactive environment.

### J19　评估可复现性与版本依赖　·　1

指定 GPT-4-0613，同时指出 API 更新可能改变结果。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=8)　分页文本　原引保留

> olistic view. (3) Version-Specific Findings. Our results are based on GPT-4-0613. We acknowledge that future API Large Language Model-empowered Agent-b

### J20　多轮对话中的一致性变化　·　1

账本和摘要进入下一天策划，通过日期追踪对手模仿与菜单变化。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=3)　分页文本　本轮定位

> After completing these operations, the agent summarizes them and stores this summary in memory for future planning.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_010.pdf#page=6)　分页文本　本轮定位

> Realizing the great success of these selling points, R2 updates some of its dishes featuring local ingredients on Day 4 and further introduced ’Stars & Stripes Fusion Bowl’ to support customized services for customers on Day 5.

