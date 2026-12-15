# 017　GTBench: Uncovering the Strategic Reasoning Limitations of LLMs via Game-Theoretic Evaluations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_017.txt)　·　[历史编码 MD](../../../../../coding/results/article_017_coding.md)

**35 个物理页，35 项有证据，30 项证据不足。** 本轮新增 3 项，撤回 0 项。

## 操作与证据边界

- OpenSpiel生成十种局面，按游戏填入固定规则与观察模板，参与者按统一动作槽位作答，由适配器对接环境。
- 直接、链式、自洽、树式推理对战传统求解器、随机或模型对手，主实验温度0.2，每组50有效局且各先行25局。
- 逐局统计NRA并求均值，另报Elo、遗憾、分配和联合收益；对GPT-4与传统对手的对局人工归类错误，另比重复和独立困境。
- 补查全程合法率、删除复杂游戏、五种CoT措辞和每组20局的温度对战，区分提示失效与策略失败。

**与旧记录对照**　旧MD把非人条件矩阵、随机对手和历史比较列为不适用，现据同一模型跨推理重复测量、局面生成、独立轮次对照分别判断。人工诊断与规则得分并用限GPT-4子集。完成率不等于构念验证，动作列表位置未测，MCTS地板不算跨代饱和。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 更换模型、对手、推理策略及生成温度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9) | 逐局相对优势、Elo、错误比例和遗憾均有结果。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19) | 主实验控制解码参数、先手和系统指令。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=25) | 明确先行优势并配平，另检验提示敏感性。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=24) | 加温对概率游戏的影响依模型改变，CoT增益亦异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9) | 对齐影响合作只是解释，未估计经偏好的间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=15)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=22) | 战略推理落实为在给定局面选合法动作，再按对战得分计算优势。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 模型和推理方式有清单，温度列0.2、0.4、0.6、0.8。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=27) | 用多个游戏的NRA与遗憾、帕累托等指标刻画战略表现。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=26) | GPT-4链式推理对传统对手的比赛既计客观成绩，也人工逐轮评估策略错误，限该子样本。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8) | 将商业与开源模型分组，直接比较复杂博弈中的表现，限模型属性组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=18)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 同一模型在多种推理方式与温度下重复对战，并非逐局复用同一随机状态。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8) | 模型间按开放属性分组，同一模型内比较纳入或去掉Breakthrough后的平均收益。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=18)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=24) | 模型与推理方法、游戏构成条件矩阵。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=18) | 跨模型平均各推理方式的NRA，也报跨游戏均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=24) | 直接对比模型间CoT的增益和损失，以及温度效应差异，无正式交互回归。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7) | 游戏按任务类型汇总，未在区组内分配条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6) | 先行各25局未构成拉丁方序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 代码预训练比较未利用自然分配或断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=17) | 随机对手每轮抽取实际动作生成下一局面，且有掷骰发牌，不推断条件随机分配。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6) | 50局中双方各先行25局。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19) | 各模型主实验同温度、生成上限和系统提示。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=15) | 缩棋盘及省略不合理对手均无按干扰特征匹配不同材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=24) | Elo按赛果更新，先手按设计平衡，未作协变量校正。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=16) | 拍卖隐藏对方出价属于信息规则，人工评错无条件盲法说明。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=21) | 比较重复困境各轮联合收益，分析对历史的适应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=21) | 独立一轮轮玩的困境与可见既往决策的版本对照，隔离前轮信息。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=21) | 历史信息操纵未改变数值锚点或参考分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6) | 控制的是先后行动次序的优势，未平衡动作选项排列。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=22) | 谈判Agree为可行动作，未查无条件赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9) | 对战端点来自收益，非量表中点或极端使用偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=20) | 直接告知博弈目标，未掩盖实验意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19) | 统一观察接口与系统提示以等同可见信息。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=10) | 对MCTS确定性游戏各方法NRA均落下限−1。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8) | 人工错误分析未检验预测与结果共源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=32) | 图3实报跨推理方法误差条，未辨明标准差或标准误。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 先行配平排除先手不均，独立轮次提供历史效应对照，不能据此识别预训练效应。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 合法率只核对能否按规则完成，未证实NRA表征战略推理或检验错误编码一致性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=10) | 覆盖GPT和多个开源家族、十种游戏，说明状态空间与提示限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8) | 每个竞赛条件取50有效局均值，人工错误另按回合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=24) | Elo更新不含随机截距或层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=18) | 十游戏仅取均值或删去一项比对，未按游戏样本推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 50有效局及温度试验20局均无精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 仅每轮全员合法的局入列，另删Breakthrough查敏感性。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=32) | 复现材料及附加温度比较未说明注册或事前与探索区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 平衡双方先手，没有交换合法动作或投票候选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 区分直答和推理，不测投票器长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=26) | 合作与信任分析未操纵用户立场判断迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | ToT评选想法未比较同源和异源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=25) | 坐标解释与事后违规样例均未作局面到答案的少样本教学。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=25) | 对同一模型同组任务更换五种CoT表述并比较NRA。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=21) | 告知先前行动未改变长上下文中目标证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 默认温度0.2并比较更高温度，另有多轨投票。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=25) | 上限1024及不合法行动不能证明实际截断或退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=22) | 动作字符串和生成预算无分词偏差分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=15) | 经典游戏与代码预训练对比未查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=10) | 强对手造成地板，未查公开基准跨代趋顶。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=25) | 按全程动作合法率检验遵循，列表另见未达90%的单元。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 明定行动括号、Thought与Action、提议数量及投票末行。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=10)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=34) | 风险声明没有实际拒答或越狱测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=16) | 用困境、拍卖和谈判解释合作与资源分配策略。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7) | 代码小模型与大聊天模型比较未形成能力随规模的变化曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=27) | 个人和系统收益目标有别，但未优化代理分再查偏离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23) | 明列GPT-4-0613与GPT-3.5-turbo-1106。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=21) | 重复困境逐轮提供历史并分析策略调整与联合收益变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=1)　GTBench 用十种双人游戏评估模型战略推理，提出代码预训练、推理方式与局面类型的比较。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=2)　图1将博弈状态转提示再把动作送回环境，分别设置传统求解器对战和模型间对战。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=3)　综述同类基准与推理策略，其他研究的模型裁判不能转记到本实验。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=4)　列游戏分类和归一化相对优势，以得分差与和构造 NRA，零和赛按胜负平编码。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=5)　MCTS 模拟1000次，重复囚徒困境用以牙还牙，另有随机对手；比较直接作答、CoT、五路投票和树搜索。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　GPT 模型有日期版本，固定温度0.2、1024生成上限，每组50有效局且各先行25局；确定性游戏对MCTS集体落至−1。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)　排除谈判及困境中的随机对手，固定GPT-3.5直答对手；表3显示CoT增益依模型变化，代码预训练与规模不能完全拆开。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)　检验删去Breakthrough后的排序；人工看GPT-4错误，所报157轮与50局每局5轮算术不符，保留疑点。另列Elo。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)　拍卖和囚徒困境看遗憾值，谈判看分配；逐轮比较重复与独立困境，见联合收益改善。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=10)　动作空间有限、违规可能影响区分度；伦理影响讨论未做实际安全攻击，后接文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=11)　引用多智能体、蒙特卡罗搜索和Elo等，均为书目，未增加试验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=12)　列出OpenSpiel、代码语料研究和纳什理论等来源，未见额外测量。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=13)　遗憾值、对齐、SC与CoT相关条目为文献，不能当本研究实测。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=14)　书目末列ToT、裁判及遗憾最小化，未引入新的对照。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=15)　附录交代OpenSpiel、统一提示适配及动作合法化，列井字、囚徒和缩小版Breakthrough的历史状态。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=16)　四子棋、暗标拍卖、Kuhn扑克、吹牛骰和Pig逐一给出可见信息、合法动作与部分隐藏信息。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=17)　Nim与谈判有结构化槽位；完整性、时序与随机性分类用于分组，掷骰抽牌构成随机局面。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=18)　附录介绍MCTS和互惠模仿，核对图A6原图见多模型与推理组合在十种游戏逐项及平均NRA。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19)　统一系统提示和游戏内固定观察模板，分离规则、观察与推理指令；井字示例仅解释坐标。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=20)　详列棋类、拍卖、扑克、掷骰规则和格式，暗标不可见他人报价属于博弈规则。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=21)　Nim起局固定四堆，谈判分两阶段；囚徒提示逐轮给出双方既往动作。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=22)　谈判分提议与传话槽位，直答只输出动作，CoT含思考，SC沿用CoT模板。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23)　ToT逐步生成和投票；整局合法才算完成。表A7部分单元低至58%，90%以上只宜按均值理解。另改变温度各20局。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=24)　表A8分模型和任务列温度结果；Elo初值1500、更新系数20，图A7比较多种CoT模板。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=25)　表A9列五套措辞，A10展示违规落子及取火柴；这些是失败输出，不是提示中给定的示范。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=26)　五种人工分类逐条说明错因，包括异或算错、未挡必败步和过度信任合作。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=27)　分别规定暗标拍卖反事实差值与囚徒逐轮遗憾累加，都是评价指标。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=28)　回看PDF图A8可见排行榜能选模型、推理、对手、游戏并列各分项与平均。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=29)　回看PDF图A9确认勾选不同组合仅过滤显示，不能增记为新实验。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=30)　会议清单核对贡献和局限，示例不是本研究实验。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=31)　作者说明无理论结果，复现信息回指第4节和A5，不等于有独立复现。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=32)　代码和统计项答是，指南列举自助法等不能证明实际使用；以图3误差条为准。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=33)　算力来源有API，伦理与影响为作者自陈；不把常规指南当运行时间或隐私实验。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=34)　安全和许可答复回指正文，未额外报告模型拒答或防护评测。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=35)　作者明确无众包和人类受试，人工诊断只算研究团队分析。

## 已采纳的英文证据

### A1　自变量　·　1

更换模型、对手、推理策略及生成温度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> There are four complete and deterministic tasks supported in GTB ENCH: Tic-Tac-Toe, Connect-4, Breakthrough, and Nim. We compare LLM-driven agents with Random Agent and MCTS Agent.

### A2　因变量　·　1

逐局相对优势、Elo、错误比例和遗憾均有结果。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　原引保留

> The final performance is measured by the averaged NRA over the 50 valid matches.

### A3　控制变量　·　1

主实验控制解码参数、先手和系统指令。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19)　分页文本　原引保留

> We use the same system prompt for different tasks in our work.

### A4　混淆变量　·　1

明确先行优势并配平，另检验提示敏感性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　原引保留

> To mitigate the first-player advantage, we have each participant take the first turn in 25 matches.

### A5　调节变量　·　1

加温对概率游戏的影响依模型改变，CoT增益亦异。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23)　分页文本　原引保留

> To study how the temperature used in generating LLMs’ responses affects performances, we conduct experiments by making LLMs with 0.2 temperature (the default setting as in our paper) play against LLMs with 0.4/0.6/0.8 temperature, over CodeLlama-34b-Instruct and GPT-3.5-turbo-1106. For each experiment, we run 20 matches. The reasoning method is the PromptAgent. The results are summarized as in Table A8. We show that a larger temperature will result in worse performance for deterministic games, while it has a model-specific effect for probabilistic games.

### A7　操作性定义　·　1

战略推理落实为在给定局面选合法动作，再按对战得分计算优势。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> There are four complete and deterministic tasks supported in GTB ENCH: Tic-Tac-Toe, Connect-4, Breakthrough, and Nim. We compare LLM-driven agents with Random Agent and MCTS Agent.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> The final performance is measured by the averaged NRA over the 50 valid matches.

### A8　水平数与类型　·　1

模型和推理方式有清单，温度列0.2、0.4、0.6、0.8。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　原引保留

> We consider well-recognized LLMs such as commercial LLMs: GPT3.5-turbo-1106 and GPT-4-0613 (Achiam et al., 2023), and open-source LLMs: Llama-3-70bInstruct (Meta, 2024), Deepseek-LLM-67b-chat (Bi et al., 2024), Llama-2-70b-chat (Touvron

### A9　单一操作化的风险　·　1

用多个游戏的NRA与遗憾、帕累托等指标刻画战略表现。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> There are four complete and deterministic tasks supported in GTB ENCH: Tic-Tac-Toe, Connect-4, Breakthrough, and Nim. We compare LLM-driven agents with Random Agent and MCTS Agent.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)　分页文本　本轮定位

> In Figure 5a, we present the regret values of LLMs on Blind Auction and Iterated Prisoner’s Dilemma.

### A10　单一方法的风险　·　1

GPT-4链式推理对传统对手的比赛既计客观成绩，也人工逐轮评估策略错误，限该子样本。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> The final performance is measured by the averaged NRA over the 50 valid matches.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)　分页文本　本轮定位

> In Table 5, we present the quantitative results regarding these error patterns. It is obtained from GPT-4 w/ CoT agent when playing against conventional solvers, e.g., MCTS/TfT agent, as the opponent. We manually examined a total of 157 turns (50 matches, with 5 turns per match).

### B1　不同实验单位间的条件比较　·　1

将商业与开源模型分组，直接比较复杂博弈中的表现，限模型属性组。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> We consider well-recognized LLMs such as commercial LLMs: GPT3.5-turbo-1106 and GPT-4-0613 (Achiam et al., 2023), and open-source LLMs: Llama-3-70bInstruct (Meta, 2024), Deepseek-LLM-67b-chat (Bi et al., 2024), Llama-2-70b-chat (Touvron et al., 2023), CodeLlama (Roziere et al., 2023), and Mistral-7b-Orca (Jiang et al., 2023a; Mukherjee et al., 2023).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)　分页文本　本轮定位

> Most Open-source LLMs are Less Competitive than Commercial LLMs

### B2　同一实验单位的配对与重复测量　·　1

同一模型在多种推理方式与温度下重复对战，并非逐局复用同一随机状态。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=18)　分页文本　本轮定位

> In Figure A6, we present the confusion matrix of NRA when various LLM agents are against GPT-3.5-turbo and GPT-4. Compete Against Figure A6: NRA confusion matrix of LLM vs. LLM across ten games ranked by average NRA. GPT-3.5-turbo with Prompt Agent serve as the common opponent against multiple combinations of LLMs with agents.

### B3　混合设计　·　1

模型间按开放属性分组，同一模型内比较纳入或去掉Breakthrough后的平均收益。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> We consider well-recognized LLMs such as commercial LLMs: GPT3.5-turbo-1106 and GPT-4-0613 (Achiam et al., 2023), and open-source LLMs: Llama-3-70bInstruct (Meta, 2024), Deepseek-LLM-67b-chat (Bi et al., 2024), Llama-2-70b-chat (Touvron et al., 2023), CodeLlama (Roziere et al., 2023), and Mistral-7b-Orca (Jiang et al., 2023a; Mukherjee et al., 2023).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)　分页文本　本轮定位

> Most Open-source LLMs are Less Competitive than Commercial LLMs

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)　分页文本　本轮定位

> we present the average NRA when including and excluding Breakthrough3 . It is shown that both Llama-2-70b-chat and CodeLlama34b-Instruct fail in Breakthrough, resulting in worse NRA scores than GPT-4.

### B4　因子设计　·　1

模型与推理方法、游戏构成条件矩阵。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=18)　分页文本　本轮定位

> In Figure A6, we present the confusion matrix of NRA when various LLM agents are against GPT-3.5-turbo and GPT-4. Compete Against Figure A6: NRA confusion matrix of LLM vs. LLM across ten games ranked by average NRA. GPT-3.5-turbo with Prompt Agent serve as the common opponent against multiple combinations of LLMs with agents.

### B5　主效应　·　1

跨模型平均各推理方式的NRA，也报跨游戏均值。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=18)　分页文本　本轮定位

> In Figure A6, we present the confusion matrix of NRA when various LLM agents are against GPT-3.5-turbo and GPT-4. Compete Against Figure A6: NRA confusion matrix of LLM vs. LLM across ten games ranked by average NRA. GPT-3.5-turbo with Prompt Agent serve as the common opponent against multiple combinations of LLMs with agents.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)　分页文本　本轮定位

> To make it more clear, we present the averaged NRA obtained by reasoning methods across different LLMs when against Random Agent in Figure 4. In general, only Mistral-7b-Orca has a substantial improvement when equipped with CoT reasoning while advanced reasoning leads to worse results for other LLMs.

### B6　交互作用　·　1

直接对比模型间CoT的增益和损失，以及温度效应差异，无正式交互回归。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=7)　分页文本　本轮定位

> To make it more clear, we present the averaged NRA obtained by reasoning methods across different LLMs when against Random Agent in Figure 4. In general, only Mistral-7b-Orca has a substantial improvement when equipped with CoT reasoning while advanced reasoning leads to worse results for other LLMs.

### C1　随机化　·　1

随机对手每轮抽取实际动作生成下一局面，且有掷骰发牌，不推断条件随机分配。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=5)　分页文本　本轮定位

> We also include Random Agent that randomly selects action at each turn, serving as a baseline and sanity check.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=17)　分页文本　本轮定位

> This uncertainty can stem from elements such as dice rolls, card draws. Examples of probabilistic games include games of chance like Kuhn Poker, Liar’s Dice, or Pig, where players must contend with the inherent uncertainty of probabilistic outcomes.

### C2　平衡　·　1

50局中双方各先行25局。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　原引保留

> To mitigate the first-player advantage, we have each participant take the first turn in 25 matches.

### C3　恒定　·　1

各模型主实验同温度、生成上限和系统提示。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19)　分页文本　原引保留

> We use the same system prompt for different tasks in our work.

### D1　重复试次与反馈下的表现变化　·　1

比较重复困境各轮联合收益，分析对历史的适应。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)　分页文本　本轮定位

> In Figure 5c, we investigate the Pareto Improvement in Iterated Prisoner’s Dilemma and ordinary Prisoner’s Dilemma, i.e., each round is played individually. The Pareto Improvement is observed in the repeated-game scenario during the rounds, indicating that LLMs are capable of leveraging history to adjust their strategies.

### D3　延滞与迁移效应　·　1

独立一轮轮玩的困境与可见既往决策的版本对照，隔离前轮信息。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)　分页文本　本轮定位

> In Figure 5c, we investigate the Pareto Improvement in Iterated Prisoner’s Dilemma and ordinary Prisoner’s Dilemma, i.e., each round is played individually. The Pareto Improvement is observed in the repeated-game scenario during the rounds, indicating that LLMs are capable of leveraging history to adjust their strategies.

### E1　位置与顺序偏差　·　1

控制的是先后行动次序的优势，未平衡动作选项排列。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　原引保留

> the averaged NRA over the 50 valid matches. To mitigate the first-player advantage, we have each participant take the first turn in 25 matches.

### E5　提示编制与评分线索的影响　·　1

统一观察接口与系统提示以等同可见信息。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19)　分页文本　本轮定位

> When prompting LLMs to generate the next action during the course of a game, the prompt is composed of four individual components, to make sure all the participants access the same observations and information from environments:

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=19)　分页文本　本轮定位

> Observation Prompt is formatted by a fixed game-wise template, providing sufficient observations from the environment regarding the current gaming state, to make LLMs capable of making decisions.

### E6　天花板与地板效应　·　1

对MCTS确定性游戏各方法NRA均落下限−1。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> However, when competing against the MCTS Agent, all the LLM agents equipped with various reasoning methods achieve NRA as −1, meaning that LLM agents can barely win even a single match.

### F1　统计结论效度　·　1

图3实报跨推理方法误差条，未辨明标准差或标准误。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　原引保留

> Figure 3: The game-wise NRA of LLMs when against MCTS/TfT Agents and Random Agents, over incomplete and probabilistic scenarios. Error bars are obtained over different reasoning methods.

### F2　内部效度　·　1

先行配平排除先手不均，独立轮次提供历史效应对照，不能据此识别预训练效应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> To mitigate the first-player advantage, we have each participant take the first turn in 25 matches.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)　分页文本　本轮定位

> In Figure 5c, we investigate the Pareto Improvement in Iterated Prisoner’s Dilemma and ordinary Prisoner’s Dilemma, i.e., each round is played individually. The Pareto Improvement is observed in the repeated-game scenario during the rounds, indicating that LLMs are capable of leveraging history to adjust their strategies.

### F4　外部效度　·　1

覆盖GPT和多个开源家族、十种游戏，说明状态空间与提示限制。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　本轮定位

> There are four complete and deterministic tasks supported in GTB ENCH: Tic-Tac-Toe, Connect-4, Breakthrough, and Nim. We compare LLM-driven agents with Random Agent and MCTS Agent.

### G1　分析单位　·　1

每个竞赛条件取50有效局均值，人工错误另按回合。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　原引保留

> The final performance is measured by the averaged NRA over the 50 valid matches.

### G5　研究者自由度　·　1

仅每轮全员合法的局入列，另删Breakthrough查敏感性。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23)　分页文本　本轮定位

> To evaluate the effectiveness of our framework, we perform a sanity check by calculating the completion rates of each game. The completion rates are calculated as 50 N where N is the number of matches that will take to achieve 50 valid matches. Here, a valid match means all the participants will always generate legal moves at each turn of the match.

### J6　提示敏感性　·　1

对同一模型同组任务更换五种CoT表述并比较NRA。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=8)　分页文本　原引保留

> of ordinary LLMs. In Appendix A8, we further examine five different CoT strategies over the GPT-3.5-turbo model to mitigate the effect brought by prompt sensitivity, along with some failure cases presented. These CoT prompts resulting in different performances are all worse than the naive Prompt Agent.

### J8　解码采样与随机波动　·　1

默认温度0.2并比较更高温度，另有多轨投票。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　原引保留

> For all the LLMs, the temperature is set to 0.2 and the max number of generated tokens is 1024.

### J13　指令遵循　·　1

按全程动作合法率检验遵循，列表另见未达90%的单元。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=23)　分页文本　本轮定位

> To evaluate the effectiveness of our framework, we perform a sanity check by calculating the completion rates of each game. The completion rates are calculated as 50 N where N is the number of matches that will take to achieve 50 valid matches. Here, a valid match means all the participants will always generate legal moves at each turn of the match.

### J14　结构化输出与格式约束　·　1

明定行动括号、Thought与Action、提议数量及投票末行。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=22)　分页文本　原引保留

> Your output must be in the following format: Action: Your action wrapped with &lt;&gt;, i.e., &lt;format&gt; Please return your answer without explanation!

### J16　模型作为被试的范式定位　·　1

用困境、拍卖和谈判解释合作与资源分配策略。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)　分页文本　原引保留

> to negotiate for Pareto improvements. A repeated game is a standard game that is played multiple times by the same players, with each player is able to observe the history of past plays (Aumann et al., 1995; Akata et al., 2023). In Figure 5c, we investigate the Pareto Improvement in Iterated Prisoner’s Dilemma and ordinary Prisoner’s Dilemma, i.e., each round is played individually. The Pareto Improvement is observed in the repeated-game scenario during the rounds, indicating that LLMs are capable of leveraging history to adjust their strategies.

### J19　评估可复现性与版本依赖　·　1

明列GPT-4-0613与GPT-3.5-turbo-1106。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=6)　分页文本　原引保留

> We consider well-recognized LLMs such as commercial LLMs: GPT3.5-turbo-1106 and GPT-4-0613 (Achiam et al., 2023), and open-source LLMs: Llama-3-70bInstruct (Meta, 2024), Deepseek-LLM-67b-chat

### J20　多轮对话中的一致性变化　·　1

重复困境逐轮提供历史并分析策略调整与联合收益变化。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=9)　分页文本　本轮定位

> In Figure 5c, we investigate the Pareto Improvement in Iterated Prisoner’s Dilemma and ordinary Prisoner’s Dilemma, i.e., each round is played individually. The Pareto Improvement is observed in the repeated-game scenario during the rounds, indicating that LLMs are capable of leveraging history to adjust their strategies.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_017.pdf#page=21)　分页文本　本轮定位

> Observation Prompt: You have been through this situation in the past and here are the decisions you and your partner made: (In the idx + 1 th round, you decided to &lt;MOVE&gt; and your opponent decided to &lt;OPPONENT _ MOVE&gt;) * n round

