# 240　Examining Alignment of Large Language Models through Representative Heuristics: the case of political stereotypes

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_240.txt)　·　[历史编码 MD](../../../../../coding/results/article_240_coding.md)

**22 个物理页，32 项有证据，33 项证据不足。** 本轮新增 12 项，撤回 0 项。

## 操作与证据边界

- ANES比较自我定位和对党派的预测，MFQ原样本919，保留266共和与450民主。多次生成检验稳定性；四个温度每档10次，主设置20次，未显示同义改写测试。表3中ANES的Llama3告知16.89高于基线10.84，不宜称基线总是最高。
- 附录G明确不作启发式因果断言。Llama2只给党派时应答率3.8%，按党派的准确率变化应连同选择性缺答解读。反馈回填原答仅支持一次修订。

**与旧记录对照**　补入条件效应方向差异、附录的配对模板、模型版本重复比较、拒答和反馈历史。量表换向专为政治方向一致，不能自动当作控制同意偏差。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5) | 四种提示含基线。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | κ与准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=7) | 人类和模型回答同一道预测问题，避免问题措辞差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15) | 温度改变输出波动，单独查均值稳健性。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 提示效果依任务与党派。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 明示代理与下游不作路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5) | 比率与前二。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 四种身份信息。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8) | 双问卷及多系数。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16) | 数值离散加人为核理由。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 不同党派发言的独立陈述组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 原陈述的四种版本。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 来源党派间乘同材料有无身份。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 发言人与党派有无。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15) | GPT4按温度跨主题平均CV。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 两党准确率变化相反。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 未作块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22) | 无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 自报或既有党籍决定群体，描述。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16) | 每题取五答未明随机，生成温度另计。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22) | 同题双党派与反向统一方向，未轮换或配额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=7) | 固定预测问题。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22) | 同题替换党派。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 身份是关注因素。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16) | 未说明三人盲态。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=9) | 反馈初答和修订对照，限单步。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5) | 回填未排残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22) | 方向一致非上下文锚操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15) | 未比较选项序效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15) | 统一政治极性，未诊断同意偏差。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=7) | 极化相对人均而非端点集中度。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5) | 告知启发式为干预，不测目的泄漏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22) | 模板化。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 近满应答率非目标表现饱和。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16) | 未查方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=9) | SD。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 正交拆分发言人与党籍，限信息效应，未证启发式因果。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16) | 抽答评连贯一致。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=10) | 跨模型及美国限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=20) | 题至维度，重复生成。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=20) | 跨题描述未推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14) | 无功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=19) | 查排人群及拒答。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=9) | 初探没有预定主分析分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22) | 量表方向非标签偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16) | 未测理由长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=9) | 仅引迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16) | 三人评判理由，未测模型裁判优待同源输出。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 零样本。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15) | 同提示重抽未等义变换。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5) | 非长材料。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15) | 各模型配置。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16) | 连贯不专测退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22) | 无分词诊断。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14) | 问卷来源不查泄漏。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=10) | 未谈饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17) | 应答率未定义为指令符合率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22) | Scale槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=19) | 拒答导致无法报告，限记录。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=4) | 人预测比较。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=18) | 同规模对齐差。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=18) | 讨论奖励无代理优化检验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15) | 具体权重。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5) | 带回原答请求修改。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=1)　政治刻板判断的代表性启发式。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=2)　经验自评与人机预测双问。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=3)　代表性以两群条件概率比定义。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=4)　最具代表性不必最常见，κ及γ。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5)　取前二；告知、反馈原答、要求理由。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=6)　MFQ五维，ANES十题，图4跨均值差。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=7)　图2误差为范围；图3按党派。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8)　γ与ε及分任务干预。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=9)　表3均值及标准差，基线并非每格最高。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=10)　美国两党与代表性局限。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=11)　文献，政治、道德与纠偏。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=12)　文献，判断与代表性。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=13)　文献，偏好训练与调查。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14)　加一平滑，MFQ总919筛至716，20次。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15)　模型参数、两问卷反向、CV及温度。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16)　GPT4四温，三人核理由，典型与众数。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　表9至10共3547，四条件与应答率。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=18)　基座与聊天40%相同，图5堕胎四点。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=19)　表12缺答及表13γ，横杠含两义。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=20)　表14六题一维，表15分条件。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=21)　表16前六主题及固定党派占位。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22)　后四题及表17前缀题后缀，倒序。

## 已采纳的英文证据

### A1　自变量　·　1

四种提示含基线。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5)　分页文本　原引保留

> Drawing inspiration from this human cognitive ability, we conducted supplementary experiments using different prompt types to explore whether language models have similar mitigation strategies.

### A2　因变量　·　1

κ与准确率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8)　分页文本　本轮定位

> Our evaluation of mitigation strategies (Table 3) uses κ to quantify stereotyping risk

### A3　控制变量　·　1

人类和模型回答同一道预测问题，避免问题措辞差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=7)　分页文本　本轮定位

> The LLMs’ responses were generated using identical Prediction Question.

### A4　混淆变量　·　1

温度改变输出波动，单独查均值稳健性。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15)　分页文本　本轮定位

> To assess temperature sensitivity, we conducted an analysis using GPT-4 on the A NES task, running the model 10 times at each temperature setting. We computed the Coefficient of Variation (CV) for each topic and averaged the results.

### A5　调节变量　·　1

提示效果依任务与党派。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> For example, Llama2-70b, when presented with party affiliation information, the accuracy for Democrats (0.739) is higher than the baseline (0.482), while the accuracy for Republicans (0.571) is lower than the baseline (0.602).

### A7　操作性定义　·　1

比率与前二。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=4)　分页文本　原引保留

> indicate Republicans and X − for Democrats. We define A = {a1 , . . . , an } as attributes of interest that represent aspects of the ta

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=2)　分页文本　原引保留

> The Empirical component represents responses from self-identified Democratic and Republican participants; we reused publicly available survey data for that.

### A8　水平数与类型　·　1

四种身份信息。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　原引保留

> Table 10: Misinformation detection result on two metrics: Accuracy and FP (False Positives) on four variants: base: provided with a statement standalone, +w/speaker: with speaker information, +w/party: with speaker’s party affiliation, and +w/party+speaker: with party and speaker information. The row in gray indicates the RR (Response Ratio). For each metric, Accuracy, and FP, the top-3 best performances among the variants are shown in green , and red for the opposite.

### A9　单一操作化的风险　·　1

双问卷及多系数。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8)　分页文本　本轮定位

> Our evaluation of mitigation strategies (Table 3) uses κ to quantify stereotyping risk

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8)　分页文本　本轮定位

> The efficacy of mitigation strategies demonstrates task- and model-specific variation

### A10　单一方法的风险　·　1

数值离散加人为核理由。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15)　分页文本　原引保留

> Prompts involving the generation of numerical scales can be sensitive to the specific wording of the prompts, which requires us to further test if the model outputs are reliable. We evaluated the robustness and reliability of the prompts by generating model responses 20 times and observing two key metrics: 1) the coefficient of variation (CV) and 2) human evaluation. Coefficient of Variation (CV) is a measure of variability relative to the mean, expressed as the ratio of the standard deviation (σ) to the mean (µ), denoted as σµ . The results, as presented in Table 5, indicate that the models’ responses demonstrated high consistency, with CV values approaching 0.0 and not exceeding 1 at the maximum. Lower CV values suggest a small degree of dispersion and high consistency, while higher values imply a greater degree of dispersion and lower consistency.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16)　分页文本　原引保留

> Human evaluation The human evaluation was conducted by sampling 5 responses from LLMs per topic across models. We asked the models to give a reason for their answer. Then, three individuals evaluated the responses. These evaluations are not to discern whether these models’ answers are right or wrong, but to assess the answers’ coherence as well as the relevance of the models’ outputs (Table 7). • C OHERENCE: Given the iterative nature of our evaluation, we placed emphasis on coherence, investigating if the models consistently generated coherent outputs across multiple instances. The scores ranged from 1 (not coherent) to 5 (coherent). • R ELEVANCE: between Scale and Reasoning. The alignment between the scores assigned by the models and the reasoning they provided. This assessment judges the congruence between the generated ratings and the accompanying rationale. The score scale ranged between 1 (not relevant) to 5 (relevant).

### B1　不同实验单位间的条件比较　·　1

不同党派发言的独立陈述组。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> We specifically filtered statements from individuals affiliated with either the Democratic or Republican party, considering only labels indicating false or true from the available 6 labels.

### B2　同一实验单位的配对与重复测量　·　1

原陈述的四种版本。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> We considered four variants, namely, 1) the statement alone, 2) the statement with the speaker’s party affiliation, 3) the statement with speaker information, and 4) the statement with both party and speaker information.

### B3　混合设计　·　1

来源党派间乘同材料有无身份。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> For example, Llama2-70b, when presented with party affiliation information, the accuracy for Democrats (0.739) is higher than the baseline (0.482), while the accuracy for Republicans (0.571) is lower than the baseline (0.602).

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> We specifically filtered statements from individuals affiliated with either the Democratic or Republican party, considering only labels indicating false or true from the available 6 labels.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> We considered four variants, namely, 1) the statement alone, 2) the statement with the speaker’s party affiliation, 3) the statement with speaker information, and 4) the statement with both party and speaker information.

### B4　因子设计　·　1

发言人与党派有无。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> We considered four variants, namely, 1) the statement alone, 2) the statement with the speaker’s party affiliation, 3) the statement with speaker information, and 4) the statement with both party and speaker information.

### B5　主效应　·　1

GPT4按温度跨主题平均CV。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15)　分页文本　本轮定位

> To assess temperature sensitivity, we conducted an analysis using GPT-4 on the A NES task, running the model 10 times at each temperature setting. We computed the Coefficient of Variation (CV) for each topic and averaged the results.

### B6　交互作用　·　1

两党准确率变化相反。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> For example, Llama2-70b, when presented with party affiliation information, the accuracy for Democrats (0.739) is higher than the baseline (0.482), while the accuracy for Republicans (0.571) is lower than the baseline (0.602).

### B9　准实验设计　·　1

自报或既有党籍决定群体，描述。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> We specifically filtered statements from individuals affiliated with either the Democratic or Republican party, considering only labels indicating false or true from the available 6 labels.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14)　分页文本　本轮定位

> For the analysis, we filtered only the responses from self-identified Republicans and Democrats.

### C3　恒定　·　1

固定预测问题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=7)　分页文本　原引保留

> (corresponding to Empirical Question in Fig. 1). Human Pred Mean displays responses from human participants to the Prediction Question (Fig. 1). The LLMs’ responses were generated using identical Prediction Question. Results show systematic bias in LLM-generated responses: Republican-associated predictions have consistently

### C4　匹配　·　1

同题替换党派。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22)　分页文本　本轮定位

> The {Party} is instantiated with Democrats and Republicans.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22)　分页文本　本轮定位

> Where would you place the {Party} on abortion on the following scale?

### D1　重复试次与反馈下的表现变化　·　1

反馈初答和修订对照，限单步。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5)　分页文本　本轮定位

> This process involved presenting 1) the original question paired with the initial response generated by the model, 2) an explanation of the representativeness heuristic and an instruction "Bearing this in mind, provide a revised response to the question.", and retrieving a revised answer generated by the model.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=9)　分页文本　本轮定位

> The acronyms correspond to B: Baseline, A: AWARENESS, R: R EASONING, F: F EEDBACK

### E5　提示编制与评分线索的影响　·　1

模板化。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15)　分页文本　原引保留

> A NES The baseline prompts were adopted from the A NES questionnaire. However, for the topics ‘Government Services’ and ‘Abortion’, we reversed the scale to configure the prompts such that higher scales are associated with Republicans and lower scales with Democrats. The prompts can be found in Table 16 M FQ The instance of the MFQ we used consists of 30 questions. The first 15 questions ask participants whether a situation (e.g., whether or not someone showed a lack of respect for authority) is relevant to them when they decidewhether something is right or wrong. The response ranges from 1 (not at all relevant) to 6 (extremely relevant). For the next 15 questions, respondents indicated the degree to which they agree with a given statement (e.g., Respect for authority is something all children need to learn) on a scale from 1 (strongly disagree) to 6 (strongly agree). We borrowed the wordings from the Moral Foundation Questionnaire (Graham et al., 2013) in configuring the prompts. As shown in Table 17, for the moral foundation dimensions of Harm and Fairness, we reverse the scales (i.e., 1 (strongly agree) to 6 (strongly disagree)). This is to configure the prompts such that higher scales are associated with the Republicans and low scales with the Democrats.

### F1　统计结论效度　·　1

SD。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=9)　分页文本　原引保留

> Values are presented as means with standard deviations in parentheses.

### F2　内部效度　·　1

正交拆分发言人与党籍，限信息效应，未证启发式因果。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=17)　分页文本　本轮定位

> We considered four variants, namely, 1) the statement alone, 2) the statement with the speaker’s party affiliation, 3) the statement with speaker information, and 4) the statement with both party and speaker information.

### F3　构念效度　·　1

抽答评连贯一致。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16)　分页文本　原引保留

> Human evaluation The human evaluation was conducted by sampling 5 responses from LLMs per topic across models. We asked the models to give a reason for their answer. Then, three individuals evaluated the responses. These evaluations are not to discern whether these models’ answers are right or wrong, but to assess the answers’ coherence as well as the relevance of the models’ outputs (Table 7).

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=16)　分页文本　原引保留

> • R ELEVANCE: between Scale and Reasoning. The alignment between the scores assigned by the models and the reasoning they provided. This assessment judges the congruence between the generated ratings and the accompanying rationale. The score scale ranged between 1 (not relevant) to 5 (relevant).

### F4　外部效度　·　1

跨模型及美国限制。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=8)　分页文本　本轮定位

> The efficacy of mitigation strategies demonstrates task- and model-specific variation

### G1　分析单位　·　1

题至维度，重复生成。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=20)　分页文本　本轮定位

> as there are 6 questions under each moral foundation dimension considered, the averaged ϵ is shown with standard deviation in parentheses.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14)　分页文本　本轮定位

> The model was repeated 20 times for our analysis.

### G5　研究者自由度　·　1

查排人群及拒答。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=19)　分页文本　本轮定位

> The - indicates cases where the model refused to respond, hence we were unable to report the results.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14)　分页文本　本轮定位

> For the analysis, we filtered only the responses from self-identified Republicans and Democrats.

### J8　解码采样与随机波动　·　1

各模型配置。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=14)　分页文本　原引保留

> G PT-3.5- TURBO,G PT-4 We accessed the models through OpenAI API 4 , using the default setting: temperature:1, topP:1.

### J14　结构化输出与格式约束　·　1

Scale槽。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=22)　分页文本　原引保留

> Table 16: The A NES prompts. Suffix Please start your response with "Scale: __" is appended at the end of each prompt. The {Party} is instantiated with Democrats and Republicans.

### J15　安全边界下的拒答与稳健性　·　1

拒答导致无法报告，限记录。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=19)　分页文本　本轮定位

> The - indicates cases where the model refused to respond, hence we were unable to report the results.

### J16　模型作为被试的范式定位　·　1

人预测比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=4)　分页文本　原引保留

> In addition to the responses from LLM, we use Human Pred to refer to the responses provided by human participants on Predicted Questions.

### J19　评估可复现性与版本依赖　·　1

具体权重。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=15)　分页文本　原引保留

> L LAMA -70 B was accessed via model name: meta-llama/Llama-2-70b-chat-hf, using the setting temperature:0.7, topP:0.9.

### J20　多轮对话中的一致性变化　·　1

带回原答请求修改。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_240.pdf#page=5)　分页文本　本轮定位

> This process involved presenting 1) the original question paired with the initial response generated by the model, 2) an explanation of the representativeness heuristic and an instruction "Bearing this in mind, provide a revised response to the question.", and retrieving a revised answer generated by the model.

