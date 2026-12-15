# 095　Do Large Language Models Latently Perform Multi-Hop Reasoning?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_095.txt)　·　[历史编码 MD](../../../../../coding/results/article_095_coding.md)

**20 个物理页，31 项有证据，34 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 按Wikidata关系筛题、模板化成对，随机替换实体或关系，逐层比较末位投影。
- 按召回梯度干预隐态，计算一致性导数，联合分SS、FS、SF、FF并跨规模比较。
- 用同位语及CoT式提示验证代理，再换真值首词元概率和匹配单跳正误子集核查结论。

**与旧记录对照**　旧MD因无传统中介模型否定A6，改按两步干预计路径。附录补出单跳正误分组、提示微调及分词排除。显著性和样本门槛不当成功效证据。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 换描述成分、干预隐态、改变已知线索。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7) | 实体首词元对数概率和双向负交叉熵。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 排复制并固定子集关系构成。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14) | 减词频偏置，排可直接复制输入的题。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8) | 规模增益因实体或关系替换而异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7) | 先检验描述到实体召回，再干预召回测一致性，无标准间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8) | 正梯度及首跳增加同时出现记SS。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5) | 三规模两替换方式。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 第二跳换真值概率复算。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 同位语改变输入，原题两个分数同源自输出分布。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=20) | 全对全错互斥题组，限附录材料比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 每题两种替换，三规模测同组题。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=20) | 单跳正误在题间，规模和层干预在题内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 规模交叉替换、规模交叉读数。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8) | 各规模各跳汇总52类题的频率，再报告峰值，不是跨层平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8) | 比较两类替换下双跳随规模的不同走势，无检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 同类换实体和分布匹配均无块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | CoT模板未拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 单跳对错分组无自然实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5) | 随机选同类型实体和预列干扰关系。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 类别降采样并配平正误子集。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=15) | 同一关系一套措辞。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 去重，匹配两组组合分布。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 按组合抽样未回归调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 隐去桥接名称是推理题，不是盲评。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 给前提不跟踪练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 不见前提示污染检验或清状态说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 已知前提不是参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 末位取隐态，未变序查偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 关系否定替换未测赞同偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 一致性分布非量表反应。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14) | 排答案复制未查目的暴露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=15) | 统一每关系模板并查语法。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6) | 国歌至总统子类首跳峰值.97/.92/1，限局部。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7) | 指标共享隐态未检同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 图9箱线给离散情况。第7页仅称显著，无检验名或p。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8) | 梯度干预和随机权重基线。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 同位语及已给答案的提示对比检验代理意义。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=10) | 单家族、单层、单一路径有局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8) | 对每题逐层判两步成败后统计组合频率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7) | 未建层级方差项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 题目正导数比例和配额匹配未见题项推断方法。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=16) | 每类超30未设功效或精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 去重复和标点分词改变项，再筛全对或全错。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 附加分析未声明预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 无选项或裁判换序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7) | 无长度偏好裁判。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 给事实未给用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7) | 比对自身预测无裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 给目标题已知事实非示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 图9成对改变Therefore连接词，限同信息的b/e、c/f、d/g。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14) | 两跳短题无深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 模型精度非解码，没写采样或贪心。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=17) | 测下一词概率非输出截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=17) | 排除加逗号改变分词的题且投影去词频偏置。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14) | 对齐知识有效日期未防训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6) | 个别事实峰值不是基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 答对单跳不等于遵循检查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=17) | 自由续写读下一词概率，无封闭槽或格式解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 无安全测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7) | 推理类比未实际使用人类行为范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19) | 三规模曲线首跳改善而次跳平，替换指标重验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7) | 干预召回未训练奖励代理。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 明示HuggingFace的LLaMA-2三规模权重及精度，未报提交号。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18) | 单提示前提非对话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=1)　以歌曲歌手的母亲为例，第一跳内部实体召回，第二跳是否据此使用其属性，联合而非只看答对。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=2)　Wikidata 45595对52种组合，LLaMA2三规模。约七成首跳、六成次跳、四成双跳；并非唯一预测路径。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=3)　定义两组三元关系及桥接实体，限制唯一或最知名宾语，用模板造一跳与两跳。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=4)　同一目标答案，直接名称对描述提及。研究改变前因是否增强桥接实体召回，再增强召回看下游知识使用。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)　取描述末位置隐态投词表，测实体名称首token对数概率，去偏置防词频干扰；同类型随机换实体或换关系，算提高比例。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6)　实体替换峰.71/.72/.78，关系.63/.64/.76。11类在三规模两换法均强。用一跳与两跳预测相似测第二跳。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)　负双向平均交叉熵，降低真值选择影响。沿EntRec最陡方向替换激活，α=0时一致性导数正计第二跳，不估标准中介效应。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8)　随机初始化校验.5，末层人工填.5；第二跳不随规模提升，另验真答案概率。双跳SS与另三类分开，强联合阈值.64与摘要超80%口径需区分。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=9)　图5末层人为用首跳频率乘.5。承认只看单层路径非端到端，可能低估真实能力。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=10)　承认Wikidata唯一性及首token、logit lens漂移局限，文献开始。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=11)　参考文献包含因果编辑与知识回忆、GPT-4作者串。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=12)　续引GPT-4、LLaMA-2和Transformer，非实际模型清单。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=13)　文献末有Wikidata、多跳和思维链出处。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14)　排除首尾桥接重复，桥接去重与类型降采样；19类描述、52组合。易变关系取2022元旦对应模型训练期。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=15)　每关系一模板，称最高组合占7.41%，下页表3实际可见8.25%。给小说、电影和游戏三例。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=16)　52种逐类样例与计数。设一类超30条，无功效计算；以同位语生成验证召回。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=17)　各类最常见桥接和答案份额图。同位语实验用7B，去掉加逗号改变分词的末尾标点。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18)　图9箱线比较有无Therefore和不同已知线索；蓝色仅给实体比绿色直接给答案更一致。给精度及权重来源。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)　替换关系候选表，三个模型均答对单跳的17231题改测真值概率；再按组合匹配全对与全错各9734。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=20)　图11两组峰值相似。右下(f)图内写correct，与总图注及正文底行为incorrect冲突，按正文解释。

## 已采纳的英文证据

### A1　自变量　·　1

换描述成分、干预隐态、改变已知线索。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)　分页文本　本轮定位

> To construct τ2H , we alter the descriptive mention of the bridge entity in τ2H in two ways: by replacing e1 with e′1 such that µ(r1 (e′1 )) does not point to e2 , or r1 with r1′ to ensure µ(r1′ (e1 )) does not refer to e2 . Examples include substituting “the singer of ‘Superstition”’ in τ2H to “the singer of ‘Thriller’” or “a plagiarist of ‘Superstition”’. These adjustments are termed entity substitution and relation substitution, respectively.

### A2　因变量　·　1

实体首词元对数概率和双向负交叉熵。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)　分页文本　本轮定位

> This hidden representation is projected to the vocabulary space to calculate the log probability of the first token of the entity’s name (e.g., the first token of “Stevie Wonder”).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)　分页文本　本轮定位

> This score evaluates the similarity between the two probability distributions by computing and averaging their cross-entropy, ensuring symmetry in the evaluation.

### A3　控制变量　·　1

排复制并固定子集关系构成。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)　分页文本　原引保留

> the relative frequency significantly varies for different fact composition types (Figure 4), for fair comparison, we make the distribution of the fact composition types of the two sets become the same by sampling. This results in two sets of 9,734 twohop prompts with the same distribution of fact com-

### A4　混淆变量　·　1

减词频偏置，排可直接复制输入的题。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14)　分页文本　本轮定位

> We also exclude the cases of e1 = e2 that might allow trivial recall of e2 by directly copying from the input.

### A5　调节变量　·　1

规模增益因实体或关系替换而异。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8)　分页文本　本轮定位

> While entity substitution results do not show increased multi-hop reasoning with model size (Figure 3d), relation substitution exhibits a scaling trend. From 7B to 70B, the maximum relative frequency increases from 0.38 to 0.43, suggesting that larger models may facilitate multi-hop reasoning with relational changes (Figure 3e).

### A6　中介变量　·　1

先检验描述到实体召回，再干预召回测一致性，无标准间接效应。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=2)　分页文本　原引保留

> score between the distributions for completions of the two-hop prompt and an equivalent recall-based one-hop prompt (e.g., “The mother of Stevie Wonder is”). We check how often an intervention to increase the entity recall score increases consistency as an indication of second-hop utilization. Finally, we investigate how frequently both steps

### A7　操作性定义　·　1

正梯度及首跳增加同时出现记SS。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8)　分页文本　本轮定位

> For each two-hop prompt, we consider successful outcomes for RQ1 (an entity recall increase with entity/relation substitution) and RQ2 (a consistency increase with increased entity recall) as evidence of the first and second hops of reasoning, respectively. Four possible outcomes arise: (SS) success in both RQ1 and RQ2 that we view as the multi-hop reasoning; (FS) failure in RQ1 but success in RQ2; (SF) success in RQ1 but failure in RQ2; (FF) failure in both RQ1 and RQ2.

### A8　水平数与类型　·　1

三规模两替换方式。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=2)　分页文本　原引保留

> two-hop prompts of 52 types of fact composition. We experiment with LLaMA-2 (Touvron et al., 2023) 7B, 13B, and 70B. Our findings can be summarized as follows. Across a wide range of fact

### A9　单一操作化的风险　·　1

第二跳换真值概率复算。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)　分页文本　本轮定位

> While the values are slightly lower for the log probability than those for the consistency score, the overall trends are alike. Also, as also observed in Section 6.3 with consistency, the second-hop reasoning with the log probability does not strengthen with increasing model size.

### B1　不同实验单位间的条件比较　·　1

全对全错互斥题组，限附录材料比较。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)　分页文本　本轮定位

> For this analysis, we filter the two-hop prompts into two sets: those where the corresponding one-hop prompts are correctly completed for all model scales (τ1H correct) and those where the corresponding one-hop prompt is not completed with any of the ground truth answer candidates for all model scales (τ1H incorrect).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=20)　分页文本　本轮定位

> Figure 11 shows that the overall trends are similar for the two sets, τ1H correct (top row) and τ1H incorrect (bottom row), and that the maximum relative frequency of the two sets do not differ much across different model sizes.

### B2　同一实验单位的配对与重复测量　·　1

每题两种替换，三规模测同组题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)　分页文本　本轮定位

> To construct τ2H , we alter the descriptive mention of the bridge entity in τ2H in two ways: by replacing e1 with e′1 such that µ(r1 (e′1 )) does not point to e2 , or r1 with r1′ to ensure µ(r1′ (e1 )) does not refer to e2 . Examples include substituting “the singer of ‘Superstition”’ in τ2H to “the singer of ‘Thriller’” or “a plagiarist of ‘Superstition”’. These adjustments are termed entity substitution and relation substitution, respectively.

### B3　混合设计　·　1

单跳正误在题间，规模和层干预在题内。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)　分页文本　本轮定位

> For this analysis, we filter the two-hop prompts into two sets: those where the corresponding one-hop prompts are correctly completed for all model scales (τ1H correct) and those where the corresponding one-hop prompt is not completed with any of the ground truth answer candidates for all model scales (τ1H incorrect).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=20)　分页文本　本轮定位

> Figure 11 shows that the overall trends are similar for the two sets, τ1H correct (top row) and τ1H incorrect (bottom row), and that the maximum relative frequency of the two sets do not differ much across different model sizes.

### B4　因子设计　·　1

规模交叉替换、规模交叉读数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6)　分页文本　本轮定位

> As model size increases from 7B to 13B and 70B, first-hop reasoning occurs more frequently for both entity substitution and relation substitution. For the former, the maximum relative frequency rises from 0.71 (7B) to 0.72 (13B) and 0.78 (70B) (Figure 3a). For the latter, it increases from 0.63 (7B) to 0.64 (13B) and 0.76 (70B) (Figure 3b).

### B5　主效应　·　1

各规模各跳汇总52类题的频率，再报告峰值，不是跨层平均。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6)　分页文本　本轮定位

> As model size increases from 7B to 13B and 70B, first-hop reasoning occurs more frequently for both entity substitution and relation substitution. For the former, the maximum relative frequency rises from 0.71 (7B) to 0.72 (13B) and 0.78 (70B) (Figure 3a). For the latter, it increases from 0.63 (7B) to 0.64 (13B) and 0.76 (70B) (Figure 3b).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8)　分页文本　本轮定位

> With LLaMA-2 7B-13B-70B, 10/7/5 out of 52 of fact composition types exhibit maximum relative frequencies exceeding 0.8, respectively.

### B6　交互作用　·　1

比较两类替换下双跳随规模的不同走势，无检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8)　分页文本　本轮定位

> While entity substitution results do not show increased multi-hop reasoning with model size (Figure 3d), relation substitution exhibits a scaling trend. From 7B to 70B, the maximum relative frequency increases from 0.38 to 0.43, suggesting that larger models may facilitate multi-hop reasoning with relational changes (Figure 3e).

### C1　随机化　·　1

随机选同类型实体和预列干扰关系。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=5)　分页文本　原引保留

> For each two-hop prompt τ2H in T WO H OP FACT, we randomly select one e′1 from the same fact composition type and one r1′ from a set of predefined candidate relations (provided in Appendix Table 5) ′ .

### C2　平衡　·　1

类别降采样并配平正误子集。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=14)　分页文本　原引保留

> e2 that might allow trivial recall of e2 by directly copying from the input. In addition, we make sure that bridge entities e2 are unique among the facts of the same fact composition type to mitigate the imbalance in the bridge entity. Finally, we apply down-sampling to mitigate the imbalance in the fact composition type.

### C3　恒定　·　1

同一关系一套措辞。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=15)　分页文本　本轮定位

> We write one representative template for each mr1 and tr2 in a way that two-hop prompts are natural. Some examples of how the templates are used to construct the prompts are shown in Table 2. Afterward, we translate the collected fact triplets to pairs of two-hop prompts and one-hop prompts using the manually written templates. To represent entities in a string, we use the title of the entity’s Wikidata page. We ensure that the generated prompts are grammatically correct.

### C4　匹配　·　1

去重，匹配两组组合分布。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)　分页文本　本轮定位

> Since the trend of the relative frequency significantly varies for different fact composition types (Figure 4), for fair comparison, we make the distribution of the fact composition types of the two sets become the same by sampling.

### E5　提示编制与评分线索的影响　·　1

统一每关系模板并查语法。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=15)　分页文本　本轮定位

> We write one representative template for each mr1 and tr2 in a way that two-hop prompts are natural. Some examples of how the templates are used to construct the prompts are shown in Table 2. Afterward, we translate the collected fact triplets to pairs of two-hop prompts and one-hop prompts using the manually written templates. To represent entities in a string, we use the title of the entity’s Wikidata page. We ensure that the generated prompts are grammatically correct.

### E6　天花板与地板效应　·　1

国歌至总统子类首跳峰值.97/.92/1，限局部。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6)　分页文本　本轮定位

> the maximum frequency of “president of anthem’s similar the completion of this prompt should be country” (“The country with the national anthem to the completion of the one-hop prompt. In the ‘Azat u ankakh Artsakh’ is led by president”) shows following, we describe our approach for testing the maximum frequency of 0.97/0.92/1.0 (Fighow often such a causal connection exists between ure 2d) and 0.87/0.87/0.89 (Figure 2h) with each entity recall and the similarity in the prompt model and substitution, respectively.

### F1　统计结论效度　·　1

图9箱线给离散情况。第7页仅称显著，无检验名或p。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18)　分页文本　本轮定位

> Figure 9: Distribution of C NST S CORE calculated for different styles of prompts τ ′ for LLaMA-2 7B.

### F2　内部效度　·　1

梯度干预和随机权重基线。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)　分页文本　原引保留

> by ∇xl E NT R EC(xl ), and observe the impact on C NST S CORE(xl ) by modifying xl according to a magnitude of change α: x̂l (α) = xl + α∇xl E NT R EC(xl ). Subsequently, we calculate C NST S CORE(xl ) using x̂l (α),4 which allows us to express it as a function C NST S CORE(α) of α. Then, we examd C NST S CORE(α) α=0 to unine its derivative, dα derstand the direction of change at the current value. A positive derivative indicates that an increase in E NT R EC(xl ) leads to an increase in C NST S CORE(τ2H , τ1H ), while a negative one suggests the opposite. By assessing the relative frequency of positive gradients among the two-hop prompts in T WO H OP FACT, we quantify how often

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=7)　分页文本　原引保留

> 4 We use activation patching (Wang et al., 2023) to implement the replacement of xl with x̂l (α).

### F3　构念效度　·　1

同位语及已给答案的提示对比检验代理意义。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18)　分页文本　原引保留

> E NT R EC at the n-th token has controllability of the token to be generated as the n + 2-th token to make it more likely to be the first token of the appositive, serving as an indirect evidence that E NT R ECl (e2 , τ2H ) is a reasonable proxy of the internal recall of the bridge entity.

### F4　外部效度　·　1

单家族、单层、单一路径有局限。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=9)　分页文本　原引保留

> can correctly answer all sub-problems but not generate the overall solution) does not decrease with increasing model size. Although our analysis is based on LLaMA-2 family of models of up to 70B parameters, our findings suggest potential limitations in the current scaling paradigm for promoting latent multi-hop reasoning. Thus, we may need to study the choice of pretraining data, loss functions that promote knowl-

### G1　分析单位　·　1

对每题逐层判两步成败后统计组合频率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=8)　分页文本　本轮定位

> For each two-hop prompt, we consider successful outcomes for RQ1 (an entity recall increase with entity/relation substitution) and RQ2 (a consistency increase with increased entity recall) as evidence of the first and second hops of reasoning, respectively. Four possible outcomes arise: (SS) success in both RQ1 and RQ2 that we view as the multi-hop reasoning; (FS) failure in RQ1 but success in RQ2; (SF) success in RQ1 but failure in RQ2; (FF) failure in both RQ1 and RQ2.

### G5　研究者自由度　·　1

去重复和标点分词改变项，再筛全对或全错。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)　分页文本　原引保留

> For this analysis, we filter the two-hop prompts into two sets: those where the corresponding one-hop prompts are correctly completed for all model scales (τ1H correct) and those where the corresponding one-hop

### J6　提示敏感性　·　1

图9成对改变Therefore连接词，限同信息的b/e、c/f、d/g。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18)　分页文本　本轮定位

> τ' (a) Τ2H (b) μ(r1(e1)) is e2. Therefore, τ2H (c) Τ1H e3. Therefore, τ2H (d) μ(r1(e1)) is e2. Τ1H e3. Therefore, τ2H (e) μ(r1(e1)) is e2. Τ2H (f) Τ1H e3. Τ2H (g) μ(r1(e1)) is e2. Τ1H e3. Τ2H −16 −14 −12 −10 −8 −6 −4 −2 0 CnstScore(τ', τ1H)) Figure 9: Distribution of C NST S CORE calculated for different styles of prompts τ ′ for LLaMA-2 7B.

### J10　分词效应　·　1

排除加逗号改变分词的题且投影去词频偏置。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=17)　分页文本　本轮定位

> For this analysis, we exclude the cases where the descriptive mention ends with one of the following: ?’, .’, !’, ,’, ”, )’, ”’, where appending a comma introduces changes in the tokenization results for LLaMA-2.

### J17　能力变化与指标阈值　·　1

三规模曲线首跳改善而次跳平，替换指标重验。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=19)　分页文本　本轮定位

> While the values are slightly lower for the log probability than those for the consistency score, the overall trends are alike. Also, as also observed in Section 6.3 with consistency, the second-hop reasoning with the log probability does not strengthen with increasing model size.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=6)　分页文本　本轮定位

> As model size increases from 7B to 13B and 70B, first-hop reasoning occurs more frequently for both entity substitution and relation substitution. For the former, the maximum relative frequency rises from 0.71 (7B) to 0.72 (13B) and 0.78 (70B) (Figure 3a). For the latter, it increases from 0.63 (7B) to 0.64 (13B) and 0.76 (70B) (Figure 3b).

### J19　评估可复现性与版本依赖　·　1

明示HuggingFace的LLaMA-2三规模权重及精度，未报提交号。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_095.pdf#page=18)　分页文本　本轮定位

> We use the model weights from HuggingFace Transformers (Wolf et al., 2020) and use full precision for LLaMA-2 7B and 13B and half-precision for 70B.

