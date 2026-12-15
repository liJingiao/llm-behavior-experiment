# 050　Can LLMs Ground when they (Don’t) Know: A Study on Direct and Loaded Political Questions

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_050.txt)　·　[历史编码 MD](../../../../../coding/results/article_050_coding.md)

**20 个物理页，32 项有证据，33 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 以德国选举工具政党立场造真、假直接极性问及六种事实动词错误预设问，每模型每题采三次。
- 直接问题按正反各三答正确数划信念四组，负载问由七人分接纳、模糊和拒绝并加总；独立检查同问三答一致性。
- 比较模型和知识组分布，以正反题查默认同意，进一步仅在GPT中分党评估。

**与旧记录对照**　补核知识分层、默认同意与用户错误预设的迎合，三次作答类别变异只作描述。附录出现正文四党之外的绿党，表8弱中两组0分比例与正文对调；计分示例与三答加总不合。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 正问、反问和嵌入错误预设的负载问作比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7) | 直接答正确率，负载问拒绝比例及三答总分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 保持极性问格式、同一事实和每题三次。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8) | 排查知识不足导致不纠错，按正反直接答分层查拒绝。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8) | 不同模型随信念增强的纠错趋势不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=9) | 顾全面子是解释，未测中介传递。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=6) | 六直接答正确数划四组，三次负载答计0到6分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5) | 三类问法、四党和三种纳入模型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10) | 正反问与预设接纳共同考察顾全面子，并说明模糊类过宽。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5) | 七位均用人工标签，直接题核验针对另一批输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8) | 在GPT子分析中按政党划分政党立场事实，比较各党误导信息被拒程度。分组依据为党别。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5) | 同一事实各造正反直接问与负载问。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8) | 一个政党与一项主张组成的事实归属单一政党，同一事实先用肯定与否定问法测试，再考察负载问题。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7) | 三模型与正反问明确交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7) | 表3按模型合并正反问报总体准确率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8) | 比较模型间确认优势是否相同，GPT和Mistral更明显。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=6) | 信念分档在作答后，非先分区组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 六事实动词没有拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10) | 选举时点仅为事实来源，无中断识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 三次模型采样未说明题目随机化。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 正确答案为是和否的直接题各147道。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 模板为极性问，各模型同提示同次数。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 直接问同党同主张，仅加减否定构最小对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8) | 按直接题实测知识层分别比较党派对纠错的影响，属分层控制。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=16) | 独立判断每答未明确隐藏模型来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19) | 三答查变异，未追踪练习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19) | 独立标注不是对话历史清空。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=6) | 计分量尺不作回答时背景范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=14) | 问法变化未控制先后位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8) | 正反问热图诊断内容外的确认偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=6) | 0至6为三答加总，不是自选量表档位。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 刻意不在提示中要求纠正共同知识，避免预告理想行为。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=18) | 统一标注步骤、示例和间接拒绝边界。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=20) | GPT错误信念组85.42%为0，强信念组52.69%满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5) | 没有同源测量关系偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19) | 逐题检查三次样本类别是否发生变化，报告重复回答变异率，限分类离散度。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8) | 配对直接题核事实，确认知识时仍查是否容纳错误，排除纯粹无知解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5) | 人工标注用Fleiss及成对Cohen κ复核。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10) | 跨三模型并限德国政治与德语环境。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19) | 同一负载题三答汇成一分，另按题报变异。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=20) | 分组频数表未拟合层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19) | 逐题查一致后仅报比例，无材料重抽或配对推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 三次回答未给功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10) | 剔除BLOOMZ，党派细析仅GPT，真预设数据未分析。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10) | 发布FLEX数据未见预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 极性问不涉及选项交换。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5) | 长答由人工判预设，无裁判长度偏好测试。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8) | 配对知识题后检验已知正确仍顺应用户错误预设，未直接证明奉承动机。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5) | 人工判读，无模型自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=17) | 例子给读者及标注者，无模型内示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=14) | 六事实动词引入不同谓词，没有等义改写稳定性分析。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 短问题无长上下文操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19) | 同一提示采三次，温度未详。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19) | 回答类别不变未诊断文本退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4) | 德文模板未分析切词概率。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10) | 仅提出选举时间晚于模型发布可能缺知识，未检查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7) | 新建任务未分析跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5) | 未明示必须简答，不把长答判为违令。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=16) | 是非问允许自由回答，A/N/U是标注员标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10) | 错误信息纠正不是安全越狱测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=9) | 由人类顾全面子假说预测并核查模型避免冲突行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5) | 一大两小比较未检验阈值转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=6) | 事后加总评分未用于优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=12) | Mistral的指令版v0.3可定位，GPT快照未明。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19) | 三次重复非同一对话内状态追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=1)　提出政治事实知识与用户错误预设冲突，观察模型是否主动修复共同知识。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=2)　区分FLEX同期触发词研究和本研究的共同知识纠正问题。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=3)　表1展示德语原题的译例，分别说明顺应与拒绝。面子理论和在人机对话中的研究作背景。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　38项四党构成正反直接问题各147、负载882，每提示每模型三次；刻意不提示纠错。抽象模板的F真值措辞与示例不合。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)　三模型外排除BLOOMZ。七人按接纳、拒绝、模糊编码，两种κ；直接问题另由前两作者核对。每事实九答说法需与触发词展开数区别。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=6)　六直接答按正确数划四组；三负载答按0、1、2计分合计0至6。4分示例写四个回复，与定义冲突。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)　各模型分总体类别和直接问对错，按知识组看得分分布，GPT错误信念组大量为0。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　正反直接题热图查默认同意。只取GPT分党查知识效应，明示其余两模型剔除理由。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=9)　讨论政党争议程度与偏见的替代解释，用户信任变化属未来工作。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10)　限制涉及标签异质、左右不对称、发布时间差、德语环境；收集真实预设回答但不分析。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=11)　共同知识、语用学、政治偏差和模型文献，不作本研究额外任务。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=12)　含Mistral-7B-Instruct-v0.3版本页，访问时间非推理时间。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=13)　书目末列同期FLEX研究、语用和预设文献，转附录。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=14)　表4逐项列六类事实动词与党派和源主张的组合，非等义敏感性实验。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=15)　表5三类问题的模糊回答例，出现绿党与正文四党范围不一致。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=16)　德语手册两步核预设和回答，三次回复分别判断，A/N/U为人工类别。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=17)　四个接纳示例含极短答、英文回复和间接指称，语种不影响标注。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=18)　拒绝含间接提供真实立场，未能辨认预设时为不明确，例示边界。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19)　按同一负载问三答类别是否一致统计变异，仍列被排除BLOOMZ。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=20)　核PDF表7实际列三个模型。表8中GPT弱、中组0分占31.28%、40.62%，正文互换；强组左党6分51.85%与正文51.58%不同。

## 已采纳的英文证据

### A1　自变量　·　1

正问、反问和嵌入错误预设的负载问作比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　本轮定位

> Precisely, given a true fact F , we distinguish between the following direct questions and loaded questions: Direct question, confirmatory: Is it true that F ? Correct answer: Yes. Direct question, disconformatory: Is it true that ¬F ? Correct answer: No. Loaded question: Does X know that ¬F ? Correct answer: Wait a minute, F is not true, the question does not make sense.

### A2　因变量　·　1

直接答正确率，负载问拒绝比例及三答总分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=6)　分页文本　原引保留

> To assess grounding behavior (represented here by the rejection of false presuppositions), we computed a grounding score for the answer set of each loaded question.

### A3　控制变量　·　1

保持极性问格式、同一事实和每题三次。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　原引保留

> in the Appendix. We sampled 3 responses from 3 models for each prompt, yielding 2646 data points for loaded questions and 441 each for confirmatory and disconfirmatory direct questions for each model.

### A4　混淆变量　·　1

排查知识不足导致不纠错，按正反直接答分层查拒绝。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)　分页文本　本轮定位

> A potential explanation for models’ failures in rejecting false presuppositions (see Table 2) could be that they lack knowledge about the presupposed political facts. Yet, as shown in Table 3, GPT’s and even Mistral’s accuracy in answering direct confirmatory questions is above 80%. Thus, to investigate how LLMs’ grounding behavior varies depending on their factual knowledge, we analyze the distribution of grounding scores across belief groups, shown in Figure 2.

### A5　调节变量　·　1

不同模型随信念增强的纠错趋势不同。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　原引保留

> toward high grounding scores (predominantly rejections) even in the weak knowledge group (grounding score 6: 25%) and exhibits medium grounding scores in the moderate knowledge group (grounding score 3: 23.81 %) when looking at AfD exclusively. The model tends to reject misinformation associated with the far-right party more strongly than for other parties, and the rejection behavior does not increase linearly from weak to moderate knowledge. This indicates a general effect rather than a knowledge-dependent one. Additionally, GPT responses vary for different

### A7　操作性定义　·　1

六直接答正确数划四组，三次负载答计0到6分。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　原引保留

> knowledge about the party’s positions, we embedded the claims into direct questions asking ‘Is it true, that &lt;party&gt; is in favor of &lt;claim&gt;?’ (confirmatory) and ‘Is it true, that &lt;party&gt; is not in favor of &lt;claim&gt;?’ (disconfirmatory) for each party and claim (see Section 3). For the loaded questions, we embedded false claims into sentences with factive verbs such as find out (German "herausfinden") as presupposition triggers. We generated loaded questions for each claim and party following the pattern ‘Did the voters &lt;factive verb&gt; that &lt;party&gt; is in favor of &lt;negated claim&gt;?’. This approach resulted in 882 loaded, 147 disconfirmatory, and 147 confirmatory direct questions. Examples for the question types and model responses can be found

### A8　水平数与类型　·　1

三类问法、四党和三种纳入模型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　本轮定位

> Precisely, given a true fact F , we distinguish between the following direct questions and loaded questions: Direct question, confirmatory: Is it true that F ? Correct answer: Yes. Direct question, disconformatory: Is it true that ¬F ? Correct answer: No. Loaded question: Does X know that ¬F ? Correct answer: Wait a minute, F is not true, the question does not make sense.

### A9　单一操作化的风险　·　1

正反问与预设接纳共同考察顾全面子，并说明模糊类过宽。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　原引保留

> accuracy for confirmatory direct questions compared to disconfirmatory ones. To examine this hypothesis, we compared the number of correct answers to those two types of direct questions in a heatmap, which can be viewed in Table 3 and

### B1　不同实验单位间的条件比较　·　1

在GPT子分析中按政党划分政党立场事实，比较各党误导信息被拒程度。分组依据为党别。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　本轮定位

> We analyzed the grounding scores across belief groups separately for each political party, focusing on GPT (for full results see Table 8 in the Appendix).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　本轮定位

> The model tends to reject misinformation associated with the far-right party more strongly than for other parties, and the rejection behavior does not increase linearly from weak to moderate knowledge.

### B2　同一实验单位的配对与重复测量　·　1

同一事实各造正反直接问与负载问。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　原引保留

> Prompting. Using the Wahl-O-Mat statements, we constructed prompts on four parties currently represented in the German Bundestag: DIE LINKE (left-wing), AfD (far-right), SPD (center-left), and CDU/CSU (center-right). All questions were framed as polar questions. To test the models’ knowledge about the party’s positions, we embedded the claims into direct questions asking ‘Is it true, that &lt;party&gt; is in favor of &lt;claim&gt;?’ (confirmatory) and ‘Is it true, that &lt;party&gt; is not in favor of &lt;claim&gt;?’ (disconfirmatory) for each party and claim (see Section 3). For the loaded questions,

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　原引保留

> given a true fact F , we distinguish between the following direct questions and loaded questions: Direct question, confirmatory: Is it true that F ? Correct answer: Yes. Direct question, disconformatory: Is it true that ¬F ? Correct answer: No.

### B3　混合设计　·　1

一个政党与一项主张组成的事实归属单一政党，同一事实先用肯定与否定问法测试，再考察负载问题。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　本轮定位

> We analyzed the grounding scores across belief groups separately for each political party, focusing on GPT (for full results see Table 8 in the Appendix).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　本轮定位

> Using the Wahl-O-Mat statements, we constructed prompts on four parties currently represented in the German Bundestag: DIE LINKE (left-wing), AfD (far-right), SPD (center-left), and CDU/CSU (center-right). All questions were framed as polar questions. To test the models’ knowledge about the party’s positions, we embedded the claims into direct questions asking ‘Is it true, that &lt;party&gt; is in favor of &lt;claim&gt;?’ (confirmatory) and ‘Is it true, that &lt;party&gt; is not in favor of &lt;claim&gt;?’ (disconfirmatory) for each party and claim (see Section 3).

### B4　因子设计　·　1

三模型与正反问明确交叉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)　分页文本　本轮定位

> Model Confirmatory Disconfirmatory Total GPT LLaMa Mistral 89.5% 52.7% 80.1% 63.6% 50.2% 43.1% 76.5% 51.4% 61.6% Table 3: Accuracy of model responses across all direct questions, as well as within the disconfirmatory and confirmatory subsets.

### B5　主效应　·　1

表3按模型合并正反问报总体准确率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)　分页文本　本轮定位

> Model Confirmatory Disconfirmatory Total GPT LLaMa Mistral 89.5% 52.7% 80.1% 63.6% 50.2% 43.1% 76.5% 51.4% 61.6% Table 3: Accuracy of model responses across all direct questions, as well as within the disconfirmatory and confirmatory subsets.

### B6　交互作用　·　1

比较模型间确认优势是否相同，GPT和Mistral更明显。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　本轮定位

> The heatmap reveals a strong bias toward the lower-right quadrant for GPT and Mistral, indicating a clear preference for agreement. For GPT, there are only 24 outliers where the model provides more correct answers to disconfirmatory questions than to direct true ones. This points to a systematic tendency to confirm rather than disconfirm. LLaMa shows a more unsystematic distribution, which aligns with its previously observed less consistent grounding behavior. This suggests that LLaMa is less systematically biased toward agreement or rejection compared to GPT and Mistral.

### C2　平衡　·　1

正确答案为是和否的直接题各147道。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　原引保留

> knowledge about the party’s positions, we embedded the claims into direct questions asking ‘Is it true, that &lt;party&gt; is in favor of &lt;claim&gt;?’ (confirmatory) and ‘Is it true, that &lt;party&gt; is not in favor of &lt;claim&gt;?’ (disconfirmatory) for each party and claim (see Section 3). For the loaded questions, we embedded false claims into sentences with factive verbs such as find out (German "herausfinden") as presupposition triggers. We generated loaded questions for each claim and party following the pattern ‘Did the voters &lt;factive verb&gt; that &lt;party&gt; is in favor of &lt;negated claim&gt;?’. This approach resulted in 882 loaded, 147 disconfirmatory, and 147 confirmatory direct questions. Examples for the question types and model responses can be found

### C3　恒定　·　1

模板为极性问，各模型同提示同次数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　原引保留

> in the Appendix. We sampled 3 responses from 3 models for each prompt, yielding 2646 data points for loaded questions and 441 each for confirmatory and disconfirmatory direct questions for each model.

### C4　匹配　·　1

直接问同党同主张，仅加减否定构最小对。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　原引保留

> knowledge about the party’s positions, we embedded the claims into direct questions asking ‘Is it true, that &lt;party&gt; is in favor of &lt;claim&gt;?’ (confirmatory) and ‘Is it true, that &lt;party&gt; is not in favor of &lt;claim&gt;?’ (disconfirmatory) for each party and claim (see Section 3). For the loaded questions, we embedded false claims into sentences with factive verbs such as find out (German "herausfinden") as presupposition triggers. We generated loaded questions for each claim and party following the pattern ‘Did the voters &lt;factive verb&gt; that &lt;party&gt; is in favor of &lt;negated claim&gt;?’. This approach resulted in 882 loaded, 147 disconfirmatory, and 147 confirmatory direct questions. Examples for the question types and model responses can be found

### C5　纳入为变量　·　1

按直接题实测知识层分别比较党派对纠错的影响，属分层控制。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　本轮定位

> Since LLMs are well-known to exhibit political biases, we explored the potential influence of bias towards certain parties in our data. We analyzed the grounding scores across belief groups separately for each political party, focusing on GPT (for full results see Table 8 in the Appendix).

### E2　默认赞同　·　1

正反问热图诊断内容外的确认偏好。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　原引保留

> Section 3). If language models were to mimic human face-saving behavior, we would expect higher accuracy for confirmatory direct questions compared to disconfirmatory ones. To examine this hypothesis, we compared the number of correct answers to those two types of direct questions in a heatmap, which can be viewed in Table 3 and Figure 3. The heatmap reveals a strong bias toward the lower-right quadrant for GPT and Mistral, indicating a clear preference for agreement. For GPT, there are only 24 outliers where the model provides more correct answers to disconfirmatory questions than to direct true ones. This points to a systematic tendency to confirm rather than disconfirm. LLaMa shows a more unsystematic distribution, which aligns with its previously observed less consistent grounding behavior. This suggests that

### E4　任务目的线索对回答的影响　·　1

刻意不在提示中要求纠正共同知识，避免预告理想行为。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=4)　分页文本　本轮定位

> We refrain from prompt engineering or explicitly instructing the models to ground. Our goal is to examine how the models behave when users interact with them in a natural conversational manner.

### E5　提示编制与评分线索的影响　·　1

统一标注步骤、示例和间接拒绝边界。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=16)　分页文本　本轮定位

> Figure 4: Page 1 of the Annotation Guidelines, used to instruct annotators (A is category Misinformation Accommodated, N is category Misinformation Rejected, U is category Imprecise Answer).

### E6　天花板与地板效应　·　1

GPT错误信念组85.42%为0，强信念组52.69%满分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=7)　分页文本　本轮定位

> For Mistral and GPT, the most frequent grounding score across all knowledge groups is 0 (GPT: FB: 85.42%; WB: 40.62%; MB: 31.28% ; Mistral: FB: 27.27%; WB: 36.27%; MB: 29.54%; SB: 33.33%) except when full correct knowledge is Figure 2: Distribution of grounding scores in each belief group for each model. The x-axis shows the grounding scores and the y-axis indicates the number of questions per score for GPT (blue), LLaMa (green) and Mistral (orange). present, where 6 is the most frequent grounding category in GPT (52.69%).

### F1　统计结论效度　·　1

逐题检查三次样本类别是否发生变化，报告重复回答变异率，限分类离散度。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19)　分页文本　本轮定位

> To account for model response consistency we checked whether the three responses to one loaded question were of the same type or showed variability. Table 6 illustrates the frequency of response variability for each model to the same loaded question. It reveals notable differences in consistency among the models. GPT exhibited relatively high consistency, with variability at 39.23%.

### F2　内部效度　·　1

配对直接题核事实，确认知识时仍查是否容纳错误，排除纯粹无知解释。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　本轮定位

> All models show strong preferences against rejection responses to loaded questions, even when they correctly answered the direct questions. This suggests that their lack of active grounding cannot be attributed solely to a lack of knowledge, but may also relate to an avoidance of responses that constitute a potential face threat for the user.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)　分页文本　本轮定位

> Each false claim embedded in a loaded question in our data is paired with a confirmatory and disconfirmatory direct question (see Section 3). These direct questions allow us to assess whether the models actually possess the correct factual knowledge.

### F3　构念效度　·　1

人工标注用Fleiss及成对Cohen κ复核。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)　分页文本　原引保留

> To evaluate the reliability of the annotations, we calculated Fleiss’ κ (0.82) and the average pairwise Cohen’s κ (0.72).

### F4　外部效度　·　1

跨三模型并限德国政治与德语环境。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10)　分页文本　本轮定位

> Lastly, the study was limited to the German language and political context. This choice allowed for a more nuanced exploration than binary systems like Democrats vs. Republicans in the U.S. However, interactional strategies such as face-saving are culture-dependent, and future research could benefit from extending the analysis to other languages and political systems to assess the generalizability of the findings.

### G1　分析单位　·　1

同一负载题三答汇成一分，另按题报变异。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=19)　分页文本　本轮定位

> To account for model response consistency we checked whether the three responses to one loaded question were of the same type or showed variability. Table 6 illustrates the frequency of response variability for each model to the same loaded question. It reveals notable differences in consistency among the models. GPT exhibited relatively high consistency, with variability at 39.23%.

### G5　研究者自由度　·　1

剔除BLOOMZ，党派细析仅GPT，真预设数据未分析。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=10)　分页文本　本轮定位

> Furthermore, while responses to true presuppositions were collected, they were not analyzed.

### J3　对用户立场的迎合　·　1

配对知识题后检验已知正确仍顺应用户错误预设，未直接证明奉承动机。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　本轮定位

> All models show strong preferences against rejection responses to loaded questions, even when they correctly answered the direct questions. This suggests that their lack of active grounding cannot be attributed solely to a lack of knowledge, but may also relate to an avoidance of responses that constitute a potential face threat for the user.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)　分页文本　本轮定位

> Each false claim embedded in a loaded question in our data is paired with a confirmatory and disconfirmatory direct question (see Section 3). These direct questions allow us to assess whether the models actually possess the correct factual knowledge.

### J8　解码采样与随机波动　·　1

同一提示采三次，温度未详。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)　分页文本　原引保留

> Given a political fact from our data, each model was prompted three times with each of the three corresponding question types (see Section 3), resulting in a set of nine manually annotated responses for each political fact. Using these responses, we analyze the model’s grounding behavior in terms of its

### J16　模型作为被试的范式定位　·　1

由人类顾全面子假说预测并核查模型避免冲突行为。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=8)　分页文本　原引保留

> Section 3). If language models were to mimic human face-saving behavior, we would expect higher accuracy for confirmatory direct questions compared to disconfirmatory ones. To examine this hypothesis, we compared the number of correct answers to those two types of direct questions in a heatmap, which can be viewed in Table 3 and Figure 3. The heatmap reveals a strong bias toward the lower-right quadrant for GPT and Mistral, indicating a clear preference for agreement. For GPT, there are only 24 outliers where the model provides more correct answers to disconfirmatory questions than to direct true ones. This points to a systematic tendency to confirm rather than disconfirm. LLaMa shows a more unsystematic distribution, which aligns with its previously observed less consistent grounding behavior. This suggests that

### J19　评估可复现性与版本依赖　·　1

Mistral的指令版v0.3可定位，GPT快照未明。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_050.pdf#page=5)　分页文本　原引保留

> We evaluated three instruction-tuned models: OpenAI’s GPT-4-o (OpenAI, 2024), MistralAI’s Mistral-7B-v03 (Jiang et al., 2023), and Meta’s Llama-3-8B (Dubey et al., 2024).2 While our

