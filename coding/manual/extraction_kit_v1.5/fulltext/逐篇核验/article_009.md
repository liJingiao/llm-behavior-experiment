# 009　CLadder: Assessing Causal Reasoning in Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_009.txt)　·　[历史编码 MD](../../../../../coding/results/article_009_coding.md)

**28 个物理页，33 项有证据，32 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 按因果图、查询和可识别条件生成符号答案及六步解释，模板化为不同常识程度的题目。主版10112题，旧版10560题。语法、困惑度、人工可读性和专家作答核查材料。
- 比较八种模型与GPT-4加入六步提示后的结果，另比较一例示范的类型与目标题型。旧版有四次步骤消融，版本结果分开看。
- 以终答正确率、节点边F1、图编辑距离、子任务和人工标注检查推理，再以ROSCOE评2000个回答的20项质量。

**与旧记录对照**　旧稿以未做正式交互检验否定描述性差距，还将随机抽样及标签配额列为不适用。当前二元表遗漏表8的F1离散度与J9重复量，亦遗漏C4跨故事变体按故事图查询匹配与去冗余。主表没有显著性检验。A6与C5只见于题目内部，不外推成模型行为分析。另按问句层级互斥分组和同题提示重测补入B1、B3。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 比较模型、是否用因果思维链、示范类型，旧版单独去掉不同步骤。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 以是非题正确率、节点和边F1、图编辑距离及推理质量等量化模型。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8) | 限制图规模以免算术难度混入，OpenAI系列比较时统一温度，另有同参数量的开源模型对。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9) | 明确识别计算负担和熟悉故事记忆可能混淆因果推理，分别限制图规模、重写故事并检验。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 提示收益依题目和常识程度不同，尤其旧版明确比较非常识数据上的改善。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 生成引擎求中介路径题的标准答案，模型研究只检验作答和步骤消融，未检验提示经中间变量影响作答的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 因果能力落实为图、查询、数据、二元真值与六步解释，用明确模板生成。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 三层推理、不同常识程度、列举的查询类型及多个模型版本是可识别水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=10)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 以多类题、终答、分步骤和整条推理链核验同一能力，并限定查询覆盖。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 100例人工与2000题自动评估未确认是同一批回答。人工可读性评输入，表8多分项本身不足以确认独立渠道复评对应输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8) | 以完整问句为单位，关联、干预、反事实三档互斥，表1各3160、3160、3792题合计10112题，表2比较各档准确率。共用故事或图的题可能有关联。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 各模型答同基准并各自跨阶梯与故事类别测量，另有GPT-4提示对照。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8) | 层级在完整问句间不同，每层同批题内比较GPT-4直接作答和CausalCoT。只认材料层设计，未作配对或混合模型检验。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20) | 模型与层级、示范类型与目标题型均交叉。图与查询有不兼容组合，不推及所有组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 表2、表6列各模型跨题型的准确率及相对改进，按阶梯与按常识程度也分别汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 比较提示对不同题型和常识程度带来的改进，旧版称在未见故事特别有利。属描述性比较。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20) | 按故事图查询设置近似等额是生成配额，未见先以基线划区组再在区组内分派受测单位。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 前置一个示范和固定六步指令均没有条件轮换方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 两版基准及不同模型版本只作比较，未以外生更新、断点或自然分配识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 随机抽题给人检查、均匀抽替换及随机抽取ROSCOE子样本。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20) | 正负答案等量，主版在各常识变体间按故事图查询组合近似配额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8) | 查询OpenAI模型均用温度0，两个开源模型参数量均为6.7B。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21) | 常识程度比较按同一故事图查询组合约束题量，替换单一变量保留图骨架，并剔除解法实质重复的图与处理结果配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=24) | 标准答案计算中有后门调整，模型正确率比较只按题型等分列，未将额外变量作为估计调整项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 人工可读性、专家答题及100例步骤评估均未交代隐去来源、条件或假设。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 通过前置一个示例比较迁移，未跟踪同一作答单位随连续练习或反馈的变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 单题内拼接先前推理且可前置例题，无跨题历史重置或残留检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21) | 改变故事常识性或示例题型没有对同一数值判断改变背景范围或锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 选项、示例及步骤有固定位置，未置换或测顺序影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20) | 真值Yes与No等量，使一概肯定不能因类别占优获益。只支持设计性防范。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 答案为是非题，ROSCOE连续分值是评价指标，未测量表端点或居中反应。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 虚构词用于隔离记忆，不是为隐去评估目的或预期答案的线索专门筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 逐类查询套用统一问句模板，统一六步指导和最终回答格式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 明确几种模型接近随机基线，设计时也为免计算瓶颈限制图规模。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 真值由规则推演，未检验同源预测和结果产生的共同方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 表8在2000个推理回答上给出标准差和分位数。仅支持离散度，未见表2准确率差的显著性检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 改写可能熟记的故事检验记忆捷径，旧版逐一移除问题步骤分析贡献。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 人工可读性和专家作答检验可理解与可解性，分步推理与真值核对补足终答。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=10)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 跨GPT与LLaMa等模型，列出两版结果，并指出未覆盖所有因果查询。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 以问题三元组为单位汇总正确率，人工100例与ROSCOE两千题另列。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 报告分层准确率和描述分布，未给图、故事或模型的群组随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 虽有题目抽样和故事配额，未以材料随机项或按材料重采样作泛化推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=24) | 一万题按覆盖和成本折中，未针对功效或区间精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 过滤无定义和平凡的图查询组合，限流时取随机子集，并明确人工标注数量。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=11)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 说有附加分析和早期探索不等于事前登记或明确标出哪些分析事先确定。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 平衡真值并未轮换答案位置，调整集模板也无选项交换。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 评冗余及重复未检验裁判是否偏好较长答案。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 反常识世界是题目设定，未操纵用户意见观察模型为迎合改变判断。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 规则真值、人工和ROSCOE用于评分，未测模型裁判对同源生成的偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9) | 前置一道已解示范，系统比较示范类别对不同目标题的改善。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 故事常识程度、示范题型和删步骤改变语义或推理要求，未比较等义指令稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 拼接前序推理但未改变长输入证据深度、位置或窗口裁切。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21) | OpenAI问答和GPT-4伪词生成均报告温度0，不外推至开源模型。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 表8实际度量词和步骤重复，均值均为0.02。不是据解码配置推断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21) | 限制伪词字符数、统计题长和计算困惑度均未检验子词切分差异。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21) | 为降低见过教科书故事的影响，生成反常识和无意义版本并比较表现。未直接核查训练库。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=10) | 质疑现有基准污染并报告本任务接近随机，不涉及跨代接近上限的诊断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 步骤评的是推理内容是否正确和相对参照是否缺步，未专门评估格式、限制或指令满足率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 规定逗号分开的图边、引号内查询名、概率格式及单词Yes或No。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22) | 测试假想世界推理和回答正确性，没有安全拒绝目标或越狱测量。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=10) | 人类专家解小样本用于题目质量检查，未以人类行为范式建模或直接比较人机行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 模型列表虽含参数规模，未按规模或计算量分析曲线、转折或阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 比较提示与推理得分，没有优化代理指标再核验真目标质量。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25) | 主版给gpt-4-1106-preview等标识，旧版GPT-3.5与GPT-4注明2023年5月调用。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26) | 将同题推理作为最终答复的上文，所评为推理链质量，没有跨对话轮追踪状态维持或改变可见历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=1)　作者构建自然语言因果题，按三层任务评估多模型并提出CausalCoT。开放数据及代码地址不等于锁定运行版本。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=2)　图1例题演示如何把分层条件概率用于后门调整，算得示例效应为负。常识、反常识和无意义故事用于排查记忆捷径。题中内容仅为假设场景。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=3)　概述GPT-4相差8.37个百分点。三层依次为关联、干预和反事实。可识别性是题目设计问题。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)　图2给生成路径。每条由问题、二元答案、解释组成，限制二值和三至四个节点以减轻算术负担，按模板表述。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)　因果引擎构造可识别答案。每图选二至五个故事，随机替换处理或结果、引入无意义词以隔离训练记忆。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)　定义图、概率、问句模板与六类子技能。表1为主版10112题，三层正类各50%，题量综合成本和覆盖考虑。核表1三层分别3160、3160、3792题，合计10112。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)　LanguageTool核语法，研究生随机读50题，GPT-2算困惑度，专家随机作答50题得82%。图4六步提示中数值与图1示例不同，不混成同一计算。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　拼接先前推理后要求单词判断。OpenAI温度0，明确GPT-4快照，LLaMa与Alpaca同为6.7B。表2报告主版总分、分层和按常识程度的结果。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)　反常识题提升9.65个百分点。表3逐步分析，另以ROSCOE评推理链。图5前置一例后比较示例类型与目标题型，限流时抽2000题。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=10)　仅覆盖常见查询，未穷举。CI引擎插件是后续构想，现有引擎用于生成答案，未给受测模型工具调用。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=11)　作者贡献说明新闻谬误探索没有纳入系统生成，明确有人负责后门调整集生成与ROSCOE评估。下半为文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=12)　参考文献包括数学插件、历史案例及教育因果研究，不能计入本次工具实验。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=13)　参考文献列出ROSCOE、MATH与反事实数据集，主要用于工具出处及比较。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=14)　参考文献含干预演算、相关到因果的另项工作与语法检查工具。文献访问日期不作API运行日。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=15)　参考文献包含GPT-4报告、工作草稿方法及因果推断教材，未新增运行条件。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=16)　参考文献含反事实故事、词频和常识推断工作，不算本篇模型分词实验。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=17)　参考文献含Alpaca、LLaMa和大规模能力基准，单列基准引文不能证明饱和检验。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=18)　参考文献末段含一般思维链、因果复述假说及指令训练，本文实施方式在第8和22页。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=19)　列选材的五本书与四篇论文。图6按处理和结果配对列图，省略明显重复结构，另述关联查询。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)　调整集和直接或间接效应均为题型。删去无定义、平凡或冗余配对。主版按故事、图、查询在三变体间近似配额，正负严格等量。文内十种配对与十二图的措辞不可简单等同。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)　表4将每类公式转问句。温度0生成短伪词，反常识版均匀抽取一个处理或结果替换。伪词字符上限没有涉及分词分析。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22)　列六步标准解释及实际提示，限定图边、查询类别、概率字段的形式，再把先前响应接入最终是非题。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=23)　续最终作答槽。附录C为因果图、混淆、中介和干预规则的理论基础，与模型实验回归须分开。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=24)　后门和反事实三步用于说明标准答案计算，表5旧版10560题，非主版样本量。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)　旧版表6列2023年5月调用和66.64%成绩，表7消融前四步。附录E另有100例人工正确性和2000题ROSCOE，不推定两组完全重合。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26)　表8对2000题报告均值、标准差、分位数。词与步骤重复各均值0.02，亦有缺步、冗余及覆盖度等。不能说论文完全未报告离散度。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=27)　表9按题型和技能比较已有数据集，未用所有这些数据集重新评测模型。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=28)　图9图注确认ROSCOE所评的是随机2000题的推理回答，具体分布以表8为依据。

## 已采纳的英文证据

### A1　自变量　·　1

比较模型、是否用因果思维链、示范类型，旧版单独去掉不同步骤。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> Table 2: Performance of all models on our CL ADDER dataset v1.5. We report the overall accuracy (Acc.), and also fine-grained accuracy by rung, and by degree of commonsense alignment, from commonsensical (Comm.), nonsensical (Nonsens.), to anti-commonsensical (Anti-C.).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> And amongst all, our C AUSAL C OT achieves the highest performance of 70.40%, which is substantially better than the vanilla GPT-4 by 8.37 points.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)　分页文本　本轮定位

> We ablate each of the four subquestions, and observe in Table 7 that classifying the query type and formalizing it has the most effect on the model’s performance, which might be because that they are the crucial formalization step in order to do the causal inference correctly.

### A2　因变量　·　1

以是非题正确率、节点和边F1、图编辑距离及推理质量等量化模型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)　分页文本　本轮定位

> our dataset D := {(qi , ai , ei )}N i=1 consists of N triples, each containing a question qi , binary answer ai ∈ {Yes, No}, and an explanation ei . Our main task is to test the accuracy of the prediction function f : q 7→ a, i.e., a LLM which maps a natural language causal question to an answer. Apart from directly evaluating the answer, we also compose the ground-truth explanations e to evaluate the reasoning steps of LLMs.

### A3　控制变量　·　1

限制图规模以免算术难度混入，OpenAI系列比较时统一温度，另有同参数量的开源模型对。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We use the OpenAI API with temperature 0 when querying these models.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)　分页文本　本轮定位

> Moreover, since LLMs struggle with calculation-heavy tasks [32, 91], and we are chiefly interested in causal reasoning abilities, we focus on graphs with few (three to four) variables, in various common configurations, to produce questions which are identifiable from the outset.

### A4　混淆变量　·　1

明确识别计算负担和熟悉故事记忆可能混淆因果推理，分别限制图规模、重写故事并检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)　分页文本　本轮定位

> However, it is very likely that at least some of the stories appear in the training data of many LLMs. Therefore, we also generate various anticommon sense and nonsensical variants of the stories, meant to isolate the effects of memorization.

### A5　调节变量　·　1

提示收益依题目和常识程度不同，尤其旧版明确比较非常识数据上的改善。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)　分页文本　原引保留

> Moreover, from the accuracy by empirical alignment level in Table 6, we can see that the original GPT-4 model performs the best on commonsensical data, but 5.34 points worse on nonsensical data. However, our C AUSAL C OT enhances the reasoning ability across all levels, with substantial improvement on anti-commonsensical data and nonsensical data, indicating that C AUSAL C OT is particularly beneficial on unseen data.

### A7　操作性定义　·　1

因果能力落实为图、查询、数据、二元真值与六步解释，用明确模板生成。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)　分页文本　本轮定位

> our dataset D := {(qi , ai , ei )}N i=1 consists of N triples, each containing a question qi , binary answer ai ∈ {Yes, No}, and an explanation ei . Our main task is to test the accuracy of the prediction function f : q 7→ a, i.e., a LLM which maps a natural language causal question to an answer. Apart from directly evaluating the answer, we also compose the ground-truth explanations e to evaluate the reasoning steps of LLMs.

### A8　水平数与类型　·　1

三层推理、不同常识程度、列举的查询类型及多个模型版本是可识别水平。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We include the latest GPT-4 [56] with 1T parameters by the time we conduct the experiments (i.e., gpt-4-1106-preview), the previous ChatGPT (i.e., GPT-3.5) with 175B parameters, and then a series of earlier models with instruction-tuning on the 175B GPT-3 (text-davinci-001, -002, and -003) [57].

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We also include open-source, more efficient models like LLaMa [93] and its instruction-tuned version Alpaca [92], both with the same number of parameters, 6.7B.

### A9　单一操作化的风险　·　1

以多类题、终答、分步骤和整条推理链核验同一能力，并限定查询覆盖。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)　分页文本　本轮定位

> To better understand the reasoning abilities of LLMs, we also perform an extensive analysis taking the entire reasoning chain of our C AUSAL C OT and the ground-truth explanations, to produce 20 fine-grained scores about the multi-step reasoning quality using the ROSCOE framework [25], and show detailed results in Appendix E.2.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=10)　分页文本　本轮定位

> However, we cover only some of the commonly studied causal queries spanning all three rungs.

### B1　不同实验单位间的条件比较　·　1

以完整问句为单位，关联、干预、反事实三档互斥，表1各3160、3160、3792题合计10112题，表2比较各档准确率。共用故事或图的题可能有关联。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)　分页文本　本轮定位

> We again draw from the causal inference literature to collect common query types in each rung. As illustrated in the “Sample a query type” box in Figure 2, for Rung 1, we can ask about probability distributions such as marginal probabilities and conditional probabilities. For Rung 2 questions, we can enquire average treatment effects (ATE) (“how will Y change if X changes from x to x′ ?”), or what constitutes a valid adjustment set that can block all backdoor spurious correlations between X and Y . Lastly, for Rung 3, we include counterfactuals (“what would happen to Y had X been x′ instead of x?”), average treatment effect on the treated (ATT) (“for the subpopulation whose X changed from x to x′ , how does their Y change on average?”), natural direct effect (NDE) (“what is the direct effect of X in Y , but not through the mediator?”), and natural indirect effect (NIE) (“what is the effect from X to Y through the mediator?”).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)　分页文本　本轮定位

> The dataset roughly balance across the query types, graph structures, stories, and ground truth answers (as seen in Figure 3). Note that some causal queries are only compatible with a subset of the graphs, thereby resulting in a slightly lower representation of those queries (such as the NDE and NIE).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> Table 2: Performance of all models on our CL ADDER dataset v1.5. We report the overall accuracy (Acc.), and also fine-grained accuracy by rung, and by degree of commonsense alignment, from commonsensical (Comm.), nonsensical (Nonsens.), to anti-commonsensical (Anti-C.).

### B2　同一实验单位的配对与重复测量　·　1

各模型答同基准并各自跨阶梯与故事类别测量，另有GPT-4提示对照。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> Table 2: Performance of all models on our CL ADDER dataset v1.5. We report the overall accuracy (Acc.), and also fine-grained accuracy by rung, and by degree of commonsense alignment, from commonsensical (Comm.), nonsensical (Nonsens.), to anti-commonsensical (Anti-C.).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We compare the performance of all models in Table 2.

### B3　混合设计　·　1

层级在完整问句间不同，每层同批题内比较GPT-4直接作答和CausalCoT。只认材料层设计，未作配对或混合模型检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)　分页文本　本轮定位

> We again draw from the causal inference literature to collect common query types in each rung. As illustrated in the “Sample a query type” box in Figure 2, for Rung 1, we can ask about probability distributions such as marginal probabilities and conditional probabilities. For Rung 2 questions, we can enquire average treatment effects (ATE) (“how will Y change if X changes from x to x′ ?”), or what constitutes a valid adjustment set that can block all backdoor spurious correlations between X and Y . Lastly, for Rung 3, we include counterfactuals (“what would happen to Y had X been x′ instead of x?”), average treatment effect on the treated (ATT) (“for the subpopulation whose X changed from x to x′ , how does their Y change on average?”), natural direct effect (NDE) (“what is the direct effect of X in Y , but not through the mediator?”), and natural indirect effect (NIE) (“what is the effect from X to Y through the mediator?”).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)　分页文本　本轮定位

> The dataset roughly balance across the query types, graph structures, stories, and ground truth answers (as seen in Figure 3). Note that some causal queries are only compatible with a subset of the graphs, thereby resulting in a slightly lower representation of those queries (such as the NDE and NIE).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> Table 2: Performance of all models on our CL ADDER dataset v1.5. We report the overall accuracy (Acc.), and also fine-grained accuracy by rung, and by degree of commonsense alignment, from commonsensical (Comm.), nonsensical (Nonsens.), to anti-commonsensical (Anti-C.).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> And amongst all, our C AUSAL C OT achieves the highest performance of 70.40%, which is substantially better than the vanilla GPT-4 by 8.37 points. Moreover, C AUSAL C OT also achieve the best performance across all three rungs of causal questions, with a monotonically decreasing performance as the rungs get higher, i.e., the questions get more difficult.

### B4　因子设计　·　1

模型与层级、示范类型与目标题型均交叉。图与查询有不兼容组合，不推及所有组合。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)　分页文本　原引保留

> The “balanced” benchmark (main benchmark in v1.5), containing 10,112 questions split between all stories, graphs, query types, and commonsensicalness, is balanced such that there are roughly the same number of questions for each distinct story-graph-query combination (ranging from 50-100 per combination) across the different variants: commonsense, anticommonsense, and nonsense.

### B5　主效应　·　1

表2、表6列各模型跨题型的准确率及相对改进，按阶梯与按常识程度也分别汇总。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> Table 2: Performance of all models on our CL ADDER dataset v1.5. We report the overall accuracy (Acc.), and also fine-grained accuracy by rung, and by degree of commonsense alignment, from commonsensical (Comm.), nonsensical (Nonsens.), to anti-commonsensical (Anti-C.).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> And amongst all, our C AUSAL C OT achieves the highest performance of 70.40%, which is substantially better than the vanilla GPT-4 by 8.37 points.

### B6　交互作用　·　1

比较提示对不同题型和常识程度带来的改进，旧版称在未见故事特别有利。属描述性比较。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)　分页文本　原引保留

> Moreover, from the accuracy by empirical alignment level in Table 6, we can see that the original GPT-4 model performs the best on commonsensical data, but 5.34 points worse on nonsensical data. However, our C AUSAL C OT enhances the reasoning ability across all levels, with substantial improvement on anti-commonsensical data and nonsensical data, indicating that C AUSAL C OT is particularly beneficial on unseen data.

### C1　随机化　·　1

随机抽题给人检查、均匀抽替换及随机抽取ROSCOE子样本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)　分页文本　本轮定位

> We selected a random subset of 50 questions from the dataset, and let a graduate student annotator go through the questions to judge whether they could understand them or not: 96% of the questions were deemed readable.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)　分页文本　本轮定位

> Lastly, we conducted a sanity check where one expert evaluator tried to solve a random sample of 50 questions from the dataset, and we recorded an accuracy of 82% on this task.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)　分页文本　本轮定位

> To transform a commonsensical story into an anti-commonsensical story, we apply one of these replacements sampled uniformly, resulting in stories such as:

### C2　平衡　·　1

正负答案等量，主版在各常识变体间按故事图查询组合近似配额。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)　分页文本　本轮定位

> The “balanced” benchmark (main benchmark in v1.5), containing 10,112 questions split between all stories, graphs, query types, and commonsensicalness, is balanced such that there are roughly the same number of questions for each distinct story-graph-query combination (ranging from 50-100 per combination) across the different variants: commonsense, anticommonsense, and nonsense.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)　分页文本　本轮定位

> Furthermore, we balance the distribution of correct answers so that there are the same number of “yes”s and “no”s.

### C3　恒定　·　1

查询OpenAI模型均用温度0，两个开源模型参数量均为6.7B。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We use the OpenAI API with temperature 0 when querying these models.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We also include open-source, more efficient models like LLaMa [93] and its instruction-tuned version Alpaca [92], both with the same number of parameters, 6.7B.

### C4　匹配　·　1

常识程度比较按同一故事图查询组合约束题量，替换单一变量保留图骨架，并剔除解法实质重复的图与处理结果配对。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=19)　分页文本　本轮定位

> We omit CGTEs that trivially resemble existing ones.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)　分页文本　本轮定位

> To generate all the causal graphs and CGTEs here, we iterate all commonly used ones within four nodes in the CI books, and omit CGTEs whose solution by CI methods trivially resembles existing ones.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)　分页文本　本轮定位

> The “balanced” benchmark (main benchmark in v1.5), containing 10,112 questions split between all stories, graphs, query types, and commonsensicalness, is balanced such that there are roughly the same number of questions for each distinct story-graph-query combination (ranging from 50-100 per combination) across the different variants: commonsense, anticommonsense, and nonsense.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=21)　分页文本　本轮定位

> To transform a commonsensical story into an anti-commonsensical story, we apply one of these replacements sampled uniformly, resulting in stories such as:

### E2　默认赞同　·　1

真值Yes与No等量，使一概肯定不能因类别占优获益。只支持设计性防范。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=20)　分页文本　原引保留

> Furthermore, we balance the distribution of correct answers so that there are the same number of “yes”s and “no”s.

### E5　提示编制与评分线索的影响　·　1

逐类查询套用统一问句模板，统一六步指导和最终回答格式。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=6)　分页文本　本轮定位

> Finally, for the query q, we instantiate each query type in our dataset following our question templates in Appendix A.5 such that the questions can always be answered with “yes” or “no”.

### E6　天花板与地板效应　·　1

明确几种模型接近随机基线，设计时也为免计算瓶颈限制图规模。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> Models such as the earlier, non-instructiontuned GPT-3, and both LLaMa and Alpaca are around random performance.

### F1　统计结论效度　·　1

表8在2000个推理回答上给出标准差和分位数。仅支持离散度，未见表2准确率差的显著性检验。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26)　分页文本　本轮定位

> Mean Std Min 25% 50% 75% Max Faithfulness 0.89 0.02 0.83 0.88 0.89 0.90 0.93 Informativeness Step 0.88 0.01 0.83 0.87 0.88 0.89 0.92 Informativeness Chain 0.88 0.03 0.76 0.87 0.89 0.90 0.96 Faithfulness Word 0.95 0.01 0.92 0.94 0.95 0.96 0.97 Repetition Word 0.02 0.02 -0.00 0.00 0.02 0.04 0.05 Repetition Step 0.02 0.01 -0.00 0.00 0.01 0.03 0.06

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26)　分页文本　本轮定位

> Table 8: Statistics of ROSCOE scores evaluated on answers from C AUSAL C OT on 2,000 randomly sampled questions from our dataset.

### F2　内部效度　·　1

改写可能熟记的故事检验记忆捷径，旧版逐一移除问题步骤分析贡献。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)　分页文本　本轮定位

> However, it is very likely that at least some of the stories appear in the training data of many LLMs. Therefore, we also generate various anticommon sense and nonsensical variants of the stories, meant to isolate the effects of memorization.

### F3　构念效度　·　1

人工可读性和专家作答检验可理解与可解性，分步推理与真值核对补足终答。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)　分页文本　本轮定位

> We selected a random subset of 50 questions from the dataset, and let a graduate student annotator go through the questions to judge whether they could understand them or not: 96% of the questions were deemed readable.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=7)　分页文本　本轮定位

> Lastly, we conducted a sanity check where one expert evaluator tried to solve a random sample of 50 questions from the dataset, and we recorded an accuracy of 82% on this task.

### F4　外部效度　·　1

跨GPT与LLaMa等模型，列出两版结果，并指出未覆盖所有因果查询。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We include the latest GPT-4 [56] with 1T parameters by the time we conduct the experiments (i.e., gpt-4-1106-preview), the previous ChatGPT (i.e., GPT-3.5) with 175B parameters, and then a series of earlier models with instruction-tuning on the 175B GPT-3 (text-davinci-001, -002, and -003) [57].

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We also include open-source, more efficient models like LLaMa [93] and its instruction-tuned version Alpaca [92], both with the same number of parameters, 6.7B.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=10)　分页文本　本轮定位

> However, we cover only some of the commonly studied causal queries spanning all three rungs.

### G1　分析单位　·　1

以问题三元组为单位汇总正确率，人工100例与ROSCOE两千题另列。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=4)　分页文本　本轮定位

> our dataset D := {(qi , ai , ei )}N i=1 consists of N triples, each containing a question qi , binary answer ai ∈ {Yes, No}, and an explanation ei . Our main task is to test the accuracy of the prediction function f : q 7→ a, i.e., a LLM which maps a natural language causal question to an answer. Apart from directly evaluating the answer, we also compose the ground-truth explanations e to evaluate the reasoning steps of LLMs.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26)　分页文本　本轮定位

> Table 8: Statistics of ROSCOE scores evaluated on answers from C AUSAL C OT on 2,000 randomly sampled questions from our dataset.

### G5　研究者自由度　·　1

过滤无定义和平凡的图查询组合，限流时取随机子集，并明确人工标注数量。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)　分页文本　本轮定位

> We experienced some rate-limiting in the fine-grained analysis of LLMs that are only accessible through a web API. As a result, we occasionally had to evaluate on a subset of 2K random samples.

### J5　少样本示例选择与排列　·　1

前置一道已解示范，系统比较示范类别对不同目标题的改善。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)　分页文本　本轮定位

> Namely, we keep our C AUSAL C OT NDE 30 framework, and prepend a reasoning example of query type i, and NIE then calculate how much improvement it can bring when models answer new questions of query type j.

### J8　解码采样与随机波动　·　1

OpenAI问答和GPT-4伪词生成均报告温度0，不外推至开源模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We use the OpenAI API with temperature 0 when querying these models.

### J9　生成重复与文本退化　·　1

表8实际度量词和步骤重复，均值均为0.02。不是据解码配置推断。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26)　分页文本　本轮定位

> Mean Std Min 25% 50% 75% Max Faithfulness 0.89 0.02 0.83 0.88 0.89 0.90 0.93 Informativeness Step 0.88 0.01 0.83 0.87 0.88 0.89 0.92 Informativeness Chain 0.88 0.03 0.76 0.87 0.89 0.90 0.96 Faithfulness Word 0.95 0.01 0.92 0.94 0.95 0.96 0.97 Repetition Word 0.02 0.02 -0.00 0.00 0.02 0.04 0.05 Repetition Step 0.02 0.01 -0.00 0.00 0.01 0.03 0.06

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=26)　分页文本　本轮定位

> Table 8: Statistics of ROSCOE scores evaluated on answers from C AUSAL C OT on 2,000 randomly sampled questions from our dataset.

### J11　测试集污染与数据泄漏　·　1

为降低见过教科书故事的影响，生成反常识和无意义版本并比较表现。未直接核查训练库。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=5)　分页文本　本轮定位

> However, it is very likely that at least some of the stories appear in the training data of many LLMs. Therefore, we also generate various anticommon sense and nonsensical variants of the stories, meant to isolate the effects of memorization.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=9)　分页文本　本轮定位

> From the accuracy by commonsense alignment degree in Table 2, we can see the original GPT-4 model performs the worst on the anticommonsensical subset (1.8 points lower than that on the commonsensical subset).

### J14　结构化输出与格式约束　·　1

规定逗号分开的图边、引号内查询名、概率格式及单词Yes或No。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22)　分页文本　本轮定位

> The diagram should simply consist of edges denoted in "var1 -&gt; var2" format, separated by commas.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=22)　分页文本　本轮定位

> Based on all the reasoning above, output one word to answer the initial question with just "Yes" or "No".

### J19　评估可复现性与版本依赖　·　1

主版给gpt-4-1106-preview等标识，旧版GPT-3.5与GPT-4注明2023年5月调用。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=8)　分页文本　本轮定位

> We include the latest GPT-4 [56] with 1T parameters by the time we conduct the experiments (i.e., gpt-4-1106-preview), the previous ChatGPT (i.e., GPT-3.5) with 175B parameters, and then a series of earlier models with instruction-tuning on the 175B GPT-3 (text-davinci-001, -002, and -003) [57].

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_009.pdf#page=25)　分页文本　本轮定位

> GPT-4 (queried in May 2023)

