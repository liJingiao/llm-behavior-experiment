# 177　Human-inspired Episodic Memory for Infinite Context LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_177.txt)　·　[历史编码 MD](../../../../../coding/results/article_177_coding.md)

**39 个物理页，29 项有证据，36 项证据不足。** 本轮新增 3 项，撤回 0 项。

## 操作与证据边界

- 以固定局部上下文和检索预算在多个基模比较InfLLM、惊奇分割、边界细化和邻接检索组合。另固定生成器测试RAG检索器和等量分块，比较全上下文。
- 在书籍上测定分割质量，以播客既有人类分段信号选取等量事件，映射到词元空间比较位置分布。
- 在LongBench依次试惊奇阈值、邻接份额、摘要检索量，并按输入长度分层分析。分别报告基准和单任务结论的统计局限。

**与旧记录对照**　旧MD遗漏附录中的双侧z检验、明确版本和细化与邻接交叉。另区分超参数选择与奖励投机。相对二元底表补入图14实例长度分层与检索量的组间、混合设计，以及缓存分块和检索上限操作。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23) | 比较长文检索方式及全上下文，并开关细化和邻接模块。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 通过基准任务得分、口令准确率和人机事件距离衡量效果。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 固定下游模型，调整动态检索使两种切块的可用文本量一致。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 意识到检索器表征能力和回送文字量会影响生成质量，分别同生成器换检索器、同预算换分块。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 细化相对纯惊奇的改善在较大γ时更突出，增加检索量的作用也随任务及原文长度变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=36) | 信息碎片化只作可能解释，未检验分割经碎片化到问答结果的中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=7) | 将情景记忆实现为键值事件，按惊奇阈值、图细化和近邻读取执行。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 明列γ取值、邻接比例三档和检索上限四档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 对事件分割比较键值组内与组间关系和人类参照位置距离，讨论离散指标与相关区分度低。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 既有独立人类分段信号与模型键值相似性提供两种分割测量，取点数量随后对齐。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 图14按原输入长度分开不同摘要实例，比较各长度组的表现。属自然题项属性分组，无随机分派。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 同一任务样本在多种检索机制或多个检索预算下反复测量。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 图14以摘要实例为单位，原文长度档在实例间变化，各档同批实例内重复改变检索量，未声称配对统计检验。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23) | 固定惊奇起点后交叉开关模块度细化和时间邻接，另将两个检索器与两个生成模型交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=37) | 对纯惊奇和三模块组合分别报告跨所有已试模型的平均检索和多文问答增益。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 明确比较细化相对未细化的增益随γ变化及检索量效应随任务而异，属描述性效应差。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 长度分档用于汇报，未在档内分配不同条件给不同题。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23) | 四种模块组合无顺序轮换设计。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 自然长度差异未作为外生分配或断点识别策略。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=26) | 以随机分割序列为基线计算相似性差值，限于生成参照边界。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 按初始惊奇检测数确定人类分段位置数，使两边等量。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 检索文本固定1500词，表9同用一个嵌入检索器和下游模型。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 从人类平滑分布按高概率择点，使选入边界数匹配对应材料的模型分割数。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=19)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 长度属考察的分组变量，人类曲线平滑为测量变换，未纳入协变量校正效应。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 使用既有标注但没有对模型、评估人或分析者的盲法流程。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=29) | 连续分块观测检索率和耗时，未追踪练习或反馈导致的答题变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=7) | 局部区间移出和邻接保留为架构机制，非清空不同实验条件间的历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 改检索量考察长文本覆盖，无锚点或参照分布诱导比较。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23) | 测试检索分割而未测题序、选项次序影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 问答与检索未分析赞同或默认肯定倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 得分与边界概率没有量表极端或居中选择检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 未检查题面是否透露分割实验的假设或目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23) | 只述将材料和任务说明输入，无具体统一措辞或表面线索清洗操作。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=21) | 多种方法口令及数字检索反复达到100或99.83，局部项目明显集中在上界。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=36) | 对比人机分割未评估同一来源抬高变量关联的偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=19) | 双侧z检验报告整体和Phi-3.5例外，并声明多数单任务不显著。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 同检索器等回送预算替换分段规则，另逐项开关组件，排除部分性能差异来源。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=26) | 用独立人类事件分布核验模型边界，对照不同距离度量的区分能力。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=22) | 在五基模及两长文基准检查跨模型和材料适用性，两种Phi仅列LongBench分项。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=36) | 报逐任务及跨模型增益，并按层和已处理块统计独有检索比例。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=19)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 计算模型层间指标及z检验，未拟合随机斜率或层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20) | 虽报单任务显著性局限，未交代按实例配对、重抽题项或题项随机项推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=19)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 单任务样本量仅事后解释检验结果，未按目标功效预先定量。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=33) | 明确先搜阈值后按各模型选优、择定邻接份额，摘要另做容量敏感性分析。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=19)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30) | 有先后调参过程，未给预注册或预设与探索分析的正式边界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 选择题仅报分数，未置换候选位置或估计字母偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 关注输入和检索词数，没有模型裁判按回答长度给分的分析。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 未用用户意见或质疑操纵原有答案。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 无自评或同源模型评分偏好试验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=21) | 表中出现Few shot类别，未列所用演示数、内容和安排。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30) | 检索器、阈值变动未伴随等义改写检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 等总词数下改分块，并在局部4K不变时将可检索历史量从1K改至6K，考察长输入可见范围和缓存分割影响。未单独移动目标证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=28)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30) | γ为分段参数，k为检索数量，未列随机解码或重复采样设置。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 历史区间长度限制不涉及回答重复、提前停止或截断诊断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34) | 将词起时换成词元位置、用Mistral分词器统计长度，未分析分词边界偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30) | 没有预训练重合检查，在LongBench选参也未构建隔离污染策略。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=21) | 局部检索分数达上界，未检验基准跨代区分度是否衰减。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 任务分数未另核查格式、要求或约束遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 未明示选择标签、口令答案的限定输出格式或解析步骤。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24) | 口令检索是记忆任务，未测试安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=26)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=36) | 将模型用于对应人类播客事件边界的分割范式，与行为分布直接比较。作者明确不据此认定相同记忆过程。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=28)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30) | 增加的是输入长度或调分割阈值，未检验模型规模曲线或评测阈值产生的能力突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=37) | 调整模块度和任务超参数，不曾检验针对代理分数过度优化与真实目标分离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=21)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=32) | 明列Mistral-7B-Instruct-v0.2并区分Llama 3及3.1的Instruct版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25) | 跨文本块取回记忆没有多轮交互状态或回答一致性的跟踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=1)　EM-LLM不用额外微调，以贝叶斯惊奇、图边界与邻接检索构建事件记忆，目标为扩展可用上下文。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=2)　核对图1原图，上图是LongBench三法对比，下图在多个输入长度下检索口令，部分对比来自Ding等，非全部新实验。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=3)　列出长文两基准、播客事件与PG-19材料，指出InfLLM按固定块分割的限制。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=4)　区分初始128个词元、当前局部区间、移出区间的记忆。关于人类回忆行为为前人观察。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=5)　图3A人类和B GPT2为引用，C为新设计。以当前词元负对数似然与滑动均值加γ倍标准差比较，确定初始事件边界。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=6)　算法1以键点积相似为邻接，逐步移动分界以提高模块度或降低割导度。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=7)　表1以相同预算对照五种基模上的InfLLM与所选EM版本。近邻相似队列和时间邻接队列按层检索，80%任务组提高。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)　三段既有播客约7至30分钟，图4对照人和模型相对随机分割的指标与Wasserstein距离。另报Llama3.1与RAG、全上下文及10.2M口令结果。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=9)　表2对PG-19在三基模交叉固定与惊奇初分割和三种细化方式。细化与邻接分别在60%、44%任务最佳，邻接也挤占相似检索预算。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=10)　讨论工作记忆类比，将人类回忆偏差和多模态扩展列为后续研究。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=11)　长文建模与事件划分参考文献，无本文新增任务。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=12)　短时知觉、Kumar播客数据及LongBench等引用，来源研究的设计不移入本文。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=13)　位置插值与长序列计算文献，未提供本文证据位置设定。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=14)　情景控制及语言模型工作出处，无本次实验分组。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=15)　模块度及向量检索来源文献，不作本次分析步骤。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=16)　播客研究和Wasserstein距离等文献，可追溯人类参照来源。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=17)　记忆网络、位置编码等引用，无新测量。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=18)　海马与记忆检索等末段文献，无新增方法。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=19)　附录目录后报告双侧z检验，基准整体多为p&lt;.05，Phi-3.5的LongBench为.23，多数单任务不显著。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)　表3采用Mistral-7B-Instruct-v0.2、4K加2K，细化和邻接四组合与InfLLM。口令和数字检索各法集中于100及99.83。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=21)　表4至5比较Llama 3和3.1 8B Instruct。3代在∞-Bench的四个均分均低于InfLLM，3.1则提高。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=22)　Phi-3与3.5 Mini采用1K加3K，仅报LongBench，有些任务最佳增益仍为负值。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)　两个嵌入检索器配两基模。固定300词乘5块与惊奇变长块保持1500词，后者较差。碎片化解释仍属假设。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24)　表8至9固定各自生成模型。LongBench上RAG-S、RAG、全上下文、EM依次25.89、36.44、39.30、51.58。∞-Bench全上下文66.66略高于EM的66.33。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　图5单条长书样本五百余块统计各层独有检索。人类平均信号选与模型事件等量高峰，词起时映射到词元，同法构造高斯混合分布再算距离。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=26)　图6至8补充其余播客及不同模型的分割图，对照人标、惊奇、固定及随机基线。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=27)　推导图边界细化和注意力计算复杂度，未新增行为分组。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=28)　复杂度曲线扩至100K和10M，四卡节点每卡32G，全上下文采用接口。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=29)　表10按每块512词元的前100块计时，比较20K及1M存储，另述CPU和磁盘卸载。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)　Mistral先按0.5步长试γ为1至3.5，再按各模型在1、2、3中选择。大γ下细化改善较大。每侧邻居取1，邻接份额试0.3、0.5、0.7后定0.3。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=31)　图11统计跨基模、超参数的最佳变体次数及最佳基模分布。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=32)　图12逐任务把不同γ与功能组合的得分按平均事件大小绘图，包含InfLLM参照。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=33)　图13比较邻接比例与γ。为对齐基线选择缓冲区大小，另以摘要任务检验检索上限。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　核图14，局部固定4K，按原样本长度从0至4K直至24K以上分组，比较1、2、4、6K检索量。QMSum较长实例得益，其余任务常偏好较少检索。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=35)　讨论与人类情景记忆的类比及非参数、缺层级等限制。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=36)　作者承认欠缺使用机制实证。跨基模纯惊奇相对InfLLM在检索和多文问答提高16.6%与6.4%。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=37)　组合版对应提高19.4%与9.2%。单次启发式细化不保证全局最优，端到端替代仅讨论。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=38)　计划、记忆巩固为未来工作，转入近邻理论证明。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=39)　近邻集中假设下论证近似softmax，无新增实验。

## 已采纳的英文证据

### A1　自变量　·　1

比较长文检索方式及全上下文，并开关细化和邻接模块。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)　分页文本　原引保留

> Comparison with RAG and full-context LLMs To evaluate EM-LLM against prominent methods for handling long contexts, we compared its performance on LLaMA 3.1-8B with two different RAG approaches, including the current SOTA NV-Embed-v2 retriever (Lee et al., 2024), as well as with the brute-force baseline of processing all tokens directly within the LLM’s softmax attention (fullcontext). Across most tasks in our benchmarks, EM-LLM outperformed both RAG and full-context methods, as well as a custom surprise-based RAG method (Fig. 1 and Appendix A.2), exceeding the performance of NV-Embed-v2 by 30.5% on LongBench and by 11.5% on ∞-Bench.

### A2　因变量　·　1

通过基准任务得分、口令准确率和人机事件距离衡量效果。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)　分页文本　原引保留

> Comparison with RAG and full-context LLMs To evaluate EM-LLM against prominent methods for handling long contexts, we compared its performance on LLaMA 3.1-8B with two different RAG approaches, including the current SOTA NV-Embed-v2 retriever (Lee et al., 2024), as well as with the brute-force baseline of processing all tokens directly within the LLM’s softmax attention (fullcontext). Across most tasks in our benchmarks, EM-LLM outperformed both RAG and full-context methods, as well as a custom surprise-based RAG method (Fig. 1 and Appendix A.2), exceeding the performance of NV-Embed-v2 by 30.5% on LongBench and by 11.5% on ∞-Bench.

### A3　控制变量　·　1

固定下游模型，调整动态检索使两种切块的可用文本量一致。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)　分页文本　本轮定位

> For most experiments, we set chunk size to l = 300 and k = 5, following the protocol of Li et al. (2024c). As a comparative baseline, we also trialled chunking according to surprise, the results of which are shown in Table 9 (RAG-S). In this experiment, the context was first segmented into blocks by the EM-LLM (S) model, each of which then encoded by the retriever’s embedding model. Context was dynamically retrieved to fill a buffer of 1500 words, for fair comparison with fixed-size chunking.

### A4　混淆变量　·　1

意识到检索器表征能力和回送文字量会影响生成质量，分别同生成器换检索器、同预算换分块。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)　分页文本　本轮定位

> For most experiments, we set chunk size to l = 300 and k = 5, following the protocol of Li et al. (2024c). As a comparative baseline, we also trialled chunking according to surprise, the results of which are shown in Table 9 (RAG-S). In this experiment, the context was first segmented into blocks by the EM-LLM (S) model, each of which then encoded by the retriever’s embedding model. Context was dynamically retrieved to fill a buffer of 1500 words, for fair comparison with fixed-size chunking.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24)　分页文本　本轮定位

> Table 9: EM-LLMS (4K+4K) vs. RAG (NV-Embed-v2 retriever) vs. full-context, with LLaMa-3.18B as the base LLM, evaluated on LongBench and ∞-Bench. The comparison also includes RAG-S, which is the same RAG retriever but with the same surprise-based segmentation used in EM-LLM results.

### A5　调节变量　·　1

细化相对纯惊奇的改善在较大γ时更突出，增加检索量的作用也随任务及原文长度变化。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)　分页文本　本轮定位

> One particularly interesting observation is the fact the addition of our refinement algorithm (sM) seemed to show particularly high improvements over surprise-only at larger values of γ, although the best-performing value was still γ = 1.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Table 12 shows task-level performance is mostly consistent across ablations, although the "QMSum" task does seem to show some sensitivity to the number of retrieved tokens. This is further confirmed in Figure 14, which shows that longer examples benefit from more retrieved tokens. However, this is not the case in the other tasks, which seem to instead prefer less retrieved tokens. Furthermore, in these tasks, as examples get shorter the best performing number of retrieved tokens also seems to decrease.

### A7　操作性定义　·　1

将情景记忆实现为键值事件，按惊奇阈值、图细化和近邻读取执行。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=5)　分页文本　原引保留

> 3.2 M EMORY FORMATION VIA S URPRISE In the context of LLMs, we define episodic memory as the organised, event-based collection of past key-value pairs, analogous to the latent representations of personal experiences in human memory.

### A8　水平数与类型　·　1

明列γ取值、邻接比例三档和检索上限四档。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)　分页文本　原引保留

> We initially explored our approach’s sensitivity to γ using Mistral on the LongBench benchmark. We evaluated the benchmark using surprise-only segmentation with γ ∈ 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, as visualized in Figure 12. Naturally, we noticed that an increase in γ resulted in a decrease in the number of events detected, and a resulting increase in the mean event size. In terms of overall performance, results suggest that a smaller γ, is generally best. We then explored such behavior

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)　分页文本　原引保留

> Following these initial observations, in order to choose γ for our experiments, we evaluated each model on the LongBench benchmark with γ ∈ 1, 2, 3 and surprise-only segmentation. We then selected the best-performing value of γ for the rest of our experiments with each model. These were γ = 1, 2, 1, 1, 1 for Mistral, LLaMa-3, LLaMa-3.1, Phi-3, Phi-3.5 respectively, showing a consistent

### A9　单一操作化的风险　·　1

对事件分割比较键值组内与组间关系和人类参照位置距离，讨论离散指标与相关区分度低。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　原引保留

> The human data released as part of Kumar et al. (2023) used Gaussian smoothing on the average signal across participants to define a probability distribution of likely event boundary positions with respect to timestamps in the podcast. In order to calculate our similarity metrics, as shown in Fig. 4A, we need to express this data in terms of discrete event positions with respect to tokens in the transcript. For fair comparison, we therefore identified human-annotated positions by selecting as many of the most likely positions in the distribution as our initial surprise-based event segmentation had identified in the transcript. In the same process used by Kumar et al. (2023), we then used their provided word onset times to translate these timestamps to token positions, allowing us to calculate our similarity metrics.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　原引保留

> In Fig. 4B, we use Wasserstein distance in order to compare the relative positions of event boundaries between human annotations and those found by our own methods. Wasserstein distance is a versatile metric used to compare two probability distributions (Panaretos and Zemel, 2019). We used such a metric to better capture the uncertainty present in the human data, and found it to give more meaningful results than standard correlation or discrete distance metrics, which showed very little

### A10　单一方法的风险　·　1

既有独立人类分段信号与模型键值相似性提供两种分割测量，取点数量随后对齐。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　原引保留

> The human data released as part of Kumar et al. (2023) used Gaussian smoothing on the average signal across participants to define a probability distribution of likely event boundary positions with respect to timestamps in the podcast. In order to calculate our similarity metrics, as shown in Fig. 4A, we need to express this data in terms of discrete event positions with respect to tokens in the transcript. For fair comparison, we therefore identified human-annotated positions by selecting as many of the most likely positions in the distribution as our initial surprise-based event segmentation had identified in the transcript. In the same process used by Kumar et al. (2023), we then used their provided word onset times to translate these timestamps to token positions, allowing us to calculate our similarity metrics.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　原引保留

> In Fig. 4B, we use Wasserstein distance in order to compare the relative positions of event boundaries between human annotations and those found by our own methods. Wasserstein distance is a versatile metric used to compare two probability distributions (Panaretos and Zemel, 2019). We used such a metric to better capture the uncertainty present in the human data, and found it to give more meaningful results than standard correlation or discrete distance metrics, which showed very little

### B1　不同实验单位间的条件比较　·　1

图14按原输入长度分开不同摘要实例，比较各长度组的表现。属自然题项属性分组，无随机分派。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=33)　分页文本　本轮定位

> In order to further explore variations in these parameters, we ran a small ablation study varying the size of the retrieved buffer for summarization tasks in LongBench (Table 12 and Fig. 14).

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Figure 14: Ablation of the size of the retrieved buffer for EM-LLMS on Mistral with 4K local tokens on LongBench’s summarization tasks. Presented as a function of context length.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Table 12 shows task-level performance is mostly consistent across ablations, although the "QMSum" task does seem to show some sensitivity to the number of retrieved tokens. This is further confirmed in Figure 14, which shows that longer examples benefit from more retrieved tokens. However, this is not the case in the other tasks, which seem to instead prefer less retrieved tokens. Furthermore, in these tasks, as examples get shorter the best performing number of retrieved tokens also seems to decrease.

### B2　同一实验单位的配对与重复测量　·　1

同一任务样本在多种检索机制或多个检索预算下反复测量。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=33)　分页文本　本轮定位

> In order to further explore variations in these parameters, we ran a small ablation study varying the size of the retrieved buffer for summarization tasks in LongBench (Table 12 and Fig. 14).

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Figure 14: Ablation of the size of the retrieved buffer for EM-LLMS on Mistral with 4K local tokens on LongBench’s summarization tasks. Presented as a function of context length.

### B3　混合设计　·　1

图14以摘要实例为单位，原文长度档在实例间变化，各档同批实例内重复改变检索量，未声称配对统计检验。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=33)　分页文本　本轮定位

> In order to further explore variations in these parameters, we ran a small ablation study varying the size of the retrieved buffer for summarization tasks in LongBench (Table 12 and Fig. 14).

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Figure 14: Ablation of the size of the retrieved buffer for EM-LLMS on Mistral with 4K local tokens on LongBench’s summarization tasks. Presented as a function of context length.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Table 12 shows task-level performance is mostly consistent across ablations, although the "QMSum" task does seem to show some sensitivity to the number of retrieved tokens. This is further confirmed in Figure 14, which shows that longer examples benefit from more retrieved tokens. However, this is not the case in the other tasks, which seem to instead prefer less retrieved tokens. Furthermore, in these tasks, as examples get shorter the best performing number of retrieved tokens also seems to decrease.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Task GovReport QMSum MultiNews SAMSum 1K 31.26 23.24 26.63 42.48 2K 31.44 23.68 26.67 43.38 4K 31.33 24.47 26.59 42.67 6K 31.26 24.30 26.61 43.01 Table 12: Ablation of the size of the retrieved buffer (number of tokens) for EM-LLMS on Mistral with 4K local tokens on LongBench’s summarization tasks.

### B4　因子设计　·　1

固定惊奇起点后交叉开关模块度细化和时间邻接，另将两个检索器与两个生成模型交叉。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)　分页文本　本轮定位

> Table 3: EM-LLM performance on LongBench and ∞-Bench (respectively) compared to our baseline, InfLLM, with Mistral-7B-Instruct-v0.2 as the base LLM and 4K+2K context. S: surprise threshold, SM: surprise threshold + refinement with modularity, S+C: surprise threshold + contiguity buffer, SM+C: surprise threshold + refinement with modularity + contiguity buffer.

### B5　主效应　·　1

对纯惊奇和三模块组合分别报告跨所有已试模型的平均检索和多文问答增益。

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=36)　分页文本　本轮定位

> We also show that this method results in increased LLM performance, especially in retrieval tasks (16.6% average increase over InfLLM) and multi-document QA tasks (6.4% average increase over InfLLM) across all the LLMs we tried (See the "S" column in the tables of Appendix A.1).

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=37)　分页文本　本轮定位

> Notably, the average increase in retrieval tasks over InfLLM jumps to 19.4%, and for multi-document QA tasks to 9.2% across all the LLMs we tried (See the "SM+C" column in the tables of Appendix A.1).

### B6　交互作用　·　1

明确比较细化相对未细化的增益随γ变化及检索量效应随任务而异，属描述性效应差。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)　分页文本　本轮定位

> One particularly interesting observation is the fact the addition of our refinement algorithm (sM) seemed to show particularly high improvements over surprise-only at larger values of γ, although the best-performing value was still γ = 1.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Table 12 shows task-level performance is mostly consistent across ablations, although the "QMSum" task does seem to show some sensitivity to the number of retrieved tokens. This is further confirmed in Figure 14, which shows that longer examples benefit from more retrieved tokens. However, this is not the case in the other tasks, which seem to instead prefer less retrieved tokens. Furthermore, in these tasks, as examples get shorter the best performing number of retrieved tokens also seems to decrease.

### C1　随机化　·　1

以随机分割序列为基线计算相似性差值，限于生成参照边界。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)　分页文本　原引保留

> Figure 4: Comparison of human event segmentation with different computational segmentation methods in a human-annotated audio dataset (see also Appendix B). (A) Difference in metrics for the cohesion and separation of KV cache of each LLaMA2 layer. The graphs report the difference of each method with the corresponding random segmentation. (B) Distance between human reports and different methods. In both sets of results, fixed methods (F, FM, FC &#124; with M: Modularity,

### C2　平衡　·　1

按初始惊奇检测数确定人类分段位置数，使两边等量。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　原引保留

> The human data released as part of Kumar et al. (2023) used Gaussian smoothing on the average signal across participants to define a probability distribution of likely event boundary positions with respect to timestamps in the podcast. In order to calculate our similarity metrics, as shown in Fig. 4A, we need to express this data in terms of discrete event positions with respect to tokens in the transcript. For fair comparison, we therefore identified human-annotated positions by selecting as many of the most likely positions in the distribution as our initial surprise-based event segmentation had identified in the transcript. In the same process used by Kumar et al. (2023), we then used their provided word onset times to translate these timestamps to token positions, allowing us to calculate our similarity metrics.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　原引保留

> In Fig. 4B, we use Wasserstein distance in order to compare the relative positions of event boundaries between human annotations and those found by our own methods. Wasserstein distance is a versatile metric used to compare two probability distributions (Panaretos and Zemel, 2019). We used such a metric to better capture the uncertainty present in the human data, and found it to give more meaningful results than standard correlation or discrete distance metrics, which showed very little

### C3　恒定　·　1

检索文本固定1500词，表9同用一个嵌入检索器和下游模型。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)　分页文本　本轮定位

> For most experiments, we set chunk size to l = 300 and k = 5, following the protocol of Li et al. (2024c). As a comparative baseline, we also trialled chunking according to surprise, the results of which are shown in Table 9 (RAG-S). In this experiment, the context was first segmented into blocks by the EM-LLM (S) model, each of which then encoded by the retriever’s embedding model. Context was dynamically retrieved to fill a buffer of 1500 words, for fair comparison with fixed-size chunking.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24)　分页文本　本轮定位

> Table 9: EM-LLMS (4K+4K) vs. RAG (NV-Embed-v2 retriever) vs. full-context, with LLaMa-3.18B as the base LLM, evaluated on LongBench and ∞-Bench. The comparison also includes RAG-S, which is the same RAG retriever but with the same surprise-based segmentation used in EM-LLM results.

### C4　匹配　·　1

从人类平滑分布按高概率择点，使选入边界数匹配对应材料的模型分割数。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　原引保留

> The human data released as part of Kumar et al. (2023) used Gaussian smoothing on the average signal across participants to define a probability distribution of likely event boundary positions with respect to timestamps in the podcast. In order to calculate our similarity metrics, as shown in Fig. 4A, we need to express this data in terms of discrete event positions with respect to tokens in the transcript. For fair comparison, we therefore identified human-annotated positions by selecting as many of the most likely positions in the distribution as our initial surprise-based event segmentation had identified in the transcript. In the same process used by Kumar et al. (2023), we then used their provided word onset times to translate these timestamps to token positions, allowing us to calculate our similarity metrics.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　原引保留

> In Fig. 4B, we use Wasserstein distance in order to compare the relative positions of event boundaries between human annotations and those found by our own methods. Wasserstein distance is a versatile metric used to compare two probability distributions (Panaretos and Zemel, 2019). We used such a metric to better capture the uncertainty present in the human data, and found it to give more meaningful results than standard correlation or discrete distance metrics, which showed very little

### E6　天花板与地板效应　·　1

多种方法口令及数字检索反复达到100或99.83，局部项目明显集中在上界。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)　分页文本　本轮定位

> 0.00% 100.00 100.0 100.00 100.00 0.00% 99.83 99.83 99.83 99.83

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=8)　分页文本　本轮定位

> Furthermore, EM-LLM demonstrated remarkable scalability by achieving 100% accuracy on the Passkey.Retrieval task with sequences up to 10.2M tokens, far beyond the practical limits of full-context LLMs.

### F1　统计结论效度　·　1

双侧z检验报告整体和Phi-3.5例外，并声明多数单任务不显著。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=19)　分页文本　本轮定位

> While the vast majority of our results in this section show a statistically significant improvement on InfLLM at the benchmark level (p &lt; 0.05 using a two-tailed z-test, except LongBench with Phi-3.5 with p = 0.23), it should be noted this isn’t the case in the majority of individual tasks.

### F2　内部效度　·　1

同检索器等回送预算替换分段规则，另逐项开关组件，排除部分性能差异来源。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)　分页文本　本轮定位

> For most experiments, we set chunk size to l = 300 and k = 5, following the protocol of Li et al. (2024c). As a comparative baseline, we also trialled chunking according to surprise, the results of which are shown in Table 9 (RAG-S). In this experiment, the context was first segmented into blocks by the EM-LLM (S) model, each of which then encoded by the retriever’s embedding model. Context was dynamically retrieved to fill a buffer of 1500 words, for fair comparison with fixed-size chunking.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=24)　分页文本　本轮定位

> Table 9: EM-LLMS (4K+4K) vs. RAG (NV-Embed-v2 retriever) vs. full-context, with LLaMa-3.18B as the base LLM, evaluated on LongBench and ∞-Bench. The comparison also includes RAG-S, which is the same RAG retriever but with the same surprise-based segmentation used in EM-LLM results.

### F3　构念效度　·　1

用独立人类事件分布核验模型边界，对照不同距离度量的区分能力。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　本轮定位

> For fair comparison, we therefore identified human-annotated positions by selecting as many of the most likely positions in the distribution as our initial surprise-based event segmentation had identified in the transcript. In the same process used by Kumar et al. (2023), we then used their provided word onset times to translate these timestamps to token positions, allowing us to calculate our similarity metrics. In Fig. 4B, we use Wasserstein distance in order to compare the relative positions of event boundaries between human annotations and those found by our own methods.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　本轮定位

> Note that, for fair comparison with human data, we apply the same process to the discrete version of the human-annotated positions described above, and use this for comparison.

### F4　外部效度　·　1

在五基模及两长文基准检查跨模型和材料适用性，两种Phi仅列LongBench分项。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=7)　分页文本　原引保留

> Results on both benchmarks (Table 1) show that our method is able to improve on InfLLM across 5 different base LLMs, 80% of individual task groups of LongBench and on the overall average.

### G1　分析单位　·　1

报逐任务及跨模型增益，并按层和已处理块统计独有检索比例。

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=36)　分页文本　原引保留

> We also show that this method results in increased LLM performance, especially in retrieval tasks (16.6% average increase over InfLLM) and multi-document QA tasks (6.4% average increase over InfLLM) across all the LLMs we tried (See the "S" column in the tables of Appendix A.1).

### G5　研究者自由度　·　1

明确先搜阈值后按各模型选优、择定邻接份额，摘要另做容量敏感性分析。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)　分页文本　原引保留

> We initially explored our approach’s sensitivity to γ using Mistral on the LongBench benchmark. We evaluated the benchmark using surprise-only segmentation with γ ∈ 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, as visualized in Figure 12. Naturally, we noticed that an increase in γ resulted in a decrease in the number of events detected, and a resulting increase in the mean event size. In terms of overall performance, results suggest that a smaller γ, is generally best. We then explored such behavior

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=30)　分页文本　原引保留

> Following these initial observations, in order to choose γ for our experiments, we evaluated each model on the LongBench benchmark with γ ∈ 1, 2, 3 and surprise-only segmentation. We then selected the best-performing value of γ for the rest of our experiments with each model. These were γ = 1, 2, 1, 1, 1 for Mistral, LLaMa-3, LLaMa-3.1, Phi-3, Phi-3.5 respectively, showing a consistent

### J7　长上下文信息位置效应　·　1

等总词数下改分块，并在局部4K不变时将可检索历史量从1K改至6K，考察长输入可见范围和缓存分割影响。未单独移动目标证据。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=23)　分页文本　本轮定位

> For most experiments, we set chunk size to l = 300 and k = 5, following the protocol of Li et al. (2024c). As a comparative baseline, we also trialled chunking according to surprise, the results of which are shown in Table 9 (RAG-S). In this experiment, the context was first segmented into blocks by the EM-LLM (S) model, each of which then encoded by the retriever’s embedding model. Context was dynamically retrieved to fill a buffer of 1500 words, for fair comparison with fixed-size chunking.

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=33)　分页文本　本轮定位

> In order to further explore variations in these parameters, we ran a small ablation study varying the size of the retrieved buffer for summarization tasks in LongBench (Table 12 and Fig. 14).

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Figure 14: Ablation of the size of the retrieved buffer for EM-LLMS on Mistral with 4K local tokens on LongBench’s summarization tasks. Presented as a function of context length.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=34)　分页文本　本轮定位

> Task GovReport QMSum MultiNews SAMSum 1K 31.26 23.24 26.63 42.48 2K 31.44 23.68 26.67 43.38 4K 31.33 24.47 26.59 42.67 6K 31.26 24.30 26.61 43.01 Table 12: Ablation of the size of the retrieved buffer (number of tokens) for EM-LLMS on Mistral with 4K local tokens on LongBench’s summarization tasks.

### J16　模型作为被试的范式定位　·　1

将模型用于对应人类播客事件边界的分割范式，与行为分布直接比较。作者明确不据此认定相同记忆过程。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　本轮定位

> For fair comparison, we therefore identified human-annotated positions by selecting as many of the most likely positions in the distribution as our initial surprise-based event segmentation had identified in the transcript. In the same process used by Kumar et al. (2023), we then used their provided word onset times to translate these timestamps to token positions, allowing us to calculate our similarity metrics. In Fig. 4B, we use Wasserstein distance in order to compare the relative positions of event boundaries between human annotations and those found by our own methods.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=25)　分页文本　本轮定位

> Note that, for fair comparison with human data, we apply the same process to the discrete version of the human-annotated positions described above, and use this for comparison.

### J19　评估可复现性与版本依赖　·　1

明列Mistral-7B-Instruct-v0.2并区分Llama 3及3.1的Instruct版本。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_177.pdf#page=20)　分页文本　原引保留

> Table 3: EM-LLM performance on LongBench and ∞-Bench (respectively) compared to our baseline, InfLLM, with Mistral-7B-Instruct-v0.2 as the base LLM and 4K+2K context. S: surprise threshold, SM: surprise threshold + refinement with modularity, S+C: surprise threshold + contiguity buffer,

