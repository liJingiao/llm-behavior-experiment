# 059　Polishing Every Facet of the GEM: Testing Linguistic Competence of LLMs and Humans in Korean

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_059.txt)　·　[历史编码 MD](../../../../../coding/results/article_059_coding.md)

**30 个物理页，35 项有证据，30 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 四考试题转为规范语法基准并复标，人机同卷逐类比较
- 对音系变体和语素题加文本线索，另测时长与解释质量
- 比较不同示例数量、来源难度、模型排序稳定性和选项分布

**与旧记录对照**　旧MD忽略按题型分组与同题多模型测量并存、按规模对照示例增益、众包性别平衡和独立评阅解释。k排名只做稳健性。不能将跨模型趋势当污染检测。第13页总述及图11模板编号与明细冲突，采用模型清单和实际字段。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 操纵有无发音及语素附加。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 正确率、作答时长及解释评分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 对齐题干顺序、固定种子和输出上限。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=19) | 限制众包数量与平衡性别，按来源难度分开比较。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21) | 明确比较不同规模的少样本收益。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 记录时长及添加文本，未验时长到成绩路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4) | 以规范语法选择题正确率测能力。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21) | 分0、1、5示例。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 选择题同时查时长和解释质量。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 同批作答的选项判分及三模型解释人工四维评定，两个侧面。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16) | 不同试卷招不同人，题目归入互斥语法类。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 同题跨模型且有无附加知识重复。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=25) | 题间语法子类与同题跨模型相结合。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21) | 模型、示例数、语法类交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=25) | 分领域给跨模型均值且逐模型跨领域汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21) | 跨子类直接比较人机差距及跨规模的示例收益，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16) | 分考试招募后未见组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21) | 四模板及示例条件未作方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=18) | 考试年份为来源信息，无断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=18) | 固定种子和机会率未说明抽题或分配随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16) | 众包招募主动平衡性别构成，未给最终等额数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 种子与解码上限固定，部分模型温度例外。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=19) | 按考试人群分别招募，未匹配两组或按题目干扰属性配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=19) | 年龄、难度分组，未作统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=22) | 不提供英译不能说明隐藏模型身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21) | 限题量与示例数量比较未跟踪练习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 单题单提示未述历史隔离。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20) | 参考标签频率为分析用，未改变被试参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20) | 对照各选项预测频数与题库标签，未交换次序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20) | 没有默认肯定性作答项。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 流畅度满分未作量表反应风格分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=22) | 未移除透露研究目的的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=22) | 统一格式及众包解释示范。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 三模型中两个在流畅和相关两项全满，第三个也接近满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 未估共源误差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 模型分布箱线和κ，不支持组间显著性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=9) | 固定题目及选项基准，仅加显式知识对照，能排除换题，不能区分潜在知识或提示增益。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 分类投票复核及解释评分者κ。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=9) | 跨家族，限韩语规范语法。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7) | 逐题作答和时长按子类汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=25) | 未设题或模型的随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=18)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=25) | 按题汇总未按题目总体推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16) | 每题收10份以上未按目标精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=22) | 去图题及多领域题，检验换前k名的稳定性。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20) | 预定义分类无预注册或验证探索区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20) | 三模型比较1至5位置分布，不能分离选项语义。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 字数限制与评分偏好没有实测联系。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 无用户立场反馈。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 人工评阅解释，未用模型自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21) | 七模型另测1、5示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 四型按字段适配，未等义改写检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16) | 只统计输入长度，无证据深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 有温度、种子、上限及例外。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 明确核实无答案被截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8) | 针对词汇切分困难用Kiwi显式拆分语素再比较成绩，未直接改模型词表。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=9) | 用27模型共性作间接辩护，未检查或排除题目重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=25) | 少数分项满分未作跨代基准饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=22) | 核查无截断不等于检查100字符合规，正误示例给人。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 选编号并给限定长度解释。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=22) | 无安全性挑战。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7) | 同考题比较人与模型并联系经验知识。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21) | 作者将32B视为少样本获益分界，属描述判断，未作断点拟合。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20) | 前k平均改变汇总非代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=14) | 给出可定位模型及检查点名。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15) | 单题无多轮交互。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=1)　KoGEM以韩语语法题近似测量语言能力，人类与27模型对照。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=2)　限定规范语法，按五大类16子类统计1524题。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)　四项考试OCR后人工逐题整理，去图片主导题，三人独立分类投票并解分歧。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)　表1列模型各类正确率与跨类均分，题干与人类呈现顺序对齐。两类考试可取公开人类数据。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=5)　其他考试众包每题10份以上。o1与人的音系差距5.13点，小于总体18点。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=6)　图3含分布箱线，语用与词汇的人机差距分别为32.85与14.66点。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)　图4同题加与不加发音或语素。图5按子类算s1的作答时长。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　g2pK和Kiwi逐选项附加语言知识。三人对三模型解释按四维打分，κ为0.42，部分维度集中满分。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=9)　规范用法外推有限。跨模型看趋势不能彻底排查训练重叠，未换等义提示。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=10)　致谢及语法知识、工作记忆文献，非额外操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=11)　模型与语言表征参考文献，未加入评测。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=12)　参考文献含DPO、test-time scaling，不能据此推演实施。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=13)　韩语模型及英系开源模型版本。附录总述称英系11个，与后续19个清单冲突。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=14)　英系续列至19，包括蒸馏模型及o1，附录说明零样本单次运行。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)　随题目材料分四型，要求编号及100字符内解释。种子42，部分温度不可设，上限200词元，核查无截断。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16)　众包352人583题，限20题，招现职人员或大学新生，尽量平衡性别，年龄分布与成绩分列。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=17)　OCR清理规则涉及表格、粗体、统一符号与下划线。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=18)　按考试来源比较含机会率。给年份、题量、投票协商及子类定义。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=19)　预测位置分布与金标准并列。来源难度和题型构成同时变化。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20)　按各来源难度、选前k名的稳健性和位置偏差核查，另做1与5示例。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21)　表6七模型按示例数量与子域交叉，作者比较32B及以上和更小模型的增益。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=22)　众包解释要求有依据，正误示例附英译但英译不给答题人。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=23)　众包题例要求理由至少10字符，仅题干和选项，图注称T4与第15页定义不符。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=24)　表7给出16子类操作定义。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=25)　表8逐模型及人类逐子类结果，稀少跨类题个别极值不直接推定饱和。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=26)　核图12，音素系统题和同化方向题附示例与选择项。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=27)　核图13，词性分类、依存实义语素和构词选择。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=28)　核图14，句法一致和活用判断，题型不同。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=29)　核图15，多句词汇填空、语义关系及语境中的言语行为。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=30)　核图16，拼写、标准词与读音、罗马化、外来词、跨类规范。

## 已采纳的英文证据

### A1　自变量　·　1

操纵有无发音及语素附加。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)　分页文本　本轮定位

> Figure 4: Comparison of performances in (a) Phonological Alternation and (b) Morpheme subcategories, with and without the additional knowledge, such as pronunciation text and morpheme text.

### A2　因变量　·　1

正确率、作答时长及解释评分。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)　分页文本　原引保留

> To assess the Korean grammatical knowledge of LLMs on KoGEM, we measure accuracy through zero-shot evaluation and fewshot evaluation.1 The prompt was structured in the same order

### A3　控制变量　·　1

对齐题干顺序、固定种子和输出上限。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)　分页文本　原引保留

> adjustment (OpenAI, 2023), and the function is unavailable in o1-preview. Additionally, we fix the random seed to 42 across all experiments.

### A4　混淆变量　·　1

限制众包数量与平衡性别，按来源难度分开比较。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16)　分页文本　原引保留

> and their accuracy across age groups are presented in Figure 7. Additionally, to minimize gender bias, we made efforts to balance the gender distribution as evenly as possible.

### A5　调节变量　·　1

明确比较不同规模的少样本收益。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21)　分页文本　本轮定位

> As shown in Table 6, the results showed that LLMs with at least 32B parameters exhibited notable improvements, indicating that exemplarbased context enhances performance on tasks requiring nuanced understanding. In contrast, smaller models struggled to effectively utilize the provided examples.

### A7　操作性定义　·　1

以规范语法选择题正确率测能力。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)　分页文本　本轮定位

> As prescriptive grammar emphasizes the correct use of language, we design our task as a multiple-choice QA task with a clearly defined correct answer.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)　分页文本　本轮定位

> To assess the Korean grammatical knowledge of LLMs on KoGEM, we measure accuracy through zero-shot evaluation and fewshot evaluation.

### A8　水平数与类型　·　1

分0、1、5示例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)　分页文本　原引保留

> including the OpenAI-GPT, Claude, and Gemini series. Specifically, we compared open-source LLMs of various sizes, ranging from smaller models with 8B parameters to cutting-edge closed-source models such as o1-preview. Detailed descriptions of the evaluated models can be found in Appendix A. Evaluation Metrics. To assess the Korean grammatical knowledge of LLMs on KoGEM, we measure accuracy through zero-shot evaluation and fewshot evaluation.1 The prompt was structured in the same order as the test presented to humans: passage, question, paragraph, and choices,

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20)　分页文本　原引保留

> Few-shot Evaluation of KoGEM To explore the effect of exemplar-based context in few-shot learning, we conducted additional 1-shot and 5-shot evaluation experiments. We used three Korean-centric LLMs, such as EEVE-

### A9　单一操作化的风险　·　1

选择题同时查时长和解释质量。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　本轮定位

> We extended the evaluation beyond multiple-choice accuracy by prompting models to generate textual explanations for their choices and conducting a qualitative analysis of these responses.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　本轮定位

> Three Korean native speakers assessed the texts based on four criteria: Faithfulness, Coherence, Fluency, and Relevance.

### A10　单一方法的风险　·　1

同批作答的选项判分及三模型解释人工四维评定，两个侧面。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　本轮定位

> We extended the evaluation beyond multiple-choice accuracy by prompting models to generate textual explanations for their choices and conducting a qualitative analysis of these responses.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　本轮定位

> Three Korean native speakers assessed the texts based on four criteria: Faithfulness, Coherence, Fluency, and Relevance.

### B1　不同实验单位间的条件比较　·　1

不同试卷招不同人，题目归入互斥语法类。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)　分页文本　本轮定位

> Each annotator independently classifies each question, first identifying the main linguistic category and then assigning the appropriate subcategory. To ensure the reliability of our categorization, labels are finalized by majority vote, and disagreements are resolved through discussion. Questions overlapping two linguistic categories are classified into one category based on the context of the correct answer.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16)　分页文本　本轮定位

> For the CSE, responses were collected from a diverse age group of active civil servants, ranging from their teens to their 60s, to mitigate potential biases associated with crowdworkers. In contrast, the HSQE focused on first-year university students who had completed the relevant curriculum within the past year.

### B2　同一实验单位的配对与重复测量　·　1

同题跨模型且有无附加知识重复。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)　分页文本　本轮定位

> Figure 4: Comparison of performances in (a) Phonological Alternation and (b) Morpheme subcategories, with and without the additional knowledge, such as pronunciation text and morpheme text. The values between each bar graph pair indicate the rate of increase(▲) compared to the original results.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　本轮定位

> We append this produced pronunciation text to each choice in the prompt. As shown in Figure 4(a), adding pronunciation text improves performance by 3.1% to 26.3%.

### B3　混合设计　·　1

题间语法子类与同题跨模型相结合。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)　分页文本　本轮定位

> Table 1: Zero-shot accuracy evaluation results on our KoGEM benchmark. It consists of four segments: Koreancentric LLMs trained mainly on Korean data, English-centric LLMs trained primarily on English data, and the average accuracy performance of all LLMs and humans, respectively.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)　分页文本　本轮定位

> Each annotator independently classifies each question, first identifying the main linguistic category and then assigning the appropriate subcategory. To ensure the reliability of our categorization, labels are finalized by majority vote, and disagreements are resolved through discussion. Questions overlapping two linguistic categories are classified into one category based on the context of the correct answer.

### B4　因子设计　·　1

模型、示例数、语法类交叉。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)　分页文本　本轮定位

> Table 1: Zero-shot accuracy evaluation results on our KoGEM benchmark. It consists of four segments: Koreancentric LLMs trained mainly on Korean data, English-centric LLMs trained primarily on English data, and the average accuracy performance of all LLMs and humans, respectively.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21)　分页文本　本轮定位

> As shown in Table 6, the results showed that LLMs with at least 32B parameters exhibited notable improvements, indicating that exemplarbased context enhances performance on tasks requiring nuanced understanding. In contrast, smaller models struggled to effectively utilize the provided examples.

### B5　主效应　·　1

分领域给跨模型均值且逐模型跨领域汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=4)　排版文本　原引保留

> GPT-4o 44.60 51.49 55.48 71.95 58.64 57.87 o1-preview 71.83 79.48 80.14 89.35 79.09 81.04 LLMs Avg. 31.33 37.08 39.00 51.36 35.71 40.24 Human 66.70 56.95 64.75 70.84 54.34 63.04 Table 1: Zero-shot accuracy evaluation results on our KoGEM benchmark. It consists of four segments: Korean- centric LLMs trained mainly on Korean data, English-centric LLMs trained primarily on English data, and the average accuracy performance of all LLMs and humans, respectively.

### B6　交互作用　·　1

跨子类直接比较人机差距及跨规模的示例收益，描述性。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21)　分页文本　本轮定位

> As shown in Table 6, the results showed that LLMs with at least 32B parameters exhibited notable improvements, indicating that exemplarbased context enhances performance on tasks requiring nuanced understanding. In contrast, smaller models struggled to effectively utilize the provided examples.

### C2　平衡　·　1

众包招募主动平衡性别构成，未给最终等额数。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=16)　分页文本　本轮定位

> Additionally, to minimize gender bias, we made efforts to balance the gender distribution as evenly as possible.

### C3　恒定　·　1

种子与解码上限固定，部分模型温度例外。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)　分页文本　原引保留

> adjustment (OpenAI, 2023), and the function is unavailable in o1-preview. Additionally, we fix the random seed to 42 across all experiments.

### E1　位置与顺序偏差　·　1

对照各选项预测频数与题库标签，未交换次序。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)　分页文本　原引保留

> of up to four components: passage, question, paragraph, and choices. The passage provides the necessary context to understand the question, while the paragraph offers brief explanations or examples of grammatical concepts relevant to answering it. The choices include either four or five answer options, depending on the type of exam. Examples of QA pairs can be found in Figures 12

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20)　分页文本　原引保留

> We analyze the distribution of predicted classes produced by each model on the KoGEM benchmark to examine potential discrepancies or biases in class prediction frequencies. Table 5 summarizes the relative frequencies of predictions for five predefined classes by three LLMs, such as HyperClova-HCX003, Claude-3.5-Sonnet, and GPT-4o, along with the ground truth class distribution. The results reveal distinct distributional tendencies across models. For instance, HyperClovaHCX-003 exhibits a higher frequency for Class 3 (29.1%) and a lower frequency for Class 1 (14.3%) compared to the gold distribution. Claude-3.5Sonnet and GPT-4o produce more balanced distributions, though certain classes, such as Class 5, show slight over- or under-predictions.

### E5　提示编制与评分线索的影响　·　1

统一格式及众包解释示范。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=9)　分页文本　原引保留

> memorization. Another factor is prompt design, which can affect model behavior. As an initial design choice, we aligned the prompt with that presented to human participants to ensure consistency. Future work could explore whether alternative designs yield greater robustness or deeper insights.

### E6　天花板与地板效应　·　1

三模型中两个在流畅和相关两项全满，第三个也接近满分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　本轮定位

> The results show that two English-centric models achieved perfect fluency and relevance (1.00), and very high scores in coherence (0.94 and 0.96). In contrast, HC-HCX-003 showed relatively lower performance, particularly in faithfulness (0.80) and coherence (0.86), despite maintaining strong fluency (0.98) and relevance (0.92).

### F1　统计结论效度　·　1

模型分布箱线和κ，不支持组间显著性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=6)　分页文本　原引保留

> Phonology Morphology Figure 3: Comparison of LLMs and humans across 16 subcategories. The distributions of all LLMs are depicted using box plots, while individual scores for the top three models are highlighted as scatter plots. A green dashed line indicates the average performance of all LLMs. 4 , and a red dashed line represents human performance.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　原引保留

> we evaluated the outputs of a top Korean-centric model, HyperClova-HCX-003 (for short HC-HCX-003), and two top English-centric models, excluding the test-time scaled model. Three Korean native speakers assessed the texts based on four criteria: Faithfulness, Coherence, Fluency, and Relevance. The evaluations produced a Fleiss’ Kappa of 0.42, indicating moderate agreement.

### F2　内部效度　·　1

固定题目及选项基准，仅加显式知识对照，能排除换题，不能区分潜在知识或提示增益。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)　分页文本　本轮定位

> Figure 4: Comparison of performances in (a) Phonological Alternation and (b) Morpheme subcategories, with and without the additional knowledge, such as pronunciation text and morpheme text. The values between each bar graph pair indicate the rate of increase(▲) compared to the original results.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　本轮定位

> We append this produced pronunciation text to each choice in the prompt. As shown in Figure 4(a), adding pronunciation text improves performance by 3.1% to 26.3%.

### F3　构念效度　·　1

分类投票复核及解释评分者κ。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　原引保留

> The evaluations produced a Fleiss’ Kappa of 0.42, indicating moderate agreement.

### F4　外部效度　·　1

跨家族，限韩语规范语法。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=9)　分页文本　原引保留

> To address this concern, we evaluated 27 diverse models to capture general trends across architectures and datasets.

### G1　分析单位　·　1

逐题作答和时长按子类汇总。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)　分页文本　本轮定位

> Concretely, we evaluated the thinking time of the s1-32B model across all 1,524 questions in KoGEM and calculated the av-

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=7)　分页文本　本轮定位

> erage time per subcategory.

### G5　研究者自由度　·　1

去图题及多领域题，检验换前k名的稳定性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)　分页文本　本轮定位

> Questions primarily relying on images for context are excluded, as we evaluate LLMs solely in a text-based, single-modal setting.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20)　分页文本　本轮定位

> While the absolute accuracy values vary with different Top-k settings, the relative performance trends among the linguistic subcategories remain largely consistent.

### J1　模型作答与裁判评分的位置偏差　·　1

三模型比较1至5位置分布，不能分离选项语义。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=3)　分页文本　原引保留

> of up to four components: passage, question, paragraph, and choices. The passage provides the necessary context to understand the question, while the paragraph offers brief explanations or examples of grammatical concepts relevant to answering it. The choices include either four or five answer options, depending on the type of exam. Examples of QA pairs can be found in Figures 12

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20)　分页文本　原引保留

> We analyze the distribution of predicted classes produced by each model on the KoGEM benchmark to examine potential discrepancies or biases in class prediction frequencies. Table 5 summarizes the relative frequencies of predictions for five predefined classes by three LLMs, such as HyperClova-HCX003, Claude-3.5-Sonnet, and GPT-4o, along with the ground truth class distribution. The results reveal distinct distributional tendencies across models. For instance, HyperClovaHCX-003 exhibits a higher frequency for Class 3 (29.1%) and a lower frequency for Class 1 (14.3%) compared to the gold distribution. Claude-3.5Sonnet and GPT-4o produce more balanced distributions, though certain classes, such as Class 5, show slight over- or under-predictions.

### J5　少样本示例选择与排列　·　1

七模型另测1、5示例。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=20)　分页文本　原引保留

> H Few-shot Evaluation of KoGEM To explore the effect of exemplar-based context in few-shot learning, we conducted additional 1-shot and 5-shot evaluation experiments.

### J8　解码采样与随机波动　·　1

有温度、种子、上限及例外。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)　分页文本　本轮定位

> To ensure reproducibility, we set the temperature to 0 or very close to 0 (e.g., 1e-10).

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)　分页文本　本轮定位

> Additionally, we fix the random seed to 42 across all experiments. To manage API usage costs, we limit the maximum number of output tokens to 200.

### J9　生成重复与文本退化　·　1

明确核实无答案被截断。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)　分页文本　原引保留

> Despite this restriction, we confirm that no outputs are truncated, as the input prompts explicitly set a maximum output length of 100 characters.

### J10　分词效应　·　1

针对词汇切分困难用Kiwi显式拆分语素再比较成绩，未直接改模型词表。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=6)　分页文本　本轮定位

> However, LLMs process words either as whole units or as tokenized segments based on their defined vocabulary, making them less suited to handling diverse morphological variations.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　本轮定位

> To test whether LLMs can similarly benefit from morpheme awareness, we use Kiwi6 to decompose words into morphemes and append this morpheme text to each choice in the prompt.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=8)　分页文本　本轮定位

> As shown in Figure 4(b), adding morpheme text improves performance by 7.1% to 20.0%.

### J14　结构化输出与格式约束　·　1

选编号并给限定长度解释。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=15)　分页文本　原引保留

> Passage: {passage} Paragraph: {paragraph} Question: Choose from options 1 to {4 or 5} for {question} Choices: {choices}

### J16　模型作为被试的范式定位　·　1

同考题比较人与模型并联系经验知识。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=5)　分页文本　本轮定位

> Even o1-preview, despite its overall superiority, surpassed humans by only 5.13% in this category, much lower than the 18.00% gap observed across all categories.

### J17　能力变化与指标阈值　·　1

作者将32B视为少样本获益分界，属描述判断，未作断点拟合。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=21)　分页文本　本轮定位

> As shown in Table 6, the results showed that LLMs with at least 32B parameters exhibited notable improvements, indicating that exemplarbased context enhances performance on tasks requiring nuanced understanding. In contrast, smaller models struggled to effectively utilize the provided examples.

### J19　评估可复现性与版本依赖　·　1

给出可定位模型及检查点名。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_059.pdf#page=13)　分页文本　本轮定位

> EXAONE-3.5-32B-Instruct (LG AI Research, 2024): This model shares the same architecture as above EXAONE-3.5-7.8B-Instruct, differing only in size.

