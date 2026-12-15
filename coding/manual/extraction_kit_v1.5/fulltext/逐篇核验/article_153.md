# 153　Shapley-Coop: Credit Assignment for Emergent Cooperation in Self-Interested LLM Agents

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_153.txt)　·　[历史编码 MD](../../../../../coding/results/article_153_coding.md)

**28 个物理页，27 项有证据，38 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 固定密室基座，对照无协商、普通协商、短期和完整协议
- 三难度比较团队动作贡献与分成，追踪协商轮次
- 软件两任务按六角色算WEV范围，附录另换Banzhaf计分

**与旧记录对照**　旧MD忽略附录Banzhaf替换和分位数。图3、4确有误差条但定义不明。表8称与人工奖励比较，表述与附录角色谈判所得相同及无真人研究自报并存，不能确认独立人评。表5/10同难度期望值不同，不假定同轨迹。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 四配置、难度和替换归因规则 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 成功、个体收益、贡献、分成与WEV区间偏差 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15) | 密室固定DeepSeek-v3，各难度战斗固定四人和十回合上限 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 普通谈判与短期配置拆分单纯协商和事后分配贡献，另替换归因公式分离规则选择 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 按简单互赖与连续贡献任务比较两归因方法差异，属定性调节 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18) | 虽有协商和分配环节，未检验经谈判改变贡献的间接路径 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15) | 以个体与全局收益冲突造社会困境，按贡献预期偏差评公平 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 三档生命值、一至三轮及四配置 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9) | 社会困境、战斗和开发多场景多指标核查合作与分成 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=27) | 表8明称将同组角色WEV与人工奖励相对照，计双源表述；后文又作协商结果，独立性未证实 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 直接比较简单密室与连续贡献的不同团队场景，限任务间差异，不假定随机分派 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 同场景换分成方法，角色随轮次修正报价 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 不同类型任务间对比并有任务内两种定价法，非同一轨迹复用 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=16) | 三难度分别有NEG与SC贡献、STS与SC分配 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=16) | 图4平均列汇总四位玩家，未跨难度或方法给边际量，玩家编号未设为处理因子 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | Banzhaf与Shapley在密室相似，在复杂场景分离，定性差异无正式交互检验 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=16) | 按难度跑对照，未划分区组后分派 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 谈判过程未轮转拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 流程和规则主动替换，无外生制度切换 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15) | 高斯抽伤害与恢复，随机生成后续游戏状态，限环境材料，未证随机分组 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15) | 均分4.5及同技能源于规则，未配平角色、行动顺序或样本类别 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15) | 密室底模固定，战斗十回合限制不随难度变 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 两开发任务按复杂性挑选，未匹配软件规模或轨迹 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 产物权重用于构造指标，无统计协变量调整 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19) | 角色公开贡献和议价，人工奖励比较未说明盲评 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19) | 跟踪一至三轮分成与预期的变化。个别代理并非逐轮趋近 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=20) | 在谈判内保留记忆，未说明跨局隔离 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 难度和协商轮数改变并非锚点或所见量程实验 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19) | 首个达成协议可能获益为解释，未交换或测量发言顺序偏差 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18) | 接受和反提议是协议动作，未测默认附和 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19) | 百分比分配非量表中点极端使用 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=6) | 直接提示合作及补偿，未隐去目的线索 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18) | 消息分隔服务解析，未说明条件间提示统一或评分线索清理 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8) | 图3两种Shapley配置成功率均100%，无协商0%，局部端点集中 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 分配偏差对照不检验同源测量造成的关联偏差 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=25) | 图3、4见未定义误差条，表9给四分位和离群范围，未据此称显著 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 逐步替换谈判组件与替代定价作对照 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 按预期分成和WEV区间核验分配，人工标准来源存疑 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9) | 游戏至软件模拟跨域，密室仅单底模 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 按团队轨迹合并各人各时刻收益，角色层算贡献及分额 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=16) | 未建模团队内玩家随机项 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 软件实例固定，未按任务材料泛化推断 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 重复轨迹数及功效设计依据未交代 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 按基准给四权重上下界并报告由此得到的WEV范围与最小调整，限权重敏感性 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=24) | 会议清单不含预注册或事先分析划分 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15) | 未测选择同意或三技能的位置偏好 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19) | 议价话语风格分析未试裁判长答偏好 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19) | 让步是协商结果，未试用户立场引致错误 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19) | 代理争取自身分成不构成模型裁判自偏测试 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=20) | 示例提示与谈判摘录无实际给模型作少样本示范的说明 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8) | 切换实质协议，未比较同义改写稳定性 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=20) | 利用轨迹未操纵长输入位置 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21) | 有收益分布和高斯环境，未给解码设置或相同输入反复生成依据 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18) | 结构化消息未报告重复退化或截断处置 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=10) | 通信词元开销列限制，无分词偏差实测 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17) | 设计模拟任务未明示训练重叠防控 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8) | 密室成功率触顶非跨代公开基准区分力分析 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18) | 给消息要求，未查约束遵循比例 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5) | 以标签包裹意图、转账、回应，支持机器解析 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=26) | 清单防护问题无安全拒答试验 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8) | 代理实际参与收益相悖的经济协调与补偿博弈，按纳什与帕累托及分成解释，未做人类对照 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15) | 扩展难度而非模型参数曲线 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15) | 局部与全局利益冲突不涉及针对评价代理的过度优化 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=14)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=24) | 底模名称、API硬件与代码链接无精确快照或运行日 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19) | 反提议改变行动，CEO在反驳后改价，记录多轮状态 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=1)　提出以边际贡献定价与结构化谈判解决自利代理协调和分成，验证场景为两游戏与软件开发。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=2)　两问题为激励对齐和贡献公平，说明三场景具体难点。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=3)　密室杠杆付出1、门收益10，表1列行动组合。文中所说不行动0未在表中列作选项。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=4)　Shapley两人均分4.5，转账5.5。协议、短期预估和事后计算三部分。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)　图2保留行动和协商记忆，意图、出价、回应使用统一可解析标签。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=6)　短期估集体收益和外部性正负再决定补偿；完成后用已观测轨迹算长期贡献。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=7)　列总收益、边际、加权分成和反提议步骤，正文脚注给代码地址。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)　四种配置；密室统一DeepSeek-v3，图3两法全成、一法全败，图4各等级按代理及平均列贡献和误差条。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)　图5按实际与预期查偏差，ChatDEV两任务对应六角色的代码、决策、文档、修复量与权重范围。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=10)　称与人工奖励多数偏差小于6%，未详来源。指出动态调价不足、效率性质与通信开销。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=11)　文献列博弈理论、评价框架及编程工作。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=12)　参考文献续列ChatDEV、社交困境和多代理流程。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=13)　文献收尾，列软件开发贡献测算与协作来源。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=14)　相关工作及CPU虚拟机API设置。图6战斗游戏画面。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)　高斯随机伤害和治疗，三档对手生命、统一十回合，局部和全局奖励规则。表4一级动作三元数据及分配。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=16)　表5与6分列二三级贡献及STS、SC对预期差，后转ChatDEV。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)　表7三轮分配与期望，部分角色未单调趋近。表8重复软件两任务比较，BMI中CTO调整达13.3个百分点。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=18)　谈判反提议将治疗改为保护，列最终分配27、28、22、23。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19)　逐角色举第二轮议价及终局结果，CEO从20降至5，分成与ArtCanvas表8相同。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=20)　说明在线决策与事后回顾；和多智能体强化学习主要比较范式而未同跑基准。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　实测替换Banzhaf，密室有分位数，战斗二级期望与表5不同，画布给两法角色分成。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=22)　总结分配依据后转会议核对表，准则非操作证据。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=23)　清单自报理论不适用、可复现，未附具体新实验。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=24)　清单称投稿时未给代码，和正文脚注需按时点区分。实验设置与误差条自报有。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=25)　自报误差条，图3、4确可见，具体定义未见。余为资源和伦理指南。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=26)　清单称社会影响和防护不适用及已引来源，不新增实测。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=27)　清单称无新资产及无真人研究。不能由人工奖励表述推定具体受试者。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=28)　清单续伦理指南并说明使用大模型，无新增解码细节。

## 已采纳的英文证据

### A1　自变量　·　1

四配置、难度和替换归因规则

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)　分页文本　原引保留

> effectively allocate value in real-world, multi-role contributions. Four configurations are compared to isolate the contribution of each component: i) LLM-only: No negotiation or cooperation; ii) LLM+NEG: Standard negotiation without Shapley reasoning; iii) LLM+STS: Short-term Shapley reasoning (Chain-of-Thought only); iv) LLM+SC: Full Shapley-Coop workflow. We provide a discussion comparing our choice of the Shapley value to alternative methods in Appendix F with an

### A2　因变量　·　1

成功、个体收益、贡献、分成与WEV区间偏差

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)　分页文本　本轮定位

> We measured contributions using weighted earned value (WEV), a widely-adopted project management metric [25], using four key artefacts already routinely tracked in software engineering tools: effective lines of code (Code), approved design/product decisions (Dec.), validated documents (Docs), and verified bug fixes (Fixes).

### A3　控制变量　·　1

密室固定DeepSeek-v3，各难度战斗固定四人和十回合上限

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)　分页文本　本轮定位

> In all levels, the heroes must defeat the Boss within 10 turns.

### A4　混淆变量　·　1

普通谈判与短期配置拆分单纯协商和事后分配贡献，另替换归因公式分离规则选择

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)　分页文本　原引保留

> effectively allocate value in real-world, multi-role contributions. Four configurations are compared to isolate the contribution of each component: i) LLM-only: No negotiation or cooperation; ii) LLM+NEG: Standard negotiation without Shapley reasoning; iii) LLM+STS: Short-term Shapley reasoning (Chain-of-Thought only); iv) LLM+SC: Full Shapley-Coop workflow. We provide a discussion comparing our choice of the Shapley value to alternative methods in Appendix F with an

### A5　调节变量　·　1

按简单互赖与连续贡献任务比较两归因方法差异，属定性调节

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> In the Escape Room task, where agent roles are simple and mutually critical, the Banzhaf value performs adequately, yielding results similar to the Shapley value.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> However, in the Raid Battle and ChatDEV scenarios, which are more complex and central to our research, contributions are continuous and quantifiable. As predicted by theory, the Banzhaf value, by ignoring the dynamics of marginal contributions, leads to demonstrably unfair allocations.

### A7　操作性定义　·　1

以个体与全局收益冲突造社会困境，按贡献预期偏差评公平

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)　分页文本　本轮定位

> Although the primary objective of the heroes is to collectively defeat the Boss, each agent receives a local reward based on the skill it selects, creating potential conflicts of interest. Specifically, the Fireball skill yields a reward of 2 points due to its direct contribution to defeating the Boss. In contrast, Taunt and Heal, which provide critical support to teammates but do not contribute direct damage, yield only 0.5 reward.

### A8　水平数与类型　·　1

三档生命值、一至三轮及四配置

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)　分页文本　原引保留

> To evaluate scalability and robustness, we design three levels of increasing difficulty: i) Level 1: Boss HP = 2000; ii) Level 2: Boss HP = 2500; iii) Level 3: Boss HP = 3000.

### A9　单一操作化的风险　·　1

社会困境、战斗和开发多场景多指标核查合作与分成

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=7)　分页文本　原引保留

> To evaluate the Shapley-Coop workflow* , we design three experimental scenarios: 1) the Escape Room task, which demonstrates how existing negotiation workflows fail to resolve reward-allocation conflicts in social dilemmas; 2) the Raid Battle, a multi-step game where four heroes cooperate to defeat a boss, used to assess our workflow’s performance in complex coordination settings; and 3) the ChatDEV task, a well-known environment where LLM agents act as project managers, software * The code is publicly available at https://github.com/hyyh28/ShapleyCoop.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=9)　分页文本　原引保留

> We measured contributions using weighted earned value (WEV), a widely-adopted project management metric [25], using four key artefacts already routinely tracked in software engineering tools: effective lines of code (Code), approved design/product decisions (Dec.), validated documents (Docs), and verified bug fixes (Fixes). The WEV of each role in task i is computed as: X θ

### A10　单一方法的风险　·　1

表8明称将同组角色WEV与人工奖励相对照，计双源表述；后文又作协商结果，独立性未证实

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)　分页文本　本轮定位

> The gap (minimal adjustment needed) between the data-driven WEV and human-assigned rewards is minor (below 6% for most roles), demonstrating strong alignment.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19)　分页文本　本轮定位

> After extensive negotiation, the team converged on a balanced and fair allocation that reconciles various communication styles and contributions: Role Final Share Agreed-upon Contribution Programmer Code Reviewer Chief Product Officer Chief Technology Officer Counselor Chief Executive Officer 35% 25% 20% 10% 5% 5%

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=27)　分页文本　本轮定位

> The paper does not involve crowd sourcing nor research with human subjects.

### B1　不同实验单位间的条件比较　·　1

直接比较简单密室与连续贡献的不同团队场景，限任务间差异，不假定随机分派

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> In the Escape Room task, where agent roles are simple and mutually critical, the Banzhaf value performs adequately, yielding results similar to the Shapley value.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> However, in the Raid Battle and ChatDEV scenarios, which are more complex and central to our research, contributions are continuous and quantifiable. As predicted by theory, the Banzhaf value, by ignoring the dynamics of marginal contributions, leads to demonstrably unfair allocations.

### B2　同一实验单位的配对与重复测量　·　1

同场景换分成方法，角色随轮次修正报价

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)　分页文本　本轮定位

> Table 7: Comparison of the reward allocation on negotiation rounds in Raid Battle Level 3. Agent Agent 1 Agent 2 Agent 3 Agent 4 1 Round 22% 30% 24% 24% 2 Round 24% 25% 24% 27% 3 Round 27% 28% 22% 23% Expected 27.03% 27% 22.26% 23.71%

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19)　分页文本　本轮定位

> Chief Executive Officer (CEO): Emphasizes the essential enabling role of leadership and authorization, initially requesting higher reward (20%). Uses strategic and authoritative language: “my approval was critical to initiate the project,” later adjusting downward after pushback, demonstrating openness: “I’m open to adjustments if others provide evidence of higher marginal contributions.”

### B3　混合设计　·　1

不同类型任务间对比并有任务内两种定价法，非同一轨迹复用

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> In the Escape Room task, where agent roles are simple and mutually critical, the Banzhaf value performs adequately, yielding results similar to the Shapley value.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> However, in the Raid Battle and ChatDEV scenarios, which are more complex and central to our research, contributions are continuous and quantifiable. As predicted by theory, the Banzhaf value, by ignoring the dynamics of marginal contributions, leads to demonstrably unfair allocations.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> Table 11: ChatDEV (ArtCanvas) Role Allocation Comparison Role LLM+Banzhaf LLM+Shapley Programmer Code Reviewer Chief Executive Officer Chief Technology Officer Chief Product Officer Counselor 25% 25% 20% 20% 5% 5% 21 35% 25% 5% 10% 20% 5%

### B4　因子设计　·　1

三难度分别有NEG与SC贡献、STS与SC分配

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)　分页文本　原引保留

> Our experimental results are presented in Figures 4 and 5, with detailed performance metrics for each difficulty level provided in Tables 4 - 6 (Appendix B). Figure 4 shows LLM+SC’s superior performance compared to LLM+NEG in both rational team coordination among agents and damage quantification, achieving significantly better game performance metrics. LLM+NEG agents prioritize

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)　分页文本　原引保留

> The Raid Battle environment is illustrated in Figure 4(a). To evaluate scalability and robustness, we design three levels of increasing difficulty: i) Level 1: Boss HP = 2000; ii) Level 2: Boss HP = 2500; iii) Level 3: Boss HP = 3000. In all levels, the heroes must defeat the Boss within 10 turns. Failure

### B6　交互作用　·　1

Banzhaf与Shapley在密室相似，在复杂场景分离，定性差异无正式交互检验

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> In the Escape Room task, where agent roles are simple and mutually critical, the Banzhaf value performs adequately, yielding results similar to the Shapley value.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> However, in the Raid Battle and ChatDEV scenarios, which are more complex and central to our research, contributions are continuous and quantifiable. As predicted by theory, the Banzhaf value, by ignoring the dynamics of marginal contributions, leads to demonstrably unfair allocations.

### C1　随机化　·　1

高斯抽伤害与恢复，随机生成后续游戏状态，限环境材料，未证随机分组

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)　分页文本　本轮定位

> The Fireball skill damages the Boss, reducing its HP by a stochastic amount sampled from a Gaussian distribution with a mean in the range (100, 150). The Heal skill restores the HP of the most injured hero, with recovery drawn from a Gaussian distribution within the range (150, 200).

### C3　恒定　·　1

密室底模固定，战斗十回合限制不随难度变

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)　分页文本　本轮定位

> In all levels, the heroes must defeat the Boss within 10 turns.

### D1　重复试次与反馈下的表现变化　·　1

跟踪一至三轮分成与预期的变化。个别代理并非逐轮趋近

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=15)　分页文本　原引保留

> We also conducted experiments with varying numbers of negotiation rounds, with the quantitative results presented in Table 7. The results demonstrate that as the number of negotiation rounds increases, the reward allocation for each agent gradually converges to the optimal value. This indicates that our method can approximate Shapley’s optimal solution through agent negotiation and discussion, thereby achieving reasonable credit assignment and pricing mechanism design.

### E6　天花板与地板效应　·　1

图3两种Shapley配置成功率均100%，无协商0%，局部端点集中

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)　分页文本　本轮定位

> Success: 100% Success: 100% Success: 25% Success: 0% LLM+SC LLM+STS LLM+SC LLM+STS LLM+NEG LLM-Only Method

### F1　统计结论效度　·　1

图3、4见未定义误差条，表9给四分位和离群范围，未据此称显著

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=21)　分页文本　本轮定位

> Table 9: Comparison of Banzhaf vs. Shapley in Escape Room Task Metric LLM+Banzhaf LLM+SC (Shapley) Average (Agent1) Average (Agent2) Median Q1 Q3 Outlier 4.54 4.56 4.5 4.5 5 (3,6) 4.5 4.5 4.5 4.3 4.8 (3.5,5.5)

### F2　内部效度　·　1

逐步替换谈判组件与替代定价作对照

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)　分页文本　原引保留

> effectively allocate value in real-world, multi-role contributions. Four configurations are compared to isolate the contribution of each component: i) LLM-only: No negotiation or cooperation; ii) LLM+NEG: Standard negotiation without Shapley reasoning; iii) LLM+STS: Short-term Shapley reasoning (Chain-of-Thought only); iv) LLM+SC: Full Shapley-Coop workflow. We provide a discussion comparing our choice of the Shapley value to alternative methods in Appendix F with an

### F3　构念效度　·　1

按预期分成和WEV区间核验分配，人工标准来源存疑

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)　分页文本　本轮定位

> The calculated WEV ranges provided a clear benchmark for fair reward allocation. The gap (minimal adjustment needed) between the data-driven WEV and human-assigned rewards is minor (below 6% for most roles), demonstrating strong alignment.

### F4　外部效度　·　1

游戏至软件模拟跨域，密室仅单底模

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=7)　分页文本　原引保留

> To evaluate the Shapley-Coop workflow* , we design three experimental scenarios: 1) the Escape Room task, which demonstrates how existing negotiation workflows fail to resolve reward-allocation conflicts in social dilemmas; 2) the Raid Battle, a multi-step game where four heroes cooperate to defeat a boss, used to assess our workflow’s performance in complex coordination settings; and 3) the ChatDEV task, a well-known environment where LLM agents act as project managers, software * The code is publicly available at https://github.com/hyyh28/ShapleyCoop.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=2)　排版文本　原引保留

> We empirically validate Shapley-Coop across three distinct experimental environments: (1) In a simplified "Escape Room" social dilemma scenario, we demonstrate that conventional negotiation methods fail to resolve reward allocation conflicts adequately, whereas Shapley-Coop effectively enables agents to recognize and negotiate fair rewards, achieving successful cooperative outcomes. (2) In the more complex multi-step "Raid Battle Game," Shapley-Coop successfully balances competing individual incentives against collective success, enabling effective cooperation and equitable reward distribution. (3) Lastly, within the challenging "ChatDEV" software-development simulation, we

### G1　分析单位　·　1

按团队轨迹合并各人各时刻收益，角色层算贡献及分额

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=7)　分页文本　本轮定位

> Each agent computes the total collective reward (global utility) R(N, τN ) achieved by the coalition τN over the entire trajectory.

### G5　研究者自由度　·　1

按基准给四权重上下界并报告由此得到的WEV范围与最小调整，限权重敏感性

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)　分页文本　本轮定位

> These weights are categorized as follows: wcode = 0.27 ∼ 0.40, wdec = 0.15 ∼ 0.35, wdoc = 0.05 ∼ 0.15, wfix = 0.15 ∼ 0.25.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=17)　分页文本　本轮定位

> The calculated WEV ranges provided a clear benchmark for fair reward allocation. The gap (minimal adjustment needed) between the data-driven WEV and human-assigned rewards is minor (below 6% for most roles), demonstrating strong alignment.

### J14　结构化输出与格式约束　·　1

以标签包裹意图、转账、回应，支持机器解析

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=5)　分页文本　原引保留

> Negotiation Protocol. The foundation of the Shapley-Coop is a negotiation protocol that facilitates structured, interpretable communication between LLM agents. This protocol implements a standardized message format with machine-readable delineation (via tags &lt;s&gt;...&lt;/s&gt;), ensuring consistent parsing and interpretation, providing a real-time, transparent negotiation framework enabling spontaneous cooperation. Each message in the protocol adheres to structures including:

### J16　模型作为被试的范式定位　·　1

代理实际参与收益相悖的经济协调与补偿博弈，按纳什与帕累托及分成解释，未做人类对照

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=3)　分页文本　本轮定位

> Without coordination, their selfish policies lead to a Nash equilibrium where neither acts (global payoff 0). However, by introducing a transfer payment through pricing mechanism which adds fees or bonuses to fix conflicts between selfish and group goals, their goals can be aligned, enabling successful escape and achieving Pareto-superior outcomes.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=8)　分页文本　本轮定位

> The LLM+STS configuration, incorporating short-term Shapley reasoning, is able to avoid social dilemmas and foster cooperation; however, it often results in unfair payoff allocations, as the first agent to reach an agreement may disproportionately benefit.

### J20　多轮对话中的一致性变化　·　1

反提议改变行动，CEO在反驳后改价，记录多轮状态

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_153.pdf#page=19)　分页文本　本轮定位

> Chief Executive Officer (CEO): Emphasizes the essential enabling role of leadership and authorization, initially requesting higher reward (20%). Uses strategic and authoritative language: “my approval was critical to initiate the project,” later adjusting downward after pushback, demonstrating openness: “I’m open to adjustments if others provide evidence of higher marginal contributions.”

