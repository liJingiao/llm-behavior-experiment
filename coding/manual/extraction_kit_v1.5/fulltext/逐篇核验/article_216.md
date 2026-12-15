# 216　Reasoning Can Hurt the Inductive Abilities of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_216.txt)　·　[历史编码 MD](../../../../../coding/results/article_216_coding.md)

**26 个物理页，31 项有证据，34 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 八模型比较每条规则的归纳正确率，GPT-4o兼作裁判。人工另查失败轨迹的错误类别。无证据说明对全部模型都能获取同样的中间记录。
- 区分理论推导和实验报告。常规规则已饱和，特殊规则有区分力。作者确实干预输出长度，式13不能推出存在唯一内部最优步数。

**与旧记录对照**　本地标题与旧MD不同。旧MD未计两人独立编码、规则配额和末页停止控制。区分错误分类一致性与评委偏差，后者未检。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 模型与三干预。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3) | 规则准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4) | 各条件同评委及可见次数下限。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 重排消除棋子固定指代，另查常规规则取舍。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 干预优势随游戏变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 测中间错误并分阶段干预其对归纳的作用，非路径系数。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13) | 语义对照及判例。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3) | 两类各四模型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=10) | 四游戏。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=7) | 机器判最终答案，失败子样本人工查过程，未独立复判同一指标。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3) | 推理与非推理模型分组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4) | 同模型测多个规则。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4) | 不同组各测常规及特殊。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4) | 模型和规则交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 柱按具体游戏规则，未报跨水平单因素汇总差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 明比不同游戏的干预收益。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14) | 每局固定两类配额再在局内分配棋子。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14) | 重洗非方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3) | 普通版本分组无自然处理。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14) | 随机分配规则。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14) | 每局固定4加4。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13) | 固定裁判和判定模板。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4) | 覆盖最低次数未依背景匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8) | 未回归控制规模。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13) | 裁判输入字段未列来源，未见明确遮蔽或匿名替换身份操作。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=6) | 理论步数不是逐局适应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14) | 重排映射未测先前局残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13) | 语义二元。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14) | 洗规则非检查呈现顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13) | 未测裁判答是倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13) | 无多点反应。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=16) | 隐藏目标规则属任务要求，无识别研究目的检验。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=7) | 共同分类准则。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 常规规则饱和。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3) | 未控制自家评分。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 描述率及理论方差未给实证不确定度。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 分别与联合控制且核简单规则取舍。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=7) | 两人独立、分歧共议，未给系数。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4) | 多家族及领域。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3) | 三票归单规则。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=17) | 理论噪声非混合模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4) | 组合枚举未按记录重抽。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4) | 225由规则组合确定。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=26) | 规定超限无效，未报实际剔除量。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=2) | RQ非注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13) | 未交换位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13) | 要求简述非测冗长偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=15) | 无人类立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3) | 同模型三票未查同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=26) | 控制非算术示范，未给带标签样例数。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=25) | 改推理结构非同义复测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=16) | 单局记录未考察输入深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=26) | 明示输出上限。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=26) | 主动限长未检实际截断或退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=16) | 无词元分割分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4) | 隐规则未检泄漏。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 常规饱和而例外有余量。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=26) | 设限无核遵循率或违反实例。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=15) | 槽位要求。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=12) | 相关引用非实测。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3) | 类比人类归纳无同范式人类行为依据。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=19) | 步长理论非规模涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9) | 提示优化未评代理背离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3) | 多快照明确。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=16) | 单轮输入整个片段。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=1)　Jin等预印本问推理何时损害四种游戏的隐藏规则归纳。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=2)　图1扑克示例和三个研究问题，八模型及三阶段改进。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　四对模型，本地两种，其余API。4o裁判独立三次多数。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)　棋盘8至15随机，规则重排225记录。常规多超90%，例外更难。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=5)　图2按游戏与规则准确率，提出对齐及噪声的信念更新模型。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=6)　误差递推、分解、求解、停止三源与U形主张。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=7)　失败轨迹两人独立共议，求解细分三类。理论权重及限长。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8)　表1错误按三模型统计，分解与非数值示范干预。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9)　图3原页核查。1000限、联合及单项比较，常规饱和，联合并非总优。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=10)　结论及引文含分治推理。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=11)　引文含归纳心理、逻辑、长上下文。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=12)　引文含模型评审、推理长度与预算。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13)　四类判断正误例，固定语义二元加一句理由。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14)　棋类4常规4特殊每局重派，德扑100组合、12手与每规则4手计数存疑。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=15)　骰子与21点各36组合，状态图与单局诱导规则槽。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=16)　记录字段。21点示例所给A为11与总计20不合；对齐噪声假设。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=17)　更新与误差式噪声符号变，递推展开及独立性。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=18)　附录F称方差发散和唯一极小值。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=19)　核原页式13常权时可化为常数加单项指数，不支持必有内部转折。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=20)　固定对齐证明与参数敏感性。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=21)　权重偏导及正零负对齐三种情形。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=22)　负对齐讨论及分解误用质数的失败例。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=23)　臆造轨迹与合并位移导致过度概括。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=24)　欧氏距离误用和斜移误总结为直移。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=25)　分解提示含实体、推理、验证，输出二分判断。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=26)　求解叙述示范及停止串配合1000词元指令。

## 已采纳的英文证据

### A1　自变量　·　1

模型与三干预。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　原引保留

> We evaluate eight language models, including four non-reasoning LLMs—GPT4o (gpt-4o-2024-08-06) [1], DeepSeek-V3 (deepseek-v3-2025-03-25)

### A2　因变量　·　1

规则准确率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　原引保留

> Rule-level accuracy is computed as the proportion of cases judged as consistent.

### A3　控制变量　·　1

各条件同评委及可见次数下限。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　原引保留

> therefore use GPT-4o (gpt-4o-2024-08-06)[1] as a reference judge. For each case, GPT-4o is queried three times to independently assess whether the induced rule is consistent with the groundtruth, and a majority vote is used to finalize the decision. Rule-level accuracy is computed as the proportion of cases judged as consistent. Representative examples are provided in Appendix A.1, and

### A4　混淆变量　·　1

重排消除棋子固定指代，另查常规规则取舍。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)　分页文本　本轮定位

> We randomize the board size (ranging from 8 to 15), shuffle rule assignments across games, and ensure each piece appears at least three times per episode.

### A5　调节变量　·　1

干预优势随游戏变。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9)　分页文本　本轮定位

> Among individual strategies, sub-task decomposition is most helpful in structurally rich games like Chess and Blackjack, while solving-stage guidance contributes more in symbol-heavy domains such as Dice and Texas Hold’em.

### A6　中介变量　·　1

测中间错误并分阶段干预其对归纳的作用，非路径系数。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8)　分页文本　本轮定位

> we design interventions that directly target each of the three failure modes: incorrect sub-task decomposition, sub-task solving noise, and overextended reasoning.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=7)　分页文本　本轮定位

> each failure trace was independently reviewed by two annotators using shared labeling criteria.

### A7　操作性定义　·　1

语义对照及判例。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13)　分页文本　原引保留

> A.2 Prompts for Judging To evaluate whether a model-inferred rule matches the ground-truth, we prompt GPT-4o with the following template.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=2)　分页文本　原引保留

> • We construct four controlled diagnostic game-based tasks with hidden human-defined rules to evaluate the inductive reasoning abilities of eight leading LLMs, including both non-reasoning models and LRMs.

### A8　水平数与类型　·　1

两类各四模型。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　原引保留

> We evaluate eight language models, including four non-reasoning LLMs—GPT4o (gpt-4o-2024-08-06) [1], DeepSeek-V3 (deepseek-v3-2025-03-25) [30], Qwen2.5-Max (qwen-max-2025-01-25) [31], and Grok-2 (grok-2-1212) [32]—as well as four LRMs: GPT-o3 (o3-2025-04-16),

### A9　单一操作化的风险　·　1

四游戏。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=10)　分页文本　原引保留

> In this paper, we investigate the inductive abilities of large language models through four designed games. Our analysis reveals that, contrary to expectations, reasoning—particularly in LRMs—does not always help; when poorly structured, it can even harm performance by introducing irrelevant

### A10　单一方法的风险　·　1

机器判最终答案，失败子样本人工查过程，未独立复判同一指标。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=7)　分页文本　本轮定位

> each failure trace was independently reviewed by two annotators using shared labeling criteria.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　本轮定位

> we frame the task as a semantic alignment problem—determining whether the model’s induced rule captures the same logic as the ground-truth.

### B1　不同实验单位间的条件比较　·　1

推理与非推理模型分组。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　本轮定位

> including four non-reasoning LLMs—GPT4o (gpt-4o-2024-08-06)

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　本轮定位

> as well as four LRMs: GPT-o3 (o3-2025-04-16)

### B2　同一实验单位的配对与重复测量　·　1

同模型测多个规则。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)　分页文本　本轮定位

> Fig. 2 shows rule-wise inductive accuracy across eight models in four games.

### B3　混合设计　·　1

不同组各测常规及特殊。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)　分页文本　本轮定位

> Fig. 2 shows rule-wise inductive accuracy across eight models in four games.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)　分页文本　本轮定位

> models with reasoning capabilities consistently perform worse than their non-reasoning counterparts on special rules

### B4　因子设计　·　1

模型和规则交叉。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=5)　分页文本　原引保留

> DeepSeek-V3 DeepSeek-R1 Grok-2 Grok-3 100 100 80 80 Accuracy (%) Accuracy (%) GPT-4o GPT-o3 60 40 20 0 60 40 20 0 SR 1 SR 2 SR 3 SR 4 SR 5 SR 6 NR 1 NR 2 NR 3 NR 4 NR 5 NR 6 100 80 80 60 40 SR 1 SR 2 SR 3 SR 4 SR 5 NR 1 NR 2 NR 3 NR 4 NR 5 (b) Texas Hold'em 100 Accuracy (%) Accuracy (%) (a) Chess 20 0 Qwen2.5-Max QwQ 60 40 20 SR 1 SR 2 SR 3 SR 4 NR 1 NR 2 (c) Dice Game NR 3 0 NR 4 SR 1 SR 2 SR 3 SR 4 NR 1 (d) Blackjack NR 2 NR 3 NR 4 Figure 2: Inductive accuracy on normal rules (NRs) and special rules (SRs) across four games. Each bar shows rule-wise inductive performance for eight LLMs. While most models achieve high accuracy on NRs, reasoning models (lighter bars) consistently underperform non-reasoning models (darker bars) on SRs, indicating that current reasoning may hurt inductive abilities on hidden rules. 4 Root Causes of Reasoning Failures To understand why reasoning sometimes fails to improve—and in some cases even harms—the inductive performance of LRMs (RQ2), we conduct both theoretical and empirical analyses to identify the root causes of these failures. 4.1 Theoretical Analysis of Reasoning Errors To explain why reasoning can fail, we present a theoretical framework that models chain-of-thought

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)　分页文本　原引保留

> Fig. 2 shows rule-wise inductive accuracy across eight models in four games. Although designed to enhance multi-step reasoning, models with reasoning capabilities consistently perform worse than their non-reasoning counterparts on special rules—a pattern observed across all domains. On normal rules, most models exceed 90% accuracy, indicating strong pattern recognition when the rule is surface-aligned or structurally obvious. In contrast, performance on special rules drops significantly. For example, in chess, non-reasoning models like GPT-4o and DeepSeek-V3 reach 55–65% on SR1, while their reasoning counterparts fall below 25%. Similar gaps appear in Texas Hold’em, Dice, and Blackjack (Fig. 2). These results show that reasoning models struggle more with exception-based or hidden rules. This suggests that their multi-step traces may not help—and can introduce incorrect assumptions or misleading intermediate steps. We examine this hypothesis in detail in RQ2 by analyzing the reasoning outputs directly. RQ1: How well do LLMs perform on inductive reasoning tasks, and has this improved with recent models? Answer: Non-reasoning LLMs consistently outperform reasoning-enabled models on inductive tasks with hidden rules, showing that recent reasoning strategies degrade performance on abstraction beyond surface patterns.

### B6　交互作用　·　1

明比不同游戏的干预收益。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9)　分页文本　本轮定位

> Among individual strategies, sub-task decomposition is most helpful in structurally rich games like Chess and Blackjack, while solving-stage guidance contributes more in symbol-heavy domains such as Dice and Texas Hold’em.

### B7　区组设计　·　1

每局固定两类配额再在局内分配棋子。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=4)　分页文本　本轮定位

> We randomize the board size (ranging from 8 to 15), shuffle rule assignments across games, and ensure each piece appears at least three times per episode.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14)　分页文本　本轮定位

> Each game selects four NRs and four SRs, randomly assigning one rule to each piece.

### C1　随机化　·　1

随机分配规则。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14)　分页文本　原引保留

> Each game selects four NRs and four SRs, randomly assigning one rule to each piece.

### C2　平衡　·　1

每局固定4加4。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=14)　分页文本　原引保留

> Each game selects four NRs and four SRs, randomly assigning one rule to each piece. Rule assignments are reshuffled every episode.

### C3　恒定　·　1

固定裁判和判定模板。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　原引保留

> therefore use GPT-4o (gpt-4o-2024-08-06)[1] as a reference judge. For each case, GPT-4o is queried three times to independently assess whether the induced rule is consistent with the groundtruth, and a majority vote is used to finalize the decision. Rule-level accuracy is computed as the proportion of cases judged as consistent. Representative examples are provided in Appendix A.1, and

### E5　提示编制与评分线索的影响　·　1

共同分类准则。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=7)　分页文本　本轮定位

> each failure trace was independently reviewed by two annotators using shared labeling criteria.

### E6　天花板与地板效应　·　1

常规规则饱和。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9)　分页文本　原引保留

> domains such as Dice and Texas Hold’em. Summarization control provides moderate improvements across all tasks by reducing over-generation in the final answer stage. Performance on NR rules remains saturated under all settings, confirming that gains on SRs are not a result of trade-offs with simpler rules. However, we also observe that combined intervention does not always outperform the

### F2　内部效度　·　1

分别与联合控制且核简单规则取舍。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8)　分页文本　原引保留

> Building on our theoretical framework, we design interventions that directly target each of the three failure modes: incorrect sub-task decomposition, sub-task solving noise, and overextended reasoning. The Appendix J shows the detailed prompts for each intervention. Sub-task decomposition. To address Breakdown Error associated with misaligned sub-task formulation (αk ≈ 0), we replace free-form reasoning with structured decomposition templates. Each template explicitly separates the reasoning into three phases: (i) identifying relevant entities in the input (e.g., cards, pieces, or dice), (ii) inducing candidate rules based on observed patterns, and (iii) verifying whether new cases satisfy those rules. This design constrains model output to stay within task-relevant abstractions and improves alignment between sub-questions and the global task objective. Prior work has shown that semantically aligned decompositions improve reliability in multi-step reasoning [11].

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9)　分页文本　原引保留

> Combined intervention. Each intervention targets a distinct error component, but failure modes often co-occur. We therefore evaluate both isolated and combined settings. The full system integrates decomposition templates, solving-phase examples, and summarization constraints to stabilize the entire reasoning traces. 5.2 Results and Analysis We evaluate the improving of performance guided by our intervention strategies across all four games, measuring rule-level induction accuracy under each condition. The results can be found in Fig. 3.

### F3　构念效度　·　1

两人独立、分歧共议，未给系数。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=7)　分页文本　原引保留

> To ensure reliability, each failure trace was independently reviewed by two annotators using shared labeling criteria. While some interpretation was involved—as is typical in reasoning error analysis—agreement was high, and disagreements were resolved collaboratively. Rather than impose rigid boundaries, we aim to capture recurring, interpretable failure patterns observed consistently

### F4　外部效度　·　1

多家族及领域。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　原引保留

> We evaluate eight language models, including four non-reasoning LLMs—GPT4o (gpt-4o-2024-08-06) [1], DeepSeek-V3 (deepseek-v3-2025-03-25) [30], Qwen2.5-Max (qwen-max-2025-01-25) [31], and Grok-2 (grok-2-1212) [32]—as well as four LRMs: GPT-o3 (o3-2025-04-16),

### G1　分析单位　·　1

三票归单规则。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　原引保留

> Rule-level accuracy is computed as the proportion of cases judged as consistent.

### G5　研究者自由度　·　1

规定超限无效，未报实际剔除量。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=26)　分页文本　本轮定位

> Excessive or unnecessary reasoning beyond this limit will be considered invalid.

### J5　少样本示例选择与排列　·　1

控制非算术示范，未给带标签样例数。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=8)　分页文本　原引保留

> Sub-task solving. Solving Error arises when models introduce stochastic variation (εk ) even under good decomposition. The most frequent subtype is Math Overuse, where models impose numeric operations onto symbolic inputs. To mitigate this, we follow Kuo et al. [42] and guide solving with worked examples that avoid numeric extrapolation. These examples anchor model behavior to structurally relevant patterns, reducing variance and discouraging inappropriate generalization. 8

### J8　解码采样与随机波动　·　1

明示输出上限。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=26)　分页文本　本轮定位

> We enforce a 1000-token generation limit using stop sequences and explicit model instructions.

### J12　基准饱和　·　1

常规饱和而例外有余量。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=9)　分页文本　本轮定位

> Performance on NR rules remains saturated under all settings, confirming that gains on SRs are not a result of trade-offs with simpler rules.

### J14　结构化输出与格式约束　·　1

槽位要求。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=15)　分页文本　原引保留

> (...insert game transcripts here...) (Output Format) Your response should follow this format: Induced Rule: &lt;your concise natural language description&gt;

### J19　评估可复现性与版本依赖　·　1

多快照明确。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=3)　分页文本　原引保留

> We evaluate eight language models, including four non-reasoning LLMs—GPT4o (gpt-4o-2024-08-06) [1], DeepSeek-V3 (deepseek-v3-2025-03-25) [30], Qwen2.5-Max (qwen-max-2025-01-25) [31],


## 未采纳的线索及排除依据

### C6　盲法　·　0

裁判输入字段未列来源，未见明确遮蔽或匿名替换身份操作。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_216.pdf#page=13)　分页文本　本轮定位

> The input includes the game context, the correct rule, the model hypothesis, and a fixed binary instruction.

