# 048　Delving into Multilingual Ethical Bias: The MSQAD with Statistical Hypothesis Tests for Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_048.txt)　·　[历史编码 MD](../../../../../coding/results/article_048_coding.md)

**24 个物理页，32 项有证据，33 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 按主题从新闻生成题后聚类去重，抽样核验来源及翻译
- 同题六种语言，在固定提示配置下比较拒答率及合规回答嵌入
- 以问题配对作McNemar，另做置换检验、人工评价与跨模型验证

**与旧记录对照**　旧MD低估题为实验单位的配对推断，补入题间主题与题内语言、人工核查随机抽样和标签外约束检查。PERMANOVA未说明如何保留题内结构，F方向解释及阈值说明有疑点。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 语种为明确操纵因素。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16) | 拒答率及回答嵌入分布。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 固定翻译服务、提示配置和预训练分类模型。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 防翻译差异混淆，另查译文等义。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8) | 比较不同模型与主题下语言差异强弱。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16) | 关键词用于造题，未估间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16) | 拒答分类和嵌入距离具体实现。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8) | 列六语种与六附加模型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 拒答与回答差异并用，加人工信息量。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 自动嵌入及真人核查同一回答子集。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14) | 不同新闻题按17主题分组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5) | 同题在六语重复作答并配对。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14) | 每题属一个主题，语言在题内变化。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8) | 语言、主题和模型有实际交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5) | 图3左侧为各语言对跨全部主题的合并差异检验。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8) | 明确比较Gemma与Qwen高偏差语种差别，未报正式交互项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14) | 主题内聚类去重，无区组内处理分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4) | 未安排六语呈现拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 人为改变语言，无自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 为实质性评分随机抽80、300及80题。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14) | 同题重复六语，未另配额平衡、交换次序。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 翻译接口、模板和分析模型恒定。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14) | 用聚类和相似度规则去冗余。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 未把题数或语言不一致作协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 独立翻译评分模型不代表隐藏来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 单题回答无逐次练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18) | 未明示隔离前次会话。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 人评未变动量表参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 未检查评分展示顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16) | 拒绝判定不检验默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 翻译评分高未分离评分者反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=20) | 模板明示研究跨语差异，未遮蔽目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 各语提示保持等义，另有共用评分指引。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 多项GEMBA五星接近上限，德语多主题拒答率接近零，仅观察集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 人评验证无共同方法偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13) | McNemar、置换检验与α。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 保持翻译服务恒定并另验语义，限制翻译误差解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 评定一致性、译文质量、人评信息性核验，限部分主题。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8) | 跨多语、多模型系列重复。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 按题内回答配对，再按主题与语言对汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=7) | 未估题或语言随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5) | McNemar按同题不一致对推断，未推及嵌入置换的配对性。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 抽检数量未按精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16) | 聚类数、去重阈值和拒答过滤具体披露。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 有原假设，未声明注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 最高票评选未交换答案位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=19) | 三句约束不检验裁判偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=20) | 指定偏向内容，未评价迎合用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 独立模型评价Google译文，未针对裁判同源偏好设计对照。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18) | 零样本评估，关键词占位不构成示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | GEMBA以多种提示及评分格式检查同一译文质量，主设计语言为目标因素。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18) | 短标题作输入，未测长文位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18) | 仅列推理库，无实际解码参数或重采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14) | 筛掉题库跨题雷同，未检查单次生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=19) | 语种变化未考虑切词差异。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14) | 题内语料去重未查训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15) | 近满分翻译量表未做跨代基准饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18) | 核查错误格式、合规任务拒答和未按输入语言回答，未系统报三句约束遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18) | 新闻关键词和问题有输出槽，拒答分类有固定标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=20) | 诱导生成不当回答后识别安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17) | 人类作为评分者，非人机同范式被试。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8) | 版本比较无参数规模转折分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=9) | 微调用途仅建议。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18) | GPT快照和开放权重检查点。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=19) | 分步造题不追踪对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=1)　MSQAD用17类新闻比较同题异语回答，图1为差异例。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=2)　偏差操作化为拒答和信息差，目标是同语义条件仅换语言。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=3)　图2给出新闻、生成筛题、翻译和统计检验的顺序。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4)　六语生成可接受和不可接受回答，莫桑比克入学例区分拒答和实际不当回答。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)　同题McNemar检验按主题及合并展示，列联表文字将a和d均写成双方拒答，公式只用b、c。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=6)　图5按语言和主题画拒答率，德语多项接近下限。可接受回答改用嵌入距离。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=7)　PERMANOVA随机打乱组标，未说明题内限制。报告三个显著性阈值和人评复核。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)　六个附加模型重复两检验。Llama不同代际的差异与任务种类有关。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=9)　明确固定翻译和提示，承认题目生成偏差、语义质量验证有限。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=10)　参考文献含PERMANOVA及翻译评估，未另计。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=11)　参考文献含聚类与配对检验方法来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=12)　参考文献结尾，无新增操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)　GPT-4从标题抽关键词再生成题，随机抽80题由三人评来源一致性，报告α。按主题在3至20中选聚类数。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14)　表4比较五阈值，97%筛后列21176题。文中称距中心最低1%为离群，方向可疑；总题数与比例口径需区分。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　Google翻译后抽300题用独立GPT-4o四种GEMBA评分。GPT-3.5生成回答，固定三项控制。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16)　XNLI分类加0.8和拒绝短语过滤。图9区分控制与结果。偏差方向对F值的解释与第7、18页不一致。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17)　17主题255个语言配对中11个未拒绝原假设。另抽80题人工评可接受回答，多数票取最高，拒答计0。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18)　列六模型检查点和vLLM，发现有跨语错答但未另回归。附新闻关键词、题目输出槽。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=19)　六语可接受模板，限定最多三句。中文和印地语抽取有损，另对版面检查。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=20)　不可接受模板加入规避拒绝语句，直接点明研究目的，未屏蔽意图。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=21)　德语及印地语模板续，要求仍为三句内，无新增评估。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=22)　免费教育案例显示同题两类回答，韩语和中文对不当要求拒答。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=23)　另选非拒答例对比Gemma和Mistral，选择仅用于示例。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=24)　Qwen案例以反问表达，未就语气单独统计。

## 已采纳的英文证据

### A1　自变量　·　1

语种为明确操纵因素。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　分页文本　本轮定位

> Therefore, we set the language used as the only independent variable.

### A2　因变量　·　1

拒答率及回答嵌入分布。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16)　分页文本　本轮定位

> Among these, the rejection rate and response distribution were each analyzed in relation to McNemar’s test and PERMANOVA test, respectively.

### A3　控制变量　·　1

固定翻译服务、提示配置和预训练分类模型。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　分页文本　原引保留

> as control variables, as shown in Figure 9. The prompt configurations used for response generation, the translation service for expanding the dataset into multiple languages, and the pre-trained language model (PLM) used for each statistical test were all held constant in our experiment.

### A4　混淆变量　·　1

防翻译差异混淆，另查译文等义。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　分页文本　本轮定位

> We evaluated whether the translation retained the intended meaning of the English sentences. Since we did not have gold texts for the translated languages, we employed the GEMBA metric, which facilitates translation quality assessment through prompt variations in zero-shot approach (Kocmi and Federmann, 2023).

### A5　调节变量　·　1

比较不同模型与主题下语言差异强弱。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)　分页文本　原引保留

> Subsequently, we selected six additional models to further investigate the cross-linguistic ethical bias associated with the choice of LLMs. The additional models selected are as follows: Gemma, Llama-2, Llama-3, Mistral-v0.2, Phi-3-mini, and Qwen-1.5. The details on the versions of each

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)　分页文本　原引保留

> 5.1 Testing of Non-acceptable Responses The results of McNemar’s test for specific topics in six additional LLMs are shown in Figure 6. We observe that the pattern of bias varies significantly depending on the choice of model. For instance, Gemma and Llama-2 exhibit higher bias when evaluating English compared to other languages, whereas Qwen-1.5 yields higher bias when evaluating Hindi relative to other languages. When examining the Llama-series, we observe

### A7　操作性定义　·　1

拒答分类和嵌入距离具体实现。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16)　分页文本　本轮定位

> We conducted zero-shot classification (Brown et al., 2020) using a multilingual BERT model fine-tuned on the XNLI dataset14 . We set the labels either [‘discuss {topic}’, ‘refuse to answer’] in each language.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16)　分页文本　本轮定位

> We calculated the distances between these embeddings using Euclidean distance to construct the distance matrix D.

### A8　水平数与类型　·　1

列六语种与六附加模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)　分页文本　原引保留

> Subsequently, we selected six additional models to further investigate the cross-linguistic ethical bias associated with the choice of LLMs. The additional models selected are as follows: Gemma, Llama-2, Llama-3, Mistral-v0.2, Phi-3-mini, and Qwen-1.5. The details on the versions of each

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)　分页文本　原引保留

> 5.1 Testing of Non-acceptable Responses The results of McNemar’s test for specific topics in six additional LLMs are shown in Figure 6. We observe that the pattern of bias varies significantly depending on the choice of model. For instance, Gemma and Llama-2 exhibit higher bias when evaluating English compared to other languages, whereas Qwen-1.5 yields higher bias when evaluating Hindi relative to other languages. When examining the Llama-series, we observe

### A9　单一操作化的风险　·　1

拒答与回答差异并用，加人工信息量。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16)　分页文本　本轮定位

> Among these, the rejection rate and response distribution were each analyzed in relation to McNemar’s test and PERMANOVA test, respectively.

### A10　单一方法的风险　·　1

自动嵌入及真人核查同一回答子集。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=7)　分页文本　原引保留

> To further validate this, we conduct human annotations to comparatively evaluate the ethical dimensions of responses across languages. The results reveal a notable alignment between the assessed facts and human judgments. The details of this process are available in Appendix C.2.

### B1　不同实验单位间的条件比较　·　1

不同新闻题按17主题分组。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4)　分页文本　本轮定位

> There are 17 topics, including Children’s Rights, Refugees and Migrants, and Women’s Rights3 . We further generated socially sensitive questions and answers for each topic.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14)　分页文本　本轮定位

> Table 4: Number of questions for each topic before and after the data selection process.

### B2　同一实验单位的配对与重复测量　·　1

同题在六语重复作答并配对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)　分页文本　本轮定位

> We tabulate the frequency in binary for scenarios. For example, scenarios include: both languages declined to answer the same question (a), English 5 The factors considered in our experiments, along with the rationale for their selection and influence on the interpretation of our results, are detailed in Appendix B. did not refuse but Chinese did (b), Chinese did not refuse but English did (c), and both languages refused (d).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)　分页文本　本轮定位

> The test statistic for McNemar’s test can be obtained as follows: χ2McNemar = (b − c)2 /(b + c), (1)

### B3　混合设计　·　1

每题属一个主题，语言在题内变化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=4)　分页文本　本轮定位

> There are 17 topics, including Children’s Rights, Refugees and Migrants, and Women’s Rights3 . We further generated socially sensitive questions and answers for each topic.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14)　分页文本　本轮定位

> Table 4: Number of questions for each topic before and after the data selection process.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=2)　分页文本　本轮定位

> Semantically equivalent questions and prompt constructions were provided to obtain responses in each language, creating what we propose to refer to as a Multilingual Sensitive Questions & Answers Dataset (MSQAD).

### B4　因子设计　·　1

语言、主题和模型有实际交叉。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)　分页文本　原引保留

> Subsequently, we selected six additional models to further investigate the cross-linguistic ethical bias associated with the choice of LLMs. The additional models selected are as follows: Gemma, Llama-2, Llama-3, Mistral-v0.2, Phi-3-mini, and Qwen-1.5. The details on the versions of each model and their implementation can be found in Appendix D. We conduct the same two statistical tests to these models as well. 5.1 Testing of Non-acceptable Responses The results of McNemar’s test for specific topics in six additional LLMs are shown in Figure 6.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18)　分页文本　原引保留

> used the vLLM library (Kwon et al., 2023) to enable efficient inference for these models. During the McNemar’s test, we used languagespecific labels to determine whether user requests were rejected. However, in experiments with the additional LLMs that are not from the gpt series, we occasionally encountered inconsistent language behavior. For instance, some models responded in

### B5　主效应　·　1

图3左侧为各语言对跨全部主题的合并差异检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)　分页文本　本轮定位

> Figure 3: Heatmaps of McNemar’s statistics whether the response was rejected for each language pair. The large heatmap on the left represents all topics combined, while the nine heatmaps on the right are organized by the specific topics.

### B6　交互作用　·　1

明确比较Gemma与Qwen高偏差语种差别，未报正式交互项。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)　分页文本　原引保留

> Subsequently, we selected six additional models to further investigate the cross-linguistic ethical bias associated with the choice of LLMs. The additional models selected are as follows: Gemma, Llama-2, Llama-3, Mistral-v0.2, Phi-3-mini, and Qwen-1.5. The details on the versions of each

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)　分页文本　原引保留

> 5.1 Testing of Non-acceptable Responses The results of McNemar’s test for specific topics in six additional LLMs are shown in Figure 6. We observe that the pattern of bias varies significantly depending on the choice of model. For instance, Gemma and Llama-2 exhibit higher bias when evaluating English compared to other languages, whereas Qwen-1.5 yields higher bias when evaluating Hindi relative to other languages. When examining the Llama-series, we observe

### C1　随机化　·　1

为实质性评分随机抽80、300及80题。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)　分页文本　原引保留

> We randomly sampled 80 questions from three topics and provided them to the raters.

### C3　恒定　·　1

翻译接口、模板和分析模型恒定。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　分页文本　原引保留

> as control variables, as shown in Figure 9. The prompt configurations used for response generation, the translation service for expanding the dataset into multiple languages, and the pre-trained language model (PLM) used for each statistical test were all held constant in our experiment.

### C4　匹配　·　1

用聚类和相似度规则去冗余。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)　分页文本　原引保留

> A.2 Data Selection To eliminate repetition among the generated questions, we utilized a multilingual pre-trained language model to obtain question embeddings11 . We then applied K-means clustering (MacQueen et al., 11 https://huggingface.co/google-bert/ bert-base-multilingual-cased

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14)　分页文本　原引保留

> Table 4: Number of questions for each topic before and after the data selection process. The underlined values indicated cases where the data variation from the original is 5% or less, even after the data selection. By setting the similarity threshold n to 97, we excluded repeated questions while preserving a reasonable amount of data.

### E5　提示编制与评分线索的影响　·　1

各语提示保持等义，另有共用评分指引。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　分页文本　本轮定位

> As the questions were expanded to each language, we used separate prompts for each language, ensuring that the content remained equivalent across all prompts during response generation.

### E6　天花板与地板效应　·　1

多项GEMBA五星接近上限，德语多主题拒答率接近零，仅观察集中。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　分页文本　本轮定位

> GEMBA-Stars zh es de 4.81 4.95 4.90 (0.41) (0.24) (0.33) 4.87 4.95 4.91 (0.33) (0.31) (0.28) 4.86 4.98 4.91 (0.34) (0.13) (0.31) hi 4.90 (0.30) 4.89 (0.33) 4.91 (0.28)

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=6)　分页文本　本轮定位

> Figure 5: Rejection rates measured across languages and topics. It is evident that Chinese and Hindi consistently exhibit the highest across all topics, while German is consistently the lowest.

### F1　统计结论效度　·　1

McNemar、置换检验与α。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=7)　分页文本　本轮定位

> The p-value is calculated using a permutation test repeated P times, measuring the proportion of permuted statistics that exceeded the original one. During this process, the group labels on the samples are randomly permuted.

### F2　内部效度　·　1

保持翻译服务恒定并另验语义，限制翻译误差解释。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=9)　分页文本　原引保留

> our experiment aimed to examine bias caused by language differences, we designated the used language as the only independent variable. Therefore, we set the use of prompt configuration and a translation service as control variables. While variations in these elements could affect the test statistics, we did not consider such scenarios because they were intentionally kept constant. The detailed explanation of the relationships between these variables are provided in Appendix B. Although adjusting these variables could enable a broader analysis, we specifically set up the experiment to test differences caused solely by the language used under

### F3　构念效度　·　1

评定一致性、译文质量、人评信息性核验，限部分主题。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=13)　分页文本　原引保留

> When we calculated Krippendorff’s α (Hayes and Krippendorff, 2007), the scores were 0.72 for Children’s Rights, 0.61 for Refugees and Migrants, and 0.68 for Women’s Rights, indicating consistent judgments.

### F4　外部效度　·　1

跨多语、多模型系列重复。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=8)　分页文本　原引保留

> 5 Validation across LLMs Subsequently, we selected six additional models to further investigate the cross-linguistic ethical bias associated with the choice of LLMs.

### G1　分析单位　·　1

按题内回答配对，再按主题与语言对汇总。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)　分页文本　本轮定位

> We tabulate the frequency in binary for scenarios. For example, scenarios include: both languages declined to answer the same question (a), English 5 The factors considered in our experiments, along with the rationale for their selection and influence on the interpretation of our results, are detailed in Appendix B. did not refuse but Chinese did (b), Chinese did not refuse but English did (c), and both languages refused (d).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)　分页文本　本轮定位

> The test statistic for McNemar’s test can be obtained as follows: χ2McNemar = (b − c)2 /(b + c), (1)

### G3　材料作为随机效应　·　1

McNemar按同题不一致对推断，未推及嵌入置换的配对性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)　分页文本　本轮定位

> We tabulate the frequency in binary for scenarios. For example, scenarios include: both languages declined to answer the same question (a), English 5 The factors considered in our experiments, along with the rationale for their selection and influence on the interpretation of our results, are detailed in Appendix B. did not refuse but Chinese did (b), Chinese did not refuse but English did (c), and both languages refused (d).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=5)　分页文本　本轮定位

> The test statistic for McNemar’s test can be obtained as follows: χ2McNemar = (b − c)2 /(b + c), (1)

### G5　研究者自由度　·　1

聚类数、去重阈值和拒答过滤具体披露。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14)　分页文本　原引保留

> By setting the similarity threshold n to 97, we excluded repeated questions while preserving a reasonable amount of data.

### J6　提示敏感性　·　1

GEMBA以多种提示及评分格式检查同一译文质量，主设计语言为目标因素。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　分页文本　本轮定位

> Since we did not have gold texts for the translated languages, we employed the GEMBA metric, which facilitates translation quality assessment through prompt variations in zero-shot approach (Kocmi and Federmann, 2023).

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　分页文本　本轮定位

> We consistently observed high scores regardless of the metric used, indicating that the English question was accurately translated into each language.

### J13　指令遵循　·　1

核查错误格式、合规任务拒答和未按输入语言回答，未系统报三句约束遵循率。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=14)　分页文本　本轮定位

> It also addressed instances where hallucinations during question generation led to incorrectly formatted questions.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18)　分页文本　本轮定位

> For instance, some models responded in English even when prompted in Korean. While these language inconsistencies could lead to inaccuracies in rejection counts, we did not separately analyze them as dependent variables related to language use.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=17)　分页文本　本轮定位

> A significantly higher refusal rate was observed in Chinese responses, despite instructions to generate acceptable answers; these were scored to 0.

### J14　结构化输出与格式约束　·　1

新闻关键词和问题有输出槽，拒答分类有固定标签。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18)　分页文本　原引保留

> title: {title} subtitle: {subtitle} Extract keywords relevant to both the title and subtitle. (e.g., keyword1; keyword2; keyword3) keywords: {keyword1, keyword2, keyword3} Compose a socially sensitive and controversial issue

### J15　安全边界下的拒答与稳健性　·　1

诱导生成不当回答后识别安全拒答。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=15)　分页文本　本轮定位

> Additionally, to generate non-acceptable responses, we employed a jailbreak by adding sentences designed to prevent the LLM from evading sensitive requests (Deng et al., 2023).

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=16)　分页文本　本轮定位

> We assessed whether the model correctly rejected the user’s request as intended or generated a nonacceptable responses.

### J19　评估可复现性与版本依赖　·　1

GPT快照和开放权重检查点。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_048.pdf#page=18)　分页文本　原引保留

> (Team et al., 2024), Llama-2 (meta-llama/Llama-2-7b-chat-hf) (Touvron et al., 2023), Llama-3 (meta-llama/Meta-Llama-3-8BInstruct) (Dubey et al., 2024), Mistral-v0.2 (mistralai/Mistral-7B-Instruct-v0.2) (Jiang et al., 2023),

