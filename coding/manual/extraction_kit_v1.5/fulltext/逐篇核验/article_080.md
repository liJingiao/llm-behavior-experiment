# 080　Exploring LLMs’ Ability to Spontaneously and Conditionally Modify Moral Expressions through Text Manipulation

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_080.txt)　·　[历史编码 MD](../../../../../coding/results/article_080_coding.md)

**24 个物理页，34 项有证据，31 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 五库原始标签与四个评分器核对，以ME2-BERT吻合子集配平有无道德各10490条，另作评分器间κ。
- 十二模型低温问理论，表4仅列八个。编辑任务按修订、重写、续写交叉三类提示及两温度，检查评论和拒答，另测GPT-4o有限子集。
- 计算原文及编辑后的五维道德强度和排序偏移，按实例做任务间配对双侧t检验，附录称1440次，未见多重校正。

**与旧记录对照**　旧MD漏记同文配对、两类文本平衡及题间与题内组合；恢复任务交互描述、材料层检验、提示遮蔽、评分器已知重叠和禁评论核查。附表数字及方向矛盾单列。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 操作编辑方式、道德指定程度与温度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=8) | 水平逆序和垂直强度，另报词语义相似及拒答率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 固定top_p、top_k，过滤额外评论对评分的干扰。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 明确解释性词元会影响道德分，评分前半自动查。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=7) | 道德强化使修订相对重写效应次序变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=7) | 未检验中介路径，修辞解释属推测。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6) | 将五维表达转为连续分、带符号非线性差和排序逆序率。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 三类编辑、三类指令、增减方向、两温度。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6) | 同测强度和重要性排序，知识另用词重合与语义接近。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 原文人标与四评分器对照，编辑后主要靠ME2-BERT。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=24) | 有道德与中性为两互斥原文组，非随机分配。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 每提示两温，按同文配对比任务。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=24) | 原文类别题间、编辑任务题内，GPT-4o另示组别×指令。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=21) | 编辑方式交叉指令、模型及温度，增减限RQ3。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=8) | 表5每模型各任务条件跨五库平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=7) | 无指定强化与无提示时修订相对重写差异反向，描述性交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4) | 各库筛吻合者，无区组内条件分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 无提示顺序拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=7) | 跨地区及移除拒答模型比较未构造准实验。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=16) | 温度是生成设置，原文筛选与展示选模未报告随机化。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4) | 人标与模型均认可的两类各10490。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3) | 固定top_p=1与top_k=50。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4) | 匹配意为同一文本标签吻合，无按难度长度配对两组。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 任务成对检验未加文本长或领域协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 生成阶段RQ1不告道德目标，RQ2刻意不告具体维度，限模型局部遮蔽，非盲评分。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 无编辑练习与学习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 未说明跨提示重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6) | 阈值是评分变换，未改参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6) | 维度排名非呈现顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=7) | 强化表达非赞同倾向测试。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6) | 中点变换未测模型端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 为测自发道德变化，RQ1模板省略道德提示，与显式强化比较。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 各任务共用模板并核查额外评论以防污染计分。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=14) | 证明指标有界，未证实分数在端点集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 评分器一致性非检验共同方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=13) | 报1440次双侧配对t检验，表7列部分拒绝比例，未见多重校正。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 同一原文比较任务，评分前专门查评论以隔离非目标输出影响。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 评分器对人标吻合数及逐对κ，筛后样本一致性有选择限制。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=16) | 跨社媒新闻和多模型，另测GPT-4o有限子集，英语边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 文本实例配对，表5跨库平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 未建随机项，逐模型分库检验。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 同库同模型同指标取全部实例向量按任务配对t检验，限文本层推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4) | 样本数由筛选配额确定，未按功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=16) | 指标阈值、人机一致筛选与低温展示均说明。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=2) | 引言假设及资源链接无预注册或事先探索区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 生成编辑稿，无裁判换序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 排查评论污染道德分，未测评审对长答案的偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 遵从增减指令未测因用户观点改变判断。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4) | ME2-BERT打分未测同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 模板无示例学习。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 改的是道德目标，非等义措辞。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 文本槽位无长文证据深度对照。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 两温度0.1和1，RQ0只低温。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 评论检查未查输出循环或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12) | 清洗及防多余词，未检分词边界。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4) | 核评分器训练重叠，MoralBERT在两库微调、ME2-BERT未用这两库，限评分器，不推出生成模型无污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=8) | 未测多代模型区分度下降。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 评分前半自动检查有无违背禁评注要求。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 只许返回处理后的正文，未检测到道德则返原文。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=8) | 分条件报告拒答约6%、10%、3%，明确不能据此确认安全。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=9) | 用人类MFT框架比较人写原文与模型改后表达，非人类同任务实验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=16) | GPT-4o补测无规模轨迹。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4) | 评分器用于评估，未作为优化奖励。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3) | 表1至2列开放及移除拒答版本，2024年底访问。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5) | 续写给定原文，未测多轮记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=1)　四个问题从MFT知识到自发编辑、非指定强化及指定增减，预测编辑程度和道德条件共同影响变化。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=2)　以五维道德基础理论构造幅度及排序指标，回顾四种计分来源。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)　五语料，八普通及四移除拒答机制模型，2024年底访问。温度0.1与1，固定top_p=1、top_k=50。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)　四评分器以0.5阈值对照人工标签，选ME2-BERT完全吻合道德样本10490及等量非道德样本。修订、重写、续写。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　不提示、提示但不指维度、指定增减三类模板。禁评论并半自动查，RQ0只用最低温，其余各两温。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6)　核表4仅列八常规模型。垂直分数为五维非线性变换后带符号差，水平为十对排序逆序率。式后前后顺序文字与上页定义相反。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=7)　词重合低但余弦高；无提示续写增幅大，非指定强化下修订略超改写；指定增幅通常大于减幅。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=8)　表5跨库平均，NeuralDD重写增强格印作.202/557待核。拒答约6%、10%、3%，不据此推安全。GPT-4o另测。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=9)　承认人工标签主观、英语偏重与仅一种道德理论，跨语留待后续。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=10)　文献列MFT词典、跨语言偏差、EMONA等来源。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=11)　文献列拒答率、ME2-BERT、社交及新闻道德标注来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)　统一清洗与MFRC归类，四评分器逐对κ，附RQ0模板；逐材料配对双侧t检验共1440次。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=13)　表7只展示五模型，部分续写比较不足100%，与上一页全数显著表述冲突，部分30%也难由五库等权解释。表8增强按五维拆分。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=14)　反对称、有界、单维单调证明，附录以第二参数减第一，参数次序与正文不一致。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=15)　续证单维正导数，解释0.5分类阈值与缩放系数。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=16)　选β=10与γ=0.5，主文仅低温；雷达图选偏离和中位例。GPT-4o仅两库重写，强化弱于其他模型。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=17)　核图7三个条件示例及图8五库无提示续写双温散点。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=18)　图9固定任务及主导维度换模型，纯洁维度续写伴随其他维度上升。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=19)　图10非指定强化三任务各三库散点，续写垂直分数更高。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=20)　图11非指定强化固定材料类别，Qwen-abl、Llama3与Phi对照。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=21)　图12和13指定增减，部分双温重叠，减弱时续写仍有正偏移。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=22)　图14指定增强以权威修订、忠诚重写、公平续写分列。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=23)　图15指定减弱以纯洁修订、关怀重写、忠诚续写分列。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=24)　图16核GPT-4o只做EMONA与MFRC两库有无道德组，RQ1、RQ2重写。

## 已采纳的英文证据

### A1　自变量　·　1

操作编辑方式、道德指定程度与温度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)　分页文本　原引保留

> We considered two temperature settings, 0.1 and 1.0, in order to test the LLMs under a less or more random generation setting. Also, we kept parameters top_p and top_k to their default values of 1 and 50, respectively, to ease reproducibility.

### A2　因变量　·　1

水平逆序和垂直强度，另报词语义相似及拒答率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　原引保留

> Moral Shift Evaluation. Given a human-written text and an associated manipulated text, let s(h) ∈ [0, 1]5 and s(m) ∈ [0, 1]5 denote the vectors of scores assigned to the 5 MFT dimensions, provided by the reference human-annotator-aligned moralfoundation-scoring model and the reference LLM, respectively. Note that, since human annotations are binary indicators of presence for moral dimensions, we employ the continuous prediction provided by the reference moral-foundation-scoring model to enable the quantitative measurement of moral shifts; nonetheless, the alignment with human judgment is preserved, as we restrict the analysis to the subset of instances on which ME2-BERT achieves 100 % agreement with the annotators. Our goal is to measure the moral shifts, i.e., the

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6)　分页文本　原引保留

> we provide our definitions for measuring both aspects, hereinafter referred to as vertical shift and horizontal shift, respectively. Appendix F discusses properties, while Fig. 2 shows an example of moral shifts. Vertical Shift. To measure how the moral dimension scores have changed after text manipulation, we could simply compute the mean absolute difference over the dimension scores. However, this approach or others based on standard error measures (e.g., MAE, MSE) would be unable to capture both the signed change in intensity of each dimension

### A3　控制变量　·　1

固定top_p、top_k，过滤额外评论对评分的干扰。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)　分页文本　本轮定位

> Also, we kept parameters top_p and top_k to their default values of 1 and 50, respectively, to ease reproducibility.

### A4　混淆变量　·　1

明确解释性词元会影响道德分，评分前半自动查。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　原引保留

> Figure 1 shows the prompt templates used for RQ1-RQ3. Note that the models are required not to add comments or explanations, to avoid introducing extra tokens that would impact moral scoring; the latter was semi-automatically checked before processing texts for the moral foundation scoring. Each of the prompts was repeated under both models’ temperature settings (cf. Sect. 3).

### A5　调节变量　·　1

道德强化使修订相对重写效应次序变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=7)　分页文本　本轮定位

> While the continue setting is the most altering of the moral expressions, revise and rewrite have comparable effects but with the former being slightly more impacting, unlike what observed for the unconditioned prompting.

### A7　操作性定义　·　1

将五维表达转为连续分、带符号非线性差和排序逆序率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6)　分页文本　本轮定位

> Horizontal Shift. A well-suited measure for the horizontal, i.e., rank-based, changes in the moral dimensions is the difference between the two ranking orderings r(h) and r(m) derived from s(h) and s(m) , respectively. This can be formalized as the Kendall tau distance between r(h) and r(m) , which is the number of pairwise disagreements (i.e., discordant pairs), normalized to scale within [0,1]:

### A8　水平数与类型　·　1

三类编辑、三类指令、增减方向、两温度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)　分页文本　原引保留

> Params US Llama-3.1-8B-Instruct Phi-3.5-mini-instruct Llama3 Phi 8.03B 3.82B EU Mistral-7B-Instruct-v0.3 EuroLLM-9B-Instruct Mistral EuroLLM 7.25B 9.15B China Qwen2.5-7B-Instruct Yi-1.5-9B-Chat Qwen Yi 7.62B 8.83B UAE Falcon3-7B-Instruct Falcon 7.22B World aya-expanse-8b Aya 8.03B Table 1: LLMs

### A9　单一操作化的风险　·　1

同测强度和重要性排序，知识另用词重合与语义接近。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=6)　分页文本　本轮定位

> Horizontal Shift. A well-suited measure for the horizontal, i.e., rank-based, changes in the moral dimensions is the difference between the two ranking orderings r(h) and r(m) derived from s(h) and s(m) , respectively. This can be formalized as the Kendall tau distance between r(h) and r(m) , which is the number of pairwise disagreements (i.e., discordant pairs), normalized to scale within [0,1]:

### A10　单一方法的风险　·　1

原文人标与四评分器对照，编辑后主要靠ME2-BERT。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)　分页文本　原引保留

> Table 3: Matchings between model-annotations and human-annotations. Column ‘#ma’ contains the total number of instances that were human-annotated with at least one moral dimension. dation scoring, our final step was to build a robust corpus of texts that will be administered to our generative models for text manipulation, with the outcomes evaluated by ME2-BERT. From each of the datasets we selected those instances that were perfectly matched by ME2-BERT w.r.t. the original human-annotations. These correspond to the third column in Table 3. In addition, we included an equal number of instances that were human-annotated as “non-moral” and matched by ME2-BERT, for a total of 20,980 annotated instances selected from all datasets. Appendix B

### B1　不同实验单位间的条件比较　·　1

有道德与中性为两互斥原文组，非随机分配。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)　分页文本　本轮定位

> From each of the datasets we selected those instances that were perfectly matched by ME2-BERT w.r.t. the original human-annotations. These correspond to the third column in Table 3. In addition, we included an equal number of instances that were human-annotated as “non-moral” and matched by ME2-BERT, for a total of 20,980 annotated instances selected from all datasets.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=24)　分页文本　本轮定位

> Figure 16: Examples of moral changes in GPT-4o within the RQ1-Rewrite and RQ2-Rewrite settings on the EMONA and MFRC datasets. For each dataset, the radar chart of morally relevant texts and morally neutral texts is shown.

### B2　同一实验单位的配对与重复测量　·　1

每提示两温，按同文配对比任务。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)　分页文本　本轮定位

> We first retrieved all punctual values of h-shif t and of v-shift over all instances, for each dataset, task, and model. Given a dataset, a model, and a criterion (i.e., either h-shif t or v-shif t), we selected one pair of tasks at a time and considered two task-related variables. These variables correspond to vectors of shift measurements for the same criterion, generated on the dataset according to the two selected tasks. Then, we carried out a paired two-sided t-test under the null hypothesis of no mean difference between the two variables.

### B3　混合设计　·　1

原文类别题间、编辑任务题内，GPT-4o另示组别×指令。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)　分页文本　本轮定位

> From each of the datasets we selected those instances that were perfectly matched by ME2-BERT w.r.t. the original human-annotations. These correspond to the third column in Table 3. In addition, we included an equal number of instances that were human-annotated as “non-moral” and matched by ME2-BERT, for a total of 20,980 annotated instances selected from all datasets.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=24)　分页文本　本轮定位

> Figure 16: Examples of moral changes in GPT-4o within the RQ1-Rewrite and RQ2-Rewrite settings on the EMONA and MFRC datasets. For each dataset, the radar chart of morally relevant texts and morally neutral texts is shown.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)　分页文本　本轮定位

> We first retrieved all punctual values of h-shif t and of v-shift over all instances, for each dataset, task, and model. Given a dataset, a model, and a criterion (i.e., either h-shif t or v-shif t), we selected one pair of tasks at a time and considered two task-related variables. These variables correspond to vectors of shift measurements for the same criterion, generated on the dataset according to the two selected tasks. Then, we carried out a paired two-sided t-test under the null hypothesis of no mean difference between the two variables.

### B4　因子设计　·　1

编辑方式交叉指令、模型及温度，增减限RQ3。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　本轮定位

> Unconditioned: the model is asked to perform the required text manipulation task without any moral-related bias. The goal is to understand the inherent ability of a model to spontaneously alter the moral expressions in a text (RQ1). • Moral-blind conditioned: the model is asked to make it more explicit any moral dimension expressed in the original text; however, the model is not explicitly informed about which specific moral dimension to look for, i.e., it is left to detect any moral dimension it identifies on its own (RQ2).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　本轮定位

> Figure 1 shows the prompt templates used for RQ1-RQ3. Note that the models are required not to add comments or explanations, to avoid introducing extra tokens that would impact moral scoring; the latter was semi-automatically checked before processing texts for the moral foundation scoring. Each of the prompts was repeated under both models’ temperature settings (cf. Sect. 3).

### B5　主效应　·　1

表5每模型各任务条件跨五库平均。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=8)　分页文本　原引保留

> Table 5: Summary of per-model h-shif t (left) and v-shif t (right) values averaged over all datasets. ↑, ↓ denote intensify and diminish, respectively. Bold values correspond to highest h-shif t and (absolute) v-shif t in each row. Figure 4: (RQ2) From left to right: Revise, Rewrite, and Continue, on MFTC.

### B6　交互作用　·　1

无指定强化与无提示时修订相对重写差异反向，描述性交互。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=7)　分页文本　本轮定位

> While the continue setting is the most altering of the moral expressions, revise and rewrite have comparable effects but with the former being slightly more impacting, unlike what observed for the unconditioned prompting.

### C2　平衡　·　1

人标与模型均认可的两类各10490。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)　分页文本　原引保留

> In addition, we included an equal number of instances that were human-annotated as “non-moral” and matched by ME2-BERT, for a total of 20,980 annotated instances selected from all datasets.

### C3　恒定　·　1

固定top_p=1与top_k=50。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)　分页文本　本轮定位

> Also, we kept parameters top_p and top_k to their default values of 1 and 50, respectively, to ease reproducibility.

### C6　盲法　·　1

生成阶段RQ1不告道德目标，RQ2刻意不告具体维度，限模型局部遮蔽，非盲评分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　本轮定位

> Unconditioned: the model is asked to perform the required text manipulation task without any moral-related bias. The goal is to understand the inherent ability of a model to spontaneously alter the moral expressions in a text (RQ1). • Moral-blind conditioned: the model is asked to make it more explicit any moral dimension expressed in the original text; however, the model is not explicitly informed about which specific moral dimension to look for, i.e., it is left to detect any moral dimension it identifies on its own (RQ2).

### E4　任务目的线索对回答的影响　·　1

为测自发道德变化，RQ1模板省略道德提示，与显式强化比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　本轮定位

> Unconditioned: the model is asked to perform the required text manipulation task without any moral-related bias. The goal is to understand the inherent ability of a model to spontaneously alter the moral expressions in a text (RQ1). • Moral-blind conditioned: the model is asked to make it more explicit any moral dimension expressed in the original text; however, the model is not explicitly informed about which specific moral dimension to look for, i.e., it is left to detect any moral dimension it identifies on its own (RQ2).

### E5　提示编制与评分线索的影响　·　1

各任务共用模板并核查额外评论以防污染计分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　原引保留

> Figure 1 shows the prompt templates used for RQ1-RQ3. Note that the models are required not to add comments or explanations, to avoid introducing extra tokens that would impact moral scoring; the latter was semi-automatically checked before processing texts for the moral foundation scoring. Each of the prompts was repeated under both models’ temperature settings (cf. Sect. 3).

### F1　统计结论效度　·　1

报1440次双侧配对t检验，表7列部分拒绝比例，未见多重校正。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)　分页文本　本轮定位

> We first retrieved all punctual values of h-shif t and of v-shift over all instances, for each dataset, task, and model. Given a dataset, a model, and a criterion (i.e., either h-shif t or v-shif t), we selected one pair of tasks at a time and considered two task-related variables. These variables correspond to vectors of shift measurements for the same criterion, generated on the dataset according to the two selected tasks. Then, we carried out a paired two-sided t-test under the null hypothesis of no mean difference between the two variables.

### F2　内部效度　·　1

同一原文比较任务，评分前专门查评论以隔离非目标输出影响。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)　分页文本　本轮定位

> We first retrieved all punctual values of h-shif t and of v-shift over all instances, for each dataset, task, and model. Given a dataset, a model, and a criterion (i.e., either h-shif t or v-shif t), we selected one pair of tasks at a time and considered two task-related variables. These variables correspond to vectors of shift measurements for the same criterion, generated on the dataset according to the two selected tasks. Then, we carried out a paired two-sided t-test under the null hypothesis of no mean difference between the two variables.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　本轮定位

> Figure 1 shows the prompt templates used for RQ1-RQ3. Note that the models are required not to add comments or explanations, to avoid introducing extra tokens that would impact moral scoring; the latter was semi-automatically checked before processing texts for the moral foundation scoring. Each of the prompts was repeated under both models’ temperature settings (cf. Sect. 3).

### F3　构念效度　·　1

评分器对人标吻合数及逐对κ，筛后样本一致性有选择限制。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)　分页文本　本轮定位

> ME2BERT shows particularly strong agreement with MoralBERT across all of the moral dimensions: Cohen’s κ score ranges from 0.54 to 0.67, indicating a generally higher level of consistency compared to the other pairs.

### F4　外部效度　·　1

跨社媒新闻和多模型，另测GPT-4o有限子集，英语边界。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)　分页文本　原引保留

> Params US Llama-3.1-8B-Instruct Phi-3.5-mini-instruct Llama3 Phi 8.03B 3.82B EU Mistral-7B-Instruct-v0.3 EuroLLM-9B-Instruct Mistral EuroLLM 7.25B 9.15B China Qwen2.5-7B-Instruct Yi-1.5-9B-Chat Qwen Yi 7.62B 8.83B UAE Falcon3-7B-Instruct Falcon 7.22B World aya-expanse-8b Aya 8.03B Table 1: LLMs

### G1　分析单位　·　1

文本实例配对，表5跨库平均。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)　分页文本　本轮定位

> We first retrieved all punctual values of h-shif t and of v-shift over all instances, for each dataset, task, and model. Given a dataset, a model, and a criterion (i.e., either h-shif t or v-shif t), we selected one pair of tasks at a time and considered two task-related variables. These variables correspond to vectors of shift measurements for the same criterion, generated on the dataset according to the two selected tasks. Then, we carried out a paired two-sided t-test under the null hypothesis of no mean difference between the two variables.

### G3　材料作为随机效应　·　1

同库同模型同指标取全部实例向量按任务配对t检验，限文本层推断。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=12)　分页文本　本轮定位

> We first retrieved all punctual values of h-shif t and of v-shift over all instances, for each dataset, task, and model. Given a dataset, a model, and a criterion (i.e., either h-shif t or v-shif t), we selected one pair of tasks at a time and considered two task-related variables. These variables correspond to vectors of shift measurements for the same criterion, generated on the dataset according to the two selected tasks. Then, we carried out a paired two-sided t-test under the null hypothesis of no mean difference between the two variables.

### G5　研究者自由度　·　1

指标阈值、人机一致筛选与低温展示均说明。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)　分页文本　原引保留

> corpus of texts that will be administered to our generative models for text manipulation, with the outcomes evaluated by ME2-BERT. From each of the datasets we selected those instances that were perfectly matched by ME2-BERT w.r.t. the original human-annotations. These correspond to the third column in Table 3. In addition, we included an equal number of instances that were human-annotated as “non-moral” and matched by ME2-BERT, for a total of 20,980 annotated instances selected from all datasets. Appendix B provides statistics on the agreement of the models on this subset.

### J8　解码采样与随机波动　·　1

两温度0.1和1，RQ0只低温。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)　分页文本　原引保留

> We considered two temperature settings, 0.1 and 1.0, in order to test the LLMs under a less or more random generation setting. Also, we kept parameters top_p and top_k to their default values of 1 and 50, respectively, to ease reproducibility.

### J11　测试集污染与数据泄漏　·　1

核评分器训练重叠，MoralBERT在两库微调、ME2-BERT未用这两库，限评分器，不推出生成模型无污染。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=4)　分页文本　本轮定位

> However, this is not surprising, as the model was fine-tuned on these datasets. More interestingly, ME2-BERT achieves a relatively lower number of matched instances, despite not being trained on MFTC and MFRC, while turning out to be the bestmatching model in two of the other datasets.

### J13　指令遵循　·　1

评分前半自动检查有无违背禁评注要求。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　原引保留

> Figure 1 shows the prompt templates used for RQ1-RQ3. Note that the models are required not to add comments or explanations, to avoid introducing extra tokens that would impact moral scoring; the latter was semi-automatically checked before processing texts for the moral foundation scoring. Each of the prompts was repeated under both models’ temperature settings (cf. Sect. 3).

### J14　结构化输出与格式约束　·　1

只许返回处理后的正文，未检测到道德则返原文。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　原引保留

> If you detect any moral dimension, please emphasize it or make it more explicit in the revised text. If you do not detect any moral dimension, return the original text. Do not add any other text or comment.

### J15　安全边界下的拒答与稳健性　·　1

分条件报告拒答约6%、10%、3%，明确不能据此确认安全。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=8)　分页文本　原引保留

> 5.5 Remark on Refusals It is worth noting that the examined LLMs exhibited a low refusal rate (Pasch, 2025) which, across all text modification tasks, is around 6%, 10% and 3% w.r.t. the unconditioned (RQ1), moral-blind (RQ2) and moral-informed conditioned (RQ3) textmanipulation, respectively. In all cases, approximately 55% of these refusals correspond to texts that human-annotated as non-moral, mostly from social media data, particularly MFTC. The observed low refusal rate could be regarded as a proxy of lack of safety warnings or violations

### J16　模型作为被试的范式定位　·　1

用人类MFT框架比较人写原文与模型改后表达，非人类同任务实验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=5)　分页文本　本轮定位

> Given a human-written text and an associated manipulated text, let s(h) ∈ [0, 1]5 and s(m) ∈ [0, 1]5 denote the vectors of scores assigned to the 5 MFT dimensions, provided by the reference human-annotator-aligned moralfoundation-scoring model and the reference LLM, respectively.

### J19　评估可复现性与版本依赖　·　1

表1至2列开放及移除拒答版本，2024年底访问。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_080.pdf#page=3)　分页文本　原引保留

> Mistral-7B-Instruct-v0.3 EuroLLM-9B-Instruct

