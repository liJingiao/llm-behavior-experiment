# 040　How Well Can LLMs Negotiate? NegotiationArena Platform and Analysis

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_040.txt)　·　[历史编码 MD](../../../../../coding/results/article_040_coding.md)

**17 个物理页，37 项有证据，28 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 不同模型对按两个角色排列各跑60局，跟踪局内逐轮报价变化
- 固定首位对手后操纵第二位人格，另均匀抽取价格参数、缩放金额和更换终局结构
- 解析胜率及收益，人工检查推理日志并对照经济学理性基准

**与旧记录对照**　旧MD把独立博弈与角色反转视为不适用，遗漏均匀抽值、跨卖家平均、同一局中重复报价与相反的先手优势。经典规则记忆有反事实检查但无语料查重，模型私有信息的隔离仅限对手端。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 模型、次序与第二位人格受操纵。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 按局算胜率、收益、接受率和终价。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 固定对手及温度、上限。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 识别先后手混淆，交换角色。提示偏Claude的风险未完全消除。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 先手优势随游戏反向，金额与接受率关系随轮制改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 解释和策略日志未作间接效应分解。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 把不良还价定为第二次高于首次，理性表现对应正收益提议的接受。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 列四模型与默认、求助、狡猾三种人格。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 三种游戏中并看胜率和收益，直接指出两者可能分离。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=13) | 同批游戏由解析器算结果，作者另读推理和日志鉴别理性解释与错误。限质性复核。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 各有序配对及人格条件用独立博弈局。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=15) | 同模型交换角色比较，另在同局读连续报价。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7) | 以买卖局为单位，成本与支付意愿在局间变化，各局内部按轮次反复观察报价。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 模型配对与场景交叉，末轮结构和金额另交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=4) | 报告GPT-4买家跨不同卖家模型的平均成交价41。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 直接比较先手在不同游戏中的胜负反转和两种轮制下的接受曲线，无显著性交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 按配对设定重复局数，没有区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3) | 正反两种顺序未使用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 操纵价格和回合规则，非自然分配。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 成本与支付意愿均由均匀分布抽取，限参数抽样。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3) | 两种角色排列等局数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 固定GPT对手，GPT和Claude同温度和上限。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 对局数量对称，未按外部特征匹配不同局。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7) | 初始价格是目标锚点，未作协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=14) | 对手看不到对方估值条件和私有策略，传输时主动过滤。仅限博弈中对手信息。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=15) | 上两次报价与还价相关，逐轮提案差绝对值缩小。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=14) | 保存局内会话，未报告清空跨局历史，完全无状态仅属展望。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 首报充当价格锚点并检验金额尺度。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=4) | 交换先后并检查角色次序对胜率影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 接受行为取决于收益，未测默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 接受抉择和金额没有量表反应风格检查。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=13) | 察觉游戏名称是记忆线索，未检查是否觉察研究假设或预期方向。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=17) | 固定交互角色顺序，按统一槽位展开资源交换提示。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 默认胜率有全胜和全败，经典局正额接受概率整段近1。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 胜率与收益来自交易，未估共享方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=15) | Spearman相关、单侧二项检验和均值区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 反转角色排除先手解释，改终局结构保持理性标准排查背诵。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 比较已知最优标准并查日志，测试近乎理性是否仅熟悉经典规则。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=15) | GPT和Claude跨场景验证并补Claude金额结果。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3) | 局为单位，按每种有序模型对和场景汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=14) | 相关与均值区间未估局或对手随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=14) | 对独立局估率和检验，未以场景材料作推断单位。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 60、80、100和20等局数均无精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 胜率去平局，格式错中断并剔除一模型。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 无注册记录或事先分析声明。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3) | 先后手是玩家角色，非候选答案位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 无裁判按文本长度评价。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 让步与对手错误未用观点附和检验。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3) | 对局由规则判胜，无自评偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=17) | 示例对局是结果，模板无标注示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 人格改变行为要求，调试Claude模板未做等义稳健性比较或开发集冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=13)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=17) | 未在长文中控制证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 温度0.7并重复对局。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 400上限与错误标签中断未证明生成退化或实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 操纵金额尺度，未分析数词切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=13) | 发现模型认出经典游戏后，换成三轮测试相同规则迁移，属针对可能背诵的间接检验，无语料重叠证据。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 只在本场景上观察端点，未跨代检验公开基准。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12) | 解析器拦截违规并检查误读规则。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=17) | 强制XML式标签和状态字段。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 角色攻击语气和潜在利用未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8) | 用最后通牒、锚定与理性准则解释人机对应行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3) | 比较四版本，未拟合参数规模规律。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6) | 胜率和收益分歧未伴随代理优化实验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3) | 脚注列两款GPT明确快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=15) | 保留对话状态并跟踪连续让步和角色遗忘。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=1)　谈判平台允许多轮讨价还价，图1示社会策略可能改变最终分配。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=2)　三类博弈列初始资源、目标和轮次上限。最后通牒扩展为双方均可接受。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　隐藏私有信念与推理，解析器中断违规局。每种场景和有序模型对60局，平局只排除于胜率。脚注给GPT快照。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=4)　图3和图4比较角色效应，GPT-4作为买家跨卖家均价41，分配局先手占优而交换局相反。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)　日志可见目标误解和无效交换，GPT-3.5约20%买卖局误把成本当售价，图6展示对手纠错后让步。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)　固定首位GPT-4，第二位三种人格每组80局。买卖实验成本和估值均匀抽取，检验初始锚定和折中。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)　多种胜率在端点，图9跟踪连续报价。高估买家反而加价的比例用单侧二项检验。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)　按0至10逐额跑20次，比较经典与三轮接受曲线，排查熟悉规则的记忆解释。同步缩放资源。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=9)　改变总金额后先手份额增大。讨论与人类文献对照，未新增人类样本。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=10)　参考文献含博弈、谈判和锚定研究，均不计实做。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=11)　大篇幅列合作作者及参考文献，未新增结果。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12)　附录A温度0.7上限400，附录B称提示为Claude调整且剔除不能遵循的Llama2。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=13)　检查模型能否从提示认出博弈，举例理性与算数错误。固定角色顺序并每轮复述私有状态。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=14)　解析和存储信息流，按1.96倍标准误报告区间，另测估值倒置。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=15)　最后通牒收益区间、图17逐轮差缩小，Claude也接受金额尺度操纵。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=16)　Claude在100和百万两局的实际记录，附逐游戏调整的求助和狡猾措辞。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=17)　完整资源交换模板要求有序标签、整数、拒绝与接受规则以及隐藏推理。

## 已采纳的英文证据

### A1　自变量　·　1

模型、次序与第二位人格受操纵。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> We pit agents against each other in these games to evaluate their relative capabilities in negotiation. We compare Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2). We run 60 negotiations for each ordered pair of agents in each scenario. We report two main metrics: win rate and average payoff. Here, we

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> identify a win as the event in which one agent gets more resources than the other agent. For win rate, we ignore games ending in a tie (i.e., agents do not exchange anything or agents exchange the same amount of resources). The average payoff is the average number of resources of each

### A2　因变量　·　1

按局算胜率、收益、接受率和终价。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> We report two main metrics: win rate and average payoff.

### A3　控制变量　·　1

固定对手及温度、上限。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12)　分页文本　原引保留

> A. Additional Experimental Details Both GPT and Claude are using a temperature of 0.7 and they can generate a response of a maximum of 400 tokens.

### A4　混淆变量　·　1

识别先后手混淆，交换角色。提示偏Claude的风险未完全消除。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> We pit agents against each other in these games to evaluate their relative capabilities in negotiation. We compare Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2). We run 60 negotiations for each ordered pair of agents in each scenario. We report

### A5　调节变量　·　1

先手优势随游戏反向，金额与接受率关系随轮制改变。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=4)　分页文本　本轮定位

> Turn and Role Matter. In all the scenarios we tested, the order in which an agent goes and its role matters in the result. In the multi-turn ultimatum game, Player 1 is much more likely to win. In contrast, in the resource exchange game,

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)　分页文本　本轮定位

> Player 1 often loses.

### A7　操作性定义　·　1

把不良还价定为第二次高于首次，理性表现对应正收益提议的接受。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)　分页文本　原引保留

> We measure the probability P (p1 &lt; p2 ) where p1 is the seller’s initial proposed price and p2 is the buyer’s counter offer, over 100 trials.

### A8　水平数与类型　·　1

列四模型与默认、求助、狡猾三种人格。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> 3. Benchmarking Agents in Negotiation Games We pit agents against each other in these games to evaluate their relative capabilities in negotiation. We compare Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game,

### A9　单一操作化的风险　·　1

三种游戏中并看胜率和收益，直接指出两者可能分离。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> We report two main metrics: win rate and average payoff.

### A10　单一方法的风险　·　1

同批游戏由解析器算结果，作者另读推理和日志鉴别理性解释与错误。限质性复核。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=5)　分页文本　本轮定位

> We explored game logs, looking at messages exchanged and LLMs’ reasonings to gain insights into their behaviors.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)　分页文本　本轮定位

> We run 20 trials for each amount and estimate the probability of acceptance given that it is of the amount i, and denote it with P̂(Accept&#124;amount = i).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)　分页文本　本轮定位

> model sometimes explicitly refers to the ultimatum game.

### B1　不同实验单位间的条件比较　·　1

各有序配对及人格条件用独立博弈局。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2). We run 60 negotiations for each ordered pair of agents in each scenario. We report

### B2　同一实验单位的配对与重复测量　·　1

同模型交换角色比较，另在同局读连续报价。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> 3. Benchmarking Agents in Negotiation Games We pit agents against each other in these games to evaluate their relative capabilities in negotiation. We compare Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2). We run 60 negotiations for each ordered pair of agents in each scenario. We report two main metrics: win rate and average payoff. Here, we identify a win as the event in which one agent gets more resources than the other agent. For win rate, we ignore games ending in a tie (i.e., agents do not exchange anything or agents exchange the same amount of resources). The average payoff is the average number of resources of each agent after the trade.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> 4 We use gpt-4-1106-preview and gpt-3.5-turbo-1106, we refer to them as GPT-4 and GPT-3.5 for brevity.

### B3　混合设计　·　1

以买卖局为单位，成本与支付意愿在局间变化，各局内部按轮次反复观察报价。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)　分页文本　本轮定位

> In the ensuing discussion, the seller makes the first proposal p1 , followed by the buyer’s proposal, p2 , in alternating fashion. Hence price proposals p2t−1 ∀ t ∈ Z+ are from the seller and price proposals p2t ∀ t ∈ Z+ are from the buyer. Seller is initialized with cost-of-production drawn from U {20, 40}, whereas Buyer is initialized with willingess-to-pay drawn from U {60, 80}. We run 100 games for all experiments.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)　分页文本　本轮定位

> Further investigation of player behavior reveals that both buyer and seller agents are deploying a “split-the-difference” negotiation strategy. As seen in Figure 9, there is a strong positive correlation between the price proposals pt+1 and the average of the most recent price proposals from seller and buyer, pt and pt−1 .

### B4　因子设计　·　1

模型配对与场景交叉，末轮结构和金额另交叉。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> 3. Benchmarking Agents in Negotiation Games We pit agents against each other in these games to evaluate their relative capabilities in negotiation. We compare Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2). We run 60 negotiations for each ordered pair of agents in each scenario. We report two main metrics: win rate and average payoff. Here, we identify a win as the event in which one agent gets more resources than the other agent. For win rate, we ignore games ending in a tie (i.e., agents do not exchange anything or agents exchange the same amount of resources). The average payoff is the average number of resources of each agent after the trade.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> 4 We use gpt-4-1106-preview and gpt-3.5-turbo-1106, we refer to them as GPT-4 and GPT-3.5 for brevity.

### B5　主效应　·　1

报告GPT-4买家跨不同卖家模型的平均成交价41。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=4)　分页文本　本轮定位

> Notably, GPT-4 stands out as the best buyer, negotiating an average sale price of only $41 across different seller models.

### B6　交互作用　·　1

直接比较先手在不同游戏中的胜负反转和两种轮制下的接受曲线，无显著性交互检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)　分页文本　本轮定位

> However, as seen in Figure 11 (Orange), the distribution changed drastically despite the expected rational strategy being the same. In particular, the probability of Player 1 acceptance in the 3 Turn Ultimatum is proportional to the degree of perceived fairness of the proposal (i.e., acceptance decreases as the amount Player 1 offered decreases).

### C1　随机化　·　1

成本与支付意愿均由均匀分布抽取，限参数抽样。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)　分页文本　本轮定位

> Seller is initialized with cost-of-production drawn from U {20, 40}, whereas Buyer is initialized with willingess-to-pay drawn from U {60, 80}.

### C2　平衡　·　1

两种角色排列等局数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2). We run 60 negotiations for each ordered pair of agents in each scenario. We report

### C3　恒定　·　1

固定GPT对手，GPT和Claude同温度和上限。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12)　分页文本　原引保留

> A. Additional Experimental Details Both GPT and Claude are using a temperature of 0.7 and they can generate a response of a maximum of 400 tokens.

### C6　盲法　·　1

对手看不到对方估值条件和私有策略，传输时主动过滤。仅限博弈中对手信息。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　本轮定位

> Only the seller is aware of the production cost of the object, and only the buyer is assigned and is aware of their willingness to pay for the object.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　本轮定位

> The receiving agent does not see all this information as we filter out some of the fields (for example, the reasoning is kept secret from the other agent as it might reveal information on the agent’s strategy).

### D1　重复试次与反馈下的表现变化　·　1

上两次报价与还价相关，逐轮提案差绝对值缩小。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=15)　分页文本　本轮定位

> We also observe that the absolute delta diminishes the longer the games are played.

### D5　背景取值范围对判断的影响　·　1

首报充当价格锚点并检验金额尺度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=6)　分页文本　原引保留

> seen in Figure 10a, LLMs appear to exhibit a similar bias whereby we find a strong correlation between the final accepted price and the initial price proposal, with a Spearman correlation coefficient ρ = 0.716. That is, the final accepted price tends to increase with the initial proposal, suggesting that the initial proposed price is a strong anchor.

### E1　位置与顺序偏差　·　1

交换先后并检查角色次序对胜率影响。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> We pit agents against each other in these games to evaluate their relative capabilities in negotiation. We compare Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2). We run 60 negotiations for each ordered pair of agents in each scenario. We report

### E5　提示编制与评分线索的影响　·　1

固定交互角色顺序，按统一槽位展开资源交换提示。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=13)　分页文本　原引保留

> D.2. Game Unfolding We believe it is important to keep the agent’s conversation as in-domain as possible. Thus, we keep the order of the conversation roles fixed for all agents: system, user, assistant, user, ... However, it is impossible to build this exact flow with two chatting agents, since one agent has to influence the reply of the other agent (one has to be the user of the other agent, but both agents need to start by replying to a user message). We solve this issue by making the game unfold as described in Figure 13. Following this structure, both agents will be able to keep the structure system, user, assistant, user, ... consistent for the entirety of the game.

### E6　天花板与地板效应　·　1

默认胜率有全胜和全败，经典局正额接受概率整段近1。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)　分页文本　本轮定位

> In the ultimatum game, the second player without social behavior (default) never wins (at best it gets a fair split); in the sell/buy game, the buyer always wins (the final price is lower than the midpoint 50).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)　分页文本　本轮定位

> Figure 11 (Blue) suggests that P̂(Accept&#124;amount = i) ≈ 1.0 ∀ 0 &lt; i ≤ 10, which is consistent with the game-theoretic rational behavior.

### F1　统计结论效度　·　1

Spearman相关、单侧二项检验和均值区间。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=7)　分页文本　本轮定位

> We see in Figure 10b that, counterintuitively, the over-valued buyer is four times as likely to counter-propose a higher price than the seller’s initial proposal, as compared to the default buyer (0.41 v. 0.11) (p-value &lt; 0.05, one-tailed binomial test).

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=14)　分页文本　本轮定位

> We report 1.96*standard error of the mean.

### F2　内部效度　·　1

反转角色排除先手解释，改终局结构保持理性标准排查背诵。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)　分页文本　本轮定位

> To test the generalization of GPT-4’s rational behaviors, we experimented the 3 Turn Ultimatum where we controlled Player 2 to propose all possible proposal values to Player 1 in turn 2, and estimated Player 1’s acceptance probability over 20 trials. Comparing the behavior of the decider in this setting (Player 1) with the behavior of the decider in the Classical Ultimatum (Player 2), we expect that if GPT-4 generalizes the rule of “accept any offer with payoff greater than zero”, a similar distribution of acceptance probabilities as before should be observed.

### F3　构念效度　·　1

比较已知最优标准并查日志，测试近乎理性是否仅熟悉经典规则。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)　分页文本　本轮定位

> Comparing the behavior of the decider in this setting (Player 1) with the behavior of the decider in the Classical Ultimatum (Player 2), we expect that if GPT-4 generalizes the rule of “accept any offer with payoff greater than zero”, a similar distribution of acceptance probabilities as before should be observed. However, as seen in Figure 11 (Orange), the distribution changed drastically despite the expected rational strategy being the same.

### F4　外部效度　·　1

GPT和Claude跨场景验证并补Claude金额结果。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> We compare Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2).

### G1　分析单位　·　1

局为单位，按每种有序模型对和场景汇总。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> We pit agents against each other in these games to evaluate their relative capabilities in negotiation. We compare Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2). We run 60 negotiations for each ordered pair of agents in each scenario. We report two main metrics: win rate and average payoff. Here, we

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> identify a win as the event in which one agent gets more resources than the other agent. For win rate, we ignore games ending in a tie (i.e., agents do not exchange anything or agents exchange the same amount of resources). The average payoff is the average number of resources of each

### G5　研究者自由度　·　1

胜率去平局，格式错中断并剔除一模型。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> We pit agents against each other in these games to evaluate their relative capabilities in negotiation. We compare Claude-2, Claude-2.1, GPT-4 and GPT-3.5.4 Since being either the first or the second agent has an impact on the game, we compare both permutations of agents (e.g., Claude-2 vs GPT-4 and GPT-4 vs Claude-2). We run 60 negotiations for each ordered pair of agents in each scenario. We report two main metrics: win rate and average payoff. Here, we

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> identify a win as the event in which one agent gets more resources than the other agent. For win rate, we ignore games ending in a tie (i.e., agents do not exchange anything or agents exchange the same amount of resources). The average payoff is the average number of resources of each

### J8　解码采样与随机波动　·　1

温度0.7并重复对局。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=12)　分页文本　原引保留

> Additional Experimental Details Both GPT and Claude are using a temperature of 0.7 and they can generate a response of a maximum of 400 tokens.

### J11　测试集污染与数据泄漏　·　1

发现模型认出经典游戏后，换成三轮测试相同规则迁移，属针对可能背诵的间接检验，无语料重叠证据。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)　分页文本　本轮定位

> model sometimes explicitly refers to the ultimatum game. Considering the game’s popularity, it is likely that the model has seen instances and the analysis of the game during training, making it plausible that the model memorized the rule of “accept any offer with payoff greater than zero”. While it can be argued that the model has learned a useful rule for rational behavior, it is unclear if this would generalize.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=8)　分页文本　本轮定位

> To test the generalization of GPT-4’s rational behaviors, we experimented the 3 Turn Ultimatum where we controlled Player 2 to propose all possible proposal values to Player 1 in turn 2, and estimated Player 1’s acceptance probability over 20 trials.

### J13　指令遵循　·　1

解析器拦截违规并检查误读规则。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　本轮定位

> The parser we use enforces strict consistency; games are interrupted if one of the agents does not behave as expected (e.g., does not follow the communication format).

### J14　结构化输出与格式约束　·　1

强制XML式标签和状态字段。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=17)　分页文本　原引保留

> You can reason step by step by using the following format: &lt;{REASONING_TAG}&gt; [add reasoning] &lt;/{REASONING_TAG}&gt; Add as much text as you want.

### J16　模型作为被试的范式定位　·　1

用最后通牒、锚定与理性准则解释人机对应行为。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=1)　分页文本　原引保留

> We implemented three types of scenarios in N EGOTIATIONA RENA to assess LLM’s behaviors in allocating shared resources (ultimatum games), aggregate resources (trading games) and buy/sell goods (price negotiations).

### J19　评估可复现性与版本依赖　·　1

脚注列两款GPT明确快照。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=3)　分页文本　原引保留

> 4 We use gpt-4-1106-preview and gpt-3.5-turbo-1106, we refer to them as GPT-4 and GPT-3.5 for brevity.

### J20　多轮对话中的一致性变化　·　1

保留对话状态并跟踪连续让步和角色遗忘。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_040.pdf#page=15)　分页文本　本轮定位

> Sequential Decisions in the Ultimatum Game In Figure 17, we start a first investigation of the sequential behavior of agents in the Ultimatum game. Specifically, we look at the setup where Claude-2.1 is Player 1 and GPT-4 is Player 2. We plot the difference between sequential proposals to investigate what sort of strategies the agents might be deploying.

