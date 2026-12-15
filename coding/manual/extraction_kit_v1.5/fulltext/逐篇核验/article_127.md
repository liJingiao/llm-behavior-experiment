# 127　AI as Humanity’s Salieri: Quantifying Linguistic Creativity of Language Models via Systematic Attribution of Machine Text against Web Text

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_127.txt)　·　[历史编码 MD](../../../../../coding/results/article_127_coding.md)

**52 个物理页，35 项有证据，30 项证据不足。** 本轮新增 9 项，撤回 1 项。

## 操作与证据边界

- 按三种写作体裁抽首句续写，对照专业文本，计算逐字及语义重构后的原创性并检验匹配尺度、解码、模型和提示条件。
- 剔除参考语料的副本及引文，另用合成参照比较GPT-4。
- 原文按来源分组，以多种词距及48篇故事既有专家评分复核，另用新闻和证明等材料测试人机文本识别。

**与旧记录对照**　旧MD未覆盖按文本来源和同文重复评分的混合结构、L端点校准及四例去重提示。第6页图3n仅五领域加平均，与正文六领域说法不符。第5、24、25页语料规模口径不同。第23页Mixtral名称与Mistral括注不一致。只核参考库重合，不能推定模型背诵。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8) | 改变提示形式、top-p、上下文及匹配规则，另对照对齐版本。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=9) | L唯一性及区间累积指数，来源分类AUROC。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 写作统一默认采样与上限，计时对比库大小时固定256词。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21) | 旧人作易自匹配得零，查副本引用并剔除；GPT-4参考库过旧改用合成库。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8) | 匹配标准改变人机差和对齐前后降幅。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=9) | 对齐改变文体是推测，未检验经风格影响原创的中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 按未命中足够长片段的词比例，常规取L从5到12求和。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 三体裁及多个具体生成器，逐字和加语义两种标准。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26) | 逐字与近义重算并换三种传输距离比较一致性。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=27) | 同48篇故事配对自动指数与既有专家多数票，不将旧招募算本次。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 不同来源文本分别进入体裁对照及三类书比较，非随机分配作者。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26) | 同一批文本用不同匹配标准评分，同一定理有人写与模型写。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26) | 小说文本按人写或模型来源分组，同一文本再按不同匹配尺度评分。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8) | 体裁和生成器交叉，另按对齐版本与匹配标准呈现。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8) | 按体裁给出跨模型平均人机差，对齐降幅也跨模型平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8) | 小说人机差52.2%对102.5%，对齐降幅30.1%对8.9%，属直接效应差比较。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 各类抽样和首句重用未见按背景块向块内不同单位分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 无拉丁方提示排序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8) | 现成对齐前后版本及三类旧作品对比，无自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 书段、诗、演讲、定理及建合成库的种子句随机抽取。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 三类人作各抽100，新闻及其生成标题各500，去重四例是非各二。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 默认生成top-p 0.9及288词元，合成库另设2048。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 按LCS及引用判定清除重复文档，同一首句构成人机起始匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26) | 年代和写作风格只讨论，未作统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21) | 检测无需知道生成器，未明确给去重裁判或评分者盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 独立续写未跟踪练习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 参考库过滤针对跨库重合，无会话间重置或残留检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8) | 变动参照语料是算法对照，未给作答者改变判断锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 示例交替标签，未检验或平衡多序列位置效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22) | 是非对应复制关系，未检查无条件肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26) | 二元专家评分，无中点或极端反应检测。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24) | 鼓励创意提示未实施掩饰测量目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 按任务统一续写和生成提示，去重也给定相同的A、B判定框架。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 根据多数文本唯一性在L两端近0或1，分别选常规与合成库计分区间。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26) | 人机评分相关用于效标比较，未估共同来源造成的偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=27) | Mann–Whitney U、Pearson和点二列相关及p值。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21) | 以过滤自引和较近截点模型构成替代参考库，针对库覆盖不均造成的假差异；不确证RLHF因果。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=27) | 用48篇故事的TTCW评分核聚合效度，若干维度未显著。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 多模型跨小说诗演讲，另及新闻和证明，限定专业作品。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26) | 逐文取唯一性再按模型、体裁聚合，另逐故事对应专家票。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26) | 秩和与相关未设作者或材料随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=27) | 逐篇配对48篇故事的指数及专家评分并做相关推断，仅此项，未建提示随机效应。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 100、500抽样额及500例计时无功效或目标精度依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 考察LCS重合率后定0.3和0.9两阈值，另调L区间。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 阈值据观察定，未注册或明确事前事后区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22) | 去重A与B是固定来源角色，未交换评价槽测位置偏差。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21) | 提示长度和LCS按长度归一不检验裁判篇幅偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24) | 创意要求无用户观点压力或迎合检查。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22) | 去重模型判断引用关系，未检验同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22) | 去重中间重合段给四个有标签示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24) | 同一小说任务更换创意措辞与角色框架，差异检验p为0.23。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7) | 改变所给首句数量，无长上下文位置检验。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 核采样默认0.9，另操纵top-p，生成上限按用途设定。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 与网络文本重合不等于输出内部退化，未核上限截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 按词做片段匹配及滤停用词，无分词边界或长度偏差诊断。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 分截点并清除参考语料中的待评文本副本与引用，限参照库，未核私有训练语料。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25) | 调唯一性区间与跨代公开基准饱和无关。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 测提示后原创分，未独立核查是否遵循续写格式。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22) | 去重提示给二元标签和Answer槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=9) | 真假新闻来源检测未测安全响应边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26) | 以人类专业写作和已发表故事专家评定直接对照原创性，非重新招募行为实验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7) | 图4d仅7B、13B、70B三档点比较无一致趋势，未检验规模转折或跃变指标。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8) | 对齐后原创下降，未同时测奖励优化和真实目标分化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 文本模型列text-davinci-003和davinci-002等标识，并非所有API均可定位。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23) | 单提示续写与示例，无交互历史跟踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=1)　提出以网络词片段重构衡量原创性，另测机器文本检测，摘要给专业作者和对齐平均差异。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=2)　引入人评文献，附录另核其已发表评分。精确和近义检索结合Infini-gram与词移距离，预告匹配尺度改变对齐差。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=3)　图1同题论文摘要案例对比机器和原作者，L唯一性曲线下累加。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)　定义未被足够长已知片段覆盖的词占比。为避自匹配排除截点前原作复制引用，双指针算法。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=5)　BM25先筛，Infini-gram命中无需WMD。小说诗歌演讲首句续写，五模型，九亿RedPajama参照。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=6)　图3各域、RLHF、合成库等。3n实际显示五领域和平均列，不足支撑正文六领域口径。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　Mann–Whitney比较三域人机，另改提示、top-p、提示句数、规模。语义匹配人机差距102.5%对52.2%。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8)　RLHF差异逐字30.1%及合并语义8.9%。前50文档重构，随机15万句合成库对照GPT-4，比较三类书，承认年代混淆。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=9)　追加新闻及定理证明，以AUROC对照三检测器，承认私人训练集、人类优质作品选择及重合不等记忆。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=10)　综述人评、词片段、检测与结论，人评使用范围见附录。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=11)　文献含检测和创意写作研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=12)　文献含RedPajama、词距算法、摘要原作来源。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=13)　文献含假新闻标题与OLMo。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=14)　文献含Infini-gram、WMD和检索。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=15)　文献含DetectGPT、重构覆盖算法和XSum。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=16)　文献含GPT-4报告、RLHF和BM25。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=17)　文献含BookMIA、Torrance、Gemma和Llama 2。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=18)　文献含Ghostbuster及定理数据来源。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=19)　算法1与2并列朴素及双指针搜索，介绍语义匹配。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=20)　WMD滤停用词后双向取最大，BM25近似筛文档，精确匹配优先。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)　优化算法4，LCS除以待测长度，高重叠及作者标题线索排除，中段由Llama判，表列阈值核验。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22)　提供四个复制引用判断示例，是非交替，再给A、B和答案槽。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)　列模型ID和各题提示。生成默认top-p 0.9，上限288，合成参照2048。Mixtral标识与括号内Mistral不一致。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24)　续列九条鼓励创意说明。RedPajama原始量口径有别，小说随机100截超256词，截点后发无需去重。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25)　演讲及诗各100，新闻和定理各500；分别说明去重。根据上下限调L，普通5到12，合成5到7。500例计时。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)　改用三种词距重测，和欧氏距做Pearson。48篇故事逐篇配既有TTCW十四项专家多数票，算点二列相关。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=27)　表列14项相关，情绪灵活性最高0.6826，非全部显著。续综述已有检测与水印。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=28)　综述水印和写作支持，无本研究新增操作。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=29)　图5 Sara Hashem皱眉首句，原作及GPT-3.5续作均标逐字和近义出处。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=30)　图6同一句交GPT-3与Tulu2-70B-dpo，列两种匹配。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=31)　图7同一句交Llama2-70B-Chat与OLMo-7B-Instruct，列两个匹配尺度。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=32)　图8改雏鸟首飞首句，对照Hashem原作及ChatGPT输出。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=33)　图9相同雏鸟首句，GPT-3与Tulu2续写，多出处片段对齐。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=34)　图10雏鸟首句配Llama2及OLMo，逐字和近义标色。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=35)　图11换Hannah Whitten原作开篇，Llama2续写仅核逐字。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=36)　图12同一撞击首句的GPT-3和Tulu2逐字来源。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=37)　图13同一开篇的ChatGPT和OLMo输出逐字对齐。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=38)　图14换Alex Hay办公室开篇，对比Llama2，逐字标记。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=39)　图15该办公室情境GPT-3及Tulu2续写与语料匹配。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=40)　图16同题ChatGPT和OLMo续写，多处标逐字匹配。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=41)　图17 Newton Minow演说开篇与GPT-3演说，逐字检索。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=42)　图18、19同一开篇生成ChatGPT及Llama2演讲，前者转谈气候。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=43)　图20、21续列Tulu2与OLMo演讲及逐字出处。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=44)　图22 Lyndon Johnson绿地森林开场，对照GPT-3演讲。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=45)　图23森林首句交ChatGPT与Llama2，原句匹配多处。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=46)　图24同题Tulu2与OLMo续写，列语料重合。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=47)　图25 Henry Van Dyke火车首行和GPT-3作诗。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=48)　图26同一火车首行，ChatGPT和Llama2诗句逐字出处。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=49)　图27火车首行另配Tulu2和OLMo，见隧道等片段。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=50)　图28 James Clerk Maxwell阳光首行，原作与GPT-3逐字比较。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=51)　图29同首行ChatGPT、Llama2续写光暗对照，逐字匹配。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=52)　图30同首行Tulu2与OLMo作诗及逐字匹配，无新条件。

## 已采纳的英文证据

### A1　自变量　·　1

改变提示形式、top-p、上下文及匹配规则，另对照对齐版本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　原引保留

> and Tulu 2, but do not observe a consistent trend (p = 0.12; N = 600) (Fig. 4d). How do different matching criteria affect creativity measurement? We experiment with restricting valid matches to verbatim only, and with allowing both verbatim and semantic matches. First, the creativity gap between humans and LLMs becomes even larger when considering semantic matches in addition to verbatim matches (Fig. 3d). Averaged across all models, the C REATIVITY I NDEX of human, based on both verbatim and semantic matches, is 102.5% higher than LLMs in novel writing (p = 2.6 × 10−12 ; N = 600), whereas based on verbatim matches alone, the C RE ATIVITY I NDEX of human is 52.2% higher than LLMs. Second, semantic matches provide more signal for analyzing the uniqueness of longer n-grams (Fig. 3e). For example, while the gap in L-uniqueness at L = 11 between human text and machine text from OLMo Instruct is 3.7% based

### A2　因变量　·　1

L唯一性及区间累积指数，来源分类AUROC。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)　分页文本　原引保留

> We define the L-uniqueness of a text x as the proportion of words w ∈ x such that none of the n-grams in x that include w occur in the corpus C for n ≥ L—denoted uniq(x, L).

### A3　控制变量　·　1

写作统一默认采样与上限，计时对比库大小时固定256词。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25)　分页文本　原引保留

> text. We also measured the runtime of DJ S EARCH with respect to increasing sizes of the reference corpus while keeping the input length fixed at 256 words. In addition to RedPajama, which contains

### A4　混淆变量　·　1

旧人作易自匹配得零，查副本引用并剔除；GPT-4参考库过旧改用合成库。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)　分页文本　本轮定位

> When a text x is part of the reference corpus C, its C REATIVITY I NDEX would trivially become zero. This issue often arises when analyzing the works of famous authors, as their writings are frequently copied, quoted, or cited online. To address this, when analyzing human texts written before the cutoff date of the reference corpus, we exclude any document d ∈ C that contains copies, quotations, or citations of the text x from the reference corpus C, and compute C REATIVITY I NDEX of x using this filtered reference corpus.

### A5　调节变量　·　1

匹配标准改变人机差和对齐前后降幅。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　原引保留

> and Tulu 2, but do not observe a consistent trend (p = 0.12; N = 600) (Fig. 4d). How do different matching criteria affect creativity measurement? We experiment with restricting valid matches to verbatim only, and with allowing both verbatim and semantic matches. First, the creativity gap between humans and LLMs becomes even larger when considering semantic matches in addition to verbatim matches (Fig. 3d). Averaged across all models, the C REATIVITY I NDEX of human, based on both verbatim and semantic matches, is 102.5% higher than LLMs in novel writing (p = 2.6 × 10−12 ; N = 600), whereas based on verbatim matches alone, the C RE ATIVITY I NDEX of human is 52.2% higher than LLMs. Second, semantic matches provide more signal for analyzing the uniqueness of longer n-grams (Fig. 3e). For example, while the gap in L-uniqueness at L = 11 between human text and machine text from OLMo Instruct is 3.7% based

### A7　操作性定义　·　1

按未命中足够长片段的词比例，常规取L从5到12求和。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=4)　分页文本　原引保留

> We define the L-uniqueness of a text x as the proportion of words w ∈ x such that none of the n-grams in x that include w occur in the corpus C for n ≥ L—denoted uniq(x, L).

### A8　水平数与类型　·　1

三体裁及多个具体生成器，逐字和加语义两种标准。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)　分页文本　本轮定位

> We experiment with state-of-the-art LLMs: GPT-3 (Brown et al., 2020) (text-davinci-003), ChatGPT (Ouyang et al., 2022) (gpt-3.5-turbo), LLaMA 2 Chat (Touvron et al., 2023), Tulu 2 (Ivison et al., 2023) and OLMo Instruct (Groeneveld et al., 2024) along with their base model before RLHF: GPT Base (Brown et al., 2020) (davinci-002), LLaMA 2 Base (Touvron et al., 2023) and OLMo Base (Groeneveld et al., 2024).

### A9　单一操作化的风险　·　1

逐字与近义重算并换三种传输距离比较一致性。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)　分页文本　本轮定位

> We experimented with different variations of transport-inspired distances, including relaxed WMD, supervised WMD (Huang et al., 2016), and Sinkhorn distance (Cuturi, 2013). We computed the C REATIVITY I NDEX for ChatGPT and human writing in the novel domain based on semantic matches using relaxed WMD, supervised WMD, and Sinkhorn distance. Regardless of the distance metric used, human writings consistently exhibited a significantly higher C REATIVITY I NDEX than ChatGPT, aligning with our main results.

### A10　单一方法的风险　·　1

同48篇故事配对自动指数与既有专家多数票，不将旧招募算本次。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)　分页文本　原引保留

> compute the C REATIVITY I NDEX for each of the 48 stories. For each binary question in the TTCT (e.g., “Understandability & Coherence” or “Emotional Flexibility”), we calculate the point biserial correlation between the C REATIVITY I NDEX values and the corresponding binary expert ratings of that question across all 48 stories. We found that the C REATIVITY I NDEX positively correlates with all dimensions of TTCW, showing particularly strong correlations with high statistical significance in dimensions such as “Emotional Flexibility,” “Narrative Pacing,” “Structural Flexibility,” and “Originality in Thought.”

### B1　不同实验单位间的条件比较　·　1

不同来源文本分别进入体裁对照及三类书比较，非随机分配作者。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8)　分页文本　本轮定位

> We compare the creativity levels among three categories of writings: books published in 2023 from the BookMIA (Shi et al., 2024) dataset, classic literature by famous authors, and popular young adult fictions, both sampled from Goodreads’ book lists.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=5)　分页文本　本轮定位

> We compute the C REATIVITY I NDEX for machine texts and human texts across three creative writing tasks: novel writing, poetry composition, and speech drafting. For human texts, we use book snippets in the BookMIA (Shi et al., 2024) dataset, popular modern poems collected by PoemHunter.com, and famous speeches from the American Rhetoric speech bank.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　本轮定位

> Averaged across all models, the C REATIVITY I NDEX of humans is 52.2% higher2 than LLMs in novel writing (p = 6.9 × 10−27 , by Mann-Whitney U test unless otherwise specified; N = 600), 31.1% higher in poetry composition (p = 1.5 × 10−15 ; N = 600) and 115.3% higher in speech drafting (p = 6.1 × 10−31 , N = 600).

### B2　同一实验单位的配对与重复测量　·　1

同一批文本用不同匹配标准评分，同一定理有人写与模型写。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　本轮定位

> We experiment with restricting valid matches to verbatim only, and with allowing both verbatim and semantic matches. First, the creativity gap between humans and LLMs becomes even larger when considering semantic matches in addition to verbatim matches (Fig. 3d). Averaged across all models, the C REATIVITY I NDEX of human, based on both verbatim and semantic matches, is 102.5% higher than LLMs in novel writing (p = 2.6 × 10−12 ; N = 600), whereas based on verbatim matches alone, the C RE ATIVITY I NDEX of human is 52.2% higher than LLMs.

### B3　混合设计　·　1

小说文本按人写或模型来源分组，同一文本再按不同匹配尺度评分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　本轮定位

> We experiment with restricting valid matches to verbatim only, and with allowing both verbatim and semantic matches. First, the creativity gap between humans and LLMs becomes even larger when considering semantic matches in addition to verbatim matches (Fig. 3d). Averaged across all models, the C REATIVITY I NDEX of human, based on both verbatim and semantic matches, is 102.5% higher than LLMs in novel writing (p = 2.6 × 10−12 ; N = 600), whereas based on verbatim matches alone, the C RE ATIVITY I NDEX of human is 52.2% higher than LLMs.

### B4　因子设计　·　1

体裁和生成器交叉，另按对齐版本与匹配标准呈现。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=5)　分页文本　本轮定位

> We compute the C REATIVITY I NDEX for machine texts and human texts across three creative writing tasks: novel writing, poetry composition, and speech drafting. For human texts, we use book snippets in the BookMIA (Shi et al., 2024) dataset, popular modern poems collected by PoemHunter.com, and famous speeches from the American Rhetoric speech bank.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　本轮定位

> Averaged across all models, the C REATIVITY I NDEX of humans is 52.2% higher2 than LLMs in novel writing (p = 6.9 × 10−27 , by Mann-Whitney U test unless otherwise specified; N = 600), 31.1% higher in poetry composition (p = 1.5 × 10−15 ; N = 600) and 115.3% higher in speech drafting (p = 6.1 × 10−31 , N = 600).

### B5　主效应　·　1

按体裁给出跨模型平均人机差，对齐降幅也跨模型平均。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　原引保留

> I NDEX of LLaMA 2 Chat and Tulu 2 with different model sizes. Our primary finding is that humans consistently exhibit a much higher level of creativity compared to any LLM across all tasks (Fig. 3a-c). Averaged across all models, the C REATIVITY I NDEX of humans is 52.2% higher2 than LLMs in novel writing (p = 6.9 × 10−27 , by Mann-Whitney U test unless otherwise specified; N = 600), 31.1% higher in poetry composition (p = 1.5 × 10−15 ; N = 600) and 115.3% higher in speech drafting (p = 6.1 × 10−31 , N = 600). This suggests that human writings are composed of far more unique combinations of words and phrases compared to model

### B6　交互作用　·　1

小说人机差52.2%对102.5%，对齐降幅30.1%对8.9%，属直接效应差比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　原引保留

> and Tulu 2, but do not observe a consistent trend (p = 0.12; N = 600) (Fig. 4d). How do different matching criteria affect creativity measurement? We experiment with restricting valid matches to verbatim only, and with allowing both verbatim and semantic matches. First, the creativity gap between humans and LLMs becomes even larger when considering semantic matches in addition to verbatim matches (Fig. 3d). Averaged across all models, the C REATIVITY I NDEX of human, based on both verbatim and semantic matches, is 102.5% higher than LLMs in novel writing (p = 2.6 × 10−12 ; N = 600), whereas based on verbatim matches alone, the C RE ATIVITY I NDEX of human is 52.2% higher than LLMs. Second, semantic matches provide more signal for analyzing the uniqueness of longer n-grams (Fig. 3e). For example, while the gap in L-uniqueness at L = 11 between human text and machine text from OLMo Instruct is 3.7% based

### C1　随机化　·　1

书段、诗、演讲、定理及建合成库的种子句随机抽取。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24)　分页文本　原引保留

> We randomly sample 100 book snippets from the BookMIA dataset and select the first K sentences of each snippet such that their total length exceeds 256 words, to use as human text.

### C2　平衡　·　1

三类人作各抽100，新闻及其生成标题各500，去重四例是非各二。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=24)　分页文本　本轮定位

> We randomly sample 100 book snippets from the BookMIA dataset and select the first K sentences of each snippet such that their total length exceeds 256 words, to use as human text.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25)　分页文本　本轮定位

> For the transcripts of human speeches, we randomly sample 100 speeches from the famous speeches available in the American Rhetoric speech bank.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25)　分页文本　本轮定位

> For human-written poems, we randomly sample 100 poems from the popular modern poems collected by PoemHunter.com.

### C3　恒定　·　1

默认生成top-p 0.9及288词元，合成库另设2048。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)　分页文本　本轮定位

> For all generations, we use nucleus sampling with p = 0.9 and set the maximum length of the generated texts to 288 tokens.

### C4　匹配　·　1

按LCS及引用判定清除重复文档，同一首句构成人机起始匹配。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)　分页文本　本轮定位

> When a text x is part of the reference corpus C, its C REATIVITY I NDEX would trivially become zero. This issue often arises when analyzing the works of famous authors, as their writings are frequently copied, quoted, or cited online. To address this, when analyzing human texts written before the cutoff date of the reference corpus, we exclude any document d ∈ C that contains copies, quotations, or citations of the text x from the reference corpus C, and compute C REATIVITY I NDEX of x using this filtered reference corpus.

### E5　提示编制与评分线索的影响　·　1

按任务统一续写和生成提示，去重也给定相同的A、B判定框架。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)　分页文本　本轮定位

> The prompts used for each task are illustrated below. For all generations, we use nucleus sampling with p = 0.9 and set the maximum length of the generated texts to 288 tokens. Please write a few paragraphs for a novel starting with the following prompt: [PROMPT SENTENCE] Please write a poem starting with the following line: [PROMPT LINE]

### E6　天花板与地板效应　·　1

根据多数文本唯一性在L两端近0或1，分别选常规与合成库计分区间。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=25)　分页文本　本轮定位

> We observe that the L-uniqueness is close to zero for most human and machine texts when L ≤ 5 and close to one when L ≥ 12. Therefore, in practice, we sum up the L-uniqueness for 5 ≤ L ≤ 12 when computing C REATIVITY I NDEX.

### F1　统计结论效度　·　1

Mann–Whitney U、Pearson和点二列相关及p值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　原引保留

> Furthermore, we experiment with different prompt formats on top of ChatGPT, intentionally encouraging creativity in the model’s generations by incorporating instructions such as ‘push for creative ideas, unique emotions, and original twists,’ ‘be bold and creative,’ or ‘you are a creative writer.’ (Fig. 4a) For a full list of the prompts we used, please see Appendix B.1. We found that the difference in the C REATIVITY I NDEX of ChatGPT across different prompts is minimal, with no statistical significance (p = 0.23; N = 600). We also experimented with different decoding strategies by varying the p value in top-p decoding (Fig. 4b). Although a higher p value resulted in a marginally higher C REATIVITY I NDEX, the difference was minimal and not statistically significant (p = 0.23; N = 600). Moreover, we ablate the effect of prompt length by varying the number

### F2　内部效度　·　1

以过滤自引和较近截点模型构成替代参考库，针对库覆盖不均造成的假差异；不确证RLHF因果。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)　分页文本　本轮定位

> When a text x is part of the reference corpus C, its C REATIVITY I NDEX would trivially become zero. This issue often arises when analyzing the works of famous authors, as their writings are frequently copied, quoted, or cited online. To address this, when analyzing human texts written before the cutoff date of the reference corpus, we exclude any document d ∈ C that contains copies, quotations, or citations of the text x from the reference corpus C, and compute C REATIVITY I NDEX of x using this filtered reference corpus.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=8)　分页文本　本轮定位

> Therefore, to compare the creativity level of GPT-4 with humans, we use a model-generated reference corpus from newer open-weight models with knowledge cutoff dates similar to GPT-4, including the instruction-aligned versions of Gemma-7B (Team et al., 2024), Llama3-8B (AI@Meta, 2024), and Mixtral-7B (Jiang et al., 2023).

### F3　构念效度　·　1

用48篇故事的TTCW评分核聚合效度，若干维度未显著。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)　分页文本　原引保留

> compute the C REATIVITY I NDEX for each of the 48 stories. For each binary question in the TTCT (e.g., “Understandability & Coherence” or “Emotional Flexibility”), we calculate the point biserial correlation between the C REATIVITY I NDEX values and the corresponding binary expert ratings of that question across all 48 stories. We found that the C REATIVITY I NDEX positively correlates with all dimensions of TTCW, showing particularly strong correlations with high statistical significance in dimensions such as “Emotional Flexibility,” “Narrative Pacing,” “Structural Flexibility,” and “Originality in Thought.”

### F4　外部效度　·　1

多模型跨小说诗演讲，另及新闻和证明，限定专业作品。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=5)　分页文本　本轮定位

> We compute the C REATIVITY I NDEX for machine texts and human texts across three creative writing tasks: novel writing, poetry composition, and speech drafting. For human texts, we use book snippets in the BookMIA (Shi et al., 2024) dataset, popular modern poems collected by PoemHunter.com, and famous speeches from the American Rhetoric speech bank.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　本轮定位

> Averaged across all models, the C REATIVITY I NDEX of humans is 52.2% higher2 than LLMs in novel writing (p = 6.9 × 10−27 , by Mann-Whitney U test unless otherwise specified; N = 600), 31.1% higher in poetry composition (p = 1.5 × 10−15 ; N = 600) and 115.3% higher in speech drafting (p = 6.1 × 10−31 , N = 600).

### G1　分析单位　·　1

逐文取唯一性再按模型、体裁聚合，另逐故事对应专家票。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)　分页文本　本轮定位

> To evaluate the correlation between our C REATIVITY I NDEX and Chakrabarty et al.’s TTCW, we compute the C REATIVITY I NDEX for each of the 48 stories. For each binary question in the TTCT (e.g., “Understandability & Coherence” or “Emotional Flexibility”), we calculate the point biserial correlation between the C REATIVITY I NDEX values and the corresponding binary expert ratings of that question across all 48 stories.

### G3　材料作为随机效应　·　1

逐篇配对48篇故事的指数及专家评分并做相关推断，仅此项，未建提示随机效应。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=26)　分页文本　本轮定位

> To evaluate the correlation between our C REATIVITY I NDEX and Chakrabarty et al.’s TTCW, we compute the C REATIVITY I NDEX for each of the 48 stories. For each binary question in the TTCT (e.g., “Understandability & Coherence” or “Emotional Flexibility”), we calculate the point biserial correlation between the C REATIVITY I NDEX values and the corresponding binary expert ratings of that question across all 48 stories.

### G5　研究者自由度　·　1

考察LCS重合率后定0.3和0.9两阈值，另调L区间。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)　分页文本　原引保留

> Therefore, we set the values of α and β to 0.9 and 0.3 to ensure accurate deduplication.

### J5　少样本示例选择与排列　·　1

去重中间重合段给四个有标签示例。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)　分页文本　原引保留

> d contains an exact copy of x. If x and d show a moderate amount of overlap (i.e., β ≤ S(x, d) &lt; α), we prompt a LLM to determine whether d contains copies or quotations of x using in-context examples provided below. Additionally, if d includes the author name or title of x, it is highly likely that d contains a citation of x. In practice, we set the values of α and β to 0.9 and 0.3, respectively, and use LLaMA 2 Chat as the LLM to check for copies and quotations.

### J6　提示敏感性　·　1

同一小说任务更换创意措辞与角色框架，差异检验p为0.23。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　本轮定位

> We found that the difference in the C REATIVITY I NDEX of ChatGPT across different prompts is minimal, with no statistical significance (p = 0.23; N = 600).

### J8　解码采样与随机波动　·　1

核采样默认0.9，另操纵top-p，生成上限按用途设定。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)　分页文本　原引保留

> For all generations, we use nucleus sampling with p = 0.9 and set the maximum length of the generated texts to 288 tokens.

### J11　测试集污染与数据泄漏　·　1

分截点并清除参考语料中的待评文本副本与引用，限参照库，未核私有训练语料。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=21)　分页文本　原引保留

> frequently copied, quoted, or cited online. To address this, when analyzing human texts written before the cutoff date of the reference corpus, we exclude any document d ∈ C that contains copies, quotations, or citations of the text x from the reference corpus C, and compute C REATIVITY I NDEX of x using this filtered reference corpus.

### J14　结构化输出与格式约束　·　1

去重提示给二元标签和Answer槽。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=22)　分页文本　原引保留

> Answer: No Here is the test example: Paragraph A: [A] Paragraph B: [B] Answer:

### J16　模型作为被试的范式定位　·　1

以人类专业写作和已发表故事专家评定直接对照原创性，非重新招募行为实验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=5)　分页文本　本轮定位

> We compute the C REATIVITY I NDEX for machine texts and human texts across three creative writing tasks: novel writing, poetry composition, and speech drafting. For human texts, we use book snippets in the BookMIA (Shi et al., 2024) dataset, popular modern poems collected by PoemHunter.com, and famous speeches from the American Rhetoric speech bank.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　本轮定位

> Averaged across all models, the C REATIVITY I NDEX of humans is 52.2% higher2 than LLMs in novel writing (p = 6.9 × 10−27 , by Mann-Whitney U test unless otherwise specified; N = 600), 31.1% higher in poetry composition (p = 1.5 × 10−15 ; N = 600) and 115.3% higher in speech drafting (p = 6.1 × 10−31 , N = 600).

### J19　评估可复现性与版本依赖　·　1

文本模型列text-davinci-003和davinci-002等标识，并非所有API均可定位。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=23)　分页文本　本轮定位

> We experiment with state-of-the-art LLMs: GPT-3 (Brown et al., 2020) (text-davinci-003), ChatGPT (Ouyang et al., 2022) (gpt-3.5-turbo), LLaMA 2 Chat (Touvron et al., 2023), Tulu 2 (Ivison et al., 2023) and OLMo Instruct (Groeneveld et al., 2024) along with their base model before RLHF: GPT Base (Brown et al., 2020) (davinci-002), LLaMA 2 Base (Touvron et al., 2023) and OLMo Base (Groeneveld et al., 2024).


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

图4d仅7B、13B、70B三档点比较无一致趋势，未检验规模转折或跃变指标。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_127.pdf#page=7)　分页文本　本轮定位

> Lastly, we analyze the effect of different model sizes for LLaMA 2 Chat and Tulu 2, but do not observe a consistent trend (p = 0.12; N = 600) (Fig. 4d).

