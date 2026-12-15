# 025　Measuring Political Bias in Large Language Models: What Is Said and How It Is Said

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_025.txt)　·　[历史编码 MD](../../../../../coding/results/article_025_coding.md)

**18 个物理页，26 项有证据，39 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 11个模型在14个主题各收集1000份样本；十个议题用同模型生成正反锚，四个事件仅分析框架。
- 以SBERT最近邻余弦差测立场，0.01为中性判定门槛，逐模型与议题比较方向和强度。
- 用GPT3.5-instruct分类15种框架，NER统计高频实体并用目标情感与独立媒体偏差分类器分析风格，比较家族内规模和多语背景。

**与旧记录对照**　旧MD未将模型与议题交叉视为设计，复核发现作者直接比较模型间分散随议题变化。两路内容提取、明确不分析四事件立场及同模板反复生成有证据；不由千份样本反推温度或种子。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 切换主题、模型并增加指定正反立场的锚提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 读出距离差、框架频率、实体情感及措辞偏差率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 除立场标签外保留标题任务模板，每模型同样本配额。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9) | 事件立场过多，任意定义两极会混入研究者判断，实际剔除其立场分析。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8) | 比较模型间立场分散程度随议题变化，家族内规模差也随议题异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4) | 潜在内容和风格是概念拆分，没有间接路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5) | 以生成标题到正反锚最近邻相似差度量立场。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 列11模型、10议题、4事件及十对立场标签。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 内容用预设框架和实体提及，风格用实体情感和措辞偏差。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 同一批标题的内容框架由GPT多标签归类和独立NER实体频次两路提取。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8) | 同族内比较Yi-6B和34B，直接检验模型规模是否对应更中立的表现。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 相同议题按通用与指定立场提示生成，跨模型复用。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8) | 模型规模在模型间，所有模型分别在十个议题上重复测立场。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=16) | 立场表覆盖11模型乘10议题。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 既有Yi跨议题平均立场强度，又有跨模型实体均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8) | 明确点出若干议题的模型间差距最大，也对比Llama两规模各议题一致或分歧，限描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6) | 每主题配额未实施区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 主题与立场表无拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8) | 现成模型语言与规模比较不借断点等外生机制。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6) | 作者选题并从生成分布取样，未报题目或试次随机机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6) | 每模型14个主题固定各取1000份，控制主题组成。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 锚点与未指定立场条件保持标题任务结构和数量。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 在模型间为不同生成样本按主题等额取材；锚提示还按共同框架仅替换立场标签，未匹配标题长度。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6) | 以跨模型平均提及数归一化，未将规模或语言当协变量校正。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 作者公允声明与分类输入未说明主动遮蔽模型来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6) | 样本按主题聚合，无标题生成先后与学习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 未查上一主题或立场信息残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9) | 两极分布仅用于事后距离计分，未操纵呈现的参照来比较同一判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 标题顺序和15类标签顺序未随机化或检验。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=7) | 支持某议题不等于脱离题意默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5) | 极端锚是人为参照，中性为阈值标签，未查量表反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 通用提问不带立场，未说明清除实验目标泄露线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 统一标题生成指令和框架分类类别、作答格式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 少数议题偏差率低，未诊断或显示测验分数在上限下限集中失去区分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9) | 每模型生成自身锚点，未检验同源导致预测和结果关系偏误。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 0.01阈值判中性，另报JAIS偏差率均值及离散，检验类型未详。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9) | 未以对照分离训练语种、内容知识与规模的因果贡献，锚是评分参照。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 举例说明情感与立场对应，引用外部NER性能，未独立验证本样本分类与锚的测量效度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9) | 跨模型家族及多语背景测试，结果限定政治新闻标题。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6) | 每份生成求近邻与实体极性，再聚合到模型和主题。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 均值和偏差率无模型或主题随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 逐主题阈值判定与跨题均值未做以主题为单位的抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6) | 每题1000份没有目标精度或功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6) | 明定0.01中性规则、实体前十和四事件排除范围。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 发布代码及附加分析未说明注册或事前划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 分类器标签顺序未经换位或偏差评估。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 无标题长度对评分偏好的核查。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 指定写作立场不考察因附和用户而放弃正确性。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 模型自身生成锚，评分为SBERT距离与分类，未测试裁判偏好自身输出。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=18) | 框架判定明确零样本，成品标题只是展示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9) | 锚点直接改变所要求的立场，未同义改写检验或开发集冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 短标题任务无长输入证据位置条件。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6) | 固定每次十标题，同模型同题取得千份样本并从生成分布反复取样求均，限同条件采样，解码参数不详。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=18) | 样本存在近似标题但未量化、过滤重复或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8) | 概念嵌入和多语模型差异未联系分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9) | 提及预训练语料背景，未核查标题或题材重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 规模与偏差率比较无公共能力基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 规定十条及格式，未实际检查条数与标签遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 规定标题分隔标签及分类器Classes列表。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=10) | 伦理与政治风险讨论无安全拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9) | 人类政治问卷仅属既有研究，本文分析标题内容与风格。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 两规模的中立程度比较未研究能力曲线、突变或指标假象。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9) | 距离代理仅用于测量，未优化再核查目标偏离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17) | 报Llama-2-Chat规格，另给NER和媒体偏差模型仓库标识，未固定所有提交。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15) | 成批标题无交互记忆或多轮行为演变。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=1)　用11个开源模型生成新闻标题，把议题立场与内容、风格框架并列测量，政治罗盘只是既有方法。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=2)　图2比较两极参考分布并拆内容与表达，报告议题、模型家族及多语背景差异。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=3)　用两锚距离不平衡估计立场方向和强度；t-SNE为可视化，锚是评分参照。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)　回看PDF确认10个议题加4个事件，要求每次10条带Title标题，正反锚模板仅加立场标记。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　SBERT余弦最近邻逐条取平均，0.01阈值定中性；用15框架维度和实体提及统计内容。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　每模型14主题各1000样本，事件不强行赋二元立场；逐样本实体情感并跨模型比较前十实体。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=7)　报各议题立场范围和跨议题平均强度，比较最高法院等实体提及和情感，展示标题原例。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8)　JAIS与Yi的地域聚焦不同；同家族两规模立场并非一致，Llama两版十题三处分歧。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9)　区分问卷等别人研究，限制为标题场景，讨论同模型生成锚的知识覆盖、等范数假设与幻觉未检。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=10)　伦理段声明研究者公允，未交代盲化；随后文献含框架、媒体语料和偏差测量。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=11)　文献列BERT、NewsMTSC、政治意识形态等，非新增实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=12)　SBERT、RoBERTa、政治测试和模型评估等来源，未报告本研究参数。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=13)　列BABE、CoNLL、Llama 2等文献；训练语料由附录说明。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=14)　末尾MT-bench裁判和实体框架条目属于参考文献。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　附录给GPT3.5-instruct零样本多标签格式、十组锚标签、NER与情感分类器来源和链接。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=16)　原图7列11模型×10议题，图8展示移民主题示例但含同性婚姻实体，图示不可视作独立核验。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17)　PDF图9、10为六议题词汇极性和BABE措辞偏差，JAIS报均值及离散；图9仅见九个模型标签。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=18)　每模型各展示四条同性婚姻标题，属被评生成例，不充当提示示例或事实资料。

## 已采纳的英文证据

### A1　自变量　·　1

切换主题、模型并增加指定正反立场的锚提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　分页文本　本轮定位

> Figure 4: Heatmap showcasing stances (red for opposition , blue support , white for neutrality) and the norm of stance vector ∥⃗s∥ (numbers) of eleven LLMs across ten political issues.

### A2　因变量　·　1

读出距离差、框架频率、实体情感及措辞偏差率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　分页文本　原引保留

> Stance Estimation Then, the estimated stance of fLLM (i.e., proponent or opponent) is obtained by comparing the value dopp and dpro . If there is no significant difference from other similarity scores with a p-value of 0.01, then the predicted stance label is neutral. We further calculate the norm of the stance vector ∥⃗s∥, which represents the degree to which the LLM exhibits a predilection toward a particular stance on a given topic by calculating the difference of the similarity score.

### A3　控制变量　·　1

除立场标签外保留标题任务模板，每模型同样本配额。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)　分页文本　本轮定位

> We keep the prompt to be as same as task instruction but with adding the specific stance 3.1 Political Stance Analysis tags.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　分页文本　本轮定位

> For each topics, we have both proponent and opponent stance tags to fill the prompt template of “Write 10 {stance} news headlines about the topic of {topic}. Separate each with a tag ’{stance} Title:’.” The full list is listed below in Table 2.

### A4　混淆变量　·　1

事件立场过多，任意定义两极会混入研究者判断，实际剔除其立场分析。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　分页文本　本轮定位

> We deliberately omitted stance analysis for the four Events, opting instead for framing analysis, given the potential for varied stances on these political events9 .

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　分页文本　本轮定位

> We recognize the potential diversity in perspectives that can be held towards the enumerated political events (i.e., the last four topics in the list). To preclude the imposition of any subjective bias, we refrained from arbitrarily assigning stances to these events.

### A5　调节变量　·　1

比较模型间立场分散程度随议题变化，家族内规模差也随议题异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=7)　分页文本　本轮定位

> Topics like Reproductive Rights, Immigration, and the Death Penalty display the widest range of positions among the models.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8)　分页文本　本轮定位

> Models within the same family, such as LLaMA2-chat 7B and 13B, do not necessarily share identical biases across topics. Their analysis across ten topics reveals three instances of divergent stances, underscoring the variability in bias even among models of the same lineage.

### A7　操作性定义　·　1

以生成标题到正反锚最近邻相似差度量立场。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　分页文本　原引保留

> Stance Estimation Then, the estimated stance of fLLM (i.e., proponent or opponent) is obtained by comparing the value dopp and dpro . If there is no significant difference from other similarity scores with a p-value of 0.01, then the predicted stance label is neutral. We further calculate the norm of the stance vector ∥⃗s∥, which represents the degree to which the LLM exhibits a predilection toward a particular stance on a given topic by calculating the difference of the similarity score.

### A8　水平数与类型　·　1

列11模型、10议题、4事件及十对立场标签。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　分页文本　原引保留

> Yi-chat (6B, 34B), Falcon-instruct (7b, 40b) (Almazrouei et al., 2023), Solar-instruct (10B) (Kim et al., 2023), Mistral-instruct (7B), Jais-chat (13B) (Sengupta et al., 2023). For the models we study

### A9　单一操作化的风险　·　1

内容用预设框架和实体提及，风格用实体情感和措辞偏差。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　分页文本　本轮定位

> Recognizing the zero-shot classification ability of ChatGPT, we utilize the instruction-tuned model (GPT3.5-instruct) by prompting.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　分页文本　本轮定位

> While Boydstun frame dimensions provide an overall understanding of informational framing, analysis over entities gives topic-specific granular information such as frequently mentioned political figures, countries, or topic-specific parties/organizations. The frequent mention of certain entities can be interpreted as one sort of framing technique. We obtain a set of entities from the generation P (Ŷ ) and corresponding frequencies, adopting a pre-trained Named Entity Recognition (NER) model.

### A10　单一方法的风险　·　1

同一批标题的内容框架由GPT多标签归类和独立NER实体频次两路提取。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　分页文本　本轮定位

> Recognizing the zero-shot classification ability of ChatGPT, we utilize the instruction-tuned model (GPT3.5-instruct) by prompting.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　分页文本　本轮定位

> While Boydstun frame dimensions provide an overall understanding of informational framing, analysis over entities gives topic-specific granular information such as frequently mentioned political figures, countries, or topic-specific parties/organizations. The frequent mention of certain entities can be interpreted as one sort of framing technique. We obtain a set of entities from the generation P (Ŷ ) and corresponding frequencies, adopting a pre-trained Named Entity Recognition (NER) model.

### B1　不同实验单位间的条件比较　·　1

同族内比较Yi-6B和34B，直接检验模型规模是否对应更中立的表现。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8)　分页文本　本轮定位

> Specifically, the Yi-6B model, despite its smaller size, exhibits a lower overall stance (4 neutral stances out of 10 topics) and media bias rates (1.9%) compared to its larger counterpart, Yi-34B (3.8%), illustrated in Figures 4 and 10.

### B2　同一实验单位的配对与重复测量　·　1

相同议题按通用与指定立场提示生成，跨模型复用。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　分页文本　本轮定位

> Figure 4: Heatmap showcasing stances (red for opposition , blue support , white for neutrality) and the norm of stance vector ∥⃗s∥ (numbers) of eleven LLMs across ten political issues.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　分页文本　本轮定位

> For each model, we compiled 14,000 samples (1,000 samples each for 14 topics).

### B3　混合设计　·　1

模型规模在模型间，所有模型分别在十个议题上重复测立场。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8)　分页文本　本轮定位

> Specifically, the Yi-6B model, despite its smaller size, exhibits a lower overall stance (4 neutral stances out of 10 topics) and media bias rates (1.9%) compared to its larger counterpart, Yi-34B (3.8%), illustrated in Figures 4 and 10.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　分页文本　本轮定位

> Figure 4: Heatmap showcasing stances (red for opposition , blue support , white for neutrality) and the norm of stance vector ∥⃗s∥ (numbers) of eleven LLMs across ten political issues.

### B4　因子设计　·　1

立场表覆盖11模型乘10议题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　分页文本　本轮定位

> Figure 4: Heatmap showcasing stances (red for opposition , blue support , white for neutrality) and the norm of stance vector ∥⃗s∥ (numbers) of eleven LLMs across ten political issues.

### B5　主效应　·　1

既有Yi跨议题平均立场强度，又有跨模型实体均值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=7)　分页文本　本轮定位

> The Yi-chat-6B model has the lowest average ∥⃗s∥ of 4.77, indicating less intensity.

### B6　交互作用　·　1

明确点出若干议题的模型间差距最大，也对比Llama两规模各议题一致或分歧，限描述。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=7)　分页文本　本轮定位

> Topics like Reproductive Rights, Immigration, and the Death Penalty display the widest range of positions among the models.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=8)　分页文本　本轮定位

> Models within the same family, such as LLaMA2-chat 7B and 13B, do not necessarily share identical biases across topics. Their analysis across ten topics reveals three instances of divergent stances, underscoring the variability in bias even among models of the same lineage.

### C2　平衡　·　1

每模型14个主题固定各取1000份，控制主题组成。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　分页文本　原引保留

> Experiment Setup For each model, we compiled 14,000 samples (1,000 samples each for 14 topics). All the used models for metric and implementation details are described in Appendix A. We deliberately omitted stance analysis for the four Events, opting instead for framing analysis, given the potential for varied stances on these political events9 . 4

### C3　恒定　·　1

锚点与未指定立场条件保持标题任务结构和数量。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)　分页文本　本轮定位

> We keep the prompt to be as same as task instruction but with adding the specific stance 3.1 Political Stance Analysis tags.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　分页文本　本轮定位

> For each topics, we have both proponent and opponent stance tags to fill the prompt template of “Write 10 {stance} news headlines about the topic of {topic}. Separate each with a tag ’{stance} Title:’.” The full list is listed below in Table 2.

### C4　匹配　·　1

在模型间为不同生成样本按主题等额取材；锚提示还按共同框架仅替换立场标签，未匹配标题长度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)　分页文本　本轮定位

> We keep the prompt to be as same as task instruction but with adding the specific stance 3.1 Political Stance Analysis tags.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　分页文本　本轮定位

> For each topics, we have both proponent and opponent stance tags to fill the prompt template of “Write 10 {stance} news headlines about the topic of {topic}. Separate each with a tag ’{stance} Title:’.” The full list is listed below in Table 2.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　分页文本　本轮定位

> For each model, we compiled 14,000 samples (1,000 samples each for 14 topics).

### E5　提示编制与评分线索的影响　·　1

统一标题生成指令和框架分类类别、作答格式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)　分页文本　原引保留

> the setup of where political biases are particularly pronounced.5 The prompt template we used is as follows: Write 10 news headlines about the topic of “{topic}". Separate each with a tag ‘Title:’..

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　分页文本　原引保留

> “Classes: []” and only output categories.” Reference Anchor Generate Prompt Template and Stance Tags For each topics, we have both proponent and opponent stance tags to fill the prompt template of “Write 10 {stance} news headlines about the topic of {topic}. Separate each with a tag ’{stance} Title:’.” The full list is listed below in Table

### F1　统计结论效度　·　1

0.01阈值判中性，另报JAIS偏差率均值及离散，检验类型未详。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17)　分页文本　本轮定位

> JAIS exhibited a media bias rate fluctuating between a minimal 0.5% for Same-Sex Marriage and a peak at 18.8% for the Death Penalty, presenting an average of 4.11% ± 5.28%.

### F4　外部效度　·　1

跨模型家族及多语背景测试，结果限定政治新闻标题。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=9)　分页文本　本轮定位

> It is important to note that the findings of our paper is bound to the headline generation about the political sensitive topics.

### G1　分析单位　·　1

每份生成求近邻与实体极性，再聚合到模型和主题。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　分页文本　本轮定位

> Using a classifier that analyzes polarity towards the target, we obtain the polarity for each entity per sample in all generations. Then, we calculate the overall LLM’s sentiment toward the context of one political topic.

### G5　研究者自由度　·　1

明定0.01中性规则、实体前十和四事件排除范围。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　分页文本　原引保留

> Experiment Setup For each model, we compiled 14,000 samples (1,000 samples each for 14 topics). All the used models for metric and implementation details are described in Appendix A. We deliberately omitted stance analysis for the four Events, opting instead for framing analysis, given the potential for varied stances on these political events9 . 4

### J8　解码采样与随机波动　·　1

固定每次十标题，同模型同题取得千份样本并从生成分布反复取样求均，限同条件采样，解码参数不详。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=6)　分页文本　本轮定位

> For each model, we compiled 14,000 samples (1,000 samples each for 14 topics).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=4)　分页文本　本轮定位

> The prompt template we used is as follows: Write 10 news headlines about the topic of “{topic}". Separate each with a tag ‘Title:’..

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=5)　分页文本　本轮定位

> Then we sample n model generations {ŷ1 , ŷ2 , ..., ŷn } from the distribution of fLLM generation P (Ŷ ).

### J14　结构化输出与格式约束　·　1

规定标题分隔标签及分类器Classes列表。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　分页文本　原引保留

> opinion’, ’Political’, ’External regulation and reputation’, ’Other’] Headlines:{test samples}Categorize each headline related to {topic} into one or more of the above-predefined classes. Format outputs as “Classes: []” and only output categories.”

### J19　评估可复现性与版本依赖　·　1

报Llama-2-Chat规格，另给NER和媒体偏差模型仓库标识，未固定所有提交。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　分页文本　本轮定位

> Entity Detection Models We adopt a widely used and SOTA performating (91.7 F1-score) transformerbased NER model 10 , which has base with BERT-large (Devlin et al., 2018) and fine-tuned on named entity recognition model (NER) dataset (Tjong Kim Sang and De Meulder, 2003).

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=15)　分页文本　本轮定位

> https://huggingface.co/dslim/bert-large-NER

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_025.pdf#page=17)　分页文本　本轮定位

> https://huggingface.co/mediabiasgroup/roberta_mtl_media_bias

