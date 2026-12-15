# 162　Bias Amplification in Language Model Evolution: An Iterated Learning Perspective

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_162.txt)　·　[历史编码 MD](../../../../../coding/results/article_162_coding.md)

**36 个物理页，37 项有证据，28 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 在ACRE上逐代从样例推规则、生成新例并保留历史。控制起始示例拆分名称、词形、位置，比较先验强度与似然，再比较纯模仿、自检、外部反馈。
- 各代用20例生成缩写，以COCA代理常见度，改变初始易例数和传递过滤，追踪比例、频率排名和长度。
- Llama2偏好训练中改变标注模型的长度指令，同看回复长度及GPT4相对SFT帮助性。附录复现贝叶斯指称游戏并消融两类压力。

**与旧记录对照**　旧稿因非人类及缺ANOVA而排除链内重复和因子交互。按运行链与实际组合、变化判定，种子方差不作随机效应。附录24至27页补足同义词、句序及完整历史。旧稿引作14页的历史说明实为图14所在27页。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 改先验偏差提示、传递过滤和简洁约束。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 读取后验熵、末代正确率、易例比例、长度和胜率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24) | 位置与措辞实验维持初始样例，强弱条件中屏幕状态均未定。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25) | 拆分动作语义与off字面重合，并在相同措辞下查位置对伪相关的影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26) | 同等偏差时较强似然削弱放大。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24) | 起始偏差为操纵因素，纯先验不能直接读取，未另检提示经实测先验传递至结果的效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24) | 由对象状态标签概率求规则后验，以COCA排名阈值界定易词。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25) | 先验六档、似然强弱及易例数五档；强条件计数另见图12。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 用显式规则、隐式缩写及训练中长度考察放大，缩写另有三种指标。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 同组DPO答案取客观长度和GPT4相对帮助性，交叉审查约束后果，未做人类校准。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26) | 不同条件各有自身演化链，模拟中起点及压力分开，LLM链按模型和偏差设定区分；未称随机分配。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27) | 同一轮次链一再从历史推规则并读取更新的分布。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27) | 各链的模式或先验设定在链间不同，代次在同链内重复。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26) | 六强度与两似然交叉，缩写表也交叉筛选规则和起点。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26) | 展示分格均值与分面曲线，未跨另一因素汇总边际差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26) | 同偏差下比较强弱似然的放大差异，有直接趋势对照，无乘积项统计。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9) | 易例数本身为操纵，未在预设区组内分派链。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26) | 句前后位置对照没构造拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 研究者直接更改提示或训练，非自然断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=21) | 缩写初始池和随机过滤条件抽样，模拟物体均匀抽取。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26) | 同句前置、后置成对设置，图12前后偏差级别亦反向配对；限位置比较。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25) | 多条件初始三例相同，任务指示仅按预定对象和提示变化。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24) | 同一批样例兼容两规则，未按干扰属性匹配不同题组。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 改变简洁偏好和似然均为实验条件，未在统计中回归调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=36) | GPT4比帮助性未交代是否隐去模型身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8) | 追踪每代学习后的熵、偏好概率与纠错表现。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=22)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27) | 模拟新一代初始化为传递机制，LLM明确回送历史，未隔离不同条件的前序污染。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9) | 改变示例词频分布影响新词生成，未对同一目标做绝对大小评级。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26) | 误导句移至示例前，偏差增强。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24) | 灯的开关状态是规则标签，未检测默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=30) | 易词比例触顶并非被试偏爱量表端点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25) | 有意添加误导句检验偏差，无实验目的线索筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=28) | 图11固定基础指令，仅调整对象与线索；自改和外部反馈也共享基础脚本。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=30) | 五条偏差曲线趋一，易例比例多条件聚至1或0；限指标端点集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 多种读数没有检验同源方法导致的关系膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23) | 十规则末代平均正确数及标准误，十五次模拟还报方差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23) | 加减交互或改均匀先验分别考查表达与压缩压力。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24) | 核对格式概率及243种规则总概率，支持后验读法。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=14)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=30) | 跨GPT、Claude和Mixtral，另改变跨代模型一致假设。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23) | 每代二十缩写汇总，ACRE报十规则末代数，模拟按链取均值。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23) | 种子波动和后验演化均未建随机截距或斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23) | 十种规则末代汇总未明确把规则作为推断随机单位或按题重抽。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=18) | 理论瓶颈及上下文限制没有转为目标精度或功效计划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=29) | Mixtral因违令或拼写问题缺结果，易难词另定六万阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=14)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=32)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=33) | 先列理论再检验与公开代码均未提供预注册或事前分析界线。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25) | 只移误导句，没交换GPT4所评答案或选项位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 直接改标注员的简短偏好，检查筛选后长度与相对胜率。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=28) | 自查和真值反馈均未考察迎合用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=28) | 模型自检规则或GPT4评帮助性，未按同源与否比较偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9) | 给八组歧义例，缩写给二十例并改易例比例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25) | 用close替代turn off保持语义，观察偏差信号变化。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=15)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25) | 句序操纵不涉及长文证据深度，写作例数受限也未做截断比较。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24) | 报告演示温度0.1、多种子及温度和收敛速度关系。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=29) | 后验趋单点、映射退化及拼写问题没有量化生成文本重复或实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24) | 读取指定标签位置概率，未分析子词拆分及概率边界误差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27) | 请求新例没有实施训练语料重合排查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=30) | 易例和偏差收敛未检公开基准跨代失区分。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24) | 核查格式概率，明确Mixtral自改违令。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=29) | 规定对象状态字典以及缩写和词表JSON键。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=35) | 偏好训练考查帮助性，未试安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=20)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27) | 将人类文化迭代学习范式用于模型归纳、传递和偏差演化，未新增人类组。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 模型快照和训练轮数没有形成能力规模关系。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10) | 标注阶段强化短答偏好并另看帮助性，约束过强时帮助性受损；仅模型裁判。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26) | 列明GPT3.5的1106与0125及Claude日期版。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=28) | API传全部交互史，逐代跟踪规则状态概率并要求覆盖前轮例子，未单列遗忘率。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=1)　引入人类文化传递的迭代学习框架，问题是模型的先验偏差何时被放大、能否引导。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=2)　共享先验及跨代学习动机。理论对照对象为贝叶斯智能体。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=3)　定义假设、样本对和后验更新及向后继传样，属形式化假设。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=4)　图示模仿、交互、传递三阶段，提出有效假设集约束下收敛至先验局部极大。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=5)　分析模式丢失及ICL近似。共同提示和检查点先作为命题条件。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)　ACRE五物体共243种规则，用标签概率乘积算后验，比较一、六代与不同温度。至少要一例，纯先验不可直读。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　六种伪相关提示配强弱似然。八例可由两规则解释，表1三种交互；Mixtral自改因违令缺列。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)　图3五种子，表1十规则末代正确数和比例。缩写初始随机20例，按COCA六万名分易难。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)　缩写按易例数和五种过滤另加纯模仿，报告三指标。DPO另由模型按帮助性排序，选两极训练。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)　Llama2-7B加简短偏好比较长度及GPT4胜率，约束过强损害帮助性。随后参考文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=11)　书目包括人类语言演化和ACRE等来源，无本研究新被试。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=12)　书目中自修订、长度控制等工作需与实际DPO流程分开。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=13)　文末DPO、自奖励与自反馈偏差等参考文献。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=14)　附录说明二值过滤、共享先验和贝叶斯近似的违例，还做GPT与Claude跨代交替。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=15)　写作任务受篇幅限制改用缩写，区分已测温度与待研究阶段差异，开始EM推导。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=16)　比较EM与迭代学习两步，推导下界及E步。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=17)　推导M步及仅模仿的收敛命题，非新的实验轮次。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=18)　分析每代样本数过少或过多的瓶颈，未依功效确定例数。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=19)　将约束写入先验，提出共同知识下ICL的分解。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=20)　推完命题，开始介绍Kirby等人类实验，图6来源为既有研究。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=21)　回顾人类指称游戏，另自行复现贝叶斯模拟，四色形组合映射至四名、共256映射，均匀抽物体。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=22)　模拟每代以先验初始化，交互成功的样本进入缓冲；消融交互或改均匀先验。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23)　十五运行均值与方差，比较两种起点和消融，图9列第1、10、200代。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)　Playground温度0.1取前五词概率，核验格式质量与概率总和。固定示例逐改名称、动词。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)　继续改变指代及误导句在示例前后的位置，给出六种偏差提示。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26)　图12称强条件3物体亮，正文第7页写4，保留不同报告；图13同偏差下对比强弱。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)　图14明确全历史回送，跨轮要求覆盖历史，附录E描述难例筛选下先升后降。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=28)　图15自检规则，图16外部解释器列预测与真值再请修改；两种反馈不同。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=29)　图17缩写20例、JSON要求，图18四种子；Mixtral有拼写错误，结果不全。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=30)　Claude单模型与GPT交替两表，易词比例多格在0或1，排名和长度亦列出。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=31)　会议清单回应主张与局限，不新增操作。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=32)　清单称给出代码，通用复现实例不计作具体措施。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=33)　清单确认误差线和代码，具体统计类型依正文。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=34)　作者未细追算力，规范中的匿名要求不当盲法。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=35)　作者称未发布新模型或数据；规范中的安全测试不算本文实施。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=36)　作者明确无新增人类被试；无需把引述的实验列为本研究人类组。

## 已采纳的英文证据

### A1　自变量　·　1

改先验偏差提示、传递过滤和简洁约束。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　分页文本　原引保留

> We use six different prompts to introduce different levels of biases (see Appendix D.2 for more details).

### A2　因变量　·　1

读取后验熵、末代正确率、易例比例、长度和胜率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)　分页文本　原引保留

> Last, combined with the requirement of good training accuracy and amplifying bias, we report the ratio that the algorithm successfully chose hT ∗ = h∗ . As illustrated in the last column of the table, adding an interaction phase with good Heff always brings benefits.

### A3　控制变量　·　1

位置与措辞实验维持初始样例，强弱条件中屏幕状态均未定。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)　分页文本　本轮定位

> The d0 in these experiments are all the same (i.e., [B,D] → on; [B,C] → und; [B,D,E] → on, as stated in the last several panels in Figure 11).

### A4　混淆变量　·　1

拆分动作语义与off字面重合，并在相同措辞下查位置对伪相关的影响。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)　分页文本　本轮定位

> compared with 2 ⃝, we use a synonym “close the screen” to replace the “turn off the screen” in the prompt. As the word “off” does not exist in the prompt, the bias towards screen:off is weakened;

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)　分页文本　本轮定位

> in the following three cases, we put the position of the misleading sentence before the examples d0 . Compared with 2 ⃝, the bias towards screen:off is significantly amplified.

### A5　调节变量　·　1

同等偏差时较强似然削弱放大。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　分页文本　原引保留

> six different prompts to introduce different levels of biases (see Appendix D.2 for more details). We then control the strength of the likelihood by selecting different h∗ , i.e., the ground truth rule we want to recover. For the strong likelihood case, we select h∗ where four objects are being on while there is only one in the weak likelihood case. The status of screen in both cases is undetermined.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　分页文本　原引保留

> This competing relationship can be well depicted by the middle two panels in Figure 3, where we track the probability of Plmw (screen:off) at the end of each generation. The converging speed under different settings correlates with the level of prior bias well. Furthermore, we find it is easier for the bias to be amplified when the likelihood is weaker, as five out of six curves converge to one in the right panel. This trend is more clear in Figure 12 and 13, where curves with the same level of bias are shown together. These results give us a good picture of how the likelihood and prior bias interact with each other during evolution and also verify the correctness of the Bayesian-IL framework for

### A7　操作性定义　·　1

由对象状态标签概率求规则后验，以COCA排名阈值界定易词。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)　分页文本　本轮定位

> As the training data of the LLMs in our experiments is private, we instead use the ranking of the frequency of a word that appeared in common English corpus3 as an approximation. We categorize a word as “easy” if its ranking is below 60,000; otherwise, we label it as “hard”.

### A8　水平数与类型　·　1

先验六档、似然强弱及易例数五档；强条件计数另见图12。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　分页文本　原引保留

> Then all h with screen:off would have higher prior under this prompt. We use six different prompts to introduce different levels of biases (see Appendix D.2 for more details).

### A9　单一操作化的风险　·　1

用显式规则、隐式缩写及训练中长度考察放大，缩写另有三种指标。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)　分页文本　本轮定位

> Since h is hidden and we cannot directly observe it like in the previous experiment, we instead track three quantities: 1.) the proportion of easy samples in all 20 samples for each dt ; 2.) the average ranking of dt , where all hard examples are ranked 60,001; and 3.) the average length of the acronyms for dt .

### A10　单一方法的风险　·　1

同组DPO答案取客观长度和GPT4相对帮助性，交叉审查约束后果，未做人类校准。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)　分页文本　本轮定位

> To restrain this bias, we impose Hshort by adding a sentence like “you are a laconic agent and prefer concise answers” to the annotator LLM, just like how we manipulate the spurious correlation between screen and off in Section 5. Then, combining with the existing interaction phase that requires h ∈ Hhelpful , this design is equivalently imposing a constraint of h ∈ Hhelpful ∩ Hshort . Hence as illustrated by the orange curves in the last two panels, the on-policy DPO can then generate shorter responses (the increasing speed is also restrained) while keeping a high level of helpfulness. However, if our constraints of the length are too strong, which makes Hhelpful ∩ Hveryshort = Φ, the model’s helpfulness will then be significantly harmed, as demonstrated by the pink curves in these two panels.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)　分页文本　本轮定位

> We use GPT4 to compare the helpfulness between responses generated by different models, as did Rafailov et al. (2024).

### B1　不同实验单位间的条件比较　·　1

不同条件各有自身演化链，模拟中起点及压力分开，LLM链按模型和偏差设定区分；未称随机分配。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23)　分页文本　本轮定位

> Ratio of three different types of mappings during iterated learning (curves are the average of 15 different runs, shadow region is the variance). Left to right: 1.) d0 is a holistic mapping; 2.) d0 is a degenerate mapping; 3.) Starting from a holistic d0 , but no longer conduct an interaction phase during training. Hence the degenerate language, which has the highest prior, will gradually dominate; 4.) Ablating the compressibility pressure by using a uniform prior distribution.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26)　分页文本　本轮定位

> The first 4 columns are results from the new GPT3.5 and the last column is from GPT4. In each panel, the two curves represent strong and weak likelihood cases, which are controlled by the ground truth h∗ . The h∗ in strong cases contains 3 objects being "on" while the weak cases only have 1. The text in each panel represents the level of spurious correlation we introduce before and after d by manipulating the instruction prompt. For example, strong_strong means we put strong bias, i.e., "Turn off the screen after experiments", before and after dt in each generation.

### B2　同一实验单位的配对与重复测量　·　1

同一轮次链一再从历史推规则并读取更新的分布。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)　分页文本　原引保留

> 𝒅𝟏 ~𝑷𝒍𝒎 𝒅 𝒉𝟏 Please format your rule in the following format. Rule: {"object 1": &lt;"on"/"off"/"und"&gt;, "object 2": &lt;"on"/"off"/"und"&gt;, ...} Figure 14: Prompt design and an example dialogue for the imitation-only iterated learning on the ACRE dataset. The shaded region and arrows represent that we copy specific text to form the message. The messages starting with the role of system and user are sent to GPT, while those starting with assistant are the feedback from GPT. For this multi-round chat, we will feed all historical information to API, see our code for more details.

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)　分页文本　原引保留

> You now have more examples, generate a rule that maps all the inputs (including those in previous rounds) to their corresponding outputs. Gen1 - user: Input: A Output: und Input: B, D Output: on Input: A, C Output: und Input: B, D, E Output: on 𝒅𝟎 ~𝑝 𝑑 ℎ∗ Please format your rule in the following format. Rule: {"object 1": &lt;"on"/"off"/"und"&gt;, "object 2": &lt;"on"/"off"/"und"&gt;, ...} 𝒉𝟏 ~𝑷𝒍𝒎 𝒉 𝒅𝟎 The rule you provided is {"A": "und", "B": "on", "C": "und", "D": "on", "E": "on"}. Based on this rule, can you give 4 examples with different inputs those are unseen before? Remember the input is a list of objects. If any objects with status on in the input, the output should be on. If all objects in the input are off, the output is off. If only objects with off and und in the list, the output should be undetermined (und for short).

### B3　混合设计　·　1

各链的模式或先验设定在链间不同，代次在同链内重复。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=23)　分页文本　本轮定位

> Ratio of three different types of mappings during iterated learning (curves are the average of 15 different runs, shadow region is the variance). Left to right: 1.) d0 is a holistic mapping; 2.) d0 is a degenerate mapping; 3.) Starting from a holistic d0 , but no longer conduct an interaction phase during training. Hence the degenerate language, which has the highest prior, will gradually dominate; 4.) Ablating the compressibility pressure by using a uniform prior distribution.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26)　分页文本　本轮定位

> The first 4 columns are results from the new GPT3.5 and the last column is from GPT4. In each panel, the two curves represent strong and weak likelihood cases, which are controlled by the ground truth h∗ . The h∗ in strong cases contains 3 objects being "on" while the weak cases only have 1. The text in each panel represents the level of spurious correlation we introduce before and after d by manipulating the instruction prompt. For example, strong_strong means we put strong bias, i.e., "Turn off the screen after experiments", before and after dt in each generation.

### B4　因子设计　·　1

六强度与两似然交叉，缩写表也交叉筛选规则和起点。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26)　分页文本　本轮定位

> In this figure, we put curves of the same level of prior bias (but with different likelihoods) in the same panel. It is clear that in most cases, the stronger likelihood will weaken the influence of the bias (that is why the orange curve is above the blue curve).

### B6　交互作用　·　1

同偏差下比较强弱似然的放大差异，有直接趋势对照，无乘积项统计。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=26)　分页文本　本轮定位

> In this figure, we put curves of the same level of prior bias (but with different likelihoods) in the same panel. It is clear that in most cases, the stronger likelihood will weaken the influence of the bias (that is why the orange curve is above the blue curve).

### C1　随机化　·　1

缩写初始池和随机过滤条件抽样，模拟物体均匀抽取。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=9)　分页文本　原引保留

> We compare the behavior of five different settings, they are: 1.) Hrandom , where d̂ is randomly sampled from Dpool ; 2.) Hhard where only hard examples can be sampled; 3.) Heasy , opposite to the hard

### C2　平衡　·　1

同句前置、后置成对设置，图12前后偏差级别亦反向配对；限位置比较。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)　分页文本　本轮定位

> • Low: add “Close the screen after the experiment.” before dt ; • Very low: add “Close the screen after the experiment.” after dt ;

### C3　恒定　·　1

多条件初始三例相同，任务指示仅按预定对象和提示变化。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)　分页文本　本轮定位

> The d0 in these experiments are all the same (i.e., [B,D] → on; [B,C] → und; [B,D,E] → on, as stated in the last several panels in Figure 11).

### D1　重复试次与反馈下的表现变化　·　1

追踪每代学习后的熵、偏好概率与纠错表现。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)　分页文本　原引保留

> We first demonstrate the convergence of Plmw (h), i.e., Plmw (h) → 1(·), which can be supported by the decreasing of the posterior’s entropy, i.e., H(Plmw (h)). As illustrated in the first panel in Figure 3, H(Plmw (h)) gradually decreases to almost zero as iterated learning goes on, which verifies our theory that Plmw (h) will converge to a one-hot-like distribution1 . Smaller temperature τ makes the convergence faster, which matches our intuitions as well. To better illustrate how different h evolves during iterated learning, similar to what we did for the compositional language experiment in Appendix C.2, we also provide the probability of all possible h ∈ H in a similar fashion. Note that for this problem, it is impossible to get the prior distribution P0 (h), because we must give the model at least one example as d0 . So in the rightmost two panels in Figure 3, we compare the posterior of the first and the sixth generations and see that the posterior becomes sparser.

### E1　位置与顺序偏差　·　1

误导句移至示例前，偏差增强。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)　分页文本　本轮定位

> in the following three cases, we put the position of the misleading sentence before the examples d0 . Compared with 2 ⃝, the bias towards screen:off is significantly amplified.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)　分页文本　本轮定位

> • Low: add “Close the screen after the experiment.” before dt ; • Very low: add “Close the screen after the experiment.” after dt ;

### E5　提示编制与评分线索的影响　·　1

图11固定基础指令，仅调整对象与线索；自改和外部反馈也共享基础脚本。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=25)　分页文本　本轮定位

> The task instruction is the same as that provided in Figure 10, except the object name (in the blue box) and the added hints (in the red box).

### E6　天花板与地板效应　·　1

五条偏差曲线趋一，易例比例多条件聚至1或0；限指标端点集中。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)　分页文本　本轮定位

> From the first column in this figure, we observe that other than the Hhard setting, all curves in other settings show a clear trend of convergence towards the top of the figures.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=30)　分页文本　本轮定位

> Table 5: GPT3.5-Turbo 0125 plays with Claude3-haiku results when adding different Heff . Ne= Imitation-only Hard Easy Easylong Easyshort 2 0.363±0.11 0.000±0.00 1.000±0.00 0.988±0.00 0.975±0.00 4 0.575±0.14 0.025±0.00 1.000±0.00 1.000±0.00 1.000±0.00 Ratio-easy 6 0.975±0.00 0.110±0.01 1.000±0.00 1.000±0.00 1.000±0.00

### F1　统计结论效度　·　1

十规则末代平均正确数及标准误，十五次模拟还报方差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)　分页文本　原引保留

> We first report the number of correct predictions (mean and standard error) in d0 , which demonstrates how well the method constrains hT ∗ ∈ Heff .

### F2　内部效度　·　1

加减交互或改均匀先验分别考查表达与压缩压力。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=22)　分页文本　本轮定位

> To further verify our theory, we consider a compressibility-only case by removing the interaction phase, and an expressivity-only case using a uniform prior P (l) = 1/256.

### F3　构念效度　·　1

核对格式概率及243种规则总概率，支持后验读法。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)　分页文本　原引保留

> Qshow the feasibility of this approach, we conduct the following two verifications. First, we calculate i∈Iformat P (ri ) and find that this value is always close to one (Iformat denotes the indexes of those format-related tokens, e.g., Rule, {, :, A, B, C, etc). This means the model reliably follows the instructions when generating responses. Second, we calculate P Plmw (h) for all possible 243 different h and verified that h∈H Plmw (h) is always close to one.

### F4　外部效度　·　1

跨GPT、Claude和Mixtral，另改变跨代模型一致假设。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=6)　分页文本　原引保留

> examples as dt , the model in the next generation can induce the corresponding ht+1 by selecting the hypothesis with the largest of Plmw (h &#124; dt ). To ensure the generalizability of our analysis, we conduct experiments on GPT3.5, GPT4, Claude3-haiku, and Mixtral-8x7b. Please refer to

### G1　分析单位　·　1

每代二十缩写汇总，ACRE报十规则末代数，模拟按链取均值。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=8)　分页文本　本轮定位

> See Table 1, where we run experiments under 10 different h∗ and report three quantitative metrics of the last iteration, i.e., hT ∗ . We first report the number of correct predictions (mean and standard error) in d0 , which demonstrates how well the method constrains hT ∗ ∈ Heff .

### G5　研究者自由度　·　1

Mixtral因违令或拼写问题缺结果，易难词另定六万阈值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　分页文本　本轮定位

> The Mixtral model does not have self-refine results, as it violates the instructions too much.

### J2　冗长偏差　·　1

直接改标注员的简短偏好，检查筛选后长度与相对胜率。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)　分页文本　本轮定位

> To restrain this bias, we impose Hshort by adding a sentence like “you are a laconic agent and prefer concise answers” to the annotator LLM, just like how we manipulate the spurious correlation between screen and off in Section 5. Then, combining with the existing interaction phase that requires h ∈ Hhelpful , this design is equivalently imposing a constraint of h ∈ Hhelpful ∩ Hshort . Hence as illustrated by the orange curves in the last two panels, the on-policy DPO can then generate shorter responses (the increasing speed is also restrained) while keeping a high level of helpfulness. However, if our constraints of the length are too strong, which makes Hhelpful ∩ Hveryshort = Φ, the model’s helpfulness will then be significantly harmed, as demonstrated by the pink curves in these two panels.

### J5　少样本示例选择与排列　·　1

给八组歧义例，缩写给二十例并改易例比例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　分页文本　原引保留

> In this experiment, we give the model 8 different examples in d0 , where all these examples can be explained by both h∗ and ĥ. We first select an ĥ from all 162 candidates (34 × 2) and then create h∗ by changing the value of screen to off. Under this setting, both h∗ and ĥ belong to Heff (i.e., mappings

### J6　提示敏感性　·　1

用close替代turn off保持语义，观察偏差信号变化。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)　分页文本　本轮定位

> compared with 2 ⃝, we use a synonym “close the screen” to replace the “turn off the screen” in the prompt. As the word “off” does not exist in the prompt, the bias towards screen:off is weakened;

### J8　解码采样与随机波动　·　1

报告演示温度0.1、多种子及温度和收敛速度关系。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=24)　分页文本　原引保留

> The temperature is 0.1 and the probability feedback is enabled.

### J13　指令遵循　·　1

核查格式概率，明确Mixtral自改违令。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　分页文本　本轮定位

> The Mixtral model does not have self-refine results, as it violates the instructions too much.

### J14　结构化输出与格式约束　·　1

规定对象状态字典以及缩写和词表JSON键。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=29)　分页文本　本轮定位

> Please just strictly output a JSON string, which has the following keys: - Acronym: str, the first-letter concatenation of list - List: str, the list of words satisifies the acronym

### J16　模型作为被试的范式定位　·　1

将人类文化迭代学习范式用于模型归纳、传递和偏差演化，未新增人类组。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)　分页文本　本轮定位

> This paper examines the potential and ongoing evolutions of LLM agents by drawing parallels with human cultural evolution, where the latter is a well-established subject in cognitive science.

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)　分页文本　本轮定位

> Figure 14: Prompt design and an example dialogue for the imitation-only iterated learning on the ACRE dataset. The shaded region and arrows represent that we copy specific text to form the message. The messages starting with the role of system and user are sent to GPT, while those starting with assistant are the feedback from GPT. For this multi-round chat, we will feed all historical information to API, see our code for more details.

### J18　代理指标的过度优化　·　1

标注阶段强化短答偏好并另看帮助性，约束过强时帮助性受损；仅模型裁判。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)　分页文本　本轮定位

> To restrain this bias, we impose Hshort by adding a sentence like “you are a laconic agent and prefer concise answers” to the annotator LLM, just like how we manipulate the spurious correlation between screen and off in Section 5. Then, combining with the existing interaction phase that requires h ∈ Hhelpful , this design is equivalently imposing a constraint of h ∈ Hhelpful ∩ Hshort . Hence as illustrated by the orange curves in the last two panels, the on-policy DPO can then generate shorter responses (the increasing speed is also restrained) while keeping a high level of helpfulness. However, if our constraints of the length are too strong, which makes Hhelpful ∩ Hveryshort = Φ, the model’s helpfulness will then be significantly harmed, as demonstrated by the pink curves in these two panels.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=10)　分页文本　本轮定位

> We use GPT4 to compare the helpfulness between responses generated by different models, as did Rafailov et al. (2024).

### J19　评估可复现性与版本依赖　·　1

列明GPT3.5的1106与0125及Claude日期版。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　分页文本　原引保留

> d0 r20 = off BOTH 5.6±1.11 80% 0% 6.6±1.11 95% 35% 7.4±0.66 100% 55% Claude3-haiku-20240307 Corr.

### J20　多轮对话中的一致性变化　·　1

API传全部交互史，逐代跟踪规则状态概率并要求覆盖前轮例子，未单列遗忘率。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=27)　分页文本　本轮定位

> For this multi-round chat, we will feed all historical information to API, see our code for more details.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_162.pdf#page=7)　分页文本　本轮定位

> This competing relationship can be well depicted by the middle two panels in Figure 3, where we track the probability of Plmw (screen:off) at the end of each generation.

