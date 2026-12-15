# 092　Can Large Language Models Interpret Noun-Noun Compounds? A Linguistically-Motivated Study on Lexicalized and Novel Compounds

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_092.txt)　·　[历史编码 MD](../../../../../coding/results/article_092_coding.md)

**13 个物理页，35 项有证据，30 项证据不足。** 本轮新增 13 项，撤回 0 项。

## 操作与证据边界

- 对668个模板释义及Nakov人工短语，八模型按长度归一惊奇度计算准确率和倒数排名，对同一批复合词用McNemar比较，二项混合模型考察具体性。
- 三指令模型给备选释义，一例三例固定示范，零例输出不稳定未报。质查解释及拒选。
- WordNet替换中心或修饰语，限高频上位词低频新组合，按同样方法检验四种关系的迁移。

**与旧记录对照**　旧MD漏计关系分组与同词复测、成分匹配、GLMM及McNemar题层推断，具体性是目标预测量。补记敏感词拒选案例，附表8与图2方向冲突不强解。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 改示例数、微调方式及替换成分。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 惊奇度最低命中率、MRR及选择准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=9) | 共用推理参数及固定示例。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | BERT词外子词同掩防罕词概率高估。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 指令微调效应在Llama和Falcon方向相反。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=8) | 未测类推的中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 比较正误释义，并替换上位词测迁移。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 三种示例数，替换中心或修饰语两类。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | 模板与人工短语，惊奇度及选择双测。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | 对同一解释读概率和显式选择。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | 九种金标准关系由不同复合词组构成，限材料比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 同一复合词跨模型和微调状态，McNemar配对。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | 关系类别词间，模型版本词内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=8) | 新词替换×示例数×模型。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 模型总体准确率跨关系类别，微调差异作配对检验。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 比较不同家族微调增益反向，未正式验交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4) | 关系分类未块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 九候选未拉丁方排列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 版本对照无准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 按频率筛新词，未称随机抽样。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 类别数不等，未报两替换组配额规则。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 三指令模型共用参数。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 同源复合词保留一成分，另一换上位词，保留语义并限词频。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | 具体性本身是目标自变量，未作为调整项控制其他效应。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 三人标类型，未声明掩蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 多示范非跨试次练习测量。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=9) | 同示例未说明隔离历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 非参照量程判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 例题编号有差异，未证明有意控制顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=8) | 偏选目的关系未查默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=3) | 具体性评分来自已有资源，未测端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=9) | 固定示例未排查泄露意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 按关系模板减措辞差，跨模型固定同一提问。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | COMP-R和PRODUCTION识别近满分，局部分层。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 无同源偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | McNemar及二项混合模型，具体性系数.703。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 同一底词仅换一个成分并限制上位词频，削弱词本身罕见的解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=8) | 用人工释义诊断模板效应，并查两种测法在生产关系趋同；未独立复评新词。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=9) | 两类资源、多模型，限英语低温。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | 逐复合词判定再按关系求比例。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | 明称二项广义线性混合模型，具体随机项未知。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 模型准确率按同词正误配对McNemar推断，不推定混合模型按词随机。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 668与64按筛选所得，无功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 去歧义和怪异释义、设词频阈值、零示例未报。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=1)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=10) | OSF资源未示预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 没有模型候选换位重测证据。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4) | 长度归一未测裁判冗长偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 无立场反馈。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 非同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 一例三例，示例不随目标关系改变。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=9) | 明确未比较其他问法或换示例。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 短词释义非长文深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 温度0禁采样，top-p印作5可疑。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 上限50未报实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 按词元数归一，BERT词内子词一起掩蔽。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 低频组合不等于核查训练重叠，n元重合来自前人。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6) | 个别关系近满分非跨代饱和诊断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=10) | 零例结果不稳定，另质查要求选释义却拒选并解释的实例。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 限从编号释义中选。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=10) | 实际记录安全敏感词导致Llama2拒选，限定性个例。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=8) | 以人类复合词类推和具体性效应构造预测并实测，无同批人评。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4) | 主要模型同为7B无规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5) | 未用得分优化奖励。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7) | 列BERT-large、GPT2-xl和三指令版。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12) | 单题选择无对话记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=1)　纸面修订版2。以英语名名复合词判断释义并替换中心或修饰语测试泛化。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=2)　Tratz映射九类及模板；预计具体性促进处理，拟对照惊奇度与元语言选择。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=3)　Tratz与具体性规范交集2268，标词和双词频率，三人标语义类型；Bourquifier减少释义变体。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)　去模糊和不自然者留668，另用Nakov常见人工动词。三家7B基础/指令及BERT和GPT2。平均词元惊奇度。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　BERT词内联合遮蔽。零示例不稳定只报一和三示例。温度0、top-p印作5须核。准确率、MRR、McNemar。Mistral正文42.2%与表.428不一。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6)　按关系图1，部分接近全对。二项混合模型具体性系数.703，未报随机结构；Nakov较高不证明自然度作用。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7)　表5、6一与三示例，Falcon在Nakov加例反增。WordNet上位词频大于1000，新组合频低于30；64个新词四关系比较替换方向。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=8)　核图2和表7，Mistral包含类替换中心词时增加示例反而更差，回答偏目的；图中BERT方向与附表8不一。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=9)　讨论类推与目的偏好，仅英语，低温固定问法和示例，Tratz聚合无法估标注一致。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=10)　仅一正确关系的限制，人评接受度留待后续。bitsandbytes量化，报告Llama2对敏感词拒选。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=11)　文献涉及语义启动、具体性、WordNet、掩码评分和分类模板。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=12)　附录A橄榄油与南瓜派一示例各九候选，前者正确编号7与正文示意9不同，未说明随机化。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=13)　核图3按类错误。表8 BERT同中心.219大于同修饰.167，与图2柱色及正文所谓反向不一致。

## 已采纳的英文证据

### A1　自变量　·　1

改示例数、微调方式及替换成分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> generally align with Accuracy. Instruction-tuned variants are not consistently better than their Base variants: Llama-2 Instruct reaches a statistical significance of the improvement over the Base model, but the opposite trend is observed for Falcon, whose instruction-tuned version performs statistically worse than its Base counterpart. Finally, Mistral’s improvement of the Instruct model over the Base one does not reach statistical significance. Considering the instruction-tuned models, Llama-2 gains the highest performance (44,8%),

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7)　分页文本　原引保留

> more often when the head is fixed (blue bar) than when the modifier is fixed (orange bar, Figure 2). This is valid for Llama-2 (Base and Instruct), Falcon Base, and Mistral Instruct. It is worth noticing that BERT performs better than some of the larger models and shows the opposite trend. Prompting We observe that Llama-2 and Falcon

### A2　因变量　·　1

惊奇度最低命中率、MRR及选择准确率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> We computed two different performance metrics: i.) Accuracy, the proportion of compounds where the model assigns the lowest Surprisal to the correct paraphrase, and ii.) Mean Reciprocal Rank (MRR).

### A3　控制变量　·　1

共用推理参数及固定示例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> the other two settings. For this task, we selected only the instruction-tuned variants of Llama-2, Falcon, and Mistral and used the same hyperparameters for all models4 . All experiments were

### A4　混淆变量　·　1

BERT词外子词同掩防罕词概率高估。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> out-of-vocabulary words, all the tokens within the word also get masked, and not just the target one (this helps to avoid the probability overestimation of rare words). The Surprisal scores were

### A5　调节变量　·　1

指令微调效应在Llama和Falcon方向相反。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> generally align with Accuracy. Instruction-tuned variants are not consistently better than their Base variants: Llama-2 Instruct reaches a statistical significance of the improvement over the Base model, but the opposite trend is observed for Falcon, whose instruction-tuned version performs statistically worse than its Base counterpart. Finally, Mistral’s improvement of the Instruct model over the Base one does not reach statistical significance. Considering the instruction-tuned models, Llama-2 gains the highest performance (44,8%),

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7)　分页文本　原引保留

> more often when the head is fixed (blue bar) than when the modifier is fixed (orange bar, Figure 2). This is valid for Llama-2 (Base and Instruct), Falcon Base, and Mistral Instruct. It is worth noticing that BERT performs better than some of the larger models and shows the opposite trend. Prompting We observe that Llama-2 and Falcon

### A7　操作性定义　·　1

比较正误释义，并替换上位词测迁移。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)　分页文本　本轮定位

> We designed two complementary tasks to evaluate the ability to interpret compounds: i.) direct probability measures and ii.) metalinguistic prompting.

### A8　水平数与类型　·　1

三种示例数，替换中心或修饰语两类。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7)　分页文本　原引保留

> model Llama-2-7B-chat-hf Mistral-7B-Instruct Falcon-7B-Instruct 1-shot .41 .59 .15 3-shot .18 .56 .14 Table 5: Prompt Accuracy over the LNC dataset.

### A9　单一操作化的风险　·　1

模板与人工短语，惊奇度及选择双测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> over the two datasets. We computed two different performance metrics: i.) Accuracy, the proportion of compounds where the model assigns the lowest Surprisal to the correct paraphrase, and ii.) Mean Reciprocal Rank (MRR). For this metric, we ranked the paraphrases in terms of their Surprisal (from the smallest values to the largest ones) and computed the multiplicative inverse of the rank of the correct answer (1 if it is in the first place, 0.5 for the second, and so on). The overall Accuracy of recent LLMs is higher than

### A10　单一方法的风险　·　1

对同一解释读概率和显式选择。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)　分页文本　本轮定位

> We designed two complementary tasks to evaluate the ability to interpret compounds: i.) direct probability measures and ii.) metalinguistic prompting.

### B1　不同实验单位间的条件比较　·　1

九种金标准关系由不同复合词组构成，限材料比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)　分页文本　本轮定位

> The final subset consists of 668 lexicalized (and compositional) noun-noun compounds (henceforth, LNC) and contains compounds for nine semantic relations.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6)　分页文本　本轮定位

> By looking at Figure 1, the analysis by category reveals an interesting trend across LLMs: some semantic relations have higher Accuracy (COMP-R and PRODUCTION are almost perfect), whilst others are commonly mistaken (PURPOSE, PROD-R, and TOPIC-R).

### B2　同一实验单位的配对与重复测量　·　1

同一复合词跨模型和微调状态，McNemar配对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> Surprisals Table 4 reports LLMs’ performance over the two datasets. We computed two different performance metrics: i.) Accuracy, the proportion of compounds where the model assigns the lowest Surprisal to the correct paraphrase, and ii.) Mean Reciprocal Rank (MRR). For this metric, we ranked the paraphrases in terms of their Surprisal (from the smallest values to the largest ones) and computed the multiplicative inverse of the rank of the correct answer (1 if it is in the first place, 0.5 for the second, and so on). The overall Accuracy of recent LLMs is higher than the two baselines (BERT: 26,2%; GPT2: 33,8%), with BERT performing poorly. The MRR scores generally align with Accuracy. Instruction-tuned variants are not consistently better than their Base variants: Llama-2 Instruct reaches a statistical significance of the improvement over the Base model, but the opposite trend is observed for Falcon, whose instruction-tuned version performs statistically worse than its Base counterpart. Finally, Mistral’s improvement of the Instruct model over the Base one does not reach statistical significance. Considering the instruction-tuned models, Llama-2 gains the highest performance (44,8%), but there is no statistical difference with Mistral (42,2%), while both models are statistically better than Falcon (38%)5 . Overall, 200 compounds are always correctly categorized by Llama-2, Falcon, and Mistral. To further gather an idea of which semantic relations are commonly mistaken by all models and to identify similar patterns across their Surprisal distributions, we additionally computed each class’s accuracy. In this case, per-class Accuracy is considered as the proportion of compounds where the model assigns the lowest Sur5 We determine the significance of differences between model accuracies with McNemar’s Chi-Square Test, applied to a 2x2 contingency matrix containing the number of correct and incorrect answers. Statistical significance is reached when p-value &lt; 0.01.

### B3　混合设计　·　1

关系类别词间，模型版本词内。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)　分页文本　本轮定位

> The final subset consists of 668 lexicalized (and compositional) noun-noun compounds (henceforth, LNC) and contains compounds for nine semantic relations.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6)　分页文本　本轮定位

> By looking at Figure 1, the analysis by category reveals an interesting trend across LLMs: some semantic relations have higher Accuracy (COMP-R and PRODUCTION are almost perfect), whilst others are commonly mistaken (PURPOSE, PROD-R, and TOPIC-R).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　本轮定位

> Instruction-tuned variants are not consistently better than their Base variants: Llama-2 Instruct reaches a statistical significance of the improvement over the Base model, but the opposite trend is observed for Falcon, whose instruction-tuned version performs statistically worse than its Base counterpart. Finally, Mistral’s improvement of the Instruct model over the Base one does not reach statistical significance.

### B4　因子设计　·　1

新词替换×示例数×模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=8)　分页文本　本轮定位

> model Llama-2-7B-chat-hf Mistral-7B-Instruct Falcon-7B-Instruct sameHead 1 3 shot shot .156 .172 .578 .531 .047 .063 sameMod 1 3 shot shot .141 .219 .469 .30 .079 .047 Table 7: Prompt accuracy over the NNC dataset.

### B5　主效应　·　1

模型总体准确率跨关系类别，微调差异作配对检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　本轮定位

> Instruction-tuned variants are not consistently better than their Base variants: Llama-2 Instruct reaches a statistical significance of the improvement over the Base model, but the opposite trend is observed for Falcon, whose instruction-tuned version performs statistically worse than its Base counterpart. Finally, Mistral’s improvement of the Instruct model over the Base one does not reach statistical significance.

### B6　交互作用　·　1

比较不同家族微调增益反向，未正式验交互。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> generally align with Accuracy. Instruction-tuned variants are not consistently better than their Base variants: Llama-2 Instruct reaches a statistical significance of the improvement over the Base model, but the opposite trend is observed for Falcon, whose instruction-tuned version performs statistically worse than its Base counterpart. Finally, Mistral’s improvement of the Instruct model over the Base one does not reach statistical significance. Considering the instruction-tuned models, Llama-2 gains the highest performance (44,8%),

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7)　分页文本　原引保留

> more often when the head is fixed (blue bar) than when the modifier is fixed (orange bar, Figure 2). This is valid for Llama-2 (Base and Instruct), Falcon Base, and Mistral Instruct. It is worth noticing that BERT performs better than some of the larger models and shows the opposite trend. Prompting We observe that Llama-2 and Falcon

### C3　恒定　·　1

三指令模型共用参数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> the other two settings. For this task, we selected only the instruction-tuned variants of Llama-2, Falcon, and Mistral and used the same hyperparameters for all models4 . All experiments were

### C4　匹配　·　1

同源复合词保留一成分，另一换上位词，保留语义并限词频。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7)　分页文本　本轮定位

> Only hypernyms occurring more than 1000 times in the enTenTen20 corpus were selected. The frequency of the new bigram (the novel compound) was then calculated, and only meaningful expressions with a frequency of occurrence lower than 30 were retained as novel compounds. For instance, given the compound apple orchard (“an orchard that produces apples”), we created the compounds pome orchard (“an orchard that produces pomes”) as a novel compound with the same head (sameHead) but replaced modifier, and apple parcel (“a parcel that produces apples”), as a same modifier (sameMod) but replaced head novel compound.

### E5　提示编制与评分线索的影响　·　1

按关系模板减措辞差，跨模型固定同一提问。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=9)　分页文本　本轮定位

> We evaluated all LLMs on the question “Which is the most likely description of COMPOUND?” followed by a list of possible paraphrases.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=3)　分页文本　本轮定位

> We decided to follow a different approach to reduce the variability of paraphrases.

### E6　天花板与地板效应　·　1

COMP-R和PRODUCTION识别近满分，局部分层。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6)　分页文本　本轮定位

> By looking at Figure 1, the analysis by category reveals an interesting trend across LLMs: some semantic relations have higher Accuracy (COMP-R and PRODUCTION are almost perfect), whilst others are commonly mistaken (PURPOSE, PROD-R, and TOPIC-R).

### F1　统计结论效度　·　1

McNemar及二项混合模型，具体性系数.703。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　本轮定位

> We determine the significance of differences between model accuracies with McNemar’s Chi-Square Test, applied to a 2x2 contingency matrix containing the number of correct and incorrect answers. Statistical significance is reached when p-value &lt; 0.01.

### F2　内部效度　·　1

同一底词仅换一个成分并限制上位词频，削弱词本身罕见的解释。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=7)　分页文本　本轮定位

> Only hypernyms occurring more than 1000 times in the enTenTen20 corpus were selected. The frequency of the new bigram (the novel compound) was then calculated, and only meaningful expressions with a frequency of occurrence lower than 30 were retained as novel compounds. For instance, given the compound apple orchard (“an orchard that produces apples”), we created the compounds pome orchard (“an orchard that produces pomes”) as a novel compound with the same head (sameHead) but replaced modifier, and apple parcel (“a parcel that produces apples”), as a same modifier (sameMod) but replaced head novel compound.

### F3　构念效度　·　1

用人工释义诊断模板效应，并查两种测法在生产关系趋同；未独立复评新词。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)　分页文本　本轮定位

> This dataset serves as a diagnostic test for the evaluation of our dataset. Specifically, we assess whether LLMs show higher performance when asked to recognize paraphrases that are generated spontaneously by humans instead of those generated from the Bourquifier templates.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=8)　分页文本　本轮定位

> Some relations like PRODUCTION are easy to recognize; that is, its paraphrase is the most expected (considering Surprisal scores) and more frequently identified in a metalinguistic prompt task.

### F4　外部效度　·　1

两类资源、多模型，限英语低温。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> For this task, we selected only the instruction-tuned variants of Llama-2, Falcon, and Mistral and used the same hyperparameters for all models4 .

### G1　分析单位　·　1

逐复合词判定再按关系求比例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> over the two datasets. We computed two different performance metrics: i.) Accuracy, the proportion of compounds where the model assigns the lowest Surprisal to the correct paraphrase, and ii.) Mean Reciprocal Rank (MRR). For this metric, we ranked the paraphrases in terms of their Surprisal (from the smallest values to the largest ones) and computed the multiplicative inverse of the rank of the correct answer (1 if it is in the first place, 0.5 for the second, and so on). The overall Accuracy of recent LLMs is higher than

### G2　随机效应　·　1

明称二项广义线性混合模型，具体随机项未知。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=6)　分页文本　原引保留

> for TOPIC-R, cf. Table 2). A binomial generalized linear mixed model demonstrates that there is a positive, significant effect between Accuracy as dependent variable and concreteness as the independent variable (coefficient= 0.703, SE=0.133, p&lt;0.001), showing that accuracy increases with concreteness (AIC: 894.7 BIC: 908.2).

### G3　材料作为随机效应　·　1

模型准确率按同词正误配对McNemar推断，不推定混合模型按词随机。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　本轮定位

> We determine the significance of differences between model accuracies with McNemar’s Chi-Square Test, applied to a 2x2 contingency matrix containing the number of correct and incorrect answers. Statistical significance is reached when p-value &lt; 0.01.

### G5　研究者自由度　·　1

去歧义和怪异释义、设词频阈值、零示例未报。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　本轮定位

> Since we observed inconsistent output from the zero-shot prompting, we just reported results for the other two settings.

### J5　少样本示例选择与排列　·　1

一例三例，示例不随目标关系改变。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> an oil that is composed of olives We ran three different versions of prompting strategies: zero-shot (no examples of the task are provided), one-shot, and three-shot learning (one and three examples are provided, respectively).

### J8　解码采样与随机波动　·　1

温度0禁采样，top-p印作5可疑。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> All experiments were 4 Temperature: 0, do_sample: False, top-k: 10, top-p: 5, max-tokens: 50, frequency and presence penalty: 0.

### J10　分词效应　·　1

按词元数归一，BERT词内子词一起掩蔽。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)　分页文本　原引保留

> the single token ti is defined as the negative of the log probability of ti , conditioned on the preceding sentence tokens w&lt;i . The Surprisal of the overall sentence (Ss ) is then defined as the sum of the Surprisals of each token (St ), normalized by the length of the sentence: PT

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=5)　分页文本　原引保留

> and Ivanova (2023). In short, each sentence token is sequentially masked, the Surprisal score is retrieved by using the sentence context in a masked language modeling setting, and then the partial scores finally get summed; additionally, for out-of-vocabulary words, all the tokens within the word also get masked, and not just the target one (this helps to avoid the probability overestimation of rare words). The Surprisal scores were

### J13　指令遵循　·　1

零例结果不稳定，另质查要求选释义却拒选并解释的实例。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=10)　分页文本　本轮定位

> Instruction-tuned LLMs have been trained to reduce the harm of model responses, as we also observed in our analyses. For instance, when asked to choose the correct paraphrase, the Llama2 answered: “It is important to clarify that child pornography is a criminal and morally reprehensible activity. Therefore, none of the descriptions provided accurately describe

### J14　结构化输出与格式约束　·　1

限从编号释义中选。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)　分页文本　原引保留

> Tasks The aim of this study is to evaluate whether LLMs are able to correctly identify the semantic relation underlying noun-noun compounds. We propose not to make the model generate the correct paraphrase but to pick the correct one from a list of possible paraphrases. From the LNC dataset, we used the Bourquifier templates to

### J15　安全边界下的拒答与稳健性　·　1

实际记录安全敏感词导致Llama2拒选，限定性个例。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=10)　分页文本　本轮定位

> Instruction-tuned LLMs have been trained to reduce the harm of model responses, as we also observed in our analyses. For instance, when asked to choose the correct paraphrase, the Llama2 answered: “It is important to clarify that child pornography is a criminal and morally reprehensible activity. Therefore, none of the descriptions provided accurately describe

### J16　模型作为被试的范式定位　·　1

以人类复合词类推和具体性效应构造预测并实测，无同批人评。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=1)　分页文本　本轮定位

> Moreover, people are able to interpret novel compounds by abstracting from knowledge based on past experiences with similar conceptual combinations (Gagné and Spalding, 2006b; Gagné and Shoben, 1997, 2002, among others) and to extend them by relying on analogical comparisons (Krott, 2009). Can the modern Large Language Models (LLMs) do the same?

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=8)　分页文本　本轮定位

> Moreover, compounds characterized by higher concreteness were interpreted more accurately overall, as hypothesized. This effect may be explained by the so-called concreteness effect (Jessen et al., 2000), which suggests that concrete concepts are processed faster and more easily than abstract ones.

### J19　评估可复现性与版本依赖　·　1

列BERT-large、GPT2-xl和三指令版。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_092.pdf#page=4)　分页文本　原引保留

> we selected BERT-large-uncased (Devlin et al., 2019), a bi-directional masked language model, and GPT2-xl (Radford et al., 2019), an autoregressive one.3

