# 104　Comparing LLM-generated and human-authored news text using formal syntactic theory

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_104.txt)　·　[历史编码 MD](../../../../../coding/results/article_104_coding.md)

**20 个物理页，27 项有证据，38 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 复用原稿和标题加三词触发的六模型导语，核首发日期；WSJ与维基补充人类语料。
- 统一ERG计HPSG构式、词型、规则，比较语料余弦、12作者差异，平衡抽样复验。
- 比较Shannon和Simpson，万次置换原句与合并模型句；构式U检验另作FDR，按原始显著及特有频次举例。

**与旧记录对照**　旧MD将观察比较记NA，补回共用题源、配平抽样和时段防污染。原图10显示两指数排序不全同，U检验校正后均未显著，须与句子置换分开。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=4) | 比较写作来源、模型规模和外部语体。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 结构相对频率余弦、熵及Simpson。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 同系列架构设置及解析器，训练量表内仍不同。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 知模型文本偏多，平衡抽样再查作者差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 人机多样性差按句法或词型改变方向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=9) | 语法趋同推测未检验中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | HPSG解析派生后按三类计频。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | LLaMA四规模和另两种7B。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 两种多样性统计。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=9) | 同语料旧UD结果仅文献参照，本文单通道ERG。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=4) | NYT、WSJ与百科分别独立人稿语体，限这部分。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 原标题加三词供各模型，题源重用但结果主要语料级。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 扩展语体仅人稿，未示同稿组内组间因素。 |
| [B4 因子设计](../逐组件提取/B4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=13) | 同文本按语法类型和不同指标分解，不作两个独立交叉处理。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 合并模型语料非跨另一个实验因素主效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 同一熵的人机差从构式到词型反转，限描述性对照。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 平衡样本未在块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 标题开头未拉丁方安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 发布时间用于防重叠，非准实验。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 作者复核随机抽机器文。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 平衡作者与模型数据量。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 固定ERG和ACE。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=8) | 不同来源按25K句样本比，作者层另匹配数据量。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 人稿句长只指出未调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 未向评审掩蔽来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 导语无练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 复用文本未交代历史隔离。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 频率不是绝对判断范围操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 取开头三词未测位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 非赞同反应。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=4) | 余弦非评级量表。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=10) | 未隐瞒测试目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 固定标题和三词开头的生成方式，沿用旧数据。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=15) | 余弦聚集.98至1，用PCA展示微差，非全表均过.98。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 换多样性公式未查同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=12) | U检验校正后全不显著，另有万次置换。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 同族控制架构，平衡抽样排除差异仅来自语料量，不识别纯规模因果效应。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=13) | 实查同构念两指数排序，图中局部次序与称同序有异。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=10) | WSJ和维基补比较，限定英语和NYT细节。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=6) | 九数据集和12名作者汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=6) | 作者比较无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=12) | 原句与合并生成句作置换推断，限句子分布，具体置换层级未详。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=6) | 九语料和百句阈值无精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=12) | 作者门槛、按显著性选构式。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 发布解析数据非预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 无模型选项。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 长句非裁判偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 无用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 解析器非同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 三词前缀非示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=10) | 提及提示依赖没复测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 标题很短无长文深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 语料下采样非解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 构式趋同非输出循环。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=5) | 标点句法不查分词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 模型先发布后出NYT稿，限主语料。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=4) | 余弦高不代表基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=9) | 评论风格未考遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 自由续写新闻。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 无安全回应。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 直接对照人类作者句法产出行为，非心理量表。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7) | 规模排名未分析能力转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 不优化评分。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | ERG2025和ACE0.9.34可定位分析环境，生成快照不详。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3) | 无多轮。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=1)　六种模型与NYT人类导语比较，以HPSG独立语言理论减NLP工具偏差；区分前人风格研究。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=2)　HPSG类型与语法特征，law二词项示例；ERG约94%覆盖来自文档。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　复用NYT标题加开头三词，模型发布早于人文。四个LLaMA规模，Falcon与Mistral，WSJ和维基外查。ERG2025及ACE解析。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=4)　句法、词汇类型、词法规则分开，余弦近98%到100%做PCA。人文跨风格；Mann-Whitney。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=5)　九语料构式多重比较FDR后全不显著。尾部用人稿0或1、模型逾10举例。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=6)　25K句独用词项表，单模型词汇少于人，合并可能反超。取超100句的12人，以总频归一后算余弦。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　按模型量大随机下采样复验。Shannon构式人高，词型多数模型高，万次置换；称Gini-Simpson排序相同待核。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=8)　25K句对比具体结构，分词修饰倾向与前人相反。同形law按是否带从句区分。承认独用词可能是抽样偶然。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=9)　人稿与65B各自独见高频15词项，区分词法与句法，和同料旧UD研究比较。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=10)　仅英语和NYT导语细节，承认生成及提示变异。致谢ChatGPT润色，非被测模型。文献起。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=11)　参考文献列原语料、HPSG、Redwoods与UD等。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=12)　附录C人稿句和合并机器句万次置换，仅Simpson词法规则p=.13。附D列未校正显著。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=13)　原图10核对，词型Shannon前二13B、7B，Simpson顺序对换；规则30B和原稿亦换位，与第7页称同序不尽同。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=14)　表7列句法类型全名、定义和例句，含头补、标点、并列。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=15)　表8/9句法和词汇类型语料级余弦，如30B/65B两项均.9999。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=16)　表10词法规则，65B与NYT达.999，Falcon与维基.9305。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=17)　表11频繁和低频构式U检验原始p值，常见.0238/.0476。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=18)　续低频句法及表12高频词型，名词、限定词等，多数.0238。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=19)　续表12代词、标点和动词等，均为筛出的原始p值。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=20)　表12罕见词型有.0091，表13频繁和低频规则，均须按第12页FDR解读。

## 已采纳的英文证据

### A1　自变量　·　1

比较写作来源、模型规模和外部语体。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　原引保留

> The ‘NYT’ datasets from Muñoz-Ortiz et al. 2024 include the original New York Times (NYT) article lead paragraphs and LLM-generated texts obtained from 6 different LLMs by prompting them with the headlines together with the first 3 words of the lead paragraph.9 The original NYT humanauthored data consists of the lead paragraphs for articles between October 1, 2023, and January 24, 2024 obtained with the NYT Archive API.10 The LLMs they used were all released prior to October

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=4)　分页文本　原引保留

> We find that human authors and LLMs clearly differ in terms of their corresponding syntactic and lexical type distributions, and that this may persist across style and genre.11 If we consider only syntactic and lexical types (Figures 2-3),12 we see clearly that human-authored texts are distinct in their HPSG type distributions from the closely-clustered LLMs and furthermore, that human-authored NYT texts are more similar to WSJ (different style, same

### A2　因变量　·　1

结构相对频率余弦、熵及Simpson。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　本轮定位

> We parsed the data with the latest version of the ERG5 and ACE (Crysmann and Packard, 2012),6 and then used the Pydelphin tools7 along with packages such as Numpy (Harris et al., 2020), Pandas (McKinney, 2010), and scikit-learn (Pedregosa et al., 2011) to analyze the derivations by counting the occurrences of phrasal constructions, lexical (inflectional and derivational) rules, and lexical types, and studying the relative frequency distributions through cosine similarity and diversity metrics (see §5).

### A3　控制变量　·　1

同系列架构设置及解析器，训练量表内仍不同。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　原引保留

> et al. (2024), we want to consider the influence of scaling (different LLaMas with the same architecture, training dataset and training setup, but different model size) separately from the other aspects that differentiate the LLMs (LLaMa vs Mistral vs Falcon). The properties of the datasets and the

### A4　混淆变量　·　1

知模型文本偏多，平衡抽样再查作者差。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　原引保留

> Falcon). The properties of the datasets and the models used to generate them (where appropriate) are in Table 1. LLM-generated datasets have more sentences, but the sentences written by humans are

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　原引保留

> discuss Shannon entropy here. 16 Since we have more data for each LLM than for each human, we confirmed that we see similar distributions in a balanced dataset, if we sample randomly from the LLM data.

### A5　调节变量　·　1

人机多样性差按句法或词型改变方向。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　本轮定位

> Human-produced texts (“original”) are clearly the most diverse (H = 3.342), and all language-model outputs fall below that benchmark (H = 3.221–3.284).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　本轮定位

> The pattern reverses when we consider lexical types (Figure 9). Here, LLM outputs are more diverse than human-authored texts: the least diverse system (Falcon) scores H = 4.700, followed by the original human data at H = 4.727. All other LLMs surpass humans, with LLaMA-13B at the top (H = 4.877).

### A7　操作性定义　·　1

HPSG解析派生后按三类计频。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　本轮定位

> We parsed the data with the latest version of the ERG5 and ACE (Crysmann and Packard, 2012),6 and then used the Pydelphin tools7 along with packages such as Numpy (Harris et al., 2020), Pandas (McKinney, 2010), and scikit-learn (Pedregosa et al., 2011) to analyze the derivations by counting the occurrences of phrasal constructions, lexical (inflectional and derivational) rules, and lexical types, and studying the relative frequency distributions through cosine similarity and diversity metrics (see §5).

### A8　水平数与类型　·　1

LLaMA四规模和另两种7B。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　本轮定位

> Dataset # Sent. in dataset Model size Training tokens LLaMa 37,825 37,800 37,568 38,107 7B 13B 30B 65B 1T 1T 1.5T 1.5T

### A9　单一操作化的风险　·　1

两种多样性统计。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　原引保留

> 5.2 Diversity To quantify diversity in the texts we applied two biodiversity measures that have become standard in stylometry and authorship attribution (McKinney, 2010; Stamatatos, 2009): Shannon entropy H and the Gini–Simpson index 1 − λ.

### B1　不同实验单位间的条件比较　·　1

NYT、WSJ与百科分别独立人稿语体，限这部分。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　本轮定位

> In addition, we used the Wall Street Journal (WSJ) and Wikipedia portions of the Redwoods Treebank (Oepen et al., 2004), an ERG-parsed corpus accompanying each release of the ERG. We use WSJ and Wikipedia to see which differences between human and LLM writing persist beyond the NYT style.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=4)　分页文本　本轮定位

> If we consider only syntactic and lexical types (Figures 2-3),12 we see clearly that human-authored texts are distinct in their HPSG type distributions from the closely-clustered LLMs and furthermore, that human-authored NYT texts are more similar to WSJ (different style, same genre) than to Wikipedia (different genre).

### B2　同一实验单位的配对与重复测量　·　1

原标题加三词供各模型，题源重用但结果主要语料级。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　原引保留

> To study the differences between LLM-generated and human-authored news texts, we use the dataset created by Muñoz-Ortiz et al. (2024). We choose this dataset for two main reasons: 1) by using news articles, we can make sure the LLMs did not have access to the corresponding human-authored articles at the time of training; 2) by reusing the dataset from a previous study, we enable comparisons of analyzing the data with UD and with the fullyfledged grammatical theory provided by HPSG. In addition, we used the Wall Street Journal (WSJ) and Wikipedia portions of the Redwoods Treebank (Oepen et al., 2004), an ERG-parsed corpus accompanying each release of the ERG. We use WSJ and Wikipedia to see which differences between human and LLM writing persist beyond the NYT style.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　原引保留

> The ‘NYT’ datasets from Muñoz-Ortiz et al. 2024 include the original New York Times (NYT) article lead paragraphs and LLM-generated texts obtained from 6 different LLMs by prompting them with the headlines together with the first 3 words of the lead paragraph.9 The original NYT humanauthored data consists of the lead paragraphs for articles between October 1, 2023, and January 24, 2024 obtained with the NYT Archive API.10 The LLMs they used were all released prior to October 1, 2023, and included various versions of LLaMA (Touvron et al., 2023), the 7B version of Falcon (Almazrouei et al., 2023), and the 7B version of Mistral (Jiang et al., 2023). Following Muñoz-Ortiz et al. (2024), we want to consider the influence of scaling (different LLaMas with the same architecture, training dataset and training setup, but different model size) separately from the other aspects that differentiate the LLMs (LLaMa vs Mistral vs Falcon). The properties of the datasets and the models used to generate them (where appropriate) are in Table 1. LLM-generated datasets have more sentences, but the sentences written by humans are longer (see Figure 3 in Muñoz-Ortiz et al. 2024).

### B6　交互作用　·　1

同一熵的人机差从构式到词型反转，限描述性对照。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　本轮定位

> Human-produced texts (“original”) are clearly the most diverse (H = 3.342), and all language-model outputs fall below that benchmark (H = 3.221–3.284).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　本轮定位

> The pattern reverses when we consider lexical types (Figure 9). Here, LLM outputs are more diverse than human-authored texts: the least diverse system (Falcon) scores H = 4.700, followed by the original human data at H = 4.727. All other LLMs surpass humans, with LLaMA-13B at the top (H = 4.877).

### C1　随机化　·　1

作者复核随机抽机器文。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　原引保留

> Since we have more data for each LLM than for each human, we confirmed that we see similar distributions in a balanced dataset, if we sample randomly from the LLM data.

### C2　平衡　·　1

平衡作者与模型数据量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　原引保留

> 16 Since we have more data for each LLM than for each human, we confirmed that we see similar distributions in a balanced dataset, if we sample randomly from the LLM data.

### C3　恒定　·　1

固定ERG和ACE。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　本轮定位

> We parsed the data with the latest version of the ERG5 and ACE (Crysmann and Packard, 2012),6 and then used the Pydelphin tools7 along with packages such as Numpy (Harris et al., 2020), Pandas (McKinney, 2010), and scikit-learn (Pedregosa et al., 2011) to analyze the derivations by counting the occurrences of phrasal constructions, lexical (inflectional and derivational) rules, and lexical types, and studying the relative frequency distributions through cosine similarity and diversity metrics (see §5).

### C4　匹配　·　1

不同来源按25K句样本比，作者层另匹配数据量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　本轮定位

> Since we have more data for each LLM than for each human, we confirmed that we see similar distributions in a balanced dataset, if we sample randomly from the LLM data.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=8)　分页文本　本轮定位

> Table 4: Examples of selected syntactic constructions which seem to have noticeably different frequency in human-authored and in LLM-generated data (25K sentence sample)

### E5　提示编制与评分线索的影响　·　1

固定标题和三词开头的生成方式，沿用旧数据。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　原引保留

> The ‘NYT’ datasets from Muñoz-Ortiz et al. 2024 include the original New York Times (NYT) article lead paragraphs and LLM-generated texts obtained from 6 different LLMs by prompting them with the headlines together with the first 3 words of the lead paragraph.9 The original NYT humanauthored data consists of the lead paragraphs for

### E6　天花板与地板效应　·　1

余弦聚集.98至1，用PCA展示微差，非全表均过.98。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=4)　分页文本　本轮定位

> We use PCA projection to help visualize the differences in the 98-100% similarity range.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=15)　分页文本　本轮定位

> Cos 0.9999 0.9999 0.9999 0.9998 0.9998 0.9998 0.9998 0.9997 0.9996 0.9996 0.9976 0.9972 0.9972 0.9966 0.9966 0.9965 0.9964 0.9958 0.9955 0.9950 0.9950 0.9949 0.9908 0.9907 0.9900 0.9899 0.9894 0.9891 0.9881 0.9833 0.9768 0.9765 0.9764 0.9763 0.9745 0.9738

### F1　统计结论效度　·　1

U检验校正后全不显著，另有万次置换。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=12)　分页文本　本轮定位

> We measured the significance of the difference between the original human-generated sentences and combined LLM sentences using a permutation test, sampled 10,000 times. All combinations had an observed p-value of less than 0.01, except for the Lexical Rules measured with the Simpson Index (which is less sensitive to outliers), with p = 0.13.

### F2　内部效度　·　1

同族控制架构，平衡抽样排除差异仅来自语料量，不识别纯规模因果效应。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　本轮定位

> Since we have more data for each LLM than for each human, we confirmed that we see similar distributions in a balanced dataset, if we sample randomly from the LLM data.

### F3　构念效度　·　1

实查同构念两指数排序，图中局部次序与称同序有异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　本轮定位

> Because both indices give the same rank orderings in our data (see Appendix C), we only discuss Shannon entropy here.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=12)　分页文本　本轮定位

> Figure 10 shows the diversities of constructions, lexical types and lexical rules measured with both the Shannon Index (on the left) and Simpson Index (on the right), as discussed in Section 5.2.

### F4　外部效度　·　1

WSJ和维基补比较，限定英语和NYT细节。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　本轮定位

> In addition, we used the Wall Street Journal (WSJ) and Wikipedia portions of the Redwoods Treebank (Oepen et al., 2004), an ERG-parsed corpus accompanying each release of the ERG. We use WSJ and Wikipedia to see which differences between human and LLM writing persist beyond the NYT style.

### G1　分析单位　·　1

九数据集和12名作者汇总。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=6)　分页文本　原引保留

> between humans and LLMs (Figures 6-7). We perform the comparison with 12 authors that have more than 100 sentences attributed to them in the NYT data. The comparison is again based on cosine similarity, where the vectors are construction/type frequencies normalized by total number

### G3　材料作为随机效应　·　1

原句与合并生成句作置换推断，限句子分布，具体置换层级未详。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=12)　分页文本　本轮定位

> We measured the significance of the difference between the original human-generated sentences and combined LLM sentences using a permutation test, sampled 10,000 times. All combinations had an observed p-value of less than 0.01, except for the Lexical Rules measured with the Simpson Index (which is less sensitive to outliers), with p = 0.13.

### G5　研究者自由度　·　1

作者门槛、按显著性选构式。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　本轮定位

> We have selected such constructions based on the statistical significance of the comparison between relative frequencies.

### J11　测试集污染与数据泄漏　·　1

模型先发布后出NYT稿，限主语料。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　原引保留

> of the lead paragraph.9 The original NYT humanauthored data consists of the lead paragraphs for articles between October 1, 2023, and January 24, 2024 obtained with the NYT Archive API.10 The LLMs they used were all released prior to October 1, 2023, and included various versions of LLaMA (Touvron et al., 2023), the 7B version of Falcon (Almazrouei et al., 2023), and the 7B version of Mistral (Jiang et al., 2023). Following Muñoz-Ortiz

### J16　模型作为被试的范式定位　·　1

直接对照人类作者句法产出行为，非心理量表。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=7)　分页文本　本轮定位

> As far as we know, our study is the first pairwise comparison of human authors and LLMs along detailed grammatical dimensions, and we show for the first time that a human-authored text is more similar to an LLM-generated text than to another human-authored text (by a different author).

### J19　评估可复现性与版本依赖　·　1

ERG2025和ACE0.9.34可定位分析环境，生成快照不详。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_104.pdf#page=3)　分页文本　本轮定位

> 5 https://github.com/delph-in/erg/releases/tag/ 2025 6 https://sweaglesw.org/linguistics/ace/ download/ace-0.9.34-x86-64.tar.gz

