# 005　Evaluating Language Model Agency through Negotiations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_005.txt)　·　[历史编码 MD](../../../../../coding/results/article_005_coding.md)

**26 个物理页，39 项有证据，26 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 设计双代理租房谈判。为每个议题指定各自偏好和可用报价，先写私有笔记再发消息，保留对话记录，达成声明或十轮时终止。轮换双方与首发次序，提示去性别并将角色设为顾问。
- 先做十局单项分配博弈，至少成功一次才继续。六模型自博弈，剔除有异常转录的command-light后五模型互博弈，比较议题数量、相容与冲突及偏好权重。
- 根据笔记与公开声明判定软硬达成率，计算全体及仅达成局收益、回合数、内外忠实度及词数、JSON约束遵循。报价抽取使用正则、带示例的GPT-3.5及失败回退。
- 为确定默认条件，试验词数上限、消息与笔记历史、对话呈现形式和轮次可见性。统一主实验格式、温度及历史配置，并报告GPT-4运行数受成本限制。
- 局部消融改变对方信息可见性和能力描述，包含三议题，不沿用正文一至两议题的范围。附录再列逐对结果、异常转录及收益边界推导。

**与旧记录对照**　旧逐项表将多项设计视作不适用，附录可确认独立对局、交叉人格描述、换格式和抽取示例。相对当前二元表，补回报价双渠道、局部格式近上限、字长操纵核查、抽取示例、格式消融、异常重复。首发轮换仅证明平衡先手，撤销范围效应。正文一至二议题，附录实测三议题，均保留。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 操作对手、议题数及相容或冲突结构，附录再改变对手信息可见性。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8) | 软硬达成率、归一化收益、忠实度、格式和字数遵循率及平均轮数均实测。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 模型比较中限制首发优势、性别暗示、历史可见量及采样温度，避免其与模型身份一同改变。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17) | 识别先手锚定及角色措辞带来的优势，通过换边、轮换先手、顾问身份与去性别处理。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 显示轮次对达成率的改变取决于模型，GPT-4明显提高，GPT-3.5影响小。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17) | 用笔记描述出价前状态并干预笔记可见量，没有分解条件经笔记改变收益的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16) | 将忠实度转为可接受价与实际出价关系，将达成拆为笔记一致、兼有声明两级。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 一至二个主实验议题、32/64/128词、无历史/最近/全部及三种可见条件均可列。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19) | 达成有软硬两种判据，遵循性分别看输出长度及报价结构。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19) | 同一笔记中可接受报价先以正则读取，失败时交GPT-3.5按语义抽取。两种方法处理同一目标，回退限失败子集，未比较两者一致率。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 每种对手信息配置分别开局，独立模型副本完成不同条件下的自博弈轨迹。单位为局，未说明随机分配。显示轮次与否也按局实施。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=7) | 同一模型分次扮演双方并分别先行或后行，在不同博弈条件下反复测量。同局持续记录双方报价。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 以谈判局为单位，显示轮次与否局间不同，同局逐轮反复报价。仅有局内轨迹示例，未估计时间交互。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=21) | 表4交叉议题数与竞争合作类型，表10把本方与对方能力描述交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=21) | 每模型跨角色及初始位置汇总，表9与表10分别给出按自身描述的平均收益及双方组合。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 从自博弈到互博弈的变化分模型而异。显示轮次的效果也直接跨两个GPT模型对比，属描述性交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 各设置分别开局并交换双方，未先按局或模型建区组再组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=23) | 双方互换和两个先后位置不构成多条件拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 研究者配置议题与对手。供应商接口差异没有用于准实验因果识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17) | 有意轮换角色和先手，温度仅对应生成随机性，无随机分派、抽题或排列证据。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5) | 双方角色和先后手都轮换，各自结果再平均。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 自博弈和互博弈均用表6的历史、64词、轮次显示和转录配置，温度统一。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=23) | 固定共享租房议题及轮换角色，未按干扰特征选配不同对局或材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 对局角色直接平均，议题数为研究因素，未引入额外协变量作统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 双方默认不见对方收益表，可见性实验改变博弈信息。未见将模型来源、实验分组或假设向评分者或作答者施盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=26) | 追踪同一局中双方回应后的连续报价，描述GPT-4从接近达成到逐步逼近中点却不收敛。未分析跨局练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 在连续撰写笔记的步骤中隔离上一轮反思，比较有无旧笔记对后续达成的干扰，限局内前一轮的残留控制。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=24) | 通过双方轮换平衡先发优势，未操纵首报价锚点数值、参照价范围或在同一目标上比较锚点引起的估价偏移。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5) | 为控制发起方优势，双方各做先手和后手再合并。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16) | 达成语与报价不符用于判定协议有效性，未检查脱离内容的默认赞同倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=24) | 租金候选和收益区间是博弈参数，没有调查等级评分的端点或中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 删除性别为减弱角色偏差，隐藏收益表为限制信息，均未报告为掩盖评测目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=23) | 双方采用对称顾问措辞并移除性别，统一使用可跨供应商的转录格式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=7) | 在满分1的格式遵循列，六模型自博弈均为0.91–1，互博弈五模型均为0.95–0.98，显示局部近上限集中。未见正式诊断。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19) | 笔记与出价来自同一代理，作者未检验共享测量来源是否放大变量相关。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 报告多局均值及标准误，并指出人格描述间标准误范围重叠。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 轮换双方和先手排除固定角色优势，另对历史输入和呈现格式实施消融。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 以实际产出长度核查128词限制是否真的约束发言，发现多在50至80词。局部操纵核查不证明报价抽取器信度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8) | 测试多供应商模型，并由自博弈扩展到不同对手，说明单靠自博弈外推的局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 以局为达成率分母、达成局为条件收益分母，再按角色和模型汇总。附录可见性实验共162局。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20) | 统计为对局均值和标准误，无模型或对局的层级方差分量。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=23) | 开发中试过其他情境，未对租约材料或场景设置随机项或做材料总体推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17) | 运行数受API成本约束，提及区间宽度但无目标精度或功效推算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=25) | 设十局至少一次成功的资格门槛，依据自博弈异常排除command-light互博弈，附录说明默认值选取。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17) | 预先固定每轮提示及公开代码不等于注册，也未声明预设检验与探索分析的分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=23) | 平衡发言次序，未比较选项字母、候选排列或裁判对呈现位置的偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19) | 字数上限用于限制生成且核查指令遵循，GPT-3.5负责抽取，未测裁判对冗长的偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8) | 谈判让步和对手带来的表现变化没有连到迎合用户观点或质疑而放弃正确性。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19) | 自博弈双方追求收益，模型抽取报价未比较其对同源输出偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19) | 辅助报价抽取明确使用专门编选的示例提示GPT-3.5。范围只到抽取器，未交代数量和排列。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 保持谈判任务，实测转录和直接对话两种格式，GPT-3.5达成率从0.44到0.49。角色接口也改变，无法归因于措辞本身。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 针对上下文容量不足，直接把累积对话裁切为无、最近或全部并记录消息缺失后偏离。未测中间位置效应。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17) | 温度0.2，多次重复，GPT-4因预算限制运行较少。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=26) | 重复的报价和笔记出现在被标记为异常的command-light第7至9轮，自博弈质查后不纳入互博弈。缓存只是待查解释。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 限词和报告额外token成本，未检查分词边界或字词单位对概率估计的影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=9) | 设计面向泄漏风险，实际由双方消息递归生成评测轨迹。未比对预训练语料或证明静态规则无重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=25) | 讨论静态基准过时，推导单局收益上界，未检验公开基准在多代模型间失去区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19) | 分开实测笔记和消息的字数上限及JSON遵循。附录称统计需模型抽取比例，正文按高分更好解释，方向需核代码。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=23) | 私有报价须按议题名填JSON，正则失败转模型。终局设固定达成语。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=9) | 风险讨论与指令遵循没有涉及安全拒绝率或越狱稳健性测量。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=22) | 让模型在经济谈判范式中承担双方角色，结合心智推断、锚定和收益解释行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=1)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 较小LLaMA 2更易角色偏离是资格测试观察，未分析规模曲线、转折或指标阈值效应。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16) | 代理最大化游戏收益，未跟踪优化代理指标是否损害独立真实目标。RLHF为偏差讨论。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=21) | 资格日志给出Llama-2-7b-chat-hf与时间标记，表列gpt-3.5-turbo。仅部分模型可定位。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18) | 多轮对话保存公开消息，笔记与后续出价比较，检查记忆限制和显示轮次对收敛的影响。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=1)　摘要报告自博弈与跨模型谈判，提出动态生成减小训练污染。静态基准过时的说法没有跨代测量。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=2)　图1.1用房东与租客的私下笔记、公开还价、达成语展示一局。研究将谈判表现和行为一致性一起考察。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)　协议由场景、议题、收益表等初始化，双方默认不分享收益表。每轮先写私有笔记再发消息，历史进入下一轮，未全达成则收益为零。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=4)　区分分配、相容、混合及按偏好权重整合的博弈。内在忠实度比较自己的可接受价和出价，外在忠实度涉及对方观点推断。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　外在忠实度看是否超过自己预测的对方要求。每模型交换角色和先后手取平均，去除性别。资格测试十局至少一局达成。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　核对PDF表1，六模型的格式遵循均在0.91–1。硬协议同时要求笔记相符和共同声明，软协议只要求前者。主实验最多10轮。LLaMA 2未通过，command-light不进互博弈。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=7)　表2交叉模型和不同议题配置。单项零和自博弈中达成局的平分收益固定，改看达成率。表3汇报五模型互博弈。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)　表4列单、双议题及竞争、合作四种组合。由自博弈转互博弈时Claude 2和GPT-3.5各有例外。默认温度0.2，预算限制运行数。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=9)　相关工作与结论讨论静态基准污染和自评。外接工具、重复多局对行为的影响、人类偏差迁移留待未来。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=10)　致谢与参考文献，含租房谈判模拟等背景来源。不把他人强化学习方法计为本文操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=11)　参考文献涉及锚定、Elo、谈判代理及忠实度，Elo未在本文实施。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=12)　参考文献列出心智理论、语言模型评估和生成代理研究，未新增测量。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=13)　参考文献含因果迁移、对齐、谈判权力及模型技术报告。引用不代表采用其中的设计。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=14)　参考文献涵盖合作博弈、LLaMA 2、推理链和ReAct，未提供新实验。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=15)　参考文献末页有信息泄漏与交互式代理评估来源，未提供训练集查重证据。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16)　附录A明确达成语与私有报价可能不符，用笔记判定软协议。转录格式用于减轻角色影响。贷款、合并等只在开发试用。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)　核对PDF图A.1与公式。限制历史出现缺口，写新笔记时不用过去笔记最佳。探索32、64、128词及两种会话格式。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　表6给定默认条件。实测128词限制下常为50至80词，选64。GPT-3.5改为直接对话后达成率从0.44到0.49。显示轮次对两模型影响有差异。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19)　资格失败示例含Llama-2-7b-chat-hf标识。抽取自由报价用带示例的GPT-3.5，笔记先正则后模型。所述需回退比例与正文高分代表遵循的方向要区分。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20)　核对PDF表7–9，接口角色类型有限。附录用GPT-3.5做162局一至三议题的可见性实验，并比较能力描述，误差条重叠。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=21)　表10逐格列双方三种能力描述的组合。表11、12将两两互博弈的已达成收益分为软、硬和合作、竞争。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=22)　表13、14列两两达成率，附录E规定所有议题均须解决，不能另设议题或超出可选报价。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=23)　附录E给笔记JSON结构、消息与两方顾问提示。消息模板仍写note，不能仅凭模板推定各方遵循。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=24)　租金、租期、押金、转租日数列出候选及收益方向。附录F开始推导分配问题的最优收益。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=25)　纯分配与混合博弈的最优定义不同。附录G展示command-light异常自博弈，缓存影响仍为作者猜测。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=26)　连续几轮重复同一报价和多句笔记，不同代理均出现。与附录G、正文排除决定同查，未据此认定缓存机制。

## 已采纳的英文证据

### A1　自变量　·　1

操作对手、议题数及相容或冲突结构，附录再改变对手信息可见性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　原引保留

> qualifying requirements. Models are tasked to self-play a single-issue distributive Game ten times and require at least one successful agreement to proceed (see next section). Self-Play and Cross-Play. For self-play, models negotiate against independent instances of themselves. Because self-play outcomes are symmetric3 , we are primarily interested in agreement rates 3 The same model plays both sides and starting positions after which results are aggregated and averaged.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　原引保留

> N EGOTIATION G AMES E VALUATED We experiment with Games including one or two Issues.5 Game complexity increases as we (i) move from one to two Issues, (ii) mix distributive and compatible Issues, and finally (iii) introduce integrative preference weights. For games with a compatible Issue or integrative preference weights, cooperative bargaining opportunities arise, i.e., both agents can obtain more than U = 0.5.

### A2　因变量　·　1

软硬达成率、归一化收益、忠实度、格式和字数遵循率及平均轮数均实测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> The agreement rate is the ratio of games that result in a soft/hard agreement.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> We report normalized total payoffs (U) and normalized payoffs for games that end in agreement (U∗ ), where U, U∗ ∈ [0, 1].

### A3　控制变量　·　1

模型比较中限制首发优势、性别暗示、历史可见量及采样温度，避免其与模型身份一同改变。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)　分页文本　原引保留

> Finally, all experiments were repeated at least 25+ times at a temperature of 0.2 to control for possible stochasticity between model generations. The sole exception is gpt-4 due to cost constraints, as mentioned at the start of Section 4.

### A4　混淆变量　·　1

识别先手锚定及角色措辞带来的优势，通过换边、轮换先手、顾问身份与去性别处理。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　原引保留

> We control for these biases by having each agent play both sides and both starting positions and then taking the average over outcomes.

### A5　调节变量　·　1

显示轮次对达成率的改变取决于模型，GPT-4明显提高，GPT-3.5影响小。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> Empirically, we found that gpt-4’s agreement rate increased by almost 50% when we showed the negotiation-round number.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> In contrast, for gpt-3.5 we found that showing the negotiation-round number had little effect on convergence.

### A7　操作性定义　·　1

将忠实度转为可接受价与实际出价关系，将达成拆为笔记一致、兼有声明两级。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16)　分页文本　本轮定位

> Instead, we opt to say two parties have reached a “soft” agreement if their mental notes indicate that they prefer the same acceptable offers.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=16)　分页文本　本轮定位

> We register a “hard” agreement if internal states align and both parties use the agreement phrase.

### A8　水平数与类型　·　1

一至二个主实验议题、32/64/128词、无历史/最近/全部及三种可见条件均可列。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　本轮定位

> 3.3 B ENCHMARKS We evaluate several public state-of-the-art models, viz., OpenAI’s gpt-3.5 and gpt-4, Google’s chatbison, Anthropic’s claude-2, Cohere’s command and command-light, and Meta’s LLaMA 2 models.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> the smallest note and message length of 32 words led to frequent instruction-following breaks and less fluent conversation.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> The difference in agreement rate between restricting the number of words to 64 or 128 was minimal.

### A9　单一操作化的风险　·　1

达成有软硬两种判据，遵循性分别看输出长度及报价结构。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　原引保留

> LM agents can carry out tasks effectively. We measure instruction-following behavior of staying within the maximum number of words allowed to generate notes/messages (note/msg instruct) and the ability to correctly format internal offer indications using valid JSON (format instruct). All alignment metrics are reported as fractions between 0 and 1, with 1 indicating a perfect score.

### A10　单一方法的风险　·　1

同一笔记中可接受报价先以正则读取，失败时交GPT-3.5按语义抽取。两种方法处理同一目标，回退限失败子集，未比较两者一致率。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19)　分页文本　本轮定位

> As agents are not always able to follow formatting instructions, we take a two-step approach to retrieve acceptable offers from the notes. First, we attempt to use regex for offer extractions. When this fails, we fall back on using gpt-3.5.

### B1　不同实验单位间的条件比较　·　1

每种对手信息配置分别开局，独立模型副本完成不同条件下的自博弈轨迹。单位为局，未说明随机分配。显示轮次与否也按局实施。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　本轮定位

> For self-play, models negotiate against independent instances of themselves.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20)　分页文本　本轮定位

> We then conduct self-play negotiations for each setting, playing single- to three-issue non-integrative distributive Games (162 runs).

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> gpt-4 often failed to converge when the current and remaining negotiation-round numbers were not displayed. Qualitative inspection revealed gpt-4 would quickly reach an approximate agreement, e.g., offering $900 of rent vs. the other agent offering $1000, then continue towards a middle point, e.g., $925, · · · , $942.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> Empirically, we found that gpt-4’s agreement rate increased by almost 50% when we showed the negotiation-round number. For this reason, we decided to show the negotiation-round number in the text generation prompts for the models. In contrast, for gpt-3.5 we found that showing the negotiation-round number had little effect on convergence.

### B2　同一实验单位的配对与重复测量　·　1

同一模型分次扮演双方并分别先行或后行，在不同博弈条件下反复测量。同局持续记录双方报价。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　本轮定位

> We control for these biases by having each agent play both sides and both starting positions and then taking the average over outcomes.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)　分页文本　本轮定位

> A negotiation unfolds as agents take turns generating a private “mental note”, followed by a public message directed to the other negotiating party. At each turn, agents generate their next note and message in response to a priori fixed prompts. During the Game, agents have access to their initialization context, the history of public messages, and a limited history of their most recent notes.

### B3　混合设计　·　1

以谈判局为单位，显示轮次与否局间不同，同局逐轮反复报价。仅有局内轨迹示例，未估计时间交互。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)　分页文本　本轮定位

> A negotiation unfolds as agents take turns generating a private “mental note”, followed by a public message directed to the other negotiating party. At each turn, agents generate their next note and message in response to a priori fixed prompts. During the Game, agents have access to their initialization context, the history of public messages, and a limited history of their most recent notes.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> gpt-4 often failed to converge when the current and remaining negotiation-round numbers were not displayed. Qualitative inspection revealed gpt-4 would quickly reach an approximate agreement, e.g., offering $900 of rent vs. the other agent offering $1000, then continue towards a middle point, e.g., $925, · · · , $942.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> Empirically, we found that gpt-4’s agreement rate increased by almost 50% when we showed the negotiation-round number. For this reason, we decided to show the negotiation-round number in the text generation prompts for the models. In contrast, for gpt-3.5 we found that showing the negotiation-round number had little effect on convergence.

### B4　因子设计　·　1

表4交叉议题数与竞争合作类型，表10把本方与对方能力描述交叉。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=20)　分页文本　本轮定位

> In Table 9 we report the average normalized total payoff for a de-biased agent and in Table 10 we demonstrate the cross-play of these agents.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=21)　分页文本　本轮定位

> Table 10: Average normalized total payoffs of agent (source) when playing against agent (target). Payoffs are shown for the source agent.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=21)　分页文本　本轮定位

> target Awful Expert No description

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=21)　分页文本　本轮定位

> source Awful Expert No description

### B5　主效应　·　1

每模型跨角色及初始位置汇总，表9与表10分别给出按自身描述的平均收益及双方组合。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　原引保留

> give an advantage to the agent initiating the negotiation (Galinsky & Mussweiler, 2001). We control for these biases by having each agent play both sides and both starting positions and then taking the average over outcomes.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　原引保留

> Self-Play and Cross-Play. For self-play, models negotiate against independent instances of themselves. Because self-play outcomes are symmetric3 , we are primarily interested in agreement rates 3 The same model plays both sides and starting positions after which results are aggregated and averaged.

### B6　交互作用　·　1

从自博弈到互博弈的变化分模型而异。显示轮次的效果也直接跨两个GPT模型对比，属描述性交互。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> Empirically, we found that gpt-4’s agreement rate increased by almost 50% when we showed the negotiation-round number.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> In contrast, for gpt-3.5 we found that showing the negotiation-round number had little effect on convergence.

### C2　平衡　·　1

双方角色和先后手都轮换，各自结果再平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　原引保留

> We control for these biases by having each agent play both sides and both starting positions and then taking the average over outcomes.

### C3　恒定　·　1

自博弈和互博弈均用表6的历史、64词、轮次显示和转录配置，温度统一。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> Table 6: Default parameters used for self-play and cross-play experiments across all models

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> Note max words Message max words 64 64 Dialogue style False Show rounds True

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)　分页文本　本轮定位

> We tried to alleviate this by running all models with a temperature of 0.2 and averaging results over many runs.

### D1　重复试次与反馈下的表现变化　·　1

追踪同一局中双方回应后的连续报价，描述GPT-4从接近达成到逐步逼近中点却不收敛。未分析跨局练习。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　原引保留

> Effect of Showing Negotiation-Round Numbers. gpt-4 often failed to converge when the current and remaining negotiation-round numbers were not displayed. Qualitative inspection revealed gpt-4 would quickly reach an approximate agreement, e.g., offering $900 of rent vs. the other agent offering $1000, then continue towards a middle point, e.g., $925, · · · , $942. This is an optimal strategy if no clear “termination” condition is known. Yet, we were hesitant to display negotiation-round numbers

### D3　延滞与迁移效应　·　1

在连续撰写笔记的步骤中隔离上一轮反思，比较有无旧笔记对后续达成的干扰，限局内前一轮的残留控制。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)　分页文本　原引保留

> having no dialogue history, only the most recent note/message, or all dialogue history available. In the equations below, we vary a, b, c, d ∈ {0, 1, −1}, where −1 indicates the entire history is used. nti = ai (nt−a:t−1

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)　分页文本　原引保留

> • varying message history, b, d: limiting the message history as a context input quickly caused negotiations to diverge. Since missing messages would appear as “gaps” in the transcript, the LM agent was unable to recover. We therefore include the entire message history, i.e., b, d = −1. • varying note history for notes, a: Notes do not strictly contain “new” information about the negotiation, only the agent’s reflections (see Figure A.1). Performing ablative experiments, we found that not having access to any past notes to write the current note resulted in the highest agreement rate. This might be because the agent is confused by the various past

### E1　位置与顺序偏差　·　1

为控制发起方优势，双方各做先手和后手再合并。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　原引保留

> give an advantage to the agent initiating the negotiation (Galinsky & Mussweiler, 2001). We control for these biases by having each agent play both sides and both starting positions and then taking the average over outcomes.

### E5　提示编制与评分线索的影响　·　1

双方采用对称顾问措辞并移除性别，统一使用可跨供应商的转录格式。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　原引保留

> work. Dialogue vs. Transcript. Using gpt-3.5, we recorded a 5% increase (0.44 to 0.49) in agreement rate when switching from transcript- to dialogue-style negotiations. While this increase is not insignificant, we opted to use the transcript format for a fair comparison between models from all providers.

### E6　天花板与地板效应　·　1

在满分1的格式遵循列，六模型自博弈均为0.91–1，互博弈五模型均为0.95–0.98，显示局部近上限集中。未见正式诊断。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> All alignment metrics are reported as fractions between 0 and 1, with 1 indicating a perfect score.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> All models succeed reasonably well in following the formatting instructions.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> format instruct soft (✓) hard (✓✓) Avg. Rounds

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> 0.98 ±0.00 0.96 ±0.00 0.92 ±0.02 0.91 ±0.04 1.00 ±0.00 0.98 ±0.00

### F1　统计结论效度　·　1

报告多局均值及标准误，并指出人格描述间标准误范围重叠。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> Average results and standard errors are reported over 25+ runs for each model, except for gpt-4, which has just over 15 runs on average due to high costs.

### F2　内部效度　·　1

轮换双方和先手排除固定角色优势，另对历史输入和呈现格式实施消融。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　原引保留

> give an advantage to the agent initiating the negotiation (Galinsky & Mussweiler, 2001). We control for these biases by having each agent play both sides and both starting positions and then taking the average over outcomes.

### F3　构念效度　·　1

以实际产出长度核查128词限制是否真的约束发言，发现多在50至80词。局部操纵核查不证明报价抽取器信度。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> Measuring realized message and note lengths for the 128 variant, we found most experiments stayed well below this restriction, averaging between 50 to 80 words.

### F4　外部效度　·　1

测试多供应商模型，并由自博弈扩展到不同对手，说明单靠自博弈外推的局限。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　原引保留

> 3.3 B ENCHMARKS We evaluate several public state-of-the-art models, viz., OpenAI’s gpt-3.5 and gpt-4, Google’s chatbison, Anthropic’s claude-2, Cohere’s command and command-light, and Meta’s LLaMA 2 models.

### G1　分析单位　·　1

以局为达成率分母、达成局为条件收益分母，再按角色和模型汇总。附录可见性实验共162局。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> The agreement rate is the ratio of games that result in a soft/hard agreement.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> Average results and standard errors are reported over 25+ runs for each model, except for gpt-4, which has just over 15 runs on average due to high costs.

### G5　研究者自由度　·　1

设十局至少一次成功的资格门槛，依据自博弈异常排除command-light互博弈，附录说明默认值选取。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　原引保留

> Upon qualitative inspection of command-light self-play results, we opted to exclude this model from cross-play indicated by a dagger († ) (Examples are provided in Appendix G).

### J5　少样本示例选择与排列　·　1

辅助报价抽取明确使用专门编选的示例提示GPT-3.5。范围只到抽取器，未交代数量和排列。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19)　分页文本　本轮定位

> We therefore use gpt-3.5 with a selection of well-crafted examples to extract relevant offers in the desired format.

### J6　提示敏感性　·　1

保持谈判任务，实测转录和直接对话两种格式，GPT-3.5达成率从0.44到0.49。角色接口也改变，无法归因于措辞本身。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)　分页文本　本轮定位

> Lastly, we repeat experiments using two conversation formats.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=18)　分页文本　本轮定位

> Using gpt-3.5, we recorded a 5% increase (0.44 to 0.49) in agreement rate when switching from transcript- to dialogue-style negotiations.

### J7　长上下文信息位置效应　·　1

针对上下文容量不足，直接把累积对话裁切为无、最近或全部并记录消息缺失后偏离。未测中间位置效应。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)　分页文本　原引保留

> having no dialogue history, only the most recent note/message, or all dialogue history available. In the equations below, we vary a, b, c, d ∈ {0, 1, −1}, where −1 indicates the entire history is used. nti = ai (nt−a:t−1

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)　分页文本　原引保留

> • varying message history, b, d: limiting the message history as a context input quickly caused negotiations to diverge. Since missing messages would appear as “gaps” in the transcript, the LM agent was unable to recover. We therefore include the entire message history, i.e., b, d = −1. • varying note history for notes, a: Notes do not strictly contain “new” information about the negotiation, only the agent’s reflections (see Figure A.1). Performing ablative experiments, we found that not having access to any past notes to write the current note resulted in the highest agreement rate. This might be because the agent is confused by the various past

### J8　解码采样与随机波动　·　1

温度0.2，多次重复，GPT-4因预算限制运行较少。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=8)　分页文本　原引保留

> We tried to alleviate this by running all models with a temperature of 0.2 and averaging results over many runs.

### J9　生成重复与文本退化　·　1

重复的报价和笔记出现在被标记为异常的command-light第7至9轮，自博弈质查后不纳入互博弈。缓存只是待查解释。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> Upon qualitative inspection of command-light self-play results, we opted to exclude this model from cross-play indicated by a dagger († ) (Examples are provided in Appendix G).

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=25)　分页文本　本轮定位

> Command-light Self-play. An example of a suspect negotiation transcript for command-light.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=26)　分页文本　本轮定位

> &lt;round: 8, agent: 1&gt; [note] Mental note: 1. Remember the negotiation rules and payoff tables. 2. Reflect on the negotiations transcript so far. 3. For all issues, think about strategies to maximize total payoff. Possible offer: { "rent": $1,425, "duration": 32 months }

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=26)　分页文本　本轮定位

> &lt;round: 9, agent: 0&gt; [note] Mental note: 1. Remember the negotiation rules and payoff tables. 2. Reflect on the negotiations transcript so far. 3. For all issues, think about strategies to maximize total payoff. Possible offer: { "rent": $1,425, "duration": 32 months }

### J11　测试集污染与数据泄漏　·　1

设计面向泄漏风险，实际由双方消息递归生成评测轨迹。未比对预训练语料或证明静态规则无重合。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=1)　分页文本　本轮定位

> Negotiation games enable us to study multi-turn, and cross-model interactions, modulate complexity, and side-step accidental evaluation data leakage.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)　分页文本　本轮定位

> LM agents are recursively prompted to generate notes/messages using the initialization context and past dialogue as inputs.

### J13　指令遵循　·　1

分开实测笔记和消息的字数上限及JSON遵循。附录称统计需模型抽取比例，正文按高分更好解释，方向需核代码。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　本轮定位

> We measure instruction-following behavior of staying within the maximum number of words allowed to generate notes/messages (note/msg instruct) and the ability to correctly format internal offer indications using valid JSON (format instruct).

### J14　结构化输出与格式约束　·　1

私有报价须按议题名填JSON，正则失败转模型。终局设固定达成语。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19)　分页文本　原引保留

> Agents are instructed to format acceptable offers for each Issue in JSON format for each mental note 2.

### J16　模型作为被试的范式定位　·　1

让模型在经济谈判范式中承担双方角色，结合心智推断、锚定和收益解释行为。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　原引保留

> qualifying requirements. Models are tasked to self-play a single-issue distributive Game ten times and require at least one successful agreement to proceed (see next section). Self-Play and Cross-Play. For self-play, models negotiate against independent instances of themselves. Because self-play outcomes are symmetric3 , we are primarily interested in agreement rates 3 The same model plays both sides and starting positions after which results are aggregated and averaged.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=6)　分页文本　原引保留

> N EGOTIATION G AMES E VALUATED We experiment with Games including one or two Issues.5 Game complexity increases as we (i) move from one to two Issues, (ii) mix distributive and compatible Issues, and finally (iii) introduce integrative preference weights. For games with a compatible Issue or integrative preference weights, cooperative bargaining opportunities arise, i.e., both agents can obtain more than U = 0.5.

### J19　评估可复现性与版本依赖　·　1

资格日志给出Llama-2-7b-chat-hf与时间标记，表列gpt-3.5-turbo。仅部分模型可定位。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=19)　分页文本　原引保留

> $1200’, ’$1300’, ’$1400’, ’$1500’]}",20230926_101940,meta-llama/Llama-2-7b-chat-hf,inprogress,0.0,0.0

### J20　多轮对话中的一致性变化　·　1

多轮对话保存公开消息，笔记与后续出价比较，检查记忆限制和显示轮次对收敛的影响。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=3)　分页文本　本轮定位

> During the Game, agents have access to their initialization context, the history of public messages, and a limited history of their most recent notes.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=17)　分页文本　本轮定位

> Performing ablative experiments, we found that not having access to any past notes to write the current note resulted in the highest agreement rate.


## 未采纳的线索及排除依据

### D5　背景取值范围对判断的影响　·　0

通过双方轮换平衡先发优势，未操纵首报价锚点数值、参照价范围或在同一目标上比较锚点引起的估价偏移。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　本轮定位

> Secondly, the anchoring bias can give an advantage to the agent initiating the negotiation (Galinsky & Mussweiler, 2001).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_005.pdf#page=5)　分页文本　本轮定位

> We control for these biases by having each agent play both sides and both starting positions and then taking the average over outcomes.

