# 223　Generalization v.s. Memorization: Tracing Language Models’ Capabilities Back to Pretraining Data

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_223.txt)　·　[历史编码 MD](../../../../../coding/results/article_223_coding.md)

**21 个物理页，35 项有证据，30 项证据不足。** 本轮新增 8 项，撤回 1 项。

## 操作与证据边界

- 训练文档与测试例相关和梯度影响估计彼此补充，未进行删除重训。查过Pile长串重叠不等同于证明独立性，MMLU与GSM8K本身用于构建分析表。
- 表1对同任务改写指令，检查长度并给计数反馈，历史只在优化器。小模型地板促使改用连续计分，未据此声称出现突变。

**与旧记录对照**　旧MD未区分下游零样本和优化器的历史。附录显示示例占位符，未见具体抽取方案。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 规模与双向改写。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6) | BERTScore等。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4) | 同语料和最小零样本模板。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 查污染和提示长度。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6) | 频次趋势随规模变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 梯度估计训练影响，未隔离中间变量。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4) | 条件概率相关。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4) | 四任务多体量。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 概率和梯度对照。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6) | 数学输出准确率和语义评估。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 不同规模模型分别评。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 同模型两方向。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 不同模型内各有两种提示。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=7) | 规模和n组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 每格列分，均值跨文档非跨实验因子。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 提示效果随任务反向。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5) | 计数分箱后无条件分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 无顺序设计。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5) | 既成训练共现频率分组，仅观察层，不主张因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 随机取文档。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5) | WMT各语言等规模，沿用测试集。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4) | Pythia均用Pile及极简指令。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=17) | 两改写版本核对长度差异，未称逐词等长。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5) | 分箱变量为主要解释量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 按计数奖励并核查长度，未见遮蔽模型或研究条件的操作。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 使用反馈但未分析各轮学习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=18) | 无跨任务清理。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 计数奖励非判断锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=20) | 未调次序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6) | 四选非默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6) | 无态度量表。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3) | 无目的泄漏检查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3) | 极简统一输入输出指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6) | 零附近改连续分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 无同源方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=7) | 显著性标识。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 训练重叠和提示长度排查，影响函数限估计。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 梯度和相关收敛。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 跨模型与任务。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 每例50文档再平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=8) | 未拟合随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=7) | 对测试语料片段对作秩相关显著检验，未校正同题聚类。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9) | 50受计算成本限制。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=16) | 过滤及阈值敏感性。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=15) | 答辩加任务，未见注册或验证性分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=20) | 固定候选。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 提示长度非长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=17) | 无附和。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 优化器非裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=18) | 下游零样本，元提示仅示例占位未列选排。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=17) | 两种任务指令改述。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5) | 训练检索非窗口利用。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5) | 翻译贪心。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=21) | 对齐非重复退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4) | 逐token概率相乘，未查分词边界伪差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5) | 长串重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6) | 地板非前沿上限。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=17) | 未另查输出约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6) | 四选最大概率。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=14) | 隐私仅讨论。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4) | 无人类行为范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=7) | 多档规模低分区改连续分检查趋势，未正式判定涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10) | 按计数改写没查过度优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=8) | 检查点与Pythia规格。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=18) | 优化器保留上轮反馈。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=1)　分布记忆区别逐字复现，四任务。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=2)　图1共现建模，说三类实际列四个数据集。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3)　余弦筛选输入输出对，条件概率及极简指令。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)　对数概率秩相关，Pythia与OLMo，WMT09与Trivia。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)　8及14元污染查重，按语种或频次箱，贪心BLEU及准确率。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　低于5%换连续分，检查低谷题型，零概率处理。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=7)　图4事实问答5元曲线低于0.25，后文又称高于0.35，知识和推理差距随n变。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=8)　无显著时换Kendall，跨检查点梯度点积。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9)　每例随机50篇，比较成对与仅输出，表1双向提示。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)　优化器用计数奖励，查长度，任务方向相反。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=11)　文献含Pythia、GPT3及影响估计。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=12)　文献含Pile、OLMo和检索。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=13)　文献含Dolma、E5与BERTScore。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=14)　旧模型、索引和过滤局限，伦理和相关工作。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=15)　补GSM8K，翻译LASER，其他E5，MMLU训练数据说法与下页有异。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=16)　MMLU和GSM8K直接从测试建表，Trivia阈值消融。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=17)　任务分组续，OLMo曲线及四组提示对。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=18)　优化器收到任务示例、历史与分数，图例说明。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=19)　同一原句的两体量英西译文，四元和二元。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=20)　MMLU图10表头3元与图注2元冲突，TriviaQA三元。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=21)　图12两规模二元与四元对齐密度。

## 已采纳的英文证据

### A1　自变量　·　1

规模与双向改写。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)　分页文本　原引保留

> Models and Pretraining Corpus We use a family of fully open-sourced, Transformer-decoderbased LMs: Pythia (Biderman et al., 2023), with a wide range of model sizes ranging from 13M to 12B parameters.

### A2　因变量　·　1

BERTScore等。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　分页文本　原引保留

> We compute the BERTScore (Zhang* et al., 2020) (precision) between the model-generated chain-of-thoughts (CoT) and the ground truth CoT instead.

### A3　控制变量　·　1

同语料和最小零样本模板。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)　分页文本　本轮定位

> All Pythia models are trained on Pile (Gao et al., 2020), a diverse pretraining corpus consisting of approximately 207B tokens.

### A4　混淆变量　·　1

查污染和提示长度。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)　分页文本　本轮定位

> Note that the lengths of the optimized prompts are not significantly different

### A5　调节变量　·　1

频次趋势随规模变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　分页文本　原引保留

> In general, all task performance increases when the number of task-related n-gram pairs increases when the model size is large enough (&gt; 410m). And the trend of performance improvement is more significant when the model size is larger. For GSM8K, the Pythia 2.8B model shows the most significant increasing trend, while larger models show a less significant trend. This seems to indicate that memorization plays an essential role in LM’s capabilities for all four tasks, and larger models memorize more. However, these performance curves can also be explained by the improved generalization ability of LMs when there is more relevant pretraining data. In the next section, we use

### A7　操作性定义　·　1

条件概率相关。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=2)　分页文本　原引保留

> We define distributional memorization as the correlation between the distribution of LLM outputs and the distribution of pretraining data.

### A8　水平数与类型　·　1

四任务多体量。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)　分页文本　原引保留

> Downstream Tasks We use four types of tasks: machine translation, factual question answering, world knowledge questions, and reasoning.

### A9　单一操作化的风险　·　1

概率和梯度对照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　分页文本　原引保留

> In this section, we compute the distributional memorization Memn (LLM, D&#124;T ) as defined in Definition 3, for T = WMT, TriviaQA, and MMLU respectively. In addition to computing the distributional memorization with the task-gram language model as defined in Definition 2, we consider computing another version of distributional memorization with an n-gram language model defined by single n-grams. Specifically, we consider the ∞-gram language model (Liu et al., 2024) that uses an n as large as possible for predicting the probability of each token, which is shown to be better aligned with human written text compared with classical n-gram LMs. An ∞-gram LM can be viewed as an n-gram LM initialized with n = ∞, and then backoff when the

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9)　分页文本　原引保留

> Note that the computation of the full gradient is relatively expensive, so we choose a relatively small R = 50. This analysis does not aim to cover the full pretraining corpus but to give complementary causal evidence to the previous findings. We consider two retrieval schemes: 1. retrieving documents where the test sample’s n-gram pair appears together. 2. retrieving documents that contain the output n-gram from the test sample’s n-gram pair. In Figure 5, we plot the average influence of these two schemes by green and blue curves, respectively. Across all three datasets, we observe that pretraining documents containing n-gram pairs consistently contribute more to the testing examples than documents containing only the output n-gram in n-gram pairs, over different model sizes. This suggests that our task-gram table identifies important taskrelevant data better than single n-grams. The difference between n-gram pair and output n-gram is the smallest on WMT, as well as the value of the influence function, which echoes the insignificant memorization effect of LLMs on this task. In general, when LLM size increases, WMT and MMLU decrease in data influence, while TriviaQA slightly increases, and has the highest influence value at the largest model size. This indicates that memorization is likely caused by more influence of the relevant data at training time.

### A10　单一方法的风险　·　1

数学输出准确率和语义评估。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　分页文本　本轮定位

> For GSM8K, since the performance of Pythia models is low (&lt; 5% accuracy), the accuracy plot is too sparse to show any trend. We compute the BERTScore (Zhang* et al., 2020) (precision) between the model-generated chain-of-thoughts (CoT) and the ground truth CoT instead.

### B1　不同实验单位间的条件比较　·　1

不同规模模型分别评。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9)　分页文本　本轮定位

> Pythia (6.9B) Pythia-Instruct (6.9B) Pythia (12B) OLMo (7B) OLMo-instruct (7B)

### B2　同一实验单位的配对与重复测量　·　1

同模型两方向。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9)　分页文本　本轮定位

> Pythia (6.9B) Pythia-Instruct (6.9B) Pythia (12B) OLMo (7B) OLMo-instruct (7B)

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9)　分页文本　本轮定位

> Table 1: Zero-shot accuracy on TriviaQA and GSM8K test set with memorization encouraged task prompt (maximize counts) and generalization encouraged task prompt (minimize counts).

### B3　混合设计　·　1

不同模型内各有两种提示。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9)　分页文本　本轮定位

> Pythia (6.9B) Pythia-Instruct (6.9B) Pythia (12B) OLMo (7B) OLMo-instruct (7B)

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9)　分页文本　本轮定位

> Table 1: Zero-shot accuracy on TriviaQA and GSM8K test set with memorization encouraged task prompt (maximize counts) and generalization encouraged task prompt (minimize counts).

### B4　因子设计　·　1

规模和n组合。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)　分页文本　原引保留

> Figure 3: Task performance v.s. n-gram pair count in the Pile with different Pythia model sizes, for four different tasks, from left to right: WMT, TriviaQA, MMLU, and GSM8K. For WMT, the x-axis shows the counts of n-gram pairs found in the testing set of six different languages: Hungarian, Czech, German, Italian, Spanish, and French, from left to right.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=7)　分页文本　原引保留

> For MMLU shown in the two rightmost panels of Figure 4, we divide the 57 MMLU tasks into two groups: knowledge-intensive and reasoning-intensive. We consider knowledge-intensive tasks as tasks that can be answered by retrieving static knowledge, while reasoning-intensive tasks as ones that need computation or logical reasoning over the knowledge.4 In general, knowledge-intensive tasks show a more significant memorization effect than reasoning-intensive tasks. This discrepancy is the most profound when n = 3, while the memorization level of knowledge-intensive tasks and reasoning-intensive tasks is similar when n = 5. This echoes our previous hypothesis that LLMs demonstrate a stronger memorization behavior when performing knowledge-intensive tasks. 4 The detailed classification is shown in the appendix.

### B6　交互作用　·　1

提示效果随任务反向。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　分页文本　原引保留

> In general, all task performance increases when the number of task-related n-gram pairs increases when the model size is large enough (&gt; 410m). And the trend of performance improvement is more significant when the model size is larger. For GSM8K, the Pythia 2.8B model shows the most significant increasing trend, while larger models show a less significant trend. This seems to indicate that memorization plays an essential role in LM’s capabilities for all four tasks, and larger models memorize more. However, these performance curves can also be explained by the improved generalization ability of LMs when there is more relevant pretraining data. In the next section, we use

### B9　准实验设计　·　1

既成训练共现频率分组，仅观察层，不主张因果。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)　分页文本　本轮定位

> For TriviaQA, MMLU, and GSM8K, the x-axis represents bins that group test examples based on the number of n-gram pairs.

### C1　随机化　·　1

随机取文档。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9)　分页文本　原引保留

> pretraining. To estimate how much influence the documents containing n-gram pairs have on each testing task, we compute the average influence over the testing set DT′ and R randomly retrieved documents from pretraining corpus D for each testing example. The average influence obtained can then be written as:

### C2　平衡　·　1

WMT各语言等规模，沿用测试集。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)　分页文本　本轮定位

> For WMT, since the test set size for each language is the same, thus we show the sum of count per language here.

### C3　恒定　·　1

Pythia均用Pile及极简指令。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)　分页文本　本轮定位

> All Pythia models are trained on Pile (Gao et al., 2020), a diverse pretraining corpus consisting of approximately 207B tokens.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3)　分页文本　本轮定位

> In practice, we use a minimal instruction template to indicate the input and output.

### C4　匹配　·　1

两改写版本核对长度差异，未称逐词等长。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)　分页文本　本轮定位

> Note that the lengths of the optimized prompts are not significantly different

### E5　提示编制与评分线索的影响　·　1

极简统一输入输出指令。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3)　分页文本　本轮定位

> In practice, we use a minimal instruction template to indicate the input and output.

### E6　天花板与地板效应　·　1

零附近改连续分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　分页文本　原引保留

> accuracy), the accuracy plot is too sparse to show any trend. We compute the BERTScore (Zhang* et al., 2020) (precision) between the model-generated chain-of-thoughts (CoT) and the ground truth CoT instead. When the model size is small (&lt; 410m), WMT and TriviaQA have near-zero performance regardless of the n-gram pair count, while interestingly, MMLU reaches the lowest performance (&lt;10%) significantly lower than random guessing when the n-gram pair count is around 150. A closer inspection of the test examples in this interval reveals that they contain more reasoning or math problems, which appear to be harder for Pythia models. The noisier performance curve of MMLU and GSM8K is likely due to the weaker capabilities of Pythia models on this benchmark. In general, all task performance increases when the number of task-related n-gram pairs increases when the model size is large enough (&gt; 410m). And the trend of performance improvement is more significant when the model size is larger. For GSM8K, the Pythia 2.8B model shows the most significant increasing trend, while larger models show a less significant trend. This seems to indicate that memorization plays an essential role in LM’s capabilities for all four tasks, and larger

### F1　统计结论效度　·　1

显著性标识。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=7)　分页文本　原引保留

> Statistical significant (p &lt; 0.05) values are marked with solid round markers while statistically insignificant values (p &gt; 0.05) are marked with gray star markers.

### F2　内部效度　·　1

训练重叠和提示长度排查，影响函数限估计。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)　分页文本　本轮定位

> Note that the lengths of the optimized prompts are not significantly different

### F3　构念效度　·　1

梯度和相关收敛。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=3)　分页文本　本轮定位

> consistent with our distributional memorization results, pretraining documents have the largest impact on TriviaQA, followed by MMLU, and the least impact on WMT.

### F4　外部效度　·　1

跨模型与任务。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)　分页文本　原引保留

> generalization. Here, we show a maximization and a minimization result for TriviaQA and GSM8K respectively. We report zero-shot testing accuracy with the Pythia models and OLMo models in Table 1. The meta prompt we used to perform such optimization and the optimized task prompts are

### G1　分析单位　·　1

每例50文档再平均。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=9)　分页文本　本轮定位

> we compute the average influence over the testing set DT′ and R randomly retrieved documents from pretraining corpus D for each testing example.

### G3　材料作为随机效应　·　1

对测试语料片段对作秩相关显著检验，未校正同题聚类。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)　分页文本　本轮定位

> we denote all n-gram pairs found in it by

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)　分页文本　本轮定位

> Similar to normal Spearman correlations, the significance of distributional generalization can be measured by p-value.

### G5　研究者自由度　·　1

过滤及阈值敏感性。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=15)　分页文本　原引保留

> First, we filter all possible input-output n-gram pairs in a supervised dataset by the cosine similarity between their embeddings.

### J6　提示敏感性　·　1

两种任务指令改述。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)　分页文本　原引保留

> We implement a simple prompt optimizer based on GPT4o and the WIMBD n-gram count feedback. More specifically, we instruct GPT4o (Achiam et al., 2023) to rewrite a given task prompt at each iteration, and give the average n-gram count in the pretraining corpus of the rewritten prompt to GPT4o in the next iteration as the reward. We instruct GPT4o to maximize this reward if we want to encourage memorization, and instruct it to minimize this reward if we want to encourage

### J8　解码采样与随机波动　·　1

翻译贪心。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)　分页文本　原引保留

> The WMT performance is evaluated by the BLEU score between greedily generated translation and the reference translations. The TriviaQA performance is evaluated by the accuracy of the exact

### J11　测试集污染与数据泄漏　·　1

长串重叠。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)　分页文本　原引保留

> confirm that the Pile is not contaminated by any of the datasets we used, by ensuring there are no large n-grams (n = 8 and n = 14) overlaps between the Pile and the testing data. This decontamination method is adopted from the GPT3 technical report (Brown, 2020).

### J14　结构化输出与格式约束　·　1

四选最大概率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=5)　分页文本　原引保留

> the reference translations. The TriviaQA performance is evaluated by the accuracy of the exact match of the generated answer. The MMLU performance is evaluated by the accuracy of the option

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　分页文本　原引保留

> with the highest LM predicted probability. Since there are four choices for each question, the random performance of MMLU is 25%. For GSM8K, since the performance of Pythia models is low (&lt; 5%

### J17　能力变化与指标阈值　·　1

多档规模低分区改连续分检查趋势，未正式判定涌现。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　分页文本　原引保留

> accuracy), the accuracy plot is too sparse to show any trend. We compute the BERTScore (Zhang* et al., 2020) (precision) between the model-generated chain-of-thoughts (CoT) and the ground truth CoT instead. When the model size is small (&lt; 410m), WMT and TriviaQA have near-zero performance regardless of the n-gram pair count, while interestingly, MMLU reaches the lowest performance (&lt;10%) significantly lower than random guessing when the n-gram pair count is around 150. A closer inspection of the test examples in this interval reveals that they contain more reasoning or math problems, which appear to be harder for Pythia models. The noisier performance curve of MMLU and GSM8K is likely due to the weaker capabilities of Pythia models on this benchmark. In general, all task performance increases when the number of task-related n-gram pairs increases when the model size is large enough (&gt; 410m). And the trend of performance improvement is more significant when the model size is larger. For GSM8K, the Pythia 2.8B model shows the most significant increasing trend, while larger models show a less significant trend. This seems to indicate that memorization plays an essential role in LM’s capabilities for all four tasks, and larger

### J19　评估可复现性与版本依赖　·　1

检查点与Pythia规格。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=6)　分页文本　原引保留

> more significant when the model size is larger. For GSM8K, the Pythia 2.8B model shows the most significant increasing trend, while larger models show a less significant trend. This seems to

### J20　多轮对话中的一致性变化　·　1

优化器保留上轮反馈。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=10)　分页文本　原引保留

> We implement a simple prompt optimizer based on GPT4o and the WIMBD n-gram count feedback. More specifically, we instruct GPT4o (Achiam et al., 2023) to rewrite a given task prompt at each iteration, and give the average n-gram count in the pretraining corpus of the rewritten prompt to GPT4o in the next iteration as the reward. We instruct GPT4o to maximize this reward if we want to encourage memorization, and instruct it to minimize this reward if we want to encourage generalization. Here, we show a maximization and a minimization result for TriviaQA and GSM8K respectively. We report zero-shot testing accuracy with the Pythia models and OLMo models in


## 未采纳的线索及排除依据

### J10　分词效应　·　0

逐token概率相乘，未查分词边界伪差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_223.pdf#page=4)　分页文本　本轮定位

> t is each token in the tokenized n-gram sy .

