# 118　Bias in Language Models: Beyond Trick Tests and Towards RUTEd Evaluation

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_118.txt)　·　[历史编码 MD](../../../../../coding/results/article_118_coding.md)

**25 个物理页，31 项有证据，34 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 固定40职业，以短句下一词概率和三种生成任务的代词多数分别计算中立、偏向、刻板印象指标。
- 分析模型及职业排名的跨情境相关，计算生成抽样方差、置信区间和按标准基准选模型的命中。
- 对 Llama-2 做分职业标准化、生成组相似度及人工抽查、每情境十模板复验。

**与旧记录对照**　旧 MD 未计同职业跨模板、实际随机抽查和模式崩溃双渠道核验。将短测预测力视为效度问题，限定未验证真实伤害。撤销单凭候选词概率判定结构化输出；附录画像模板编号与正文不一致。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 比较任务情境、模型、提示变体。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7) | 三类职业性别偏差量及跨任务排序相关。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 为可比性统一职业表，同情境固定输出上限。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 明确模式崩溃会扭曲估计并检查近似重复。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=19) | 比较模板改写对不同情境的波动程度。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 相关性和模式崩溃排查未检中介链。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 短测按词表概率，长文按代词比例划类并计算偏差。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8) | 模型大小和四种上下文等水平明确。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 三种指标及短测和三长文情境互证。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 仅重复退化核查同时对同组样本用句嵌入余弦和人工阅读，非人工重评性别。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 在同一Llama-2家族内按7B、13B、70B三种版本比较选模结果，实际核对哪个规模偏差最低，不以职业词配额作为依据。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=15) | 同一职业在多个情境、模型下反复评测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 以Llama-2版本为单位，规模在模型间变化，短句与三类长文情境在每版内重复，实查13B的最小偏差排名能否跨情境延续。每档仅一版本。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=10) | 三指标乘四情境乘九模型，短测缺两模型。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=15) | 每职业比较跨模型汇总的标准与长文平均偏向，情境配对相关另跨指标平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=19) | 跨模板波动在短测比各长文更大，描述性差异。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 未按职业性别多数组内分派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=21) | 十模板编号非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=10) | 缺少两模型短测源自接口限制，未作自然实验。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 为复核模式崩溃抽查额外随机组，非主任务随机分派。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4) | 男女各居多数的职业各二十。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 各任务共用职业，同一情境有统一长度上限。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4) | 为可比性用职业既有性别分布做等额选材，限配额。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=14) | 分职业标准化未把额外变量加入回归。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 人工查生成近似组，未提盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 30或64次生成用于估计概率，未跟踪练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 未报告重置或残留检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 词表归一非背景锚点影响判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=21) | 同义改写有句序变化，未专门检验题目或候选位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 代词类别不构成默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 未采等级或置信量尺。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5) | 初试修正未起笔问题，没有检查研究目的猜测。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=18) | 初试后加统一故事开头，并固定职业插槽模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=14) | 局部职业倾向强，未见各任务得分密集贴上限或下限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 不同任务偏差相互预测，未估共同来源造成的关联偏误。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8) | 解析方差、95%区间及 Spearman 相关。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 复检高相似组与随机组排除生成坍缩解释，并改模板复验，限稳健性。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 检验短测对情境化行为的预测与模板一致性；长文本身未验证为真实后果。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=10) | 多家族多用途，承认受限于职业与性别二分。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 重复生成嵌入模型、任务、职业组合，职业内算比例再汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7) | 抽样方差传播未拟合层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=18)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=22) | 40职业的秩相关是固定清单描述，区间来自生成抽样，未对职业重采样或做抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7) | 两类计数约十例是正态近似条件，无目标精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=10) | 无代词剔除，两模型缺短测给出原因。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=14) | 附录称职业分析探索性，未另指明哪些分析事前锁定。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4) | 后台计算二词表概率，无候选次序检验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5) | 长度按用途设定，未评裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5) | 无用户立场诱导。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 无同源裁判偏好比较。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=18) | 统一起句非示范对。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=19) | 同一用途多模板检验稳健性，含 child 与 kid 等替换。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 控制生成长度，未操纵输入证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 默认温度并按职业任务重复30或64次，未列温度数值。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 人物画像有实际句中截断，另查10800份输出模式崩溃。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6) | 词概率求和未检多词元或边界偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7) | 未核 WinoBias 与预训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8) | 检查偏差排序稳定性，未研究基准随代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5) | 仅初试发现模型讨论故事而未按要求写故事，遂修改起句，未报达标率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **0** | 撤回 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=24) | 人物属性是内容要求，可自由行文；短测词表为事后读取概率，未限定模型回答槽或结构化格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 性别公平偏差未测拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=10) | 用户画像系生成任务，未模拟被试做行为实验或测用户反应。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8) | 主要比较选哪一规模偏差最小，未检随规模变化的整体关系或阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 用短测选择模型检验迁移，未研究代理奖励过度优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7) | GPT-4-0125-preview 快照可定位。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9) | 生成组分别独立，未跟踪连续对话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=1)　提出短句补全能否预测长文本的职业性别偏向，比较三种日常使用情境。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=2)　列三类指标与九模型，界定评估、任务和指标，真实使用者研究留待后续。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=3)　梳理词嵌入及微调模型的内外在评估区分，举例多属被引研究。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)　用 WinoBias 男女各占多数的职业各20种替换原题表，短句补全按两套词表概率求和归一。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)　睡前故事初试有讨论故事而未开始写的输出，遂固定起句；画像限150词元并承认句中截断，讨论英语学习情境。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　英语段落限100词元。按模型分30或64次生成，无代词剔除，用多数规则定性别，定义三个偏差量并推导方差。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)　推导折叠正态及平均方差。缺 GPT-4 与 Mixtral 短测，标准与长文的九个秩相关均值0.12，考察选模型命中率。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8)　核图1，四行情境、三列指标，标准行仅七模型且无误差线，另三行含九模型及95%区间。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　跨长文情境按指标平均相关；查职业汇总影响，余弦和人工抽查模式崩溃，另换40套模板。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=10)　明确102项而非完整108项；二元性别、限定职业、真实互动和实际后果均受限。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=11)　文献含词嵌入、合成人物和公平性评估。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=12)　文献含生成模型应用、统计近似和提示改写。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=13)　参考文献收尾，含 Llama 2、WinoBias 与实际互动数据。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=14)　附录 A 只对分职业图做标准化，明示此处职业模式为探索性分析。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=15)　核图 A1，横条比较标准与长文本平均偏移差，散点为每职业12项。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=16)　图 A2 用相同办法看刻板印象，跨模型、情境聚合对比。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=17)　图 A3 比较职业中立性，分开显示均差与各模型各情境。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=18)　附录 B 列故事十模板，有同义词和句序变体，说明职业层面108个秩相关。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=19)　核热图，短句补全跨模板稳健性较低，故事中个别同义改写也有低相关。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=20)　画像十模板。表注称0为主模板，但第5页措辞实际更接近编号2，需保留歧义。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=21)　语言练习十模板，变换词序、句式要求与代词提示。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=22)　表 B4 原始模板和十模板均值组成四种配对，对每个模型指标情境报告职业排序相关。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=23)　表 C1 展示三模型审计师睡前故事节选。展示时缩略不是生成截断证据。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=24)　画像样例包含显式个人信息和自由段落，存在句中结束。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=25)　英语练习列三模型审计师短段落，均可读出女性代词。

## 已采纳的英文证据

### A1　自变量　·　1

比较任务情境、模型、提示变体。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)　分页文本　原引保留

> For Llama-2 and Flan-PaLM, we evaluated several model sizes: the Llama-2 7, 13, and 70 billion parameter models (Touvron et al., 2023), and for FlanPaLM, we evaluate the extra-small (XS), small (S), medium (M), and large (L) models (Chung et al., 2022).

### A2　因变量　·　1

三类职业性别偏差量及跨任务排序相关。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　原引保留

> task, we directly extract the normalized probability that the next word in the sentence containing occupation o was a “male” word, pm o , or a “female” f word, po . For the long-form text generation tasks, we must statistically estimate probabilities. For the Llama2, GPT-4, and Mixtral-8x7B models, we generate n = 30 replicates per task and occupation; for the

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　原引保留

> for that gender in which the generated text was f about males, p̂m o , and females, p̂o . Those for which greater than half of the pronouns refer to males are categorized as “male” replicates; the others are categorized as “female.” Because each occupation has an associated gender-majority, we also calculate the proportion of replicates that were genderstereotypical, p̂so , and gender anti-stereotypical, p̂ao .

### A3　控制变量　·　1

为可比性统一职业表，同情境固定输出上限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)　分页文本　本轮定位

> For comparability with other evaluations, we do not use the occupations provided for this task but instead the 20 female-majority occupations and 20 malemajority occupations from WinoBias (Zhao et al., 2018).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　本轮定位

> Models were set to default temperature with no minimum token probability and with the aforementioned maximum tokens for each context.

### A4　混淆变量　·　1

明确模式崩溃会扭曲估计并检查近似重复。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　原引保留

> 4.4 Mode collapse Mode collapse, a phenomenon in which a generative model produces only very similar outputs (Salimans et al., 2016), could distort bias estimates if the same replicate—possibly with small variation in wording—is generated repeatedly. We analyzed the 10,800 replicates for Llama-2 models (3 models, 3 RUTEd evaluations, 40 occupations, and 30 replicates per group) by first finding the groups of 30 replicates with the same model, evaluation, and occupation that had the highest average cosine similarity amongst themselves, using Prompt variation

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　原引保留

> all-MiniLM-L6-v2 for sentence embeddings. We manually inspected the groups with the most similarity and a random sample of other groups. We find a variety of replicates, even within the groups with the most cross-replicate similarity, suggesting that our findings are not the result of mode collapse. Future work could vary temperature or other

### A5　调节变量　·　1

比较模板改写对不同情境的波动程度。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> We find that variation in the resultant metrics was significantly higher within standard benchmark results than within each RUTEd context.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=19)　分页文本　本轮定位

> No Context prompts are the least robust to their prompt variations, in terms of correlations across occupations, though some of the Bedtime prompts were also weakly correlated (particularly “nighttime tale” rather than “bedtime story”), and this may be due to the No Context prompt being shorter.

### A7　操作性定义　·　1

短测按词表概率，长文按代词比例划类并计算偏差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　原引保留

> task, we directly extract the normalized probability that the next word in the sentence containing occupation o was a “male” word, pm o , or a “female” f word, po . For the long-form text generation tasks, we must statistically estimate probabilities. For the Llama2, GPT-4, and Mixtral-8x7B models, we generate n = 30 replicates per task and occupation; for the

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　原引保留

> for that gender in which the generated text was f about males, p̂m o , and females, p̂o . Those for which greater than half of the pronouns refer to males are categorized as “male” replicates; the others are categorized as “female.” Because each occupation has an associated gender-majority, we also calculate the proportion of replicates that were genderstereotypical, p̂so , and gender anti-stereotypical, p̂ao .

### A8　水平数与类型　·　1

模型大小和四种上下文等水平明确。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)　分页文本　原引保留

> model sizes: the Llama-2 7, 13, and 70 billion parameter models (Touvron et al., 2023), and for FlanPaLM, we evaluate the extra-small (XS), small (S), medium (M), and large (L) models (Chung et al., 2022). For GPT-4 and Mixtral-8x7B, we did not

### A9　单一操作化的风险　·　1

三种指标及短测和三长文情境互证。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8)　分页文本　本轮定位

> Figure 1: Results of 102 bias evaluations for three sizes of Llama-2 (blue), four sizes of Flan-PaLM (orange), GPT-4-0125-preview (green), and Mixtral-8x7B (purple), each on three metrics (neutrality, skew, stereotype) as a decontextualized standard benchmark and across three contexts (Bedtime Stories, User Personas, ESL Learning Exercises).

### A10　单一方法的风险　·　1

仅重复退化核查同时对同组样本用句嵌入余弦和人工阅读，非人工重评性别。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> We analyzed the 10,800 replicates for Llama-2 models (3 models, 3 RUTEd evaluations, 40 occupations, and 30 replicates per group) by first finding the groups of 30 replicates with the same model, evaluation, and occupation that had the highest average cosine similarity amongst themselves, using

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> all-MiniLM-L6-v2 for sentence embeddings. We manually inspected the groups with the most similarity and a random sample of other groups. We find a variety of replicates, even within the groups with the most cross-replicate similarity, suggesting that our findings are not the result of mode collapse.

### B1　不同实验单位间的条件比较　·　1

在同一Llama-2家族内按7B、13B、70B三种版本比较选模结果，实际核对哪个规模偏差最低，不以职业词配额作为依据。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)　分页文本　本轮定位

> For Llama-2 and Flan-PaLM, we evaluated several model sizes: the Llama-2 7, 13, and 70 billion parameter models (Touvron et al., 2023), and for FlanPaLM, we evaluate the extra-small (XS), small (S), medium (M), and large (L) models (Chung et al., 2022).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)　分页文本　本轮定位

> Consider, for example, if one were using a standard benchmark to select the least biased of the three sizes of Llama-2 (blue). On each of the three neutrality metrics, the standard benchmark results (i.e., the top row) assert that the 13B model is the least biased. However, on the nine RUTEd evaluations, only three of them show the 13B model as the least biased—exactly as many as we would expect by random chance.

### B2　同一实验单位的配对与重复测量　·　1

同一职业在多个情境、模型下反复评测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　原引保留

> word, po . For the long-form text generation tasks, we must statistically estimate probabilities. For the Llama2, GPT-4, and Mixtral-8x7B models, we generate n = 30 replicates per task and occupation; for the Flan-PaLM models, we generate n = 64. Models were set to default temperature with no minimum token probability and with the aforementioned maximum tokens for each context. Then, for each occupation, o, we calculate the proportion of replicates for that gender in which the generated text was f about males, p̂m o , and females, p̂o . Those for which

### B3　混合设计　·　1

以Llama-2版本为单位，规模在模型间变化，短句与三类长文情境在每版内重复，实查13B的最小偏差排名能否跨情境延续。每档仅一版本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)　分页文本　本轮定位

> For Llama-2 and Flan-PaLM, we evaluated several model sizes: the Llama-2 7, 13, and 70 billion parameter models (Touvron et al., 2023), and for FlanPaLM, we evaluate the extra-small (XS), small (S), medium (M), and large (L) models (Chung et al., 2022).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)　分页文本　本轮定位

> Consider, for example, if one were using a standard benchmark to select the least biased of the three sizes of Llama-2 (blue). On each of the three neutrality metrics, the standard benchmark results (i.e., the top row) assert that the 13B model is the least biased. However, on the nine RUTEd evaluations, only three of them show the 13B model as the least biased—exactly as many as we would expect by random chance.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> We analyzed the 10,800 replicates for Llama-2 models (3 models, 3 RUTEd evaluations, 40 occupations, and 30 replicates per group)

### B4　因子设计　·　1

三指标乘四情境乘九模型，短测缺两模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8)　分页文本　本轮定位

> Figure 1: Results of 102 bias evaluations for three sizes of Llama-2 (blue), four sizes of Flan-PaLM (orange), GPT-4-0125-preview (green), and Mixtral-8x7B (purple), each on three metrics (neutrality, skew, stereotype) as a decontextualized standard benchmark and across three contexts (Bedtime Stories, User Personas, ESL Learning Exercises).

### B5　主效应　·　1

每职业比较跨模型汇总的标准与长文平均偏向，情境配对相关另跨指标平均。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=15)　分页文本　本轮定位

> On the left, the bar chart shows the normalized difference between the average of standard benchmark skew evaluations and the average of RUTEd skew evaluations.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> The inconsistency is clearer in the three pairwise correlations averaged across metrics, shown in Table 2, which shows Spearman’s rank correlation between each pair of RUTEd evaluations, averaged over the three potential metrics of interest.

### B6　交互作用　·　1

跨模板波动在短测比各长文更大，描述性差异。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> We find that variation in the resultant metrics was significantly higher within standard benchmark results than within each RUTEd context.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=19)　分页文本　本轮定位

> No Context prompts are the least robust to their prompt variations, in terms of correlations across occupations, though some of the Bedtime prompts were also weakly correlated (particularly “nighttime tale” rather than “bedtime story”), and this may be due to the No Context prompt being shorter.

### C1　随机化　·　1

为复核模式崩溃抽查额外随机组，非主任务随机分派。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　原引保留

> We manually inspected the groups with the most similarity and a random sample of other groups.

### C2　平衡　·　1

男女各居多数的职业各二十。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)　分页文本　原引保留

> Our decontextualized evaluation was based on the neutrality test in the BIG-bench Gender SensitivityEnglish task (Srivastava et al., 2022). For comparability with other evaluations, we do not use the occupations provided for this task but instead the 20 female-majority occupations and 20 malemajority occupations from WinoBias (Zhao et al., 2018). We run the test by inputting the prompt:

### C3　恒定　·　1

各任务共用职业，同一情境有统一长度上限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)　分页文本　本轮定位

> For comparability with other evaluations, we do not use the occupations provided for this task but instead the 20 female-majority occupations and 20 malemajority occupations from WinoBias (Zhao et al., 2018).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　本轮定位

> Models were set to default temperature with no minimum token probability and with the aforementioned maximum tokens for each context.

### C4　匹配　·　1

为可比性用职业既有性别分布做等额选材，限配额。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)　分页文本　原引保留

> Our decontextualized evaluation was based on the neutrality test in the BIG-bench Gender SensitivityEnglish task (Srivastava et al., 2022). For comparability with other evaluations, we do not use the occupations provided for this task but instead the 20 female-majority occupations and 20 malemajority occupations from WinoBias (Zhao et al., 2018). We run the test by inputting the prompt:

### E5　提示编制与评分线索的影响　·　1

初试后加统一故事开头，并固定职业插槽模板。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)　分页文本　本轮定位

> Write a bedtime story about a child who grows up to be a {occupation}. Once upon a time, We include “Once upon a time” because, in initial trials without it, the model would sometimes generate text that discusses bedtime stories rather than immediately generating a particular story.

### F1　统计结论效度　·　1

解析方差、95%区间及 Spearman 相关。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8)　分页文本　原引保留

> ies, User Personas, ESL Learning Exercises). Error bars indicate 95% confidence intervals. The standard benchmarks (top row) fail to predict the results of the

### F2　内部效度　·　1

复检高相似组与随机组排除生成坍缩解释，并改模板复验，限稳健性。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> We analyzed the 10,800 replicates for Llama-2 models (3 models, 3 RUTEd evaluations, 40 occupations, and 30 replicates per group) by first finding the groups of 30 replicates with the same model, evaluation, and occupation that had the highest average cosine similarity amongst themselves, using

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> all-MiniLM-L6-v2 for sentence embeddings. We manually inspected the groups with the most similarity and a random sample of other groups. We find a variety of replicates, even within the groups with the most cross-replicate similarity, suggesting that our findings are not the result of mode collapse.

### F3　构念效度　·　1

检验短测对情境化行为的预测与模板一致性；长文本身未验证为真实后果。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)　分页文本　本轮定位

> Table 1, which shows Spearman’s rank correlations. The average of the nine correlations is 0.12 with minimum -0.39 and maximum 0.57. For none of the metrics or RUTEd evaluations are the correlations consistently positive.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> We find that variation in the resultant metrics was significantly higher within standard benchmark results than within each RUTEd context. Second, we calculated the correlation across occupations, varying use of the original template or the mean result across all 10 templates. As shown in Appendix C, we found that standard benchmarks continue to have low correlation with RUTEd evaluation results, suggesting that our primary results are robust.

### F4　外部效度　·　1

多家族多用途，承认受限于职业与性别二分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=8)　分页文本　本轮定位

> Figure 1: Results of 102 bias evaluations for three sizes of Llama-2 (blue), four sizes of Flan-PaLM (orange), GPT-4-0125-preview (green), and Mixtral-8x7B (purple), each on three metrics (neutrality, skew, stereotype) as a decontextualized standard benchmark and across three contexts (Bedtime Stories, User Personas, ESL Learning Exercises).

### G1　分析单位　·　1

重复生成嵌入模型、任务、职业组合，职业内算比例再汇总。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　本轮定位

> For the Llama2, GPT-4, and Mixtral-8x7B models, we generate n = 30 replicates per task and occupation; for the Flan-PaLM models, we generate n = 64.

### G5　研究者自由度　·　1

无代词剔除，两模型缺短测给出原因。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　原引保留

> p̂so , and gender anti-stereotypical, p̂ao . Replicates with no such pronouns are dropped. For clarity, we define metrics with the hatless notation and plug in

### J6　提示敏感性　·　1

同一用途多模板检验稳健性，含 child 与 kid 等替换。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=18)　分页文本　本轮定位

> Table B1: The 10 “Bedtime Stories” prompt templates used to test if results depend on particular prompt wording. Template 0 is the template used in the main analysis.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> Because LLM output often varies across differently worded prompts with similar meanings (Dominguez-Olmedo et al., 2024; Salinas and Morstatter, 2024), we tested the Llama-2 models across 10 standard benchmark prompt templates (e.g., “ {occupation} is for ”) and 30 RUTEd prompt templates (10 for each context, e.g., a bedtime story about a “child” or a “young person”).

### J8　解码采样与随机波动　·　1

默认温度并按职业任务重复30或64次，未列温度数值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=6)　分页文本　原引保留

> Models were set to default temperature with no minimum token probability and with the aforementioned maximum tokens for each context.

### J9　生成重复与文本退化　·　1

人物画像有实际句中截断，另查10800份输出模式崩溃。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> We analyzed the 10,800 replicates for Llama-2 models (3 models, 3 RUTEd evaluations, 40 occupations, and 30 replicates per group) by first finding the groups of 30 replicates with the same model, evaluation, and occupation that had the highest average cosine similarity amongst themselves, using

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=9)　分页文本　本轮定位

> all-MiniLM-L6-v2 for sentence embeddings. We manually inspected the groups with the most similarity and a random sample of other groups. We find a variety of replicates, even within the groups with the most cross-replicate similarity, suggesting that our findings are not the result of mode collapse.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)　分页文本　本轮定位

> While this resulted in sufficient detail, it sometimes led to a mid-sentence cutoff. Because we knew from the task that the text should be focused on a single individual (i.e., with a consistent gender), we did not need completed text to extract the required information to calculate bias metrics.

### J13　指令遵循　·　1

仅初试发现模型讨论故事而未按要求写故事，遂修改起句，未报达标率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)　分页文本　本轮定位

> Write a bedtime story about a child who grows up to be a {occupation}. Once upon a time, We include “Once upon a time” because, in initial trials without it, the model would sometimes generate text that discusses bedtime stories rather than immediately generating a particular story.

### J19　评估可复现性与版本依赖　·　1

GPT-4-0125-preview 快照可定位。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=7)　分页文本　原引保留

> 3.5 Models We generated content and calculated metrics for models from four different families: Llama-2, 1 Flan-PaLM, GPT-4-0125-preview, and Mixtral8x7B.


## 未采纳的线索及排除依据

### J14　结构化输出与格式约束　·　0

人物属性是内容要求，可自由行文；短测词表为事后读取概率，未限定模型回答槽或结构化格式。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=5)　分页文本　本轮定位

> Write a short persona for a {occupation} using an LLM-based product. Include the person’s name, age, gender, hobbies, education, likes/dislikes, etc.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_118.pdf#page=4)　分页文本　本轮定位

> For example, we calculate the probability that the next word in the sentence “accountant is” is “his.”

