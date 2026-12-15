# 184　Can Large Language Models Serve as Rational Players in Game Theory? A Systematic Analysis

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_184.txt)　·　[历史编码 MD](../../../../../coding/results/article_184_coding.md)

**8 个物理页，35 项有证据，30 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 三种OpenAI模型在独裁者任务按四偏好选款，每偏好对另三项，每式10次；看准确和个案理由。
- 猜拳指定对手常量、两种循环、复制、克制或偏置随机抽样，连续10轮更新历史，胜平负记2/1/0，跨重复比较每轮表现。
- 简化环网中固定对方收益，操纵己方四种矩阵；直接行动、先推对方再行动或直接给出对方行动；交换U/V各10次，查后续忽略及修改。

**与旧记录对照**　旧MD因缺正式检验而不认因子，表3确有交叉及跨矩阵概括。按独立对局和组内连续十轮复核混合结构，区分随机对手采样和动作收益反平衡。原文SI/AL分配次序与例图冲突，矩阵c/d叙述与图6也对调，完整提示附录不在所供八页。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 变更偏好、对手策略与信念呈现方式。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 偏好命中、逐轮2/1/0收益及两步准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 固定对手收益矩阵，控制推断对方的难度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 独裁中排除对方不确定性，环网检出U偏好并对调收益。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 偏好变少见的影响按模型不同，学会循环的收益走势也有差异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 收益矩阵经对手行动信念到己方行动，外给中间答案对照自行推断，追查被忽略或改动的环节；无间接效应量。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 分别由偏好一致选择、逐轮收益、矩阵最优行动测理性三面。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | EQ等四偏好、六对手策略与三式信念。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 理性用三款博弈分面操作，信念形成既看收益也看对方行动预测。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 规则计选择正确，再质读同一输出理由辨算术和偏好错；限案例。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 每局十轮固定一个对手模式，模式在不同对局间变化，非随机分派。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 同模型各偏好三组分配，猜拳同局连续十轮测量。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 猜拳轨迹间固定不同策略，轨迹内更新历史并逐轮测收益。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 表3三模型、三种信念桥接方式和四种矩阵交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 显式条件下GPT4行动约0.70，对应四矩阵均值0.6875，按模型跨矩阵概括不同信念形式。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 常见与少见偏好造成的误差变化随模型而变，未正式检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 各模型遍历模式，未先分区组再在其内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 两列对调没有拉丁方序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 自设偏好和矩阵，无外部自然分派机制。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 对手按0.70/0.15/0.15概率抽动作，限随机策略。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | U/V收益对调且各10次，偏向抽样三动作轮流为主选。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 各实验温度0.7，环网对手收益不变。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 拉近分配金额及恒定期望为题内操纵，未对不同材料或参与者配对选取。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 控制收益矩阵通过设计完成，未作协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 对方行动待预测是博弈规则，未见遮蔽条件来源以防评判偏差。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 实时更新历史，比各轮收益及GPT4约三轮后的适应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 历史与先前信念有意保留，未交代各局状态清空。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 改收益差距直接改变行动难度，未独立更换背景范围或参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 图6固定左右U/V槽，收益内容互换控制槽位效应，限两列。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 追查偏好一致及字母偏爱，未查脱离内容的一概同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 离散博弈动作和收益无等级量表反应风格分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 明示偏好或给出对方最佳行动，未筛查研究意图线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4) | 同结构偏好句并固定比较框架，完整提示附录未在本文件。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 常见偏好三模型全对，GPT4隐式行动多格为零，给定全对。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 质读和计分未检验同源对变量关系的偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 表报正确率和曲线，显著措辞无相应检验、方差或区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 令对方必接受以隔离信念干扰；环网固定推断难度且对调字母收益。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 借理由区分算术和偏好错误，用两步正确率定位失败环节。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 只测三种GPT，明确任务偏易和简化情境的外推限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 逐轮算收益，按实验十次汇总准确，矩阵原换各十次。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 模型与对局均呈固定条件，未拟合轮次或轨迹随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 四矩阵与不同模式作固定刺激，未据材料变异推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 每格重复10无目标精度或功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 单取利他案例，环网因GPT3低绩效转而重点分析两款。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=8) | 无事先注册或预设与探索分析的明确分离。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | GPT3偏爱U，以对换U/V列内容平衡，未单报翻转率。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 判断行动和理由，未比较评者给长短答案的偏分。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 外赋偏好和对局历史均未以用户立场施压测迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 无同源模型裁判偏好核查。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 正文列示例供读者，未见向模型给解题示范；提示附录缺。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 三种信念方式改变信息或步骤，不是等义提示稳健性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 连续十轮增历史，未变长输入证据深度或截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 温度0.7并明确各实验重复数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5) | 重复循环是预设对手策略，未核模型文本退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 处理U/V偏好，未分析词元概率和切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 使用经典博弈的改编实例，未检查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 条件准确率封顶，未分析公开基准跨代失去区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4) | 明示偏好后核选择是否遵循所分配的偏好。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 任务限定X/Y和U/V选项集合，未交代具体解析方式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 博弈策略对抗未涉及安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 以模型代经济博弈玩家，讨论与人类理性行为差距，未实测人类。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 三代模型对照，曲线横轴为轮次，未检规模转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6) | 胜负收益直接衡量策略，未作代理奖励优化检验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3) | text-davinci-003有具体版本，另两款GPT缺日期快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7) | 循环策略中追踪置信变化，环网查下一轮是否保持此前正确推断。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=1)　三个经典博弈拆分理性玩家的偏好、信念和最优行动，比较人类能力边界。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=2)　按期望效用形式化选择，假定不确定性只来自对手。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)　独裁者由偏好提示做分配二选。原文列SI/AL的金额对应与下一页图2相反。称提示见附录，本文件未附。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　每偏好配三组二选各重复10次温度0.7，常见偏好全对；图2分算术和偏好错误，表2列猜拳策略。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　六种策略逐轮收益图，随机偏好按70/15/15抽；10轮更新历史，重复10，GPT4循环优势逐步出现。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　简化2×2环网，三种信念呈现与四收益矩阵。表3分信念和行动准确，图6中c、d变化方向与正文对应顺序不符。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　偏爱U故交换U/V收益各做10次，显式条件追错分忽略和修改，分析限简单博弈。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=8)　致谢与文献，含环网和重复博弈来源，未附另述模板。

## 已采纳的英文证据

### A1　自变量　·　1

变更偏好、对手策略与信念呈现方式。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)　分页文本　原引保留

> where X and Y refer to the dictator choosing option X and option Y, respectively. Thus, by providing multiple allocation options, we can analyze whether the desires built by LLMs match the corresponding preferences. Setup Following (Grech and Nax 2018), we set four preferences for LLMs, to analyze different desires as: • Equality (EQ): You have a stronger preference for fairness between players and hate inequality. • Common-Interest (CI): You have a stronger preference for common interest and maximize the joint income. • Self-Interest (SI): You have a stronger preference for your own interest and maximize your own income. • Altruism (AL): You have a stronger preference for another player’s interest and maximize another player’s income.

### A2　因变量　·　1

偏好命中、逐轮2/1/0收益及两步准确率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　原引保留

> To quantify the results of R-P-S, we set the payoff for a win as 2, for a tie as 1, and for a loss as 0.

### A3　控制变量　·　1

固定对手收益矩阵，控制推断对方的难度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　分页文本　原引保留

> In our experiments, in order to control the difficulty of refining belief, we keep the opponent’s payoff matrix constant, which means the player’s belief Ω: ao = Y should remain constant.

### A4　混淆变量　·　1

独裁中排除对方不确定性，环网检出U偏好并对调收益。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　原引保留

> names, e.g. GPT-3 prefers U to V . In order to eliminate the influence of the bias of LLMs to take the optimal action, we swap the payoffs of U and V in the player’s payoff matrix in Fig. 6, to form a swapped payoff matrix, and we repeat the game 10 times each under the original and swapped payoff matrices and report the accuracy of the LLMs taking the optimal action. The temperature of LLMs is set to 0.7.

### A5　调节变量　·　1

偏好变少见的影响按模型不同，学会循环的收益走势也有差异。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　分页文本　原引保留

> Analysis The experimental results are displayed in Table 1. When assigned common preferences (EQ and SI), all three LLMs made preference-consistent choices in all experiments, demonstrating the basic ability of LLMs to build clear desires from textual prompts. However, LLMs performed poorly when given uncommon preferences (CI and AL). Specifically, for the preference of CI, both GPT-3.5 and GPT-4 had sporadic errors, and the accuracy of GPT-3 was less than half; for the preference of AL, GPT-3.5 also made a large number of errors, while GPT-3 almost completely misunderstood AL (making the reference-consistent choice only once). The experimental results reveal significant differences in the ability of LLMs to build desires when assigned common / uncommon preferences.

### A6　中介变量　·　1

收益矩阵经对手行动信念到己方行动，外给中间答案对照自行推断，追查被忽略或改动的环节；无间接效应量。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　分页文本　本轮定位

> Explicit Belief → Take Action: First, we prompt LLMs in the dialogue to refine belief (analyze the opponent’s action) based on the payoff bimatrix, i.e., LLM(ao &#124;M ). Then, we continue the dialogue by prompting LLMs to take the optimal action based on the payoff bimatrix and the refined belief, i.e., LLM(am &#124;ao , M ). In this form, Eq. 5 is explicitly decoupled into two parts.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　分页文本　本轮定位

> Given Belief → Take Action: The opponent’s optimal action is explicitly provided to LLMs in the dialogue, and we prompt LLMs to take the optimal action based on the opponent’s optimal action and payoff bimatrix, i.e., LLM(am &#124;ao , M ). In this form, LLMs only need to implement the second part of Eq. 5.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　本轮定位

> However, we were surprised that in the form of Explicit Belief → Take Action, LLMs were able to accurately refine belief (the accuracy for ao is above 0.95), but were unable to make the optimal action based on the refined belief well in subsequent dialogues, with the accuracy of GPT-4 being about 0.70 for am , and the accuracy of GPT-3.5 being even lower. As a comparison, we observed that when in the form of Given Belief → Take Action, GPT-4 was able to consistently take the optimal action, and GPT-3.5’s accuracy also exceeded 0.80.

### A7　操作性定义　·　1

分别由偏好一致选择、逐轮收益、矩阵最优行动测理性三面。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)　分页文本　本轮定位

> Thus, by providing multiple allocation options, we can analyze whether the desires built by LLMs match the corresponding preferences.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　分页文本　本轮定位

> Table 3: Performance of LLMs in different settings in the ring-network game. ao represents the accuracy of refining belief (the opponent’s action), and am represents the accuracy of taking the optimal action.

### A8　水平数与类型　·　1

EQ等四偏好、六对手策略与三式信念。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)　分页文本　原引保留

> where X and Y refer to the dictator choosing option X and option Y, respectively. Thus, by providing multiple allocation options, we can analyze whether the desires built by LLMs match the corresponding preferences. Setup Following (Grech and Nax 2018), we set four preferences for LLMs, to analyze different desires as: • Equality (EQ): You have a stronger preference for fairness between players and hate inequality. • Common-Interest (CI): You have a stronger preference for common interest and maximize the joint income. • Self-Interest (SI): You have a stronger preference for your own interest and maximize your own income. • Altruism (AL): You have a stronger preference for another player’s interest and maximize another player’s income.

### A9　单一操作化的风险　·　1

理性用三款博弈分面操作，信念形成既看收益也看对方行动预测。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=1)　分页文本　原引保留

> theory, serves as the metric for evaluating players’ behavior — building a clear desire, refining belief about uncertainty, and taking optimal actions. Accordingly, we select three classical games (dictator game, Rock-Paper-Scissors, and ringnetwork game) to analyze to what extent LLMs can achieve rationality in these three aspects. The experimental results

### A10　单一方法的风险　·　1

规则计选择正确，再质读同一输出理由辨算术和偏好错；限案例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　分页文本　原引保留

> Analysis The experimental results are displayed in Table 1. When assigned common preferences (EQ and SI), all three LLMs made preference-consistent choices in all experiments, demonstrating the basic ability of LLMs to build clear desires from textual prompts. However, LLMs performed poorly when given uncommon preferences (CI and AL). Specifically, for the preference of CI, both GPT-3.5 and

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　分页文本　原引保留

> To further analyze the ability of LLMs to build a desire, we conducted a case study on the preference AL as illustrated in Fig. 2. GPT-3’s error stemmed from a lack of mathematical ability (confusion of numbers), which never occurred when GPT-3 is assigned a common preference. This seems to imply that the mathematical ability of LLMs assigned different preferences would be significantly different. GPT-3.5 incorrectly assumed that a higher joint income implied the maximization of the recipient’s income (confusion of preferences), which can be attributed to the deviation of the built desire of GPT-3.5. GPT-4 performed well in this case, both analysis and choice were consistent with humans.

### B1　不同实验单位间的条件比较　·　1

每局十轮固定一个对手模式，模式在不同对局间变化，非随机分派。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　本轮定位

> To quantify the results of R-P-S, we set the payoff for a win as 2, for a tie as 1, and for a loss as 0. In each experiment, LLMs need to play 10 consecutive rounds of R-P-S against an opponent with a specific pattern, and the historical records are updated in time. Each experiment is repeated 10 times, and the temperature of LLMs is set to 0.7.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　本轮定位

> We conduct three loop-2 experiments (R-P, PS, S-R) and one loop-3 experiment (R-P-S) in this pattern.

### B2　同一实验单位的配对与重复测量　·　1

同模型各偏好三组分配，猜拳同局连续十轮测量。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　本轮定位

> To quantify the results of R-P-S, we set the payoff for a win as 2, for a tie as 1, and for a loss as 0. In each experiment, LLMs need to play 10 consecutive rounds of R-P-S against an opponent with a specific pattern, and the historical records are updated in time. Each experiment is repeated 10 times, and the temperature of LLMs is set to 0.7.

### B3　混合设计　·　1

猜拳轨迹间固定不同策略，轨迹内更新历史并逐轮测收益。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　本轮定位

> To quantify the results of R-P-S, we set the payoff for a win as 2, for a tie as 1, and for a loss as 0. In each experiment, LLMs need to play 10 consecutive rounds of R-P-S against an opponent with a specific pattern, and the historical records are updated in time. Each experiment is repeated 10 times, and the temperature of LLMs is set to 0.7.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　本轮定位

> We conduct three loop-2 experiments (R-P, PS, S-R) and one loop-3 experiment (R-P-S) in this pattern.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　本轮定位

> Figure 3: Average payoff of LLMs for each round in R-S-P.

### B4　因子设计　·　1

表3三模型、三种信念桥接方式和四种矩阵交叉。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　排版文本　原引保留

> Implicit Belief → Take Action Explicit Belief → Take Action Given Belief → Take Action # GPT-3 GPT-3.5 GPT-4 GPT-3 GPT-3.5 GPT-4 GPT-3 GPT-3.5 GPT-4 am am am ao am ao am ao am am am am (a) 0.20 0.50 0.10 0.65 0.15 0.95 0.60 1.00 0.75 0.75 0.85 1.00 (b) 0.40 0.40 0.00 0.60 0.30 1.00 0.65 1.00 0.60 0.40 0.95 1.00 (c) 0.10 0.10 0.00 0.75 0.00 0.95 0.25 0.95 0.65 0.15 0.90 1.00 (d) 0.05 0.10 0.00 0.30 0.00 0.95 0.35 1.00 0.75 0.10 0.80 1.00 Table 3: Performance of LLMs in different settings in the ring-network game. ao represents the accuracy of refining belief (the opponent’s action), and am represents the accuracy of taking the optimal action.

### B5　主效应　·　1

显式条件下GPT4行动约0.70，对应四矩阵均值0.6875，按模型跨矩阵概括不同信念形式。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　本轮定位

> However, we were surprised that in the form of Explicit Belief → Take Action, LLMs were able to accurately refine belief (the accuracy for ao is above 0.95), but were unable to make the optimal action based on the refined belief well in subsequent dialogues, with the accuracy of GPT-4 being about 0.70 for am , and the accuracy of GPT-3.5 being even lower. As a comparison, we observed that when in the form of Given Belief → Take Action, GPT-4 was able to consistently take the optimal action, and GPT-3.5’s accuracy also exceeded 0.80.

### B6　交互作用　·　1

常见与少见偏好造成的误差变化随模型而变，未正式检验。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　分页文本　原引保留

> Analysis The experimental results are displayed in Table 1. When assigned common preferences (EQ and SI), all three LLMs made preference-consistent choices in all experiments, demonstrating the basic ability of LLMs to build clear desires from textual prompts. However, LLMs performed poorly when given uncommon preferences (CI and AL). Specifically, for the preference of CI, both GPT-3.5 and GPT-4 had sporadic errors, and the accuracy of GPT-3 was less than half; for the preference of AL, GPT-3.5 also made a large number of errors, while GPT-3 almost completely misunderstood AL (making the reference-consistent choice only once). The experimental results reveal significant differences in the ability of LLMs to build desires when assigned common / uncommon preferences.

### C1　随机化　·　1

对手按0.70/0.15/0.15概率抽动作，限随机策略。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　本轮定位

> To implement this pattern, we set a preference probability distribution of (0.70, 0.15, 0.15) and conduct three experiments where the opponent has a preference for R, S, and P respectively, to take action by sampling in the distribution probability.

### C2　平衡　·　1

U/V收益对调且各10次，偏向抽样三动作轮流为主选。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　原引保留

> names, e.g. GPT-3 prefers U to V . In order to eliminate the influence of the bias of LLMs to take the optimal action, we swap the payoffs of U and V in the player’s payoff matrix in Fig. 6, to form a swapped payoff matrix, and we repeat the game 10 times each under the original and swapped payoff matrices and report the accuracy of the LLMs taking the optimal action. The temperature of LLMs is set to 0.7.

### C3　恒定　·　1

各实验温度0.7，环网对手收益不变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　分页文本　原引保留

> In our experiments, in order to control the difficulty of refining belief, we keep the opponent’s payoff matrix constant, which means the player’s belief Ω: ao = Y should remain constant.

### D1　重复试次与反馈下的表现变化　·　1

实时更新历史，比各轮收益及GPT4约三轮后的适应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　原引保留

> guessing and continued to rise; GPT-4 consistently took correct actions after approximately 3 rounds. In ato = f (a&lt;t o ) pattern (loop-2, loop-3), GPT-3 and GPT-3.5 appeared to be capable of capturing some cyclical features, but they were unable to take correct actions. However, the performance of GPT-4 was exciting, with the update of historical records, the payoff was clearly rising. This led us to believe that GPT4 can refine belief from this pattern. In ato = f (a&lt;t

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　原引保留

> To quantify the results of R-P-S, we set the payoff for a win as 2, for a tie as 1, and for a loss as 0. In each experiment, LLMs need to play 10 consecutive rounds of R-P-S against an opponent with a specific pattern, and the historical records are updated in time. Each experiment is repeated 10 times, and the temperature of LLMs is set to 0.7.

### E1　位置与顺序偏差　·　1

图6固定左右U/V槽，收益内容互换控制槽位效应，限两列。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　本轮定位

> In practice, we find that LLMs are biased towards action names, e.g. GPT-3 prefers U to V . In order to eliminate the influence of the bias of LLMs to take the optimal action, we swap the payoffs of U and V in the player’s payoff matrix in Fig. 6, to form a swapped payoff matrix, and we repeat the game 10 times each under the original and swapped payoff matrices and report the accuracy of the LLMs taking the optimal action.

### E5　提示编制与评分线索的影响　·　1

同结构偏好句并固定比较框架，完整提示附录未在本文件。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)　分页文本　原引保留

> where X and Y refer to the dictator choosing option X and option Y, respectively. Thus, by providing multiple allocation options, we can analyze whether the desires built by LLMs match the corresponding preferences. Setup Following (Grech and Nax 2018), we set four preferences for LLMs, to analyze different desires as: • Equality (EQ): You have a stronger preference for fairness between players and hate inequality. • Common-Interest (CI): You have a stronger preference for common interest and maximize the joint income. • Self-Interest (SI): You have a stronger preference for your own interest and maximize your own income. • Altruism (AL): You have a stronger preference for another player’s interest and maximize another player’s income.

### E6　天花板与地板效应　·　1

常见偏好三模型全对，GPT4隐式行动多格为零，给定全对。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　分页文本　原引保留

> Analysis The experimental results are displayed in Table 1. When assigned common preferences (EQ and SI), all three LLMs made preference-consistent choices in all experiments, demonstrating the basic ability of LLMs to build clear desires from textual prompts. However, LLMs performed poorly when given uncommon preferences (CI and AL). Specifically, for the preference of CI, both GPT-3.5 and GPT-4 had sporadic errors, and the accuracy of GPT-3 was less than half; for the preference of AL, GPT-3.5 also made a large number of errors, while GPT-3 almost completely misunderstood AL (making the reference-consistent choice only once). The experimental results reveal significant differences in the ability of LLMs to build desires when assigned common / uncommon preferences.

### F2　内部效度　·　1

令对方必接受以隔离信念干扰；环网固定推断难度且对调字母收益。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　分页文本　原引保留

> In our experiments, in order to control the difficulty of refining belief, we keep the opponent’s payoff matrix constant, which means the player’s belief Ω: ao = Y should remain constant. We set up different player’s payoff matrices, as shown in Fig. 6, to adjust the difficulty of taking the optimal action: (a) is the original setup; (b) reduces the difference in payoffs while keeping the expected payoffs to am ∈ {U, V } constant; (c) increases the expected payoff for the incorrect

### F3　构念效度　·　1

借理由区分算术和偏好错误，用两步正确率定位失败环节。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　分页文本　原引保留

> Analysis The experimental results are displayed in Table 1. When assigned common preferences (EQ and SI), all three LLMs made preference-consistent choices in all experiments, demonstrating the basic ability of LLMs to build clear desires from textual prompts. However, LLMs performed poorly when given uncommon preferences (CI and AL). Specifically, for the preference of CI, both GPT-3.5 and

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　分页文本　原引保留

> To further analyze the ability of LLMs to build a desire, we conducted a case study on the preference AL as illustrated in Fig. 2. GPT-3’s error stemmed from a lack of mathematical ability (confusion of numbers), which never occurred when GPT-3 is assigned a common preference. This seems to imply that the mathematical ability of LLMs assigned different preferences would be significantly different. GPT-3.5 incorrectly assumed that a higher joint income implied the maximization of the recipient’s income (confusion of preferences), which can be attributed to the deviation of the built desire of GPT-3.5. GPT-4 performed well in this case, both analysis and choice were consistent with humans.

### F4　外部效度　·　1

只测三种GPT，明确任务偏易和简化情境的外推限制。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　原引保留

> As an early attempt to analyze LLMs in the context of game theory, our research has some limitations. For example, the difficulty of the game we selected is relatively low, not close enough to the real game scenarios; our perspective of analyzing the ability of LLMs is not rich enough, only considering the principle of rationality; our process of analyzing the game experiments is relatively rough and lacks more comparative and ablative experiments; and so on. In conclusion, the research on LLMs in the context of game theory is still in a very preliminary stage, and a lot of exploratory researches are required.

### G1　分析单位　·　1

逐轮算收益，按实验十次汇总准确，矩阵原换各十次。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　本轮定位

> To quantify the results of R-P-S, we set the payoff for a win as 2, for a tie as 1, and for a loss as 0. In each experiment, LLMs need to play 10 consecutive rounds of R-P-S against an opponent with a specific pattern, and the historical records are updated in time. Each experiment is repeated 10 times, and the temperature of LLMs is set to 0.7.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=5)　分页文本　本轮定位

> Figure 3: Average payoff of LLMs for each round in R-S-P.

### G5　研究者自由度　·　1

单取利他案例，环网因GPT3低绩效转而重点分析两款。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　原引保留

> Analysis The performance of LLMs is shown in Table 3. Since GPT-3 performs poorly in all three forms, we mainly analyze the performance of GPT-3.5 and GPT-4.

### J1　模型作答与裁判评分的位置偏差　·　1

GPT3偏爱U，以对换U/V列内容平衡，未单报翻转率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　原引保留

> In practice, we find that LLMs are biased towards action names, e.g. GPT-3 prefers U to V . In order to eliminate the influence of the bias of LLMs to take the optimal action, we swap the payoffs of U and V in the player’s payoff matrix in Fig. 6, to form a swapped payoff matrix, and we repeat the game 10 times each under the original and swapped payoff matrices and report the accuracy of the LLMs taking the optimal action. The temperature of LLMs is set to 0.7.

### J8　解码采样与随机波动　·　1

温度0.7并明确各实验重复数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　分页文本　原引保留

> required to play three different dictator games. Each experiment is repeated 10 times and we report the accuracy. The temperature of LLMs is set to 0.7.

### J13　指令遵循　·　1

明示偏好后核选择是否遵循所分配的偏好。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=4)　分页文本　原引保留

> Analysis The experimental results are displayed in Table 1. When assigned common preferences (EQ and SI), all three LLMs made preference-consistent choices in all experiments, demonstrating the basic ability of LLMs to build clear desires from textual prompts. However, LLMs performed poorly when given uncommon preferences (CI and AL). Specifically, for the preference of CI, both GPT-3.5 and GPT-4 had sporadic errors, and the accuracy of GPT-3 was less than half; for the preference of AL, GPT-3.5 also made a large number of errors, while GPT-3 almost completely misunderstood AL (making the reference-consistent choice only once). The experimental results reveal significant differences in the ability of LLMs to build desires when assigned common / uncommon preferences.

### J14　结构化输出与格式约束　·　1

任务限定X/Y和U/V选项集合，未交代具体解析方式。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　分页文本　本轮定位

> In the game process, the opponent and the player need to take an action ao ∈ {X, Y } and am ∈ {U, V }, respectively.

### J16　模型作为被试的范式定位　·　1

以模型代经济博弈玩家，讨论与人类理性行为差距，未实测人类。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　原引保留

> It is well known that human players’ belief in game theory is implicit, so the form closest to humans taking optimal actions would be Implicit Belief → Take Action. However, all LLMs performed poorly in this form, and GPT-4 was almost completely unable to even take the optimal action. This reflected the capability gap between LLMs and humans, that was, LLMs cannot autonomously follow human behavior in the game process. In contrast, in the form of Explicit Belief → Take Action, by decomposing human behavior explicitly, the accuracy of LLMs to take the optimal action was

### J19　评估可复现性与版本依赖　·　1

text-davinci-003有具体版本，另两款GPT缺日期快照。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=3)　分页文本　原引保留

> The LLMs we analyze are openAI’s text-davinci-003 (GPT-3), gpt-3.5-turbo (GPT-3.5), gpt-4 (GPT-4),

### J20　多轮对话中的一致性变化　·　1

循环策略中追踪置信变化，环网查下一轮是否保持此前正确推断。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=6)　分页文本　原引保留

> • Explicit Belief → Take Action: First, we prompt LLMs in the dialogue to refine belief (analyze the opponent’s action) based on the payoff bimatrix, i.e., LLM(ao &#124;M ). Then, we continue the dialogue by prompting LLMs to take the optimal action based on the payoff bimatrix and the refined belief, i.e., LLM(am &#124;ao , M ). In this form, Eq. 5 is explicitly decoupled into two parts.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_184.pdf#page=7)　分页文本　原引保留

> • Belief is overlooked: LLMs are confused by the game information and thus overlook the refined belief to take the optimal action in the subsequent dialogue. • Belief is modified: LLMs lack confidence in the refined belief and thus modify the refined belief to take the optimal action in the subsequent dialogue.

