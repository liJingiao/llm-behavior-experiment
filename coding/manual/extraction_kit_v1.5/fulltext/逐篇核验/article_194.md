# 194　Unveiling the Learning Mind of Language Models: A Cognitive Framework and Empirical Study

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_194.txt)　·　[历史编码 MD](../../../../../coding/results/article_194_coding.md)

**50 个物理页，33 项有证据，32 项证据不足。** 本轮新增 9 项，撤回 2 项。

## 操作与证据边界

- 初答加澄清使监督量可能变化，不能纯归因交互。正文称每模型环境20局，附录A.1另报50任务每任务20次。跨局显式利用过往经验，实际独立层级未交代。第26页逐轮阈值与遵从检查列入未来。
- 附录按不同对手做子集稳健性。表2十模型，表8多Phi且文本称拼词均低于350与列值冲突，勿直接复算88对关联。第39页被动答案的5+8不等于41，40至42页一个追问轮次列五个问题。

**与旧记录对照**　补对手敏感性、提示标准化、迭代选材与历史可见性。撤销把语料去重当材料匹配。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=6) | 规则有无。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=10) | 胜率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=5) | 比较不同规模教师时固定学习者为Qwen2.5-7B，避免双方能力同时变化。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25) | 换对手检依赖。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=6) | 指导效果随规模反转。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=29) | 逐轮选材，记录噪声下降并联系留出表现，描述途径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 三机制。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9) | 示例数。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=27) | 分开与联合。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25) | 跨任务排名非同答多法。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 各架构实例。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 同模型不同环境。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 模型间乘环境内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 同一环境组跨模型。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25) | 跨环境平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=6) | 规模改变概念收益方向。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=28) | 四片非分块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 未轮转。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=29) | 迭代训练非自然分组。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=28) | 随机抽四分一。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 固定对手非轮转。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30) | 训练超参除轮次固定。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **0** | 撤回 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30) | 语料内去重非条件间材料匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30) | 长度仅与胜率相关，未调协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=29) | 过滤后留出数据用于评估，未见向评估者隐去训练条件或模型来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=29) | 示例曲线与四轮。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 主动比较保留先前经验与无经验，未证清空全部隐状态。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=32) | 示例量非锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 选三未测位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=34) | 判断示例无同意偏检验。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=10) | 非量表。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=36) | 未查目的暗示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=36) | 一致结构语气。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=10)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=26) | 有若干满分，讨论强敌压低胜率，未直接诊断上限聚集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 同模型兼教师对手未检方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 重复标准差及秩相关。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25) | 固定协议换对手，局部。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=26) | 排名复验与区分。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9) | 多族。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=18) | 按模型环境，次数口径冲突。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 跨种子非题目推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=18) | 无目标精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30) | 启发式过滤。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=27) | 两阶段非注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=22) | 选项格式非位置偏。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30) | 长度对应游戏胜率非裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=37) | 听反馈非迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 对手非评分裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 经验数与示范数。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=37) | 提示角色改变机制非等义。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=26) | 专门比较长窗容量与多示例退化，未定位深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **0** | 撤回 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=18)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24) | 多随机种子可指材料抽取，未明确随机解码重复或配置。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30) | 长度非退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30) | 计词元非伪差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30) | 去重未指向训练测试交集。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=21) | 既有基准背景。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=20)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=26) | 词链明确违规判负，未核教师建议依从。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=37) | 固定四项输出。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=28) | 未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=3)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=27) | 认知启发未直接复用人类行为实验或对标。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=8) | 分规模增益与涌现，未查度量伪差。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30) | 未测代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=18) | 版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=43) | 历史及状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=1)　LearnArena，教学、概念、经验三维。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=2)　分别测后综合，区分既有静态评估。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=3)　情境输入形式，动态教学与过往记录。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=4)　数学八库，互动限一次追问，初答与澄清均进训练。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=5)　固定一方分开扩师生，按各自未训模型归一。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=6)　弱老师互动有害，概念条件固定对手每环境20局。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=7)　表1非全部改善，BabyAI大模型两格不变。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=8)　经验取此前三局或全取，弱模型有损。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9)　示范至1300，20次均值与标准差；综合框架用既往反馈。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=10)　表2十模型八环境，GPT-4o平均0.77。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=11)　文献，学习和强指导。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=12)　文献，快速指令及算术。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=13)　文献，经验与偏好评估。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=14)　文献，推理及非数学材料。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=15)　文献，规划与新兴能力。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=16)　文献，模型和训练工具。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=17)　文献末，AGIEval与LIMA。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=18)　版本清单，称每环境50任务每任务20次。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=19)　数学基准及对弈规则。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=20)　轮流构词与判负、规划按子目标。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=21)　子目标标注、指令库与分难度库。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=22)　选项格式与四个非数学语料。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=23)　各域五题型，固定教师和对手。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24)　随机种子、历史选择、九库秩相关。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25)　图8最高0.66，三替代对手仅四环境。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=26)　排行稳定，逐轮改善指标属将来，长窗复验。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=27)　核图表5仅标题，区分静态指导与经验，分两阶段。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=28)　合成范围，30%注噪，四步训练。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=29)　新切片选七成，留出评估，图9噪声率。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30)　核图表8多一个Phi模型，文字0.75与表2不同。跨域配置。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=31)　四域五题例说明。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=32)　表9人类学五例。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=33)　表10经济样例含法学主题。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=34)　表11法学五例。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=35)　表12哲学五例。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=36)　统一语气，表13概念策略。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=37)　表14和15用户模板相同角色不同，数学首步相同。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=38)　互动三步，含学生问题及初答。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=39)　被动案例末值14不满足题设，互动改用另一题。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=40)　一轮学生消息列五个疑问。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=41)　表21回带初答。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=42)　第二个备选式遗漏9，不能据示例认为反馈无误。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=43)　图11逐步棋盘记录，清单起。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=44)　局限答是，理论不适用。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=45)　复现与开放答是。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=46)　统计答是，说明中Bootstrap只属指南。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=47)　伦理声明无人体。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=48)　保障不适用，许可与资产答是。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=49)　人体与审查均不适用，LLM仅写作说法与实际实验抵牾。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=50)　清单末政策链接。

## 已采纳的英文证据

### A1　自变量　·　1

规则有无。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=6)　分页文本　原引保留

> We evaluate whether conceptual knowledge improves strategic performance in multi-agent settings using TextArena [28], a suite of competitive environments with symbolic rules and multi-turn dynamics.

### A2　因变量　·　1

胜率。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=10)　分页文本　原引保留

> We evaluate each model-environment pair across 20 independent matches and report the average win rate of Player-1.

### A3　控制变量　·　1

比较不同规模教师时固定学习者为Qwen2.5-7B，避免双方能力同时变化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=5)　分页文本　原引保留

> Experiment Setup. We examine how the scale of the instructor model influences learning effectiveness under different supervision paradigms. Specifically, we fix the learner model as Qwen2.5-7B and vary the instructor across Qwen2.5-1.5B, 7B, 32B, and 72B. In each setting, we compare two

### A4　混淆变量　·　1

换对手检依赖。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25)　分页文本　本轮定位

> To assess robustness to opponent choice and reduce the risk that models overfit to a single opponent’s idiosyncrasies, we repeated the evaluation with three alternative Player-0 models

### A5　调节变量　·　1

指导效果随规模反转。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=6)　分页文本　本轮定位

> In contrast, as model size increases, the gap progressively narrows and eventually reverses.

### A6　中介变量　·　1

逐轮选材，记录噪声下降并联系留出表现，描述途径。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=28)　分页文本　本轮定位

> Performance consistently improves as training data becomes cleaner through selection.

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=29)　分页文本　本轮定位

> from 30.00% in Iter-1 to 17.28% by Iter-4.

### A7　操作性定义　·　1

三机制。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24)　分页文本　本轮定位

> At each round k, Player-1 selects three prior experiences from rounds 0 to k−1 and submits them to Player-0 to receive feedback.

### A8　水平数与类型　·　1

示例数。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9)　分页文本　原引保留

> In Figure 7b, we scale the amount of examples up to 1300 and track the performance of Qwen2.5-14B-Instruct-1M as well as Qwen2.5-7B-Instruct-1M variants.

### A9　单一操作化的风险　·　1

分开与联合。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=27)　分页文本　本轮定位

> Section 7 then integrates all three mechanisms in a unified setting via LearnArena, enabling a holistic assessment.

### B1　不同实验单位间的条件比较　·　1

各架构实例。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24)　分页文本　本轮定位

> Each model plays all environments under the same setup, enabling controlled and comparable assessment across architectures and scales.

### B2　同一实验单位的配对与重复测量　·　1

同模型不同环境。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=8)　分页文本　原引保留

> Experiment Setup. We adopt the same experimental setup as in Section 5.1, using TextArena [28], a suite of competitive environments featuring symbolic rules and multi-turn dynamics. The results are shown in Figure 6. Here, "with experience" refers to a setting where, during the k-th game, the player selects three prior game experiences from rounds 0 to k−1 (or all available ones if fewer than three exist), which are then used as ICL examples, allowing the model to learn from past experiences. Implementation details are provided in Appendix A.5.

### B3　混合设计　·　1

模型间乘环境内。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24)　分页文本　本轮定位

> Each model plays all environments under the same setup, enabling controlled and comparable assessment across architectures and scales.

### B4　因子设计　·　1

同一环境组跨模型。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24)　分页文本　本轮定位

> Each model plays all environments under the same setup, enabling controlled and comparable assessment across architectures and scales.

### B5　主效应　·　1

跨环境平均。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25)　分页文本　本轮定位

> averaged win rates across the four environments to obtain a per–Player-1 score

### B6　交互作用　·　1

规模改变概念收益方向。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=6)　分页文本　本轮定位

> In contrast, as model size increases, the gap progressively narrows and eventually reverses.

### C1　随机化　·　1

随机抽四分一。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=28)　分页文本　原引保留

> We adopt a four-step iterative training procedure: (1) Model-1 is trained on a randomly sampled 25% of the full dataset, 28

### C3　恒定　·　1

训练超参除轮次固定。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30)　分页文本　本轮定位

> we train for two epochs on Math and four epochs on the remaining domains while keeping the effective batch size, learning rate, sequence length, and other hyper-parameters identical

### D1　重复试次与反馈下的表现变化　·　1

示例曲线与四轮。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=29)　分页文本　本轮定位

> from 30.00% in Iter-1 to 17.28% by Iter-4.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9)　分页文本　本轮定位

> performance improves initially, peaks, and then declines.

### D3　延滞与迁移效应　·　1

主动比较保留先前经验与无经验，未证清空全部隐状态。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=8)　分页文本　原引保留

> are shown in Figure 6. Here, "with experience" refers to a setting where, during the k-th game, the player selects three prior game experiences from rounds 0 to k−1 (or all available ones if fewer than three exist), which are then used as ICL examples, allowing the model to learn from past experiences. Implementation details are provided in Appendix A.5. Main Result. Figure 6 presents win rates of Player-1 across six competitive environments in the

### E5　提示编制与评分线索的影响　·　1

一致结构语气。

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=36)　分页文本　本轮定位

> All prompts share a consistent structure and tone, enabling fair comparison across models and environments.

### F1　统计结论效度　·　1

重复标准差及秩相关。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9)　分页文本　原引保留

> All ICL-example experiments were run 20 times, and we report the mean and standard deviation.

### F2　内部效度　·　1

固定协议换对手，局部。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=25)　分页文本　本轮定位

> To assess robustness to opponent choice and reduce the risk that models overfit to a single opponent’s idiosyncrasies, we repeated the evaluation with three alternative Player-0 models

### F3　构念效度　·　1

排名复验与区分。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=26)　分页文本　原引保留

> Across these alternative opponents, the rank-order agreement with the baseline is high. The Spearman correlations with the Qwen2.5-32B–based ranking are ρPhi-4 = 1.000, ρGPT-4o-mini = 0.829, ρGPT-4o = 0.714. These values indicate that relative model rankings are largely preserved across substantially different opponents. In practice, stronger opponents compress absolute win rates yet retain the broad ordering of Player-1 models, which is useful for difficulty calibration while maintaining comparative validity. Taken together, these results suggest that the main conclusions of the benchmark are not overly sensitive to the specific choice of Player-0. While average win rate remains a clear and

### F4　外部效度　·　1

多族。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9)　分页文本　原引保留

> we evaluate four base models, LLaMA3.1-8B, Qwen2.5-7B, Mistral-7B, and Phi-3-mini, under varying numbers of in-context exemplars. In Figure 7b, we scale the amount of examples up to 1300 and track the performance of Qwen2.5-14B-Instruct-1M as well as Qwen2.5-7B-Instruct-1M variants. “Norm acc" in Figure 7b denotes accuracy normalized by the model’s zero-shot performance. Finally, in Figure 7c, we compare two supervision regimes: in-context learning and instruction tuning. We use MagpieMath [86], as introduced in Section 4, as the source of experience (i.e., the ICL examples), and the test set is also drawn from it. All ICL-example experiments were run 20 times, and we report

### G1　分析单位　·　1

按模型环境，次数口径冲突。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=10)　分页文本　原引保留

> We evaluate each model-environment pair across 20 independent matches and report the average win rate of Player-1.

### G5　研究者自由度　·　1

启发式过滤。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30)　分页文本　原引保留

> After deduplication and shuffling, the resulting datasets contain between 12k and 100k samples per domain, as detailed in Table 7.

### J5　少样本示例选择与排列　·　1

经验数与示范数。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=9)　分页文本　原引保留

> we evaluate four base models, LLaMA3.1-8B, Qwen2.5-7B, Mistral-7B, and Phi-3-mini, under varying numbers of in-context exemplars. In Figure 7b, we scale the amount of examples up to 1300 and track the performance of Qwen2.5-14B-Instruct-1M as well as Qwen2.5-7B-Instruct-1M variants. “Norm acc" in Figure 7b denotes accuracy normalized by the model’s zero-shot performance. Finally, in Figure 7c, we compare two supervision regimes: in-context learning and instruction tuning. We use MagpieMath [86], as introduced in Section 4, as the source of experience (i.e., the ICL examples), and the test set is also drawn from it. All ICL-example experiments were run 20 times, and we report

### J7　长上下文信息位置效应　·　1

专门比较长窗容量与多示例退化，未定位深度。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=26)　分页文本　本轮定位

> This section examines whether degradation in many-shot settings is merely a consequence of poor long-context capability.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=26)　分页文本　本轮定位

> even with extended context windows, current models remain effective few-shot learners while many-shot generalization remains challenging.

### J13　指令遵循　·　1

词链明确违规判负，未核教师建议依从。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=20)　分页文本　本轮定位

> The game enforces rules such as no word repetition and requires valid English words. Players lose if they fail to provide a valid word.

### J14　结构化输出与格式约束　·　1

固定四项输出。

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=37)　分页文本　原引保留

> Game history: {game history} Provide your analysis in this format: 1. Strategic principles to follow 2. Specific moves to consider 3. Moves to avoid

### J17　能力变化与指标阈值　·　1

分规模增益与涌现，未查度量伪差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=8)　分页文本　原引保留

> such input as noise or distractors, leading to suboptimal decisions. Second, as model size increases, the ability to benefit from experience becomes more pronounced. Qwen2.5-7B exhibits mixed but improving trends, while Qwen2.5-14B and Qwen2.5-32B demonstrate consistent performance gains across most games when experience is incorporated. Notably, Qwen2.5-32B shows substantial improvements in complex environments like Stratego (0.6 to 0.8) and TruthAndDeception (0.6 to 0.9),

### J19　评估可复现性与版本依赖　·　1

版本。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=18)　分页文本　本轮定位

> Mistral-7B-Instruct-v0.3

### J20　多轮对话中的一致性变化　·　1

历史及状态。

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=43)　分页文本　本轮定位

> It includes the initial rules, followed by a turn-by-turn log of actions and resulting board states.


## 未采纳的线索及排除依据

### C4　匹配　·　0

语料内去重非条件间材料匹配。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=30)　分页文本　本轮定位

> After deduplication and shuffling, the resulting datasets contain between 12k and 100k samples per domain

### J8　解码采样与随机波动　·　0

多随机种子可指材料抽取，未明确随机解码重复或配置。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_194.pdf#page=24)　分页文本　本轮定位

> All in-context experiments are repeated 20 times using different random seeds.

