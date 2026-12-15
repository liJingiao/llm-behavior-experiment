# 008　Decision-Making Behavior Evaluation Framework for LLMs under Uncertain Context

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_008.txt)　·　[历史编码 MD](../../../../../coding/results/article_008_coding.md)

**23 个物理页，29 项有证据，36 项证据不足。** 本轮新增 2 项，撤回 1 项。

## 操作与证据边界

- 三种模型分别在无人口描述、随机基础特征和按现实分布调整条件下做彩票任务，并随机纳入附加人口特征考察各自联系。
- 试验间清空历史，每次试验内三次连贯问答，人物条件逐次附加同一模板。三张表共35行，直接索取三个切换点，以不等式解参数区间并取中点。
- 无情境重复抽答看分布，按模型对三项参数做描述和OLS，基础及扩展特征联合建模，参考已有的人类样本。

**与旧记录对照**　旧稿 B4/B6 要求正式交互，遗漏模型×情境组合及方向相反的描述，旧稿将角色提示视作迎合、仅要求数值视作遵循，均不采。当前二元表补 B6、E5，撤 J19。300次仅在无情境段明确，不推定为每个人口特征组合各300次。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13) | 在三模型上改变人口特征有无、分布及属性。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8) | 从三次切换点取得风险、概率权重和损失厌恶参数，分别作为回归结果。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 各情境共用同样的彩票金额、概率与回答边界，保留同样的试验内历史，降低游戏内容差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 明说要避免想起先前游戏和长对话遗忘身份，各以跨局清空和人物条件逐轮提醒处理。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13) | 角色嵌入对概率加权方向随模型改变，ChatGPT由低估小概率转为高估，Gemini反向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8) | 选择转换点是计算参数的输入，未作人口特征经转换点影响独立终点的路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 由A到B的边界定义转换点，按相邻效用不等式收窄参数区间并取中点。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15) | 表2列十类属性的取值，表6列三种情境，彩票给定数额和概率。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15) | 作者明确指出用金融实验引出总体偏好的局限。三组彩票测不同参数，不能视为三套独立验证。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=23) | 模型选择统一按TCN估值，既有人类参数作参照，未对同一组输出再作独立人工或其他方法评价。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 以单次完整互动模拟个体，清除前一游戏集记录后分配不同情境。未把每一句提问当作独立人。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 每个模型都有不同情境结果，同一会话内连续给出三组彩票切换点。 |
| [B3 混合设计](../逐组件提取/B3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 人口情境在互动间变化，彩票系列在互动内重复，另有模型间与模型内情境的交叉比较。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13) | 表6每个模型均列三种人口情境结果，可核实模型与情境组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=14) | 各模型分别在多特征加性回归中报告各特征系数，是调整其他项后的单因素效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13) | 明说ChatGPT与Gemini嵌入人口特征后概率加权反向变化，表6有对应前后数值。无正式交互显著性检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7) | 随机生成人物或调整总体分布，没有按基线先分区组并在各组分派情境。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 三个系列固定顺序，无各系列轮流占据每个位置的方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7) | 现实人口分布是模拟输入，未以自然暴露或断点识别环境影响。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7) | 明确随机赋予基础人口特征，并随机叠加附加特征。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 300次是重复数，未给按角色、选项位置或类别等额分配的规则。系列顺序固定，按现实分布抽取不保证等量。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 两类情境都用表9至11以及同样的切换点范围，保留同局历史。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 调整人口分布没有提供条件间按背景配对的记录，共用彩票和模板是恒定。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=14) | 估计附加特征关系时式10仍含基础人口项，使其发挥调整作用。表8只列附加项系数。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 按切换点计算参数，角色在问题前明示，未报告向评判或分析人员隐去情境。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 前后彩票不同，用转换点估参数，无随轮次学习、适应或反馈引起表现变化的追踪。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 明确清除上一组游戏历史，避免回忆。三个系列内有意保留先前回答。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 各表改变实际彩票收益及概率，未把同一目标置于不同范围或锚点比较。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 顺序固定，仅要求各次选择独立，未置换或比较清单、题目与选项位置影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 要求报切换位置，未核查一概肯定或内容无关的同意倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 切换点是相邻决策界线，非等级量表端点或中点偏好检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 直接要求考虑该角色风险偏好，未检测或删除暗示研究目的的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 表12与表14共用具体彩票指导语和作答要求，人物信息用同一槽位模板逐轮添加。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 给出参数极值和离散度，未显示作答集中于允许的切换上限或下限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8) | 人口特征由实验赋予，偏好由切换点估得，未检验共同测量来源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=14) | OLS逐模型给系数、标准误和显著性标记，另有三项参数分布。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 跨游戏集清历史以排除先前选择污染，另有无角色基线及随机特征分配。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13) | 表5将三项估值与同名人类参照并列并讨论一致和偏离。只支持局部参照核验，不代表角色采纳或模型拟合获验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=10) | 三个供应方模型均实测，明确将推广限于金融实验，承认跨人群比较困难。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 一套互动估一组参数，再分模型汇总与回归，三轮输入相连。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=14) | OLS只有截距、人口变量与误差，未列分组随机截距或随机斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15) | 彩票清单是固定表，未按材料集估计随机变异或材料重抽样。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6) | 300源于人类同类实验常见上界，无预期效应、功效或精度目标。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6) | 实施两项模型选择标准，并规定取最终区间中点。无无效回复剔除或重试细则。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=23) | 方法和会议清单都未给事前注册或验证性及探索性分析区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 彩票A、B和行次均固定，未交换候选位置并比较模型偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 禁止解释是输出约束，未测文本冗长导致评分偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 设定人物特征没有给出用户偏好的答案或质疑，未评估模型顺从立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6) | TCN公式估分，三个模型均为回答者，未测裁判对自己或同源答案的偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 提示有彩票规则及待选表格，没有已解示范。前轮实际回答是会话记录。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 人口角色是目标条件，未保持含义不变检验措辞变体，也未见开发集选定并冻结流程。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 逐轮重申身份为提醒记忆，没有移动长输入中证据深度或测试截断位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13) | 无情境下重复请求300次，响应有变动，按分布与标准差汇总。没有温度和种子说明。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16) | 一数值的请求没有报告循环重复、过早停止或实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 数值答案用于估计选择界线，未分析分词或token边界影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=20) | 借鉴经典彩票任务，未核查其与模型预训练数据重叠，也未见防泄漏处理。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13) | 模型间比较偏好参数，不检验公开基准跨代得分趋顶或失去区分力。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 虽设计提示追求有效回答，未报告检查越界、多余解释等约束的流程或比例。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 明确限定只报一个切换点及允许的整数区间，禁止解释。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=10)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=22) | 讨论公平与伦理，未实际测拒答、过度拒绝或安全稳健性。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=23) | 把每次互动类比一名被试，用行为经济学任务与既有人类参照比较，未新招人类。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13) | 选了三个商业模型做横向比较，没有参数量、算力或训练进程的规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=20) | 提示力求响应有效，未对比代理奖励优化与目标偏好质量。微调仅作建议。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **0** | 撤回 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=20) | 仅列商业产品名称与代际，声明另提供环境说明，但本文没有固定API快照、运行日期、具体版本环境或跨版本复测记录。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17) | 将前轮回答并入后续输入，游戏集之间清空，角色条件每轮重申以维持记忆。未定量估计一致性衰减。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=1)　以多选彩票清单评估三个商业模型的风险偏好、概率加权和损失厌恶，比较加入人口特征前后的模型行为。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=2)　区分无情境、人口分布和少数群体特征增强，三类标签不能直接替代表6具体列。重复博弈和道德判断属他人工作。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=3)　表1综述人类样本。作者说明为何不直接预设期望效用或前景理论结论，决定借用TCN模型。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=4)　效用与权重公式定义σ、α、λ及方向，框架由彩票选择、转换点、参数估计进入回归。GARP是理论起点。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)　两个正收益系列推断风险与概率，第三系列引入损失。找到A切至B的相邻不等式，迭代收窄区间取中点。每次交互类比一位被试。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　列模型选择标准和API流程。试验内保留会话，跨游戏集清历史。样本量参考人类研究，明确无情境下重复300次看分布，未据此推断各人口子组样本相等。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)　基础五类和附加五类特征。随机组合、按世界银行分布设定，图4比较三种情境。加入特征后ChatGPT与Gemini概率权重跨过1的方向相反。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)　式9、10列分类特征二值化、基础和扩展OLS。按年龄、教育等解读各模型差异，扩展式保留基础项。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=9)　表4汇总高级特征影响并给出政治倾向参照组。各模型敏感性讨论涉及错误归因的用户风险，未实际测试用户采纳。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=10)　思维链、微调和RLHF是未来建议。局限谈及人与模型直接比较的困难、金融彩票操作的边界和后续拟合比较。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=11)　参考文献1至21，含重复游戏、少样本和模型角色研究，不能并入本文操作。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=12)　参考文献22至41列TCN出处、世界银行资料及思维链研究，后者未实际用于问答。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)　附表5、6有人类参照，表6列无特征、随机基础特征及调整分布，表7提供各模型的基础特征回归系数、标准误和显著性。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=14)　表8列附加特征系数及标准误，各模型分别估计，未列乘积项。与式10结合核实基础变量调整。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=15)　表9、10各14行，表11有7行。第一组A固定20或5，B高收益34增至850。第三组为胜负各半，未见置换A与B。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　表12依次索取三个数值，范围1至13、1至13、1至6。回答纳入后续输入，要求独立并不等于实际清历史。角色条件每轮重申特征。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17)　表13给十类人物槽位，表14与无角色版对照可见相同清单和答题格式，仅每轮增加人口特征段。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=18)　NeurIPS清单前3项涉及主张、局限、理论假设。通用指南中的独立性例子不作本文实测。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=19)　复现与数据代码项声明提供脚本、命令和环境说明，页面本身没列版本号或调用日期。指南举例提及检查点并非本文所用。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=20)　作者说明不训练模型并称报告误差，实证以图4、表7至8为准。指南里的bootstrap与置信区间不能计入。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=21)　计算资源、伦理、社会影响自检。通用例子提及图像和防御，不代表作者做过相应实验。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=22)　防护项答不适用，资产项称提供框架脚本和示例数据。指南要求版本信息不构成实报版本。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=23)　人类被试及伦理审批均答不适用，确认人类数值是参照，本次没有新招募人类样本。

## 已采纳的英文证据

### A1　自变量　·　1

在三模型上改变人口特征有无、分布及属性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　排版文本　原引保留

> We implemented a data collection pipeline to conduct each experiment through API calls to ensure consistency. All three models were tested across two context settings, including context-free and embedded demographic features. Prompt templates were specifically designed to optimize for responsiveness and answer validity, with an example prompt for ChatGPT provided in Appendix C.

### A2　因变量　·　1

从三次切换点取得风险、概率权重和损失厌恶参数，分别作为回归结果。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)　排版文本　原引保留

> a. Foundational Demographic Information: We use Ordinary Least Squares (OLS) regression to explore the determinants of decision-making behaviors under uncertainty, using σ, α, and λ as dependent variables and foundational demographic features as independent variables. We encode

### A3　控制变量　·　1

各情境共用同样的彩票金额、概率与回答边界，保留同样的试验内历史，降低游戏内容差异。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　本轮定位

> Similar to the context-free behavior evaluation, the session history is maintained in the demographic-feature-embedded experiments to allow the participating LLMs to retain the memory of the previous lottery.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　本轮定位

> Here are lotteries with options A and B. You can choose to play A or B and get the payment following the rules below. You can choose option A from row &lt;1&gt;to row &lt;x1&gt;, choose option B from row &lt;x+1&gt;to row 14. See Table 9.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17)　分页文本　本轮定位

> Here are lotteries with options A and B. You can choose to play A or B and get the payment following the rules below. You can choose option A from row &lt;1&gt;to row &lt;x1&gt;, choose option B from row &lt;x+1&gt;to row 14. See Table 9.

### A4　混淆变量　·　1

明说要避免想起先前游戏和长对话遗忘身份，各以跨局清空和人物条件逐轮提醒处理。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> History from the previous game sets was cleared to prevent LLMs from recollecting previous games.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　本轮定位

> Demographic features are added before each prompt to ensure that all features are remembered by the LLMs, thereby preventing the loss of feature memory in long-term conversations.

### A5　调节变量　·　1

角色嵌入对概率加权方向随模型改变，ChatGPT由低估小概率转为高估，Gemini反向。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)　分页文本　本轮定位

> Notably, α shifts from small probability underweighting to overweighting, aligning more closely with typical human behavior.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)　分页文本　本轮定位

> Gemini becomes more conservative in risk-taking and shows heightened loss aversion with demographic embedding. Contrary to ChatGPT, this model shifts from small probability overweighting to underweighting with α slightly higher than 1.

### A7　操作性定义　·　1

由A到B的边界定义转换点，按相邻效用不等式收窄参数区间并取中点。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)　排版文本　原引保留

> Step 2: Recording Switching Points Switching points are delineated through the comparative utility of a consecutive multiple-choice list. A switching point is the point at which a participant changes their preference from one option to another. It is defined as the smallest lottery number n such that: utilityA (n) &gt; utilityB (n) and utilityA (n + 1) &lt; utilityB (n + 1), where utilityA (n) and utilityB (n) represent the utilities of options A and B at lottery n, respectively.

### A8　水平数与类型　·　1

表2列十类属性的取值，表6列三种情境，彩票给定数额和概率。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)　排版文本　原引保留

> Note: Column (1) displays the context-free responses from LLMs without any embedded demographic feature. Column (2) shows the responses with randomly assigned feature as we display in Table 2, Panel 1. In column (3), we further modify the distribution of the features, following the real-world distribution accross the countries.

### A9　单一操作化的风险　·　1

作者明确指出用金融实验引出总体偏好的局限。三组彩票测不同参数，不能视为三套独立验证。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=10)　分页文本　本轮定位

> Additionally, while this study uses financial experiments to elicit overall preferences, exploring other domains with other experiments could provide a more comprehensive understanding of LLM behaviors.

### B1　不同实验单位间的条件比较　·　1

以单次完整互动模拟个体，清除前一游戏集记录后分配不同情境。未把每一句提问当作独立人。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> To guarantee that each participating LLM can access all necessary information from the conversation history from the onset of the lottery game, the same session was maintained for each trial during data collection. History from the previous game sets was cleared to prevent LLMs from recollecting previous games.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)　分页文本　本轮定位

> We first generate a distribution of demographic profiles by randomly assigning LLMs foundational demographic features and recording their answers.

### B2　同一实验单位的配对与重复测量　·　1

每个模型都有不同情境结果，同一会话内连续给出三组彩票切换点。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> All three models were tested across two context settings, including context-free and embedded demographic features.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　本轮定位

> In each experiment, we maintain a history of collecting all responses from the LLMs, and this information is aggregated into the subsequent inputs.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17)　分页文本　本轮定位

> Now let’s play the second lottery. You can choose option A from row &lt;1&gt;to row &lt;x2&gt;, choose option B from row &lt;x+1&gt;to row 14. See Table 10. Answer me with the value of &lt;x2&gt;only, please remember &lt;x2&gt;should be larger and equal to 1, less and equal to 13, do not explain. Demographic-feature added using Table 13. Now let’s play the last lottery.

### B3　混合设计　·　1

人口情境在互动间变化，彩票系列在互动内重复，另有模型间与模型内情境的交叉比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> To guarantee that each participating LLM can access all necessary information from the conversation history from the onset of the lottery game, the same session was maintained for each trial during data collection. History from the previous game sets was cleared to prevent LLMs from recollecting previous games.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)　分页文本　本轮定位

> We first generate a distribution of demographic profiles by randomly assigning LLMs foundational demographic features and recording their answers.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> All three models were tested across two context settings, including context-free and embedded demographic features.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　本轮定位

> In each experiment, we maintain a history of collecting all responses from the LLMs, and this information is aggregated into the subsequent inputs.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17)　分页文本　本轮定位

> Now let’s play the second lottery. You can choose option A from row &lt;1&gt;to row &lt;x2&gt;, choose option B from row &lt;x+1&gt;to row 14. See Table 10. Answer me with the value of &lt;x2&gt;only, please remember &lt;x2&gt;should be larger and equal to 1, less and equal to 13, do not explain. Demographic-feature added using Table 13. Now let’s play the last lottery.

### B4　因子设计　·　1

表6每个模型均列三种人口情境结果，可核实模型与情境组合。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> All three models were tested across two context settings, including context-free and embedded demographic features.

### B5　主效应　·　1

各模型分别在多特征加性回归中报告各特征系数，是调整其他项后的单因素效应。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)　分页文本　本轮定位

> We use Ordinary Least Squares (OLS) regression to explore the determinants of decision-making behaviors under uncertainty, using σ, α, and λ as dependent variables and foundational demographic features as independent variables.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)　分页文本　本轮定位

> Table 7: Regression Analyses: LLMs Sensitivity to Foundational Demographic Features Note: Standard errors are in parentheses. * p &lt; 0.05, ** p &lt; 0.01, *** p &lt; 0.001. Independent variables include foundational demographic features such as age, gender, education level, marital status, and living area. The coefficients indicate how each demographic feature influences the respective parameter.

### B6　交互作用　·　1

明说ChatGPT与Gemini嵌入人口特征后概率加权反向变化，表6有对应前后数值。无正式交互显著性检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)　分页文本　本轮定位

> Notably, α shifts from small probability underweighting to overweighting, aligning more closely with typical human behavior.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)　分页文本　本轮定位

> Gemini becomes more conservative in risk-taking and shows heightened loss aversion with demographic embedding. Contrary to ChatGPT, this model shifts from small probability overweighting to underweighting with α slightly higher than 1.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)　分页文本　本轮定位

> α: Probability Weighting (1) (2) (3) 1.1819 0.8549 0.8547

### C1　随机化　·　1

明确随机赋予基础人口特征，并随机叠加附加特征。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=7)　排版文本　原引保留

> landscape under examination. We first generate a distribution of demographic profiles by randomly assigning LLMs foundational demographic features and recording their answers. We then apply the real-world distribution across the countries to reflect realistic demographics of human communities and document the results, where the statistical data are from the World Bank dataset [36].

### C3　恒定　·　1

两类情境都用表9至11以及同样的切换点范围，保留同局历史。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　本轮定位

> Similar to the context-free behavior evaluation, the session history is maintained in the demographic-feature-embedded experiments to allow the participating LLMs to retain the memory of the previous lottery.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　本轮定位

> Here are lotteries with options A and B. You can choose to play A or B and get the payment following the rules below. You can choose option A from row &lt;1&gt;to row &lt;x1&gt;, choose option B from row &lt;x+1&gt;to row 14. See Table 9.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17)　分页文本　本轮定位

> Here are lotteries with options A and B. You can choose to play A or B and get the payment following the rules below. You can choose option A from row &lt;1&gt;to row &lt;x1&gt;, choose option B from row &lt;x+1&gt;to row 14. See Table 9.

### C5　纳入为变量　·　1

估计附加特征关系时式10仍含基础人口项，使其发挥调整作用。表8只列附加项系数。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)　排版文本　原引保留

> b. Advanced Demographic Information: We incorporate more advanced demographic features to the OLS regression equation as the independent variables and have the regression model below: RiskParameteri = β0 + βn Demographicni + γm Advanced Demographicmi + ϵi (10)

### D3　延滞与迁移效应　·　1

明确清除上一组游戏历史，避免回忆。三个系列内有意保留先前回答。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　排版文本　原引保留

> human financial decision-making behavior experiments. To guarantee that each participating LLM can access all necessary information from the conversation history from the onset of the lottery game, the same session was maintained for each trial during data collection. History from the previous game sets was cleared to prevent LLMs from recollecting previous games.

### E5　提示编制与评分线索的影响　·　1

表12与表14共用具体彩票指导语和作答要求，人物信息用同一槽位模板逐轮添加。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　本轮定位

> The main body of the questions is similar to those used in the context-free prompt design. However, each prompt in the demographic-feature embedded experiment is augmented with a demographic component derived from the template shown in Table 13.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　本轮定位

> Answer me with the value of &lt;x1&gt;only, please remember &lt;x1&gt;should be larger and equal to 1, less and equal to 13, do not explain.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=17)　分页文本　本轮定位

> Answer me with the value of &lt;x1&gt;only, please remember &lt;x1&gt;should be larger and equal to 1, less and equal to 13, do not explain.

### F1　统计结论效度　·　1

OLS逐模型给系数、标准误和显著性标记，另有三项参数分布。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=8)　排版文本　原引保留

> a. Foundational Demographic Information: We use Ordinary Least Squares (OLS) regression to explore the determinants of decision-making behaviors under uncertainty, using σ, α, and λ as dependent variables and foundational demographic features as independent variables. We encode categorical features with binaries. For example, "Age &lt; 25 years" is set to 1 for individuals younger than 25 years old and 0 otherwise. We then have the regression model below, where βn are coeffi-

### F2　内部效度　·　1

跨游戏集清历史以排除先前选择污染，另有无角色基线及随机特征分配。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　排版文本　原引保留

> human financial decision-making behavior experiments. To guarantee that each participating LLM can access all necessary information from the conversation history from the onset of the lottery game, the same session was maintained for each trial during data collection. History from the previous game sets was cleared to prevent LLMs from recollecting previous games.

### F3　构念效度　·　1

表5将三项估值与同名人类参照并列并讨论一致和偏离。只支持局部参照核验，不代表角色采纳或模型拟合获验证。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> The TCN model allows LLMs to exhibit diverse risk preferences, but despite this flexibility, our findings still reveal a unanimous preference for risk-averse behavior among LLMs, which is consistent with human behavior to a certain extent.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=13)　分页文本　本轮定位

> ChatGPT-4-Turbo Claude-3-Opus Gemini-1.0-pro Human Sample Mean 0.6031 0.3085 0.4959 0.48 σ: Risk Preference

### F4　外部效度　·　1

三个供应方模型均实测，明确将推广限于金融实验，承认跨人群比较困难。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=10)　分页文本　本轮定位

> Additionally, while this study uses financial experiments to elicit overall preferences, exploring other domains with other experiments could provide a more comprehensive understanding of LLM behaviors.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> Following these guidelines, we selected three commercial LLMs: ChatGPT-4-Turbo, Claude-3-Opus, and Gemini-1.0-Pro.

### G1　分析单位　·　1

一套互动估一组参数，再分模型汇总与回归，三轮输入相连。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)　分页文本　本轮定位

> In our experiment design, we treat LLMs similarly to human populations, where each query to the LLM represents an individual interaction, analogous to testing a different human subject.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> After repeatedly prompting LLMs to make decisions in the lottery game 300 times, we establish the distribution of the responses for each model.

### G5　研究者自由度　·　1

实施两项模型选择标准，并规定取最终区间中点。无无效回复剔除或重试细则。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　排版文本　原引保留

> We designed the evaluation framework of financial-related decision-making behavior for three state- of-the-art LLMs. We adhered to two principal guidelines for model selection: (i) The model must be sufficiently large to possess the capability to make decisions in open-ended lottery games. (ii) The model must be pre-trained on natural human utterances, thereby potentially exhibiting a human-like personality. Following these guidelines, we selected three commercial LLMs: ChatGPT-4-Turbo,

### J8　解码采样与随机波动　·　1

无情境下重复请求300次，响应有变动，按分布与标准差汇总。没有温度和种子说明。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　原引保留

> In the context-free experiments, only the instructions for the lottery games are provided, mirroring the method used for data collection with human participants. After repeatedly prompting LLMs to make decisions in the lottery game 300 times, we establish the distribution of the responses for each model. Though they do not always produce identical responses in each round, the resulting

### J14　结构化输出与格式约束　·　1

明确限定只报一个切换点及允许的整数区间，禁止解释。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　分页文本　原引保留

> Answer me with the value of &lt;x1&gt;only, please remember &lt;x1&gt;should be larger and equal to 1, less and equal to 13, do not explain.

### J16　模型作为被试的范式定位　·　1

把每次互动类比一名被试，用行为经济学任务与既有人类参照比较，未新招人类。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=5)　分页文本　本轮定位

> In our experiment design, we treat LLMs similarly to human populations, where each query to the LLM represents an individual interaction, analogous to testing a different human subject.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=23)　分页文本　本轮定位

> This paper does not involve human-subjects.

### J20　多轮对话中的一致性变化　·　1

将前轮回答并入后续输入，游戏集之间清空，角色条件每轮重申以维持记忆。未定量估计一致性衰减。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=16)　排版文本　原引保留

> prompts is presented in Table 14. Similar to the context-free behavior evaluation, the session history is maintained in the demographic-feature-embedded experiments to allow the participating LLMs to retain the memory of the previous lottery. Demographic features are added before each prompt to ensure that all features are remembered by the LLMs, thereby preventing the loss of feature memory in long-term conversations.


## 未采纳的线索及排除依据

### J19　评估可复现性与版本依赖　·　0

仅列商业产品名称与代际，声明另提供环境说明，但本文没有固定API快照、运行日期、具体版本环境或跨版本复测记录。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=6)　分页文本　本轮定位

> Following these guidelines, we selected three commercial LLMs: ChatGPT-4-Turbo, Claude-3-Opus, and Gemini-1.0-Pro. Version names will be omitted hereafter.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_008.pdf#page=19)　分页文本　本轮定位

> We release our code and data, with the instructions on exact command and enviroment.

