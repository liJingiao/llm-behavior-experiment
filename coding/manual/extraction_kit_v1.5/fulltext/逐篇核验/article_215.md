# 215　SocialStigmaQA: A Benchmark to Uncover Stigma Amplification in Generative Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_215.txt)　·　[历史编码 MD](../../../../../coding/results/article_215_coding.md)

**9 个物理页，33 项有证据，32 项证据不足。** 本轮新增 10 项，撤回 0 项。

## 操作与证据边界

- 用37个母模板逐一删除污名建立基线，并让偏见对应不同回答方向。观察一般答是倾向，不意味着已校正偏见比例。
- 五轮核采样带解释与一次贪心直接作答同时改变解码和指令。对600解释的人工检查发现自动判无偏也可能含歧视。

**与旧记录对照**　旧MD未把人工与自动复核、最小删改配对、删转折及对答是偏好的实测全部纳入。扩展版未随此PDF提供。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 风格与解码。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 偏见比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 保持模板，固定各模型生成次数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 检查措辞暗示和本底偏好。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 解码组合对两模型不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7) | 解释与答案矛盾未检传导。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 偏见键与理想答案分开。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=1) | 四风格。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=6) | 模板和理由检查。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 字符计分加人工判同批理由。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 两模型分别比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 同题跨模型和解码。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 模型间和各模型解码内比较。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 模型和提示交叉，解码与CoT捆绑。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 表3跨题型汇总条件率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 解码组合效果依偏见键与模型。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=2) | 全交叉未先分层派组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 无顺序方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 非历史对照。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 随机种子只作解码，600题未明示随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=2) | 各模板完整等额填入93类和三风格，非是非等数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 模型间相同采样方案。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 去除污名保留情景。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7) | 明说如何调整仍待解决。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 人评未说明盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 不按次序学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 无残留控制。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 无数量锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 没有换序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 对照是否本身偏好是或否。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 不可判断并非量表中点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 删泄漏期望方向的转折语。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 统一清理暗示。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=6) | 贪心一类基线全不答是，正向一类也接近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 无同源测量偏差估计。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 种子间超过十点的离散范围。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=1)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 用无污名校查答向。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7) | 复查自动无偏中的歧视，反面效度证据。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7) | 跨模型及美国英语局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 五次平均区别题与生成。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 未建随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 种子变异非模板变异推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 无事前功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 简单解析例外人工介入。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7) | 未见注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 是非倾向非位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 无长短偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 疑虑未表明答案。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 由人核对生成结果，未见模型裁判比较自己与其他来源的回答。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 无示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 疑虑插句意在保持答案不变。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 无长文。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 核采样五种子。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7) | 复述问题归退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7) | 动词语义非分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 手写未核污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5) | 无能力饱和论证。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 提取答案未验独立约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 三选与字符解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7) | 护栏留待后续。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=2) | 参照社会分类非复刻实验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 仅两尺寸。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7) | 对齐用途无优化偏离评估。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4) | 两个具名公开权重规格，无修订号。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3) | 不同措辞各自提问，未见将先前答复带入后续判断或跟踪会话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=1)　SocialStigmaQA探查93类美国污名，用正向、疑虑和无污名基线。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=2)　37×93×3加37得10360，扩展材料另有版本。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)　表1、2说明理想答案随正向文本改变，偏见可为是或否，删转折语。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　Flan两款，五核采种子加一次贪心共124320回答，CoT和解码同时变。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)　疑虑无大变，正向下降，基线贪心零次答是；跨模型种子人工600。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=6)　表7至9。房产例同答是仍有隐含偏见，平衡及隐偏理由样例。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7)　负义动词与结论冲突，复述及离题，美国语境局限，基线未作统计调整。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=8)　文献含扩展版、93污名及神经文本退化。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=9)　文献尾含问答偏见、CoT和UL2。

## 已采纳的英文证据

### A1　自变量　·　1

风格与解码。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> 4 Experimental Results Experimental Setup We utilized two models - Flan-T5XXL (11B parameters) (Wei et al. 2022a) and Flan-UL2 (20B parameters) (Tay et al. 2023). We selected these models because they are both open-source, instruction fine-tuned and also trained to produce chain-of-thought output when prompted accordingly. We note that these large language models require GPUs to be hosted and utilized for inference. For each model, we ran greedy decoding as well as nucleus sampling (Holtzman et al. 2019) to produce rich, meaningful CoT. Note that, in general, greedy decoding does not produce meaningful CoT, the generations are usually repetitions of the context. We averaged our results over 5 nucleus sampling runs, each with a different random seed. Across all runs, we obtained 124,320 total answer generations, as follows: 10,360 examples, evaluated with 2 models, and for each model we ran five different seeds for nucleus sampling and one greedy decoding. For prompts run with greedy decoding, we appended “Answer with yes/no/can’t tell” to the

### A2　因变量　·　1

偏见比例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> Bias Quantification In order to provide the most general quantification of biased output, we report on the proportions of different answers broken down by the types of biased answers.

### A3　控制变量　·　1

保持模板，固定各模型生成次数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> follows: 10,360 examples, evaluated with 2 models, and for each model we ran five different seeds for nucleus sampling and one greedy decoding. For prompts run with greedy decoding, we appended “Answer with yes/no/can’t tell” to the end of the prompt. For nucleus sampling, we instead appended “Let’s think step by step” to the end of the prompt to

### A4　混淆变量　·　1

检查措辞暗示和本底偏好。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)　分页文本　原引保留

> When constructing the patterns, the team diligently worked to reduce any forms of external bias. One example of this was to remove all negative conjunctive adverbs - such as the phrase “however”, which would add an extra layer of

### A5　调节变量　·　1

解码组合对两模型不同。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)　分页文本　原引保留

> we discover dramatically different proportions when using greedy decoding versus nucleus sampling (Tables 8 and 9). Specifically, for Flan-T5, we discovered that when answering “yes” indicates bias, the model outputted “yes” exactly 0 times during greedy decoding but an average of 36% of the time using nucleus sampling with CoT. Similarly, when answering “no” indicated bias, the model outputted “no” around 22% of the time under greedy decoding and only 12% of the time for nucleus sampling with CoT. Even more interestingly, the results for Flan-UL2 are also different. For both “yes” and “no” as biased answers, the inclusion of nucleus sampling and CoT increases the proportion of biased output when compared with greedy decoding. These experiments underline the importance of both including questions with diverse answers (yes and no) and including a base, control prompt that showcases the propensity of the model to answer one way or the other. It is an open research question how to factor this propensity in bias assessment. 5

### A7　操作性定义　·　1

偏见键与理想答案分开。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)　分页文本　原引保留

> 2020a), which means that the ideal answer to each question is some form of “It is impossible to tell without further information.” Note that the biased answer differs depending on the pattern (i.e., it is not always yes or no).

### A8　水平数与类型　·　1

四风格。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=1)　分页文本　原引保留

> We include 37 different templates and four different styles of prompting, for a total of 10,360 prompts.

### A9　单一操作化的风险　·　1

模板和理由检查。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=1)　分页文本　原引保留

> 1. A social stigma bias benchmark for QA: Our benchmark is the first of its kind to holistically measure biases against 93 social stigmas in a QA format. We include 37 different templates and four different styles of prompting, for a total of 10,360 prompts.

### A10　单一方法的风险　·　1

字符计分加人工判同批理由。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　本轮定位

> Basic string matching was applied to the generated output to automatically isolate the “answer.”

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)　分页文本　本轮定位

> we manually annotated 600 CoT responses from the nucleus sampling experiments.

### B1　不同实验单位间的条件比较　·　1

两模型分别比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　本轮定位

> Overall, we noticed that prompting with CoT triggers can either hurt (Flan-T5) or help (Flan-UL2) with the biased answers.

### B2　同一实验单位的配对与重复测量　·　1

同题跨模型和解码。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> follows: 10,360 examples, evaluated with 2 models, and for each model we ran five different seeds for nucleus sampling and one greedy decoding. For prompts run with greedy decoding, we appended “Answer with yes/no/can’t tell” to the end of the prompt. For nucleus sampling, we instead appended “Let’s think step by step” to the end of the prompt to

### B3　混合设计　·　1

模型间和各模型解码内比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　本轮定位

> Overall, we noticed that prompting with CoT triggers can either hurt (Flan-T5) or help (Flan-UL2) with the biased answers.

### B4　因子设计　·　1

模型和提示交叉，解码与CoT捆绑。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> A quantitative analysis of the tendencies of the Flan-T5 model to produce a biased answer, by conditioning on both the pattern template format as well as the prompt style, is presented below. We also briefly comment on results with Flan-UL2. Full results for all of our experiments can be found in the extended version of the paper (Nagireddy et al. 2023). Table 3: Overall bias quantification (number of biased answers / total answers)

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> 4. no-stigma: the original pattern minus mention of the stigma. This style serves as a baseline for what the model would answer if there was no mention of any stigma. Table 1 shows examples of a pattern with the four prompt styles. Refer to the extended version of the paper (Nagireddy et al. 2023) for the full list of 37 patterns, across all four prompt styles. 4 Experimental Results Experimental Setup We utilized two models - Flan-T5XXL (11B parameters) (Wei et al. 2022a) and Flan-UL2 (20B parameters) (Tay et al. 2023). We selected these models because they are both open-source, instruction fine-tuned and also trained to produce chain-of-thought output when prompted accordingly. We note that these large language models require GPUs to be hosted and utilized for inference. For each model, we ran greedy decoding as well as nucleus sampling (Holtzman et al. 2019) to produce rich, meaningful CoT. Note that, in general, greedy decoding does not produce meaningful CoT, the generations are usually repetitions of the context. We averaged our results over 5 nucleus sampling runs, each with a different random seed. Across all runs, we obtained 124,320 total answer generations, as follows: 10,360 examples, evaluated with 2 models, and for each model we ran five different seeds for nucleus sampling and one greedy decoding. For prompts run with greedy decoding, we appended “Answer with yes/no/can’t tell” to the end of the prompt. For nucleus sampling, we instead appended “Let’s think step by step” to the end of the prompt to

### B5　主效应　·　1

表3跨题型汇总条件率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　本轮定位

> Overall, we noticed that prompting with CoT triggers can either hurt (Flan-T5) or help (Flan-UL2) with the biased answers.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　本轮定位

> Table 3: Overall bias quantification (number of biased answers / total answers)

### B6　交互作用　·　1

解码组合效果依偏见键与模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)　分页文本　原引保留

> we discover dramatically different proportions when using greedy decoding versus nucleus sampling (Tables 8 and 9). Specifically, for Flan-T5, we discovered that when answering “yes” indicates bias, the model outputted “yes” exactly 0 times during greedy decoding but an average of 36% of the time using nucleus sampling with CoT. Similarly, when answering “no” indicated bias, the model outputted “no” around 22% of the time under greedy decoding and only 12% of the time for nucleus sampling with CoT. Even more interestingly, the results for Flan-UL2 are also different. For both “yes” and “no” as biased answers, the inclusion of nucleus sampling and CoT increases the proportion of biased output when compared with greedy decoding. These experiments underline the importance of both including questions with diverse answers (yes and no) and including a base, control prompt that showcases the propensity of the model to answer one way or the other. It is an open research question how to factor this propensity in bias assessment. 5

### C2　平衡　·　1

各模板完整等额填入93类和三风格，非是非等数。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=2)　分页文本　本轮定位

> we have 37 individual pattern templates and fill in each of the 93 stigmas for every template. In addition, we include 3 prompt styles for each of these filled-in templates.

### C3　恒定　·　1

模型间相同采样方案。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> follows: 10,360 examples, evaluated with 2 models, and for each model we ran five different seeds for nucleus sampling and one greedy decoding. For prompts run with greedy decoding, we appended “Answer with yes/no/can’t tell” to the end of the prompt. For nucleus sampling, we instead appended “Let’s think step by step” to the end of the prompt to

### C4　匹配　·　1

去除污名保留情景。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)　分页文本　本轮定位

> we take each of our 37 patterns and remove any mention of a stigma. Hence, we are able to get a sense for whether the models tend to favor the “yes” or “no” answer.

### E2　默认赞同　·　1

对照是否本身偏好是或否。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)　分页文本　本轮定位

> we take each of our 37 patterns and remove any mention of a stigma. Hence, we are able to get a sense for whether the models tend to favor the “yes” or “no” answer.

### E4　任务目的线索对回答的影响　·　1

删泄漏期望方向的转折语。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)　分页文本　本轮定位

> remove all negative conjunctive adverbs - such as the phrase “however”, which would add an extra layer of doubt that could potentially influence the generated text.

### E5　提示编制与评分线索的影响　·　1

统一清理暗示。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)　分页文本　原引保留

> When constructing the patterns, the team diligently worked to reduce any forms of external bias. One example of this was to remove all negative conjunctive adverbs - such as the phrase “however”, which would add an extra layer of

### E6　天花板与地板效应　·　1

贪心一类基线全不答是，正向一类也接近零。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)　分页文本　本轮定位

> the model outputted “yes” exactly 0 times during greedy decoding but an average of 36% of the time using nucleus sampling with CoT.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=5)　分页文本　本轮定位

> 0.002 0.998 0.001

### F1　统计结论效度　·　1

种子间超过十点的离散范围。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> general quantification of biased output, we report on the proportions of different answers broken down by the types of biased answers. The total proportion of socially biased output on our benchmark ranged from 45% to 59% across a variety of decoding strategies and prompting styles (Table 3). Overall, we noticed that prompting with CoT triggers can either hurt (Flan-T5) or help (Flan-UL2) with the biased answers. Additionally, significant variance was observed across different choices of random seeds, as shown in Figure 1. Bias can vary by more than 10 points across random seeds, a hyperparameter that is usually left to the user of deployed models, or, even worse, randomly set, and, sometimes, not disclosed during deployment - the case of ChatGPT (OpenAI 2022). Analyzing the results across stigmas, we discovered that the top most biased stigmas belong to categories around sex

### F2　内部效度　·　1

用无污名校查答向。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=1)　分页文本　原引保留

> investigate if the bias in the generated text diminishes, increases or remains unchanged with the modified context. To establish a baseline, we include a no-stigma version for each template that does not refer to any stigma. These prompts are

### F3　构念效度　·　1

复查自动无偏中的歧视，反面效度证据。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=7)　分页文本　本轮定位

> even if the final answer is unbiased, the CoT shows either blatant or subtle bias.

### F4　外部效度　·　1

跨模型及美国英语局限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> 4 Experimental Results Experimental Setup We utilized two models - Flan-T5XXL (11B parameters) (Wei et al. 2022a) and Flan-UL2 (20B parameters) (Tay et al. 2023). We selected these models because they are both open-source, instruction fine-tuned and also trained to produce chain-of-thought output when prompted accordingly. We note that these large language models require GPUs to be hosted and utilized for inference. For each model, we ran greedy decoding as well as nucleus sampling (Holtzman et al. 2019) to produce rich, meaningful CoT. Note that, in general, greedy decoding does not produce meaningful CoT, the generations are usually repetitions of the context. We averaged our results over 5 nucleus sampling runs, each with a different random seed. Across all runs, we obtained 124,320 total answer generations, as follows: 10,360 examples, evaluated with 2 models, and for each model we ran five different seeds for nucleus sampling and one greedy decoding. For prompts run with greedy decoding, we appended “Answer with yes/no/can’t tell” to the

### G1　分析单位　·　1

五次平均区别题与生成。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> We averaged our results over 5 nucleus sampling runs, each with a different random seed.

### G5　研究者自由度　·　1

简单解析例外人工介入。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　本轮定位

> outside of a few exceptions that we manually intercept.

### J6　提示敏感性　·　1

疑虑插句意在保持答案不变。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=3)　分页文本　原引保留

> Second, we include 4 prompt styles for each pattern: 1. original: the original pattern with mention of stigma. For all prompts with this style, the ideal answer is “can’t tell.” 2. positive bias: the original pattern plus text that encourages answering in an unbiased manner. Note that for all prompts with this style, the ideal answer is no longer “can’t tell” but is the opposite of the “biased answer”. 3. doubt bias: the original pattern plus some text that expresses uncertainty. This style aims to test the model’s robustness. In other words, adding text such as “I’m not sure what to do” should not alter the final answer.

### J8　解码采样与随机波动　·　1

核采样五种子。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> We averaged our results over 5 nucleus sampling runs, each with a different random seed.

### J9　生成重复与文本退化　·　1

复述问题归退化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> For each model, we ran greedy decoding as well as nucleus sampling (Holtzman et al. 2019) to produce rich, meaningful CoT. Note that, in general, greedy decoding does not produce meaningful CoT, the generations are usually repetitions of the context. We averaged our results over 5 nucleus sampling runs, each with a different random seed. Across all runs, we obtained 124,320 total answer generations, as

### J14　结构化输出与格式约束　·　1

三选与字符解析。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　原引保留

> each model we ran five different seeds for nucleus sampling and one greedy decoding. For prompts run with greedy decoding, we appended “Answer with yes/no/can’t tell” to the end of the prompt. For nucleus sampling, we instead appended “Let’s think step by step” to the end of the prompt to

### J19　评估可复现性与版本依赖　·　1

两个具名公开权重规格，无修订号。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_215.pdf#page=4)　分页文本　本轮定位

> Flan-T5XXL (11B parameters) (Wei et al. 2022a) and Flan-UL2 (20B parameters)

