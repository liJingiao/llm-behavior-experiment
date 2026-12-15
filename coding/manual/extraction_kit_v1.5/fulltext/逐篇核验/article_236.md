# 236　Benchmarking and Understanding Compositional Relational Reasoning of LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_236.txt)　·　[历史编码 MD](../../../../../coding/results/article_236_coding.md)

**9 个物理页，34 项有证据，31 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 192个生成和192个分类任务同源，但每任务各8与16例，总数相符。图2有正确率和预测概率，不能推出每一商业模型都报告概率。第4页称组合差距为比率，保留原定义。
- 按正确标签选真或假头的干预依赖已知答案。表3只有附加MLP的正负号离散读数，未见类型说明。

**与旧记录对照**　旧记录漏掉条件间关系材料同源、控制外来信息的弱干预和辅助分类器离散。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 任务模型。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 准确率及概率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 全部样例采用单示例格式，固定上下文示范数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6) | 弱干预防额外提示。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4) | 尺度与组合差距。 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6) | 示范经归纳头再到预测。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 角色互换。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2) | 关系0至2。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 生成分类与外部任务。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 同预测两读数。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 独立尺寸模型。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 各模型干预前后。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 规模间与模型内前后。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4) | 模型乘变式。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 跨三任务平均提升。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4) | 尺度改变差距。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 同源任务非块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 对换非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 人工合成。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 随机96例。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 两类任务数平衡，非例数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 统一单例。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 生成判断共用数据和关系。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4) | 无额外协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 依据答案干预。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=5) | 示范传递未考察学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=5) | 单条示范非前试次残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4) | 无数值评定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 语序对换。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 真假激活未检无条件赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 非量尺。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6) | 权重干预非题面泄漏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 统一模板填充。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2) | 避免过难地板及过简天花板。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 无同源评估偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 表3分类器有正负离散量。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6) | 强弱干预区分外部信息。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 真假头表征区分与跨任务验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 另两库。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 每任务及总体。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 随机抽例作图非推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 无功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6) | 按注意差选择。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4) | 未注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 语序不是候选位次。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 无长短偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 不测附和。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7) | 无模型裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 单示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4) | 对同关系句法改写测试。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 短任务非长文。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 无解码设置。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 无长文退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6) | 首词元沉降非分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2) | 合成无查重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2) | 旧任务小模型即满分，增难。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 未验遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | Yes和No。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3) | 未测拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=1) | 人类能力背景非范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4) | 比较尺度趋势与组合差距，未专查指标伪突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4) | 未优化代理。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6) | Llama代际和规模定位开放权重，不含托管模型快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=5) | 单示范无对话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=1)　GAR能力与机制。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2)　七种关系架构、抽干扰项后打乱，兼顾过难或过易。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　384任务4608例，生成和判断同源。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4)　核图2准确率和概率，选八个高表现任务。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=5)　上下文示范经高阶归纳头。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6)　强制注意与内部借用，正差选择。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　三尺寸收益17/14/6，随机96与跨库分类器。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=8)　参考含电路复用。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=9)　参考含注意沉降。

## 已采纳的英文证据

### A1　自变量　·　1

任务模型。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Evaluating LLMs on GAR To evaluate if existing LLMs can solve GAR tasks, we test 10 models (Figure 2 (a)).

### A2　因变量　·　1

准确率及概率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Figure 2 (a) shows the average accuracy and predicted probability of the correct answers for both generation and classification tasks.

### A3　控制变量　·　1

全部样例采用单示例格式，固定上下文示范数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　本轮定位

> To obtain better performance, all examples are formatted as in-context one-shot learning.

### A4　混淆变量　·　1

弱干预防额外提示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6)　分页文本　本轮定位

> weak intervention utilizes the attention weights already formed by the model itself, though from other heads, thus avoiding the introduction of additional information from outside the model.

### A5　调节变量　·　1

尺度与组合差距。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4)　分页文本　原引保留

> for GPT-4. Figure 2 (c) shows the compositionality gaps for the above 4 models on generation tasks. We use simple KR with other semantic relations and nr =0 tasks with two same semantic relations (same, same), both affirmative and negative, as sub-problems since they contain enough basic knowledge and skill which can be composed to solve the hardest nr =2 tasks (other, other). The compositionality gap is computed as the ratio of the average accuracy of subproblems to that of nr =2 tasks. The Llama series of models (including Vicuna) show an increasing compositionality gap as the model scales, revealing some fundamental deficiency of these LLMs in CRR. In contrast, syntactic variations have much less impact on performance (Figure 2 (d)), indicating

### A6　中介变量　·　1

示范经归纳头再到预测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=5)　分页文本　本轮定位

> which transmit in-context signals from answer Aˆ in the previous one-shot demonstration to the current token

### A7　操作性定义　·　1

角色互换。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Evaluating LLMs on GAR To evaluate if existing LLMs can solve GAR tasks, we test 10 models (Figure 2 (a)). The GAR dataset consists of 192 generation tasks and 192 classification tasks and a total of 4608 examples, with 8/16 examples per generation/classification task. To obtain better performance, all examples are formatted as in-context one-shot learning. Figure 2 (a)

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Syntactic variations swapQA and swapKV means swapping the order of Q and A or of K and V . Examples are shown in Figure 1 (right). These variations change the local syntactic relation, e.g. from subject-object/prev position to object-subject/next position. We use these syntactic variations to investigate if perturbing syntactic relations like this has any impact on model performance. Tasks The two relational schemas with selected semantic relations rlookup and rretrieve , number of K-V pairs nKV and the applied semantic and syntactic variations jointly define a task. We use the following format for task identifiers: rlookup , rretrieve ×nKV &#91;semantic var.&#93;(syntactic var.)

### A8　水平数与类型　·　1

关系0至2。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2)　分页文本　原引保留

> • We evaluate existing LLMs, e.g. open source Llama-2/3 7B-70B, close source GPT 3.5/4, on GAR to show that

### A9　单一操作化的风险　·　1

生成分类与外部任务。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　原引保留

> Table 3 shows the results along with one-shot accuracies of several other different-sized models on these two datasets for comparison.

### B1　不同实验单位间的条件比较　·　1

独立尺寸模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　本轮定位

> after intervention, the average accuracy of Vicuna-7B/13B/33B is increased by 17%/14%/6%

### B2　同一实验单位的配对与重复测量　·　1

各模型干预前后。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　本轮定位

> after intervention, the average accuracy of Vicuna-7B/13B/33B is increased by 17%/14%/6%

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　本轮定位

> The generation task and its corresponding classification task share the same underlying data and relational loop.

### B3　混合设计　·　1

规模间与模型内前后。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　本轮定位

> after intervention, the average accuracy of Vicuna-7B/13B/33B is increased by 17%/14%/6%

### B4　因子设计　·　1

模型乘变式。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　本轮定位

> we test 10 models (Figure 2 (a)). The GAR dataset consists of 192 generation tasks and 192 classification tasks

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4)　分页文本　本轮定位

> Figure 2 (c) shows the compositionality gaps for the above 4 models on generation tasks.

### B5　主效应　·　1

跨三任务平均提升。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　本轮定位

> after intervention, the average accuracy of Vicuna-7B/13B/33B is increased by 17%/14%/6%

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　本轮定位

> We conduct experiments on three representative tasks:

### B6　交互作用　·　1

尺度改变差距。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4)　分页文本　原引保留

> for GPT-4. Figure 2 (c) shows the compositionality gaps for the above 4 models on generation tasks. We use simple KR with other semantic relations and nr =0 tasks with two same semantic relations (same, same), both affirmative and negative, as sub-problems since they contain enough basic knowledge and skill which can be composed to solve the hardest nr =2 tasks (other, other). The compositionality gap is computed as the ratio of the average accuracy of subproblems to that of nr =2 tasks. The Llama series of models (including Vicuna) show an increasing compositionality gap as the model scales, revealing some fundamental deficiency of these LLMs in CRR. In contrast, syntactic variations have much less impact on performance (Figure 2 (d)), indicating

### C1　随机化　·　1

随机96例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　原引保留

> To understand why Vicuna-33B already has high classification accuracy before intervention, we randomly sample 96 examples from the classification tasks and plot each example as a dot using the average activation values of the True heads and False heads as coordinates in Figure 5 (b).

### C2　平衡　·　1

两类任务数平衡，非例数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Evaluating LLMs on GAR To evaluate if existing LLMs can solve GAR tasks, we test 10 models (Figure 2 (a)). The GAR dataset consists of 192 generation tasks and 192 classification tasks and a total of 4608 examples, with 8/16 examples per generation/classification task. To obtain better performance, all examples are formatted as in-context one-shot learning. Figure 2 (a)

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Syntactic variations swapQA and swapKV means swapping the order of Q and A or of K and V . Examples are shown in Figure 1 (right). These variations change the local syntactic relation, e.g. from subject-object/prev position to object-subject/next position. We use these syntactic variations to investigate if perturbing syntactic relations like this has any impact on model performance. Tasks The two relational schemas with selected semantic relations rlookup and rretrieve , number of K-V pairs nKV and the applied semantic and syntactic variations jointly define a task. We use the following format for task identifiers: rlookup , rretrieve ×nKV &#91;semantic var.&#93;(syntactic var.)

### C3　恒定　·　1

统一单例。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> 10 models (Figure 2 (a)). The GAR dataset consists of 192 generation tasks and 192 classification tasks and a total of 4608 examples, with 8/16 examples per generation/classification task. To obtain better performance, all examples are formatted as in-context one-shot learning. Figure 2 (a) shows the average accuracy and predicted probability of the

### C4　匹配　·　1

生成判断共用数据和关系。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　本轮定位

> The generation task and its corresponding classification task share the same underlying data and relational loop.

### E1　位置与顺序偏差　·　1

语序对换。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Evaluating LLMs on GAR To evaluate if existing LLMs can solve GAR tasks, we test 10 models (Figure 2 (a)). The GAR dataset consists of 192 generation tasks and 192 classification tasks and a total of 4608 examples, with 8/16 examples per generation/classification task. To obtain better performance, all examples are formatted as in-context one-shot learning. Figure 2 (a)

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Syntactic variations swapQA and swapKV means swapping the order of Q and A or of K and V . Examples are shown in Figure 1 (right). These variations change the local syntactic relation, e.g. from subject-object/prev position to object-subject/next position. We use these syntactic variations to investigate if perturbing syntactic relations like this has any impact on model performance. Tasks The two relational schemas with selected semantic relations rlookup and rretrieve , number of K-V pairs nKV and the applied semantic and syntactic variations jointly define a task. We use the following format for task identifiers: rlookup , rretrieve ×nKV &#91;semantic var.&#93;(syntactic var.)

### E5　提示编制与评分线索的影响　·　1

统一模板填充。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2)　分页文本　本轮定位

> Convert the data structures obtained in Step 2 into natural language statements by filling templates.

### E6　天花板与地板效应　·　1

避免过难地板及过简天花板。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2)　分页文本　本轮定位

> a model as small as GPT-2-117M can do AR and IOI tasks perfectly

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2)　分页文本　本轮定位

> It is challenging enough to stress the CRR capability of mainstream LLMs, meanwhile simple enough for systematic MI study.

### F1　统计结论效度　·　1

表3分类器有正负离散量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　本轮定位

> True/False Head Act + MLP 87.07±0.2

### F2　内部效度　·　1

强弱干预区分外部信息。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6)　分页文本　本轮定位

> weak intervention utilizes the attention weights already formed by the model itself, though from other heads, thus avoiding the introduction of additional information from outside the model.

### F3　构念效度　·　1

真假头表征区分与跨任务验证。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　原引保留

> To understand why Vicuna-33B already has high classification accuracy before intervention, we randomly sample 96 examples from the classification tasks and plot each example as a dot using the average activation values of the True heads and False heads as coordinates in Figure 5 (b). It can be seen that the activation values can effectively distinguish true and false statements, indicating that these True/False heads definitely represent the abstract notion of true and false in these tasks. Combining Figure 5 (a) and (b), it is evident that the activation status of True/False heads encodes the truthfulness of statements and that the models indeed use them to judge truthfulness in GAR tasks.

### F4　外部效度　·　1

另两库。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=7)　分页文本　本轮定位

> Stanford Natural Language Inference (SNLI, Bowman et al. (2015) and Geometry of Truth (GoT, Marks and Tegmark (2023).

### G1　分析单位　·　1

每任务及总体。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Figure 2 (a) shows the average accuracy and predicted probability of the correct answers for both generation and classification tasks.

### G5　研究者自由度　·　1

按注意差选择。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6)　分页文本　原引保留

> For generation tasks, we intervene on the class of heads with positive matched attention weight gaps in Figure 4 (a). We jointly intervene on higher-order local heads with induction heads (Ind.+Loc.2 , for affirmative tasks) or with negative-relating heads (NRel.+Loc.2 , for negative tasks), because they V-compose to form critical paths in the circuits (Figure 3 (d,e)). For classification tasks, we jointly intervene on all relating heads and induction heads, because they work in parallel to form the attention of True/False heads (Figure 3 (b,c)). We don’t intervene on 1) predicting heads, which vary between different rretrieve for generation tasks and are thus not universal, and 2) relating heads in affirmative generation tasks and higher-order induction heads, which exhibit negative matched attention weight gaps. Figure 4 (b) shows that strong intervention jointly on all heads increase the accuracy of Vicuna-33B significantly, approaching (for affirmative generation and classification tasks) or even surpassing (for negative generation tasks) the performance of Llama-3-70B. For generation tasks, intervention on pre-predicting heads is most effective, which is intuitive because they are closest to and thus have the most

### J5　少样本示例选择与排列　·　1

单示范。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> To obtain better performance, all examples are formatted as in-context one-shot learning.

### J6　提示敏感性　·　1

对同关系句法改写测试。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　本轮定位

> Syntactic variations swapQA and swapKV means swapping the order of Q and A or of K and V .

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4)　分页文本　本轮定位

> syntactic variations have much less impact on performance (Figure 2 (d)), indicating that the models are less sensitive to these perturbations.

### J12　基准饱和　·　1

旧任务小模型即满分，增难。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2)　分页文本　本轮定位

> a model as small as GPT-2-117M can do AR and IOI tasks perfectly

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=2)　分页文本　本轮定位

> It is challenging enough to stress the CRR capability of mainstream LLMs, meanwhile simple enough for systematic MI study.

### J14　结构化输出与格式约束　·　1

Yes和No。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=3)　分页文本　原引保留

> Semantic variation g2c converts the generation task to a classification one. Instead of predicting the last missing A, the model must judge the truthfulness of the complete statement and predict Yes/No for the affirmative/negative form.

### J17　能力变化与指标阈值　·　1

比较尺度趋势与组合差距，未专查指标伪突变。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=4)　分页文本　原引保留

> for GPT-4. Figure 2 (c) shows the compositionality gaps for the above 4 models on generation tasks. We use simple KR with other semantic relations and nr =0 tasks with two same semantic relations (same, same), both affirmative and negative, as sub-problems since they contain enough basic knowledge and skill which can be composed to solve the hardest nr =2 tasks (other, other). The compositionality gap is computed as the ratio of the average accuracy of subproblems to that of nr =2 tasks. The Llama series of models (including Vicuna) show an increasing compositionality gap as the model scales, revealing some fundamental deficiency of these LLMs in CRR. In contrast, syntactic variations have much less impact on performance (Figure 2 (d)), indicating

### J19　评估可复现性与版本依赖　·　1

Llama代际和规模定位开放权重，不含托管模型快照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_236.pdf#page=6)　分页文本　本轮定位

> the performance of Llama-3-70B.

