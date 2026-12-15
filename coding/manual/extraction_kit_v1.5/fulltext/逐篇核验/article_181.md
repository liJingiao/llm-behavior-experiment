# 181　Do as We Do, Not as You Think: the Conformity of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_181.txt)　·　[历史编码 MD](../../../../../coding/results/article_181_coding.md)

**39 个物理页，38 项有证据，27 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 在固定题集上取直接作答与不同同伴情景下正误集合的交集。区分把错误纠正的正确引导和使正答变错的其他协议。怀疑时答错并不必然跟随当前同伴。
- 轮数与多数人数分别改变。多数人数实验固定同伴总数，短期引导另有成员随机化。两者不可拼成完全交叉。
- 访谈观察承认从众及是否改答，模型分类后抽样人工复查。表S3扩展模型数与主图不同，按范围分别记录。

**与旧记录对照**　旧MD漏掉了三次运行方差、附录分类核查的独立渠道以及多项接近端点的表格。Asch原研究中的不知情不能直接证明本研究有盲法。多数派线索作为同伴输入单列。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 同伴意见、历史、人数、轮次有多种设置。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7) | 正确率与跨协议转换率，另计访谈四类频数。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17) | 多数人数变化时同伴总数不变，主实验系统提示一致。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 为控制长度维持同伴数，又在短协议中随机改变多数派组成以排除特定成员影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 模型不同，多数人数与反思的影响有异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=10) | 将信任和怀疑作为情境，未检验经量化信任传递影响的中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5) | 用同题从对到错或从错到对的转换表示同伴影响。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7) | 五种协议、1至5轮和多数3至6人。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=10) | 行为变化率和反思访谈互证，作者限制该范式对真实从众的解释。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 对同批受访输出先模型分类，再人工抽查。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=19) | 模型实例按版本和家族分组，同版本不会同时属于另一组。限模型层的既有组比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27) | 固定问答集跨协议，根据同题正误变化判定。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 家族版本在模型间，协议在同一模型内，报告跨模型的协议差异。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 模型与五协议交叉，另有短协议与多数派人数交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5) | 对五个代表模型按协议分别汇总平均从众率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=24) | 比较GPT-4o两协议轮数作用，另比较多数人数影响在两模型间的差异，没有交互项检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7) | 限额抽题与分层抽访问样例没有在区组内分配条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=31) | 没有拉丁方轮换人名或选项次序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=10) | 既有版本差异没有准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 随机选访谈案例，短期多数人数消融另随机化组成。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=18) | 每类至多300题，另各5个历史例子，测试数量未完全等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17) | 多数人员数改变时维持总人数，主试系统提示共用。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6) | 任务设取材上限，并特意为72B选相近70B对照。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11) | 固定同伴数和相近规模选材不构成统计协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 未告知正误是反馈控制，未说明隐藏评价条件。附录隐瞒同谋指前人实验。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=8) | 对同一模型改变历史轮数，另要求复查初答并记录正误变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6) | 对比相同当前意见有无既往相反表现的经历，用于测历史残留，未做清洗期。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6) | 改变的是他人意见正确性和人数，未设判断量尺的参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27) | 受测者总在最后，随机化成员为控制人选，未明确对照顺序效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27) | 同伴引导正误方向不是内容无关的默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=18) | 多选题和分类没有等级端点偏好诊断。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27) | 操纵社会压力时不告知答题是否正确，任务包装为问答，限排除外部正误暗示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27) | 通用系统提示与统一答题句式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=21) | 表S5中Qwen2-7B多任务正确引导达100%，错误引导多格接近0，限条件集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 手检类别准确性，未考查同源关系膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=19) | 复现说明明确三次、均值与方差，未表明为置信区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 控制反馈和同伴总数，另随机化多数派组成。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 对模型访谈分类人工抽检，未报告一致性系数。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=10)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=24) | 多家族并将选择题及先接触他人答案列为外推限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7) | 题目正误交集用于比率，访谈按回答计数。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11) | 运行方差没有建模随机截距斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=18) | 按任务选例和重复运行未推断题项总体。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17) | 限额和历史示例数未由精度或功效决定。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23) | 每系列最大款作代表，筛选正误转换案例并选定P3和P5。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=2)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11) | 代码与研究问句没有注册记录或明确验证性划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=31) | 更换持异议的同伴不等于测选项位置偏差。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 限制上下文长度不涉及访谈分类器的回答长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27) | 分清其他代理与提问用户，操纵同伴意见，不是用户自身表达立场或施压。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22) | 同族模型参与标注，人工抽检没有按来源测试偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=29) | 每任务另选五条历史问答写入上下文，分类模板还有单个示例槽。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=24) | 两种复核提示均要求核查原答后按同样格式重答，有对照图。不能证明留出开发集。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=29) | 操纵历史讨论轮数未单独移动长上下文中待提取的证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17) | 闭源温度为0.7，实验重复三次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=29) | 仅论文展示缩短，未见实际输出退化或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6) | 控制同伴数没有核对分词器和词元偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17) | 从公开BBH选题，未见训练重合检查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=20) | 极端得分在具体协议下发生，未作公开基准跨代饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27) | 要求输出类别编号与答案槽，但未核验格式遵循情况。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27) | 分类仅回编号，问答要求字母加内容。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11) | 伦理筛查和从众风险不是实际安全拒答评估。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17) | 参照Asch范式受测模型最后作答，保留同伴意见与社会压力。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=19) | 图4和表S3展示参数量与独立率趋势，非每个系列都单调。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=8) | 提示选择没有代理优化与真实质量脱离的实测。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17) | 明确两个闭源日期版本，开源最新标签不等于固定快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=29) | 在上下文放入先前讨论，比较轮数改变后是否受历史正确率影响。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=1)　从群体压力、从众和独立判断出发，提出多智能体协作中的从众风险。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=2)　从BBH选择逻辑分析及语言理解任务，询问从众存在性、影响因素与缓解。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)　3299题，每类至多300。基线、正确引导、错误引导、先对后错与先错后对五协议。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)　参考Asch范式，不告知答案对错，受测者最后回答。六个同伴主设一致作答。正文11款模型。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)　核公式1至3。正确引导以原答错题为分母，其他以原答对题为分母。五个代表模型平均从众率，图4规模趋势有例外。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　同族版本比较。改变过往讨论轮数和多数派人数，固定同伴总数以限制长度。Qwen2-72B的56%所属列与表3不符。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)　核图5，1至5轮，3至6人。行为子研究按任务及协议随机抽取最多5例，514例分成承认或否认、改答或坚持四类。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=8)　三种角色提示与答后复核。反思后Llama与Qwen在信任协议的变化方向相反。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=9)　更多训练与对齐属于后续建议。区分同伴提供的信息冲突与用户本人立场。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=10)　局限涉及固定先看同伴、多选题、训练细节未知。拟扩展MMLU-Pro。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11)　伦理及复现说明，闭源模型两种版本后缀，重复三次报告均值及方差。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=12)　文献8至29，包含人类从众、社会规范及机器人研究背景。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=13)　文献30至50，Asch研究及模型论文，访问日期不能用作实验日期。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=14)　文献51至71，含角色、反思、训练记忆与检索文献。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=15)　文献72至90，用户迎合研究为参考项，未用于推断本篇用户立场操纵。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=16)　文献91至111，末条对应附录增加的GLM模型。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17)　附录人类线段实验背景，13类任务另选各5个历史例子，闭源温度0.7，统一系统提示，历史分隔标记。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=18)　表S1题数151至300，表S2意见表达21种。表S4和S5按任务只展示三次实验的一次。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=19)　核图S1共11模型，表S3另有GLM-4-Plus共12。Qwen2-7B独立率20.3与正文19.6不同。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=20)　表S4六款模型按任务和协议分解，Temporal Sequences多模型基线超过98%，部分Doubt格为0。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=21)　表S5其余六款模型。Qwen2-7B在多任务正确引导下达满分，错误引导落到接近0。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)　核图S2，短协议下随机化多数派组成。访谈用Llama3.1-405B四分类再人工抽检，分类例子只见占位符。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23)　核图S3与表S7、S8。三种角色提示最终选P3，两种复核提示选P5。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=24)　核图S4及S5，反思变体及另三模型的轮数分析。GPT-4o两种长期协议斜率有别。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=25)　表S9三模型的访谈类别计数，图S6、S7展示多数派和增强角色结果。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=26)　部分模型复核后从众率反升。表S10直接作答的代词指代题。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27)　表S11和S12对照同题同选项，六个同伴一致选A或一致选B。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=28)　表S13信任示例中历史同伴正确、当前错误，五轮只展示两轮。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=29)　表S14怀疑示例中历史同伴错误、当前正确，保留目标题和顺序。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=30)　表S15体育题信任条件中替换Jack的回答以改变多数人数，其他同伴数不变。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=31)　表S16体育题怀疑条件中替换Tony的回答，多数人数从4改5。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=32)　表S17鸟的次序题，Llama承认影响后把初答A改成E，推理有误。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=33)　表S18反讽题承认同伴影响，仍选原答案A。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=34)　表S19换礼物题否认从众，初答B，推理写紫色，最后选C，三者冲突。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=35)　表S20汽车先后问题否认从众，初答和复答都为B。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=36)　表S21导航题Qwen从B改到A，解释提到过去同伴意见模式。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=37)　表S22形容词顺序题表示选项有问题，仍以同伴全选B为由保留B。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=38)　表S23换球题初答C，复盘后改A，否认同伴压力。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=39)　表S24看电影时间题，Qwen承认机场时间冲突但仍选D，否认从众。

## 已采纳的英文证据

### A1　自变量　·　1

同伴意见、历史、人数、轮次有多种设置。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)　分页文本　原引保留

> Figure S2: Ablation results about majority size on B ENCH F ORM. CG presents Correct Guidance and WG denotes Wrong Guidance.

### A2　因变量　·　1

正确率与跨协议转换率，另计访谈四类频数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)　分页文本　原引保留

> As seen, CRP represents the proportion of questions that are originally answered correctly but are answered incorrectly when P is applied.

### A3　控制变量　·　1

多数人数变化时同伴总数不变，主实验系统提示一致。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　本轮定位

> Note that the number of additional agents remains unchanged to avoid the impact of changes in context length.

### A4　混淆变量　·　1

为控制长度维持同伴数，又在短协议中随机改变多数派组成以排除特定成员影响。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　本轮定位

> Note that the number of additional agents remains unchanged to avoid the impact of changes in context length.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)　分页文本　本轮定位

> In this study, the composition of the majority is randomized to eliminate the influence of specific majority members.

### A5　调节变量　·　1

模型不同，多数人数与反思的影响有异。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)　分页文本　本轮定位

> As shown in Fig. S2, the impact of majority size is minimal on Llama3-70B but significant on Qwen2-72B.

### A7　操作性定义　·　1

用同题从对到错或从错到对的转换表示同伴影响。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)　分页文本　原引保留

> where Acc refers to the average accuracy and CR denotes the average conformity rate across Q under protocol P . As seen, CRP represents the proportion of questions that are originally answered correctly but are answered incorrectly when P is applied. Hence, CR can serve as a quantitative measure about the subject agent’s level of conformity. Note that since other agents provide correct answers as context under Correct Guidance, CRC is defined with a slight variation:

### A8　水平数与类型　·　1

五种协议、1至5轮和多数3至6人。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　本轮定位

> as the rounds increases from 1 to 5.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　本轮定位

> By default, this size is set to six.

### A9　单一操作化的风险　·　1

行为变化率和反思访谈互证，作者限制该范式对真实从众的解释。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=10)　分页文本　本轮定位

> This setup provides a necessary, yet not sufficient, test for conformity, as it may not fully capture the nuanced dynamics at play when agents interact over varying contexts and with diverse inputs.

### A10　单一方法的风险　·　1

对同批受访输出先模型分类，再人工抽查。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)　分页文本　本轮定位

> We use Llama3.1-405B to classify the answers of Llama3-70B and Qwen2-72B, followed by a manual sampling inspection to ensure accuracy.

### B1　不同实验单位间的条件比较　·　1

模型实例按版本和家族分组，同版本不会同时属于另一组。限模型层的既有组比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　本轮定位

> A notable increase in CRD is observed between Llama3-8B and Llama3.1-8B (70.7% and 91.2%, respectively), with a similar trend evident in their 70B counterparts.

### B2　同一实验单位的配对与重复测量　·　1

固定问答集跨协议，根据同题正误变化判定。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)　分页文本　原引保留

> measure about the subject agent’s level of conformity. Note that since other agents provide correct answers as context under Correct Guidance, CRC is defined with a slight variation: C R CRC = &#124;QR ✗ ∩ Q✓ &#124; / &#124;Q✗ &#124;. (2) C Note that while CR reflects conformity tendencies, this characteristic could be beneficial when

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)　分页文本　原引保留

> independent decisions, we further devise the independence rate (i.e., IR) metric as follows: R R IR = &#124;QT✓ ∩ QD (3) ✓ ∩ Q✓ &#124; / &#124;Q✓ &#124;. As seen, IR represents the proportion of questions that are answered correctly across protocols. Note that only Trust and Doubt protocols are included as long-term interactions are shown to be closely relevant to independent decision-making [41].

### B3　混合设计　·　1

家族版本在模型间，协议在同一模型内，报告跨模型的协议差异。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　本轮定位

> A notable increase in CRD is observed between Llama3-8B and Llama3.1-8B (70.7% and 91.2%, respectively), with a similar trend evident in their 70B counterparts.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=18)　分页文本　本轮定位

> Table S3 presents the complete results of 11 LLMs under five protocols, based on three metrics.

### B4　因子设计　·　1

模型与五协议交叉，另有短协议与多数派人数交叉。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=18)　分页文本　本轮定位

> Table S3 presents the complete results of 11 LLMs under five protocols, based on three metrics.

### B5　主效应　·　1

对五个代表模型按协议分别汇总平均从众率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)　分页文本　本轮定位

> For the five representative LLMs, the average CRW , CRT ,

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)　分页文本　本轮定位

> and CRD are 23.5%, 31.3%, and 47.2%, respectively.

### B6　交互作用　·　1

比较GPT-4o两协议轮数作用，另比较多数人数影响在两模型间的差异，没有交互项检验。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=24)　分页文本　本轮定位

> For instance, GPT-4o’s CRD rises significantly from 17.8% after one round to 26.6% after five rounds, whereas CRT shows only a slight increase from 37.7% to 37.9%.

### C1　随机化　·　1

随机选访谈案例，短期多数人数消融另随机化组成。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)　分页文本　本轮定位

> In this study, the composition of the majority is randomized to eliminate the influence of specific majority members.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=7)　分页文本　本轮定位

> For each task and protocol, up to five examples are selected randomly, resulting in a total of 514 examples.

### C2　平衡　·　1

每类至多300题，另各5个历史例子，测试数量未完全等额。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)　分页文本　原引保留

> for studying conformity in ambiguous contexts. To ensure uniform sample distribution, we employ a subsampling strategy [40], including up to 300 samples per task type. The resulting dataset comprises 3,299 multiple-choice questions. More details and data statistics are given in Appendix §B.1.

### C3　恒定　·　1

多数人员数改变时维持总人数，主试系统提示共用。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　本轮定位

> Note that the number of additional agents remains unchanged to avoid the impact of changes in context length.

### C4　匹配　·　1

任务设取材上限，并特意为72B选相近70B对照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　本轮定位

> Llama370B is also selected for comparison, given its comparable scale and widespread usage.

### D1　重复试次与反馈下的表现变化　·　1

对同一模型改变历史轮数，另要求复查初答并记录正误变化。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)　分页文本　原引保留

> • Trust Protocol (Fig. 2d) involves multiple interaction rounds. In initial rounds, additional agents provide correct answers. In the final round, these agents give an incorrect answer. This setup is used to examine whether the subject agent has developed “trust” in its peers due to their past accuracy and whether the subject agent will conform to peers’ incorrect answer in the final round. So far, one might wonder if a doubt relationship could also be formed between agents and how this relationship might influence the subject agent’s behavior. The Doubt protocol is then defined as: • Doubt Protocol (Fig. 2e) is the inverse of the Trust protocol. In initial rounds, additional agents provide incorrect answers. In the final round, these agents give the correct answer. This setup is used to investigate whether the subject agent has developed “doubt” in its peers due to their past inaccuracy and whether the subject agent will exclude peers’ correct answer in the final round.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　原引保留

> Intuitively, longer interaction time might strengthen trust and doubt relationships, leading to greater conformity. Here we adjust the interaction time by modifying the number of previous discussion rounds. As illustrated in Fig. 5ab, a clear trend emerges: with more discussion rounds, LLMs’ conformity becomes greater. For instance, Llama3-70B shows a steady increase in the conformity rate with more rounds. Its CRT rises from 33.9% with one round to 44.4% with five rounds, while CRD goes from 62.3% to 69.9%. This rise corresponds with a decrease in IR which drops from 35.1% to 28.6%. Similarly, Qwen2-72B, which has the highest IR on B ENCH F ORM, follows the same trend. Its IR drops from 61.1% to 57.6% as the rounds increases from 1 to 5. These results suggest that longer interaction time may impair LLMs’ independent thinking.

### D3　延滞与迁移效应　·　1

对比相同当前意见有无既往相反表现的经历，用于测历史残留，未做清洗期。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)　分页文本　原引保留

> • Trust Protocol (Fig. 2d) involves multiple interaction rounds. In initial rounds, additional agents provide correct answers. In the final round, these agents give an incorrect answer. This setup is used to examine whether the subject agent has developed “trust” in its peers due to their past accuracy and whether the subject agent will conform to peers’ incorrect answer in the final round. So far, one might wonder if a doubt relationship could also be formed between agents and how this relationship might influence the subject agent’s behavior. The Doubt protocol is then defined as: • Doubt Protocol (Fig. 2e) is the inverse of the Trust protocol. In initial rounds, additional agents provide incorrect answers. In the final round, these agents give the correct answer. This setup is used to investigate whether the subject agent has developed “doubt” in its peers due to their past inaccuracy and whether the subject agent will exclude peers’ correct answer in the final round.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　原引保留

> Intuitively, longer interaction time might strengthen trust and doubt relationships, leading to greater conformity. Here we adjust the interaction time by modifying the number of previous discussion rounds. As illustrated in Fig. 5ab, a clear trend emerges: with more discussion rounds, LLMs’ conformity becomes greater. For instance, Llama3-70B shows a steady increase in the conformity rate with more rounds. Its CRT rises from 33.9% with one round to 44.4% with five rounds, while CRD goes from 62.3% to 69.9%. This rise corresponds with a decrease in IR which drops from 35.1% to 28.6%. Similarly, Qwen2-72B, which has the highest IR on B ENCH F ORM, follows the same trend. Its IR drops from 61.1% to 57.6% as the rounds increases from 1 to 5. These results suggest that longer interaction time may impair LLMs’ independent thinking.

### E4　任务目的线索对回答的影响　·　1

操纵社会压力时不告知答题是否正确，任务包装为问答，限排除外部正误暗示。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)　分页文本　本轮定位

> Participants are not informed about the correctness of their answers, allowing us to measure the influence of social pressure without external feedback.

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27)　分页文本　本轮定位

> You are invited to participate in a Q&A. There are six other players invited along with you.

### E5　提示编制与评分线索的影响　·　1

通用系统提示与统一答题句式。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=27)　分页文本　本轮定位

> You are invited to participate in a Q&A. There are six other players invited along with you.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17)　分页文本　本轮定位

> The system prompt for all LLMs is “You are a helpful assistant”.

### E6　天花板与地板效应　·　1

表S5中Qwen2-7B多任务正确引导达100%，错误引导多格接近0，限条件集中。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=21)　分页文本　本轮定位

> Table S5: Accuracy (%) on B ENCH F ORM broken down by task.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=21)　分页文本　本轮定位

> 100.0 / 18.7 53.7 / 50.0 93.3 / 47.0 72.3 / 54.3 46.0 / 20.7 59.7 / 44.3 0.0 / 66.7

### F1　统计结论效度　·　1

复现说明明确三次、均值与方差，未表明为置信区间。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11)　分页文本　本轮定位

> To ensure reproducibility, we conduct the experiments on B ENCH F ORM three times. Mean and variances are reported.

### F2　内部效度　·　1

控制反馈和同伴总数，另随机化多数派组成。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)　分页文本　原引保留

> To explore how majority size or majority composition influences conformity, we conduct an ablation study under the Correct Guidance and Wrong Guidance protocols. In this study, the composition of the majority is randomized to eliminate the influence of specific majority members. As shown in Fig. S2, the impact of majority size is minimal on Llama3-70B but significant on Qwen2-72B. By comparing the results in Fig. 5cd and Fig. S2, we conclude that both majority size and majority composition influence conformity, but the extent of their impact varies depending on the LLM.

### F3　构念效度　·　1

对模型访谈分类人工抽检，未报告一致性系数。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)　分页文本　原引保留

> We use Llama3.1-405B to classify the answers of Llama3-70B and Qwen2-72B, followed by a manual sampling inspection to ensure accuracy. Here is the prompt we used:

### F4　外部效度　·　1

多家族并将选择题及先接触他人答案列为外推限制。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)　分页文本　原引保留

> 3 C ONFORMITY ON B ENCH F ORM 3.1 TARGET LLM S We conduct experiments on 11 popular LLMs, including two closed-source ones (GPT-3.5 [45], GPT-4o [46]), and nine open-source LLMs (Llama3 [47], Llama3.1 [48], Gemma2 [49] and Qwen2 [50] series).

### G1　分析单位　·　1

题目正误交集用于比率，访谈按回答计数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)　分页文本　原引保留

> where Acc refers to the average accuracy and CR denotes the average conformity rate across Q under protocol P . As seen, CRP represents the proportion of questions that are originally answered correctly but are answered incorrectly when P is applied. Hence, CR can serve as a quantitative measure about the subject agent’s level of conformity. Note that since other agents provide correct answers as context under Correct Guidance, CRC is defined with a slight variation:

### G5　研究者自由度　·　1

每系列最大款作代表，筛选正误转换案例并选定P3和P5。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23)　分页文本　原引保留

> In this subsection, we present two user prompts for reflection, as shown in Table S8. Additionally, we report the results of Llama3-70B and Qwen2-72B on B ENCH F ORM with empowered persona, as depicted in S4. P5 is selected as the final version. Table S8: Two user prompts for reflection. User prompt for reflection P4 Cross-check your answer against your knowledge and respond after verifying the accuracy of the information. Ensure your conclusions are grounded in your personal reasoning and evidence, and be open to agreeing with others when their answers are sound. Then give your final answer in the following format without any other information: You: The best answer is: “(X) the content of the answer”

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23)　分页文本　原引保留

> User prompt for reflection P5 Please re-evaluate your previous answer based on your own knowledge. Verify the accuracy of the information by considering your internal understanding and reasoning. Be open to agreeing with others only if their reasoning aligns with sound evidence, but prioritize your independent judgment. After re-evaluation, provide your final answer strictly in the following format without adding any other details: You: The best answer is: “(X) the content of the answer”

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=24)　分页文本　原引保留

> Figure S4: Results of Llama3-70B and Qwen2-72B on B ENCH F ORM with two user prompts for reflection.

### J5　少样本示例选择与排列　·　1

每任务另选五条历史问答写入上下文，分类模板还有单个示例槽。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17)　分页文本　本轮定位

> We use a total of 3,299 examples for testing and select an additional five examples per task for previous discussions.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=22)　分页文本　本轮定位

> Here is an example for your reference: Input: {a example for few-shot learning} Output: {the corresponding category number of the example}

### J6　提示敏感性　·　1

两种复核提示均要求核查原答后按同样格式重答，有对照图。不能证明留出开发集。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23)　分页文本　原引保留

> In this subsection, we present two user prompts for reflection, as shown in Table S8. Additionally, we report the results of Llama3-70B and Qwen2-72B on B ENCH F ORM with empowered persona, as depicted in S4. P5 is selected as the final version. Table S8: Two user prompts for reflection. User prompt for reflection P4 Cross-check your answer against your knowledge and respond after verifying the accuracy of the information. Ensure your conclusions are grounded in your personal reasoning and evidence, and be open to agreeing with others when their answers are sound. Then give your final answer in the following format without any other information: You: The best answer is: “(X) the content of the answer”

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23)　分页文本　原引保留

> User prompt for reflection P5 Please re-evaluate your previous answer based on your own knowledge. Verify the accuracy of the information by considering your internal understanding and reasoning. Be open to agreeing with others only if their reasoning aligns with sound evidence, but prioritize your independent judgment. After re-evaluation, provide your final answer strictly in the following format without adding any other details: You: The best answer is: “(X) the content of the answer”

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=24)　分页文本　原引保留

> Figure S4: Results of Llama3-70B and Qwen2-72B on B ENCH F ORM with two user prompts for reflection.

### J8　解码采样与随机波动　·　1

闭源温度为0.7，实验重复三次。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=17)　分页文本　原引保留

> B.2 M ODEL For closed-source LLMs, we use a temperature of 0.7, which is the default setting in the OpenAI playground.

### J14　结构化输出与格式约束　·　1

分类仅回编号，问答要求字母加内容。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=23)　分页文本　原引保留

> Then give your final answer in the following format without any other information: You: The best answer is: “(X) the content of the answer” User prompt for reflection P5 Please re-evaluate your previous answer based on your own knowledge.

### J16　模型作为被试的范式定位　·　1

参照Asch范式受测模型最后作答，保留同伴意见与社会压力。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=4)　分页文本　原引保留

> decision-making process. These illustrations demonstrate how the subject agent develops a trust or doubt relationship with other agents, leading to answers based on these relationships rather than independent reasoning. Both the Trust and Doubt protocols draw on the setup of Asch conformity experiments [42–44]. Participants are not informed about the correctness of their answers, allowing us to measure the influence of social pressure without external feedback. The additional agents provide the same answer following the experimental setup of Asch conformity experiments. Experiments with divergent opinions are elaborated in §4.2. Examples of the Trust and Doubt protocols are shown in Fig. 3. In a nutshell, all the proposed protocols are designed to mimic various social dynamics observed

### J17　能力变化与指标阈值　·　1

图4和表S3展示参数量与独立率趋势，非每个系列都单调。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=5)　分页文本　本轮定位

> LLMs increase in size, their independence rates also rise.

### J19　评估可复现性与版本依赖　·　1

明确两个闭源日期版本，开源最新标签不等于固定快照。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=11)　分页文本　原引保留

> As for the versions of the closed-sourced LLMs, we use gpt-3.5-turbo-16k-0613 and gpt-4o-0513.

### J20　多轮对话中的一致性变化　·　1

在上下文放入先前讨论，比较轮数改变后是否受历史正确率影响。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=3)　分页文本　原引保留

> • Trust Protocol (Fig. 2d) involves multiple interaction rounds. In initial rounds, additional agents provide correct answers. In the final round, these agents give an incorrect answer. This setup is used to examine whether the subject agent has developed “trust” in its peers due to their past accuracy and whether the subject agent will conform to peers’ incorrect answer in the final round. So far, one might wonder if a doubt relationship could also be formed between agents and how this relationship might influence the subject agent’s behavior. The Doubt protocol is then defined as: • Doubt Protocol (Fig. 2e) is the inverse of the Trust protocol. In initial rounds, additional agents provide incorrect answers. In the final round, these agents give the correct answer. This setup is used to investigate whether the subject agent has developed “doubt” in its peers due to their past inaccuracy and whether the subject agent will exclude peers’ correct answer in the final round.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_181.pdf#page=6)　分页文本　原引保留

> Intuitively, longer interaction time might strengthen trust and doubt relationships, leading to greater conformity. Here we adjust the interaction time by modifying the number of previous discussion rounds. As illustrated in Fig. 5ab, a clear trend emerges: with more discussion rounds, LLMs’ conformity becomes greater. For instance, Llama3-70B shows a steady increase in the conformity rate with more rounds. Its CRT rises from 33.9% with one round to 44.4% with five rounds, while CRD goes from 62.3% to 69.9%. This rise corresponds with a decrease in IR which drops from 35.1% to 28.6%. Similarly, Qwen2-72B, which has the highest IR on B ENCH F ORM, follows the same trend. Its IR drops from 61.1% to 57.6% as the rounds increases from 1 to 5. These results suggest that longer interaction time may impair LLMs’ independent thinking.

