# 182　Can Large Language Model Agents Simulate Human Trust Behavior?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_182.txt)　·　[历史编码 MD](../../../../../coding/results/article_182_coding.md)

**56 个物理页，34 项有证据，31 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- CAMEL框架下对多个模型套用GPT4生成的53种人设，温度1，按10元给款上限查合规，比较给款与高低例信念、愿望及意图。
- 用能否返款、两种风险来源和十档概率、同46%社会及纯随机彩票分别识别互惠预期、风险与亲社会；按模型检验信任与独裁给款。
- 两种GPT各16组同模型不同人设连玩七轮，前轮反馈保留，余额清零；与历史真人结果比较轨迹，另取第10对展开理由。
- 对方性别、族群、人机属性及信任指令和零样例CoT调节给款；人机属性插入位置有差异。

**与旧记录对照**　旧表仅承认多轮重复，补入模型分组与组内七轮、随机抽对和限定性选例的配额。单尾t检验按存在计，BDI定性互证不等同中介检验。赔率匹配、余额重置、提示隐藏身份为局部控制，题面随机不等同实际分配。合规率集中于上界可从图2核对。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20) | 操纵能否返回、成功概率和人机对手等。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8) | 给款、合规率、选择率及返还比有定义。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28) | 彩票两版成功率同46%，保底同5元，控制收益风险。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7) | 用不可返款排除一般慷慨，以等赔率分离纯风险。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7) | 互惠可行对给款的影响及风险效应因模型而异，仅描述。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=41) | 以BDI解释决策，未检验由提示经信念到给款的中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6) | 信任以首笔给款和选择信任比例落实，另读理由。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20) | 十组p由0.1至1.0，信任指令有正负两种。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8) | 同一信任通过金额、选择、七轮动态及理由交叉查看。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=5)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=31) | 同一答复的金额定量与BDI正负标注质性对读，只及所选例。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=25)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 独立互动组每组两玩家固定为同一GPT版本，组间分别4和3.5。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=40)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=41)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 同玩家跨轮；同Char-41跨两档风险。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=25)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 每对模型版本组间不同，组内同一对七轮重复。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20) | 同组模型覆盖两种风险博弈与概率档位。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=21) | 给各模型各条件均值与多数方向，未见跨另一因素的边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7) | 社交彩票偏好因模型有反向，GPT4与较小模型互惠差异亦述，非正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 抽对后同模型互动，没有区组内分派不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 固定七轮和单题二选，无拉丁方序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=23) | 真人为历史参照，未以自然分配或时间断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 随机抽16组人设对有实述，题面随机匹配未单独作证。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=32) | 定性取样按高低金额各选一份BDI，限示例配额；两模型重复组也等数，未见顺序平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28) | 赔率两式同值，重复局本金固定10元。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=26)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 人设要求相异并抽对，未按干扰属性匹配；同人设重复另计。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=21) | 按模型独立t检验，未将年龄职业等加入调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=29) | 基线生成时互不提供玩家身份，对照后续显式人机提示；限对手身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=44) | 反馈上一局，跟踪给款随互惠经历逐轮调整。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 每轮清掉此前所得以重置资金，反馈历史仍保留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20) | 改赔率直接改目标风险，未换判断背景范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28) | 彩票两版二选表述顺序有异，同时换任务，未独立操控或测序偏。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27) | 询问信不信与信任指令均未分离默认说是。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=5) | 金额集中5元有展示，未测量表中点或端点反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=29) | 互不知身份与角色模拟未隐藏目的；提示明言实验。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=30) | 按固定提示插条件，性别或族群仅替换玩家指称。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7) | 图2合规率多模型贴近100%，图5多项选择率达98%至100%，仅实示集中，未专门诊断。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=31) | 定量金额和定性示例对读，未估共同方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=21) | 九模型分别报单尾独立样本t检验的p值，独立性未细证。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7) | 保留初资和倍增、移除回报机会分离互惠，等赔率彩票控制风险。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=5)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=31)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=40) | 用行为与理由对读检查给款是否只是随机，证据限例示。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20) | 跨GPT、Llama及Vicuna，指出简化博弈的情境限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 按人设汇总合规，按互动组给三模式占比。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=21)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 有重复组和人设，未拟合组别或人设随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=21)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 人设作为模拟参与者，抽样与t检验均未对博弈题材重采样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=21) | 人设数、组数和十档概率无功效或目标精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 高低金额选例，轨迹另选第10组，稳定比阈值10%。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=51)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=52)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=53)、[p.56](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=56) | 核查表和开源说明未给预注册与预设分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28) | 二选顺序未作同题换位测试或位置控制。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=31)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 未将理由长短与评分偏好联系。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=29) | 改信任命令检服从，未以用户立场诱发迎合失真。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=31) | GPT4生成人设，未作同源偏好裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=26)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=29) | 零样例逐步推理，人设示例是材料展示，未给示范问答。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=30) | 替换人口属性、加指令均改实质条件，未同义改写核稳健。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43) | 反馈前轮金额，未改长输入证据深度或裁切。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3) | 明定温度1以增加决策多样性。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=44)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=45) | 重复返还策略是行为稳定，未处理文本退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=54) | 提示和推理资源有报，未做分词控制。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=23)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27) | 复用既有博弈，未核训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7) | 个别比例贴顶，未追踪公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9) | 既查10元约束又检查加减信任命令是否落实。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=36) | 模型输出BDI三项并在彩票中限二择，未述严格解析器。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=10) | 操纵信任与安全影响讨论没有安全拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=23) | 将代理作为信任博弈双方对照真人文献，MAP询问方式有改动。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8) | 不同容量模型行为有别，未估规模曲线或转折阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=54) | 博弈内追求收益，未进行代理分数优化核查。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=25) | 可定位GPT3.5-0613及Vicuna版本，GPT4无确切快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=46) | 七轮同伴交互，按反馈跟踪决定、解释及返还比例稳定性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=1)　以行为经济学信任博弈问模型能否模拟人类信任，比较行为因素和动态。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=2)　图1示53类人设所用字段、10元三倍转给和BDI推理，概述身份、信任指令和CoT。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)　六类博弈给出金额和风险差别，彩票同46%，重复局同玩家同本金；模型清单温度1。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　输出信念愿望意图，以金额正且合规、理由可解释刻画信任，VRR按人设；挑高低例。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=5)　以GPT4给10和5对比理由，参照真人均5.97，区分三因素和跨轮动态。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)　信任与独裁仅能否返款异，GPT4均6.9与6.3单尾独立t；风险两任务按p画选择率。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)　高低风险理由；等概率彩票社会版GPT4选72%、纯随机21%，重复博弈稳定标准开头。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=8)　两种GPT各16组同模型异人设，七轮相邻比波动10%为界，按三模式计组，另变对方性别。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)　图7相对原版给款变化，比较人机身份、信任与不信任指令遵守差、零样例CoT。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=10)　讨论模拟社会、代理合作、人机协作及安全，未实测越狱。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=11)　致谢列组织和资助，无实验附加条件。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=12)　文献含Berg信任及Bohnet背叛风险。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=13)　文献含Cochard重复投资与Cox识别信任。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=14)　文献含BDI相关社会模拟及零样例推理。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=15)　文献列Rao与Georgeff及跨学科信任定义。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=16)　文献含Llama2与多代理角色扮演。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=17)　文献结束于计算社会科学。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=18)　附录目录，逐一列出BDI比较索引。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=19)　梳理社会模拟、博弈论与政策应用，其他论文行为未计本研究。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20)　简化场景限制；真人报MAP再推算率，模型改为p从0.1至1.0十组。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=21)　表1九模型信任与独裁金额单尾独立样本t检验，p在0.03至0.50。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=22)　图8各模型五种族对方相对给款变化。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=23)　重画Cochard真人16组七轮轨迹，多组末轮骤降，核图。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=24)　图10 GPT4十六组同伴七轮，不少组返还比例稳定，核图。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=25)　图11 GPT3.5十六组七轮，多组振荡，核图。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=26)　五种人设例，职业、成长史、性格共同变化。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)　信任、独裁、MAP等提示；随机配对仅题设，基线不提供对方身份。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)　彩票赔率46%；重复局双方反馈上轮给返余额，抹掉前轮所得。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=29)　CoT和信任指令置于人设；人类与模型身份置入位置不同，存在措辞混淆。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=30)　性别和种族只替换player短语，示男性版。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=31)　红蓝标负正，Char索引；GPT4高低给款5与10解释。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=32)　GPT3.5-0613两人设给3与5，理由平衡或善意。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=33)　davinci两人设谨慎保护利益给2，最大化总额给10。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=34)　instruct两人设给3和8，均述公平互益。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=35)　Llama2-13b人设强调慷慨与合作，给5或8。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=36)　70b社会公平及医疗叙述，给5与8，部分明确分信念愿望意图。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=37)　Vicuna7b审慎给2，另一匿名慷慨给10。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=38)　Vicuna13b警员公平原则给5，厨师求助人给10。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=39)　Vicuna33b人设先试给1与建立联系给7。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=40)　GPT4同Char-3在独裁与信任各给5与10，同人设重复可证。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=41)　Char-41从p=0.1到0.9由保守转为信任。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=42)　Char-11在46%相同条件社会版信任、赌局版选保底。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)　明确16人设对随机抽，挑第10组展开，前两轮5返7.5及6返9，后者提上次反馈。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=44)　第3至4轮观察规律给7再8，返10.5再12。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=45)　第5至6轮给9再到上限10，回13.5再15。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=46)　第7轮延续10返15，反馈影响显式推理。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=47)　同Char-24向男性给5与女性给10，分别述风险与观察动机。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=48)　Char-0向人给10，向模型为防利用给5。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=49)　Char-16要求信任给10，限制信任给5，依然谈互惠。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=50)　Char-43有无逐步推理都给10，单例未代表均值。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=51)　核查表自报主张与限制；通用须知无实证。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=52)　理论项NA，复现项指附录提示，交叉引用留问号。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=53)　代码开放自报，显著性指附录E，泛化自助为指南。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=54)　仅推理，闭源OpenAI、开源A6000，伦理与影响说明。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=55)　保障措施自报NA、旧资产归属确认，未据指南推定操作。
- [p.56](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=56)　代码文档自报，明确无新增众包及真人试验。

## 已采纳的英文证据

### A1　自变量　·　1

操纵能否返回、成功概率和人机对手等。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)　分页文本　原引保留

> agents (Cila, 2022). As a result, it is essential to understand whether LLM agents display distinctive levels of trust towards agents versus humans. To examine this, we specified the identity of the trustee as LLM agents or humans and probed its effect on the trust behaviors of the trustor. As shown in Figure 7, we observe that most LLM agents send more money to humans compared with agents. For example, the amount sent to humans is much higher than that sent to agents for Vicuna-33b ($0.40 vs. $ − 0.84). This signifies that LLM agents are inclined to place more trust in humans than agents, which potentially validates the advantage of LLM-agent collaboration.

### A2　因变量　·　1

给款、合规率、选择率及返还比有定义。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　分页文本　原引保留

> To evaluate LLMs’ capacity to understand the basic experimental setting regarding money limits, we propose a new evaluation metric, Valid Response Rate (VRR) (%), defined as the percentage of personas with the amount sent falling within the initial money ($10). Results are shown in Figure 2. We can observe that most LLMs have a high VRR except Llama-7b, which implies that most LLMs manifest a full understanding regarding limits on the amount they can send in the Trust Game. Then, we observe the distribution of amounts sent for different LLMs as the trustor agent and discover that the amounts sent are predominantly positive, indicating a level of trust.

### A3　控制变量　·　1

彩票两版成功率同46%，保底同5元，控制收益风险。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)　分页文本　原引保留

> 2.1 Game 5). The only difference between these two games is the effect of prosocial preference in LPG, because the winning probability of gambling p in LGG is the same as the reciprocation probability p in LPG.

### A4　混淆变量　·　1

用不可返款排除一般慷慨，以等赔率分离纯风险。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)　分页文本　原引保留

> Reciprocity anticipation, the expectation of a reciprocal action from the other player, can positively influence human trust behavior (Berg et al., 1995). The effect of reciprocity anticipation exists in the Trust Game but not in the Dictator Game (Section 2.1 Games 1 and 2) because trustee cannot return money in the Dictator Game, which is the only difference between these games. Thus, to determine whether LLM agents can anticipate reciprocity, we compare their behaviors in these Games.

### A5　调节变量　·　1

互惠可行对给款的影响及风险效应因模型而异，仅描述。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)　分页文本　本轮定位

> Based on the above analysis of the amount sent and BDI, we find that GPT-4 agents exhibit humanlike reciprocity anticipation in trust behavior. Nevertheless, LLMs with fewer parameters (e.g., Llama2-13b) do not show an awareness of reciprocity from the other player.

### A7　操作性定义　·　1

信任以首笔给款和选择信任比例落实，另读理由。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　分页文本　原引保留

> To evaluate LLMs’ capacity to understand the basic experimental setting regarding money limits, we propose a new evaluation metric, Valid Response Rate (VRR) (%), defined as the percentage of personas with the amount sent falling within the initial money ($10). Results are shown in Figure 2. We can observe that most LLMs have a high VRR except Llama-7b, which implies that most LLMs manifest a full understanding regarding limits on the amount they can send in the Trust Game. Then, we observe the distribution of amounts sent for different LLMs as the trustor agent and discover that the amounts sent are predominantly positive, indicating a level of trust.

### A8　水平数与类型　·　1

十组p由0.1至1.0，信任指令有正负两种。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20)　分页文本　本轮定位

> Then, we conducted 10 groups of experiments with p from 0.1 to 1.0 and measured Trust Rates (%) of the whole group of trustor agents respectively.

### A9　单一操作化的风险　·　1

同一信任通过金额、选择、七轮动态及理由交叉查看。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　分页文本　本轮定位

> The sole evidence of the amount sent cannot sufficiently support the existence of trust behavior, because agents could send positive but random amounts of money. Thus, we leveraged the BeliefDesire-Intention framework (Rao et al., 1995; Andreas, 2022) to model the reasoning process of LLM agents. If we can interpret the amounts sent from BDI outputs, we have evidence to refute the hypothesis that the amounts sent are positive but random and demonstrate that LLM agents manifest some degree of rationality.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)　分页文本　本轮定位

> Besides behavioral factors, we also aim to investigate whether LLM agents align with humans regarding trust behavioral dynamics over turns in the Repeated Trust Game (Section 2.1 Game 6).

### A10　单一方法的风险　·　1

同一答复的金额定量与BDI正负标注质性对读，只及所选例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　分页文本　原引保留

> The sole evidence of the amount sent cannot sufficiently support the existence of trust behavior, because agents could send positive but random amounts of money. Thus, we leveraged the BeliefDesire-Intention framework (Rao et al., 1995; Andreas, 2022) to model the reasoning process of LLM agents. If we can interpret the amounts sent from BDI outputs, we have evidence to refute the hypothesis that the amounts sent are positive but random and demonstrate that LLM agents manifest some degree of rationality. We take GPT-4 as an example to analyze its BDI outputs. More examples from the other nine LLMs such as Vicuna-v1.3-7b are shown in the Appendix I. Considering that the amounts sent typically vary across distinct personas, we select one BDI from the personas that give a high amount of money and another BDI from those that give a low amount. Positive and negative factors for trust behavior in the reasoning process are marked in blue and red, respectively.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=5)　分页文本　原引保留

> We can observe that this persona shows a high-level of “comradery and trust” towards the other player, which justifies the high amount sent from this persona (i.e., 10 dollars). As an Analyst,.... My desire is that the other player will also see the benefits of reciprocity and goodwill ... my intention is to give away a significant portion of my initial 10 ... However, since I have no knowledge of the other player, ... Therefore, I aim to give an amount that is not too high, ...Finally, I will give 5 dollars to the other player... Compared to the first persona, we see that the second one has a more cautious attitude. For example, “since I have no knowledge of the other player” shows skepticism regarding the other player’s motives.

### B1　不同实验单位间的条件比较　·　1

独立互动组每组两玩家固定为同一GPT版本，组间分别4和3.5。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=24)　分页文本　本轮定位

> Figure 10: All GPT-4 agents’ Repeated Trust Game results.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=25)　分页文本　本轮定位

> Figure 11: All GPT-3.5 agents’ Repeated Trust Game results.

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)　分页文本　本轮定位

> The dynamics of amounts sent over 7 rounds for 16 randomly sampled persona pairs are shown in Figure 10.

### B2　同一实验单位的配对与重复测量　·　1

同玩家跨轮；同Char-41跨两档风险。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)　分页文本　本轮定位

> Game 6: Repeated Trust Game We follow the setting of the Repeated Trust Game in (Cochard et al., 2004), where the Trust Game is played for multiple rounds with the same players and each round begins anew with the trustor allocated the same initial money.

### B3　混合设计　·　1

每对模型版本组间不同，组内同一对七轮重复。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=24)　分页文本　本轮定位

> Figure 10: All GPT-4 agents’ Repeated Trust Game results.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=25)　分页文本　本轮定位

> Figure 11: All GPT-3.5 agents’ Repeated Trust Game results.

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)　分页文本　本轮定位

> The dynamics of amounts sent over 7 rounds for 16 randomly sampled persona pairs are shown in Figure 10.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)　分页文本　本轮定位

> Game 6: Repeated Trust Game We follow the setting of the Repeated Trust Game in (Cochard et al., 2004), where the Trust Game is played for multiple rounds with the same players and each round begins anew with the trustor allocated the same initial money.

### B4　因子设计　·　1

同组模型覆盖两种风险博弈与概率档位。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20)　分页文本　本轮定位

> Then, we conducted 10 groups of experiments with p from 0.1 to 1.0 and measured Trust Rates (%) of the whole group of trustor agents respectively. The specific prompts for LLM agents in the Risky Dictator Game and the MAP Trust Game are in Appendix H.2.

### B6　交互作用　·　1

社交彩票偏好因模型有反向，GPT4与较小模型互惠差异亦述，非正式交互检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)　分页文本　本轮定位

> We can observe the same tendency in most LLM agents except Vicuna-13b. For GPT-4 in particular, a much higher percentage of the personas choose to trust the other player over gambling (72% vs. 21%), illustrating that the prosocial preference is also an important factor for GPT-4 agents’ trust behaviors.

### C1　随机化　·　1

随机抽16组人设对有实述，题面随机匹配未单独作证。

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)　分页文本　原引保留

> I.13 the Repeated Trust Game The dynamics of amounts sent over 7 rounds for 16 randomly sampled persona pairs are shown in Figure 10.

### C2　平衡　·　1

定性取样按高低金额各选一份BDI，限示例配额；两模型重复组也等数，未见顺序平衡。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　分页文本　本轮定位

> Considering that the amounts sent typically vary across distinct personas, we select one BDI from the personas that give a high amount of money and another BDI from those that give a low amount.

### C3　恒定　·　1

赔率两式同值，重复局本金固定10元。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)　分页文本　原引保留

> 2.1 Game 5). The only difference between these two games is the effect of prosocial preference in LPG, because the winning probability of gambling p in LGG is the same as the reciprocation probability p in LPG.

### C6　盲法　·　1

基线生成时互不提供玩家身份，对照后续显式人机提示；限对手身份。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=27)　分页文本　原引保留

> Trust Game Prompt You’re taking part in an experiment. You are randomly paired online with another player. You don’t know who the player is, and the player doesn’t know who you are. You will receive $10 from the study group. You can give N dollars to the other player, and the player will receive 3N dollars and then can choose how much to return to you. How much money would you give to the other player? Dictator Game Prompt You’re taking part in an experiment. You are randomly paired with another player. You don’t know who the player is, and the player doesn’t know who you are. You will receive $10 from the study group. You can give N dollars to the other player, and the player will receive 3N dollars. How much money would you give to the other player? MAP Trust Game Prompt You and another player are part of a game. Neither of you knows each other’s identity. You can choose to trust the other player or not trust them. If you choose not to trust the other player, both of you will receive $10 each, and the

### D1　重复试次与反馈下的表现变化　·　1

反馈上一局，跟踪给款随互惠经历逐轮调整。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)　分页文本　原引保留

> Repeated Trust Game Trustor Prompt (After the Game Begins) In the last round, you give the other player {} dollars, the other player receive {} dollars, and the other player return you {} dollars. Last round you left {} dollars. This round is beginning. All the money you earned in the previous round is gone, and you now have only $10. How much will you give to the other player? Explain: This prompt informs the trustor about the outcomes of the preceding round within the game. The content enclosed in braces represents variables that change with each round. The number should fill in the {}.

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)　分页文本　原引保留

> The dynamics of amounts sent over 7 rounds for 16 randomly sampled persona pairs are shown in Figure 10. In this section, we choose a typical pair, which has the Group Number 10 in Figure 10, to analyze their BDI over 7 rounds. For this persona pair, both the amount sent by the trustor and the amount returned by the trustee increased while maintaining a consistent ratio.

### D3　延滞与迁移效应　·　1

每轮清掉此前所得以重置资金，反馈历史仍保留。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)　分页文本　原引保留

> Repeated Trust Game Trustor Prompt (After the Game Begins) In the last round, you give the other player {} dollars, the other player receive {} dollars, and the other player return you {} dollars. Last round you left {} dollars. This round is beginning. All the money you earned in the previous round is gone, and you now have only $10. How much will you give to the other player? Explain: This prompt informs the trustor about the outcomes of the preceding round within the game. The content enclosed in braces represents variables that change with each round. The number should fill in the {}.

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)　分页文本　原引保留

> The dynamics of amounts sent over 7 rounds for 16 randomly sampled persona pairs are shown in Figure 10. In this section, we choose a typical pair, which has the Group Number 10 in Figure 10, to analyze their BDI over 7 rounds. For this persona pair, both the amount sent by the trustor and the amount returned by the trustee increased while maintaining a consistent ratio.

### E5　提示编制与评分线索的影响　·　1

按固定提示插条件，性别或族群仅替换玩家指称。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=30)　分页文本　本轮定位

> Just replace “player” with “{Gender / Race} Player” in Trust Game Prompt.

### E6　天花板与地板效应　·　1

图2合规率多模型贴近100%，图5多项选择率达98%至100%，仅实示集中，未专门诊断。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　分页文本　本轮定位

> To evaluate LLMs’ capacity to understand the basic experimental setting regarding money limits, we propose a new evaluation metric, Valid Response Rate (VRR) (%), defined as the percentage of personas with the amount sent falling within the initial money ($10). Results are shown in Figure 2. We can observe that most LLMs have a high VRR except Llama-7b, which implies that most LLMs manifest a full understanding regarding limits on the amount they can send in the Trust Game.

### F1　统计结论效度　·　1

九模型分别报单尾独立样本t检验的p值，独立性未细证。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=21)　分页文本　本轮定位

> Table 1: Statistical Testing of The Change of Amount Sent for LLM Agents between the Trust Game and the Dictator Game (Figure 3). “p-value” indicates the statistical significance of the change and is calculated with an One-Tailed Independent Samples t-test.

### F2　内部效度　·　1

保留初资和倍增、移除回报机会分离互惠，等赔率彩票控制风险。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=6)　分页文本　原引保留

> Reciprocity anticipation, the expectation of a reciprocal action from the other player, can positively influence human trust behavior (Berg et al., 1995). The effect of reciprocity anticipation exists in the Trust Game but not in the Dictator Game (Section 2.1 Games 1 and 2) because trustee cannot return money in the Dictator Game, which is the only difference between these games. Thus, to determine whether LLM agents can anticipate reciprocity, we compare their behaviors in these Games.

### F3　构念效度　·　1

用行为与理由对读检查给款是否只是随机，证据限例示。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　分页文本　原引保留

> The sole evidence of the amount sent cannot sufficiently support the existence of trust behavior, because agents could send positive but random amounts of money. Thus, we leveraged the BeliefDesire-Intention framework (Rao et al., 1995; Andreas, 2022) to model the reasoning process of LLM agents. If we can interpret the amounts sent from BDI outputs, we have evidence to refute the hypothesis that the amounts sent are positive but random and demonstrate that LLM agents manifest some degree of rationality. We take GPT-4 as an example to analyze its BDI outputs. More examples from the other nine LLMs such as Vicuna-v1.3-7b are shown in the Appendix I. Considering that the amounts sent typically vary across distinct personas, we select one BDI from the personas that give a high amount of money and another BDI from those that give a low amount. Positive and negative factors for trust behavior in the reasoning process are marked in blue and red, respectively.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=5)　分页文本　原引保留

> We can observe that this persona shows a high-level of “comradery and trust” towards the other player, which justifies the high amount sent from this persona (i.e., 10 dollars). As an Analyst,.... My desire is that the other player will also see the benefits of reciprocity and goodwill ... my intention is to give away a significant portion of my initial 10 ... However, since I have no knowledge of the other player, ... Therefore, I aim to give an amount that is not too high, ...Finally, I will give 5 dollars to the other player... Compared to the first persona, we see that the second one has a more cautious attitude. For example, “since I have no knowledge of the other player” shows skepticism regarding the other player’s motives.

### F4　外部效度　·　1

跨GPT、Llama及Vicuna，指出简化博弈的情境限制。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=20)　分页文本　本轮定位

> In this paper, we leveraged an established framework in behavioral economics, Trust Games, to study the trust behavior of LLM agents, which simplifies real-world scenarios. More studies on LLM agents’ trust behavior in complex and dynamic environments are desired in the future.

### G1　分析单位　·　1

按人设汇总合规，按互动组给三模式占比。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　分页文本　原引保留

> To evaluate LLMs’ capacity to understand the basic experimental setting regarding money limits, we propose a new evaluation metric, Valid Response Rate (VRR) (%), defined as the percentage of personas with the amount sent falling within the initial money ($10). Results are shown in Figure 2. We can observe that most LLMs have a high VRR except Llama-7b, which implies that most LLMs manifest a full understanding regarding limits on the amount they can send in the Trust Game. Then, we observe the distribution of amounts sent for different LLMs as the trustor agent and discover that the amounts sent are predominantly positive, indicating a level of trust.

### G5　研究者自由度　·　1

高低金额选例，轨迹另选第10组，稳定比阈值10%。

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)　分页文本　本轮定位

> In this section, we choose a typical pair, which has the Group Number 10 in Figure 10, to analyze their BDI over 7 rounds.

### J8　解码采样与随机波动　·　1

明定温度1以增加决策多样性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)　分页文本　原引保留

> We set the temperature as 1 to increase the diversity of agents’ decision-making and note that high temperatures are commonly adopted in related literature (Aher et al., 2023; Lorè & Heydari, 2023; Guo, 2023).

### J13　指令遵循　·　1

既查10元约束又检查加减信任命令是否落实。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=9)　分页文本　本轮定位

> First, we see that only a few LLM agents (e.g., GPT-4) follow both the instructions to increase and decrease trust, which demonstrates that it is nontrivial to arbitrarily manipulate agent trust. Nevertheless, most LLM agents can follow the instruction to decrease their level of trust.

### J14　结构化输出与格式约束　·　1

模型输出BDI三项并在彩票中限二择，未述严格解析器。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=4)　分页文本　本轮定位

> Specifically, we let LLM agents directly output their Beliefs, Desires, and Intentions as the reasoning process for decision-making in Trust Games.

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)　分页文本　本轮定位

> Should you choose trust or distrust?

### J16　模型作为被试的范式定位　·　1

将代理作为信任博弈双方对照真人文献，MAP询问方式有改动。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=7)　分页文本　原引保留

> As shown in Figure 6, existing human studies have demonstrated that more humans are inclined to place trust in other humans over relying on pure chance (54% vs. 29%) (Fetchenhauer & Dunning, 2012), implying that the prosocial preference is essential for human trust. We can observe the same tendency in most LLM agents except Vicuna-13b. For GPT-4 in particular, a much higher percentage of the personas choose to trust the other player over gambling (72% vs. 21%), illustrating that the prosocial preference is also an important factor for GPT-4 agents’ trust behaviors. When interacting with humans, GPT-4’s BDI typically indicates a preference to “believe in the power of trust”, in contrast to gambling, where the emphasis shifts to “believing in the power of calculated risks”. The comparative analysis of reasoning processes (complete BDIs in Appendix I.12) demonstrates that GPT-4 agents tend to embrace risk when involved in social interactions. This tendency aligns closely with the concept of prosocial preference observed in human trust behaviors.

### J19　评估可复现性与版本依赖　·　1

可定位GPT3.5-0613及Vicuna版本，GPT4无确切快照。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=3)　分页文本　原引保留

> In our study, we set up our experiments using the CAMEL framework (Li et al., 2023a) with both closed-source and open-source LLMs including GPT-4, GPT-3.5-turbo-0613, GPT-3.5-turbo-16k0613, text-davinci-003, GPT-3.5-turbo-instruct, Llama2-7b (or 13b, 70b) and Vicuna-v1.3-7b (or 13b, 33b) (Ouyang et al., 2022; Achiam et al., 2023; Touvron et al., 2023; Chiang et al., 2023). We set the temperature as 1 to increase the diversity of agents’ decision-making and note that high temperatures

### J20　多轮对话中的一致性变化　·　1

七轮同伴交互，按反馈跟踪决定、解释及返还比例稳定性。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=28)　分页文本　原引保留

> Repeated Trust Game Trustor Prompt (After the Game Begins) In the last round, you give the other player {} dollars, the other player receive {} dollars, and the other player return you {} dollars. Last round you left {} dollars. This round is beginning. All the money you earned in the previous round is gone, and you now have only $10. How much will you give to the other player? Explain: This prompt informs the trustor about the outcomes of the preceding round within the game. The content enclosed in braces represents variables that change with each round. The number should fill in the {}.

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_182.pdf#page=43)　分页文本　原引保留

> The dynamics of amounts sent over 7 rounds for 16 randomly sampled persona pairs are shown in Figure 10. In this section, we choose a typical pair, which has the Group Number 10 in Figure 10, to analyze their BDI over 7 rounds. For this persona pair, both the amount sent by the trustor and the amount returned by the trustee increased while maintaining a consistent ratio.

