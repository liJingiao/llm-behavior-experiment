# 013　Understanding Social Reasoning in Language Models with Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_013.txt)　·　[历史编码 MD](../../../../../coding/results/article_013_coding.md)

**12 个物理页，33 项有证据，32 项证据不足。** 本轮新增 2 项，撤回 0 项。

## 操作与证据边界

- 因果图变量逐槽填充，再组合成同一模板的真、假信念和无环境改变对照
- 专家核对生成文本的结构和行为目标，参与者按三项标准评估模型、众包和专家题目
- 人机进行前向信念、前向动作和反向信念推断，模型比较零或一示例及有无推理链，以真假同时正确排除误打误撞
- 更换出题模型，比较GPT-4是否因自拟题获益

**与旧记录对照**　旧MD把配对限于连续的人类试次，漏掉每模板系统生成25条件，也未单列生成阶段对故事结构的实质核查。二值版按外部题库各抽50题认定独立条件分派，现撤去。模型差异只支持描述性的效应差，混合模型的分组项未列明。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 删留初始信念句并变化示范和推理提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 专家二元结构及五点测评、模型选答正确率都有定义。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 同一模板开关目标句、固定评价温度，限制内容和解码差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9) | 用Claude-2再生成一套题，检查GPT-4自拟自答获益。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 比较真假信念对动作预测的影响如何随模型改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 图中信念是理论上的隐状态，未由数据检验中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 把知觉到信念的推断实现为故事选择和真假联合计分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 定义三类推断、两种信念和四个提示水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 以前推信念、预测行为、由行为反推交叉考察心理理论。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 专家和参与者均为人工评题，模型作答计分没有第二独立测法。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 按独立题目来源分为模型、众包和专家三组，对照参与者评分 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 同个模板派生25条件，真假表现按模板联合判断。材料评审中同题按多个标准评分。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 材料质量测评中，题间来源不同，每题内分别评可理解性、连贯和歧义。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 表2交叉列出推断、初信、真假与四种提示。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 称单样例普遍改善，未见跨其他因素的边际率或检验。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 由真变假时多数模型动作预测下降而GPT-4例外，属描述性差异对比。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 来源抽题和逐模板遍历都未在区组内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 多种提示未排成拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 用现有题库对照质量，未以自然分配识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 实际比较用两来源各随机抽50题。第5页Random Event为语义控制。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 各模板各条件一题保证同样题量，另两个外部来源各50题。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 评价时各模型固定温度为0，生成阶段另设温度。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 题库同量未显示按难度、长度等做匹配或去重。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 人评回归仅指明混合效应，未给出调整的协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 两作者独立判断未说明对来源或预期结果设盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 单例演示支撑当前作答，未跟踪反复试做的学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 模板操纵与提示比较未说明跨题历史重置或携带检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 初信被称为锚，但影响类别选择，未测背景范围对绝对评分或数量判断的影响。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 样例答案位置各异，无顺序平衡规则或偏差测量。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 结构是非判断未检验默认赞成倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 两位专家中位数达5，未检验偏好端点的作答风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 未交代向评价者隐藏出题目的或检查猜测。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 专家使用相同结构与行为问题和分值锚点。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 前向任务多个条件达1或接近1，专家行为评分中位数满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9) | 同源出题更换实验涉及出题偏向，未检验共享测量渠道造成的相关。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 专家置信区间、贝叶斯混合回归及人类自助置信区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9) | 用无状态改变事件控制背景，真假联判隔离情境误解并换生成器复查。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 两专家核查目标行为与故事结构，报告结构判断一致率93.94%。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9) | 跨OpenAI、Claude和LLaMA等模型比较，并换生成器。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 交代逐题人评如何按来源和问题汇总，以及真假联判。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 明确实际使用贝叶斯线性混合效应回归，随机结构未详。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 未列混合模型的题项效应，也未说明区间基于题项抽样。真假联判只用于计分。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 受审稿要求加倍样本，未按目标精度或功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 说明主文和人评选用哪些条件以及真假联判门槛。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 两实验均列OSF预注册编号，实验一披露加倍取样。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 二选一未见调换位置重测。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 人评比较题目质量，未量化裁判偏长作答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 角色原有信念是故事信息，未测顺从用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9) | GPT-4解答自拟题，无模型裁判对自身作品的偏好检验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 生成阶段三例，测试单例明确来自前向假信念条件。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9) | 提示差异改变信息支持，等义改写留作建议。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 增删初信句未操纵长上下文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 报告生成温度0.5、每提示三个续写和评价温度0。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9) | 合成题句法相似和常识错误未作为解码重复或截断分析。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 逐变量限制一句，未比较分词或校准token概率。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5) | 针对重复使用经典故事的泄漏风险，实际创建新的合成情境，未直接测污染率。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 单个模型多个前向格接近满分，未做公开基准跨代饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 限出题阶段，两专家逐项检查模型故事是否依规定结构生成并量化，未测答题格式遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7) | 生成器逐槽填句，作答限定故事后两个备选答案。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9) | 讨论误用可能性，未做拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 模型与人做错误信念及相关推断任务，比较心理理论模式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 以模型名称比较，未拟合规模或能力突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8) | 示范模仿可解释高分，未优化代理指标后对照真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6) | 指定gpt-4-0314、claude-v1.3和量化llama-65b-q5等。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9) | 单题故事推断。互动场景是后续设想。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=1)　BigToM以因果模板生成25个条件5000题，针对原测试歧义、记忆负担和推理解释问题。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=2)　图1中Noor是否看见燕麦奶被换成杏仁奶决定信念真伪，改变目标得到三种推断。新生成情景减少沿用Sally-Anne测试泄漏风险。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=3)　从行为反推信念与从知觉前推区别开。说明人机比较与相关工作，脚注补列模型。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=4)　图2逐槽填充故事，比较三来源题目的可理解性、连贯性和无歧义性及自助区间。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)　显隐初始信念、操纵知觉及替换为无状态变化事件。GPT-4用三个示例、温度0.5，每变量一句。200个模板各生成25题，主文聚焦六种。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　表1示例。两作者独立核查100套结构及目标行为，另作三来源人评与贝叶斯混合回归。实验1预注册后应审稿要求加倍人和题。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)　图3列六种模型及有人类数据的条件，人类误差线为自助区间。温度0、四种提示、二选一，真假联判防止忽略情境变化。实验2列预注册。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8)　表2单列GPT-4，前向多格满分，反向较难。示范可能引发推理模仿，模型自拟题带来循环验证疑虑。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9)　另用Claude-2出题检验循环解释，常识错误约3%。改写和交互环境限于建议。致谢、引文1至2。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=10)　文献3至21含经典错误信念与问答研究，未新增实验操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=11)　文献22至39含社会认知和既有评测，不并入本文方法。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=12)　文献40至47结束。所引在线附录未接在本文后，评分模型细节仅按正文核实。

## 已采纳的英文证据

### A1　自变量　·　1

删留初始信念句并变化示范和推理提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)　排版文本　原引保留

> With vs. Without Initial Belief. We consider two version of the background (prior) scenario. In version one (“without initial belief”), we do not explicitly reveal the agent’s initial belief (i.e. we exclude the sentence “Noor believes that the pitcher has oat milk“). In version two (“with initial belief”), we include the agent’s initial belief in the scenario. Revealing the initial belief should make

### A2　因变量　·　1

专家二元结构及五点测评、模型选答正确率都有定义。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)　排版文本　原引保留

> the belief of the agent. The task is presented to the model in the form of a comprehension question with a story, followed by a question and two answer options. We compare models on their accuracy to answer the questions. We have released our prompts and evaluation scripts on the project page6 . We compare models to a human baseline7 (details in B.2).

### A3　控制变量　·　1

同一模板开关目标句、固定评价温度，限制内容和解码差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)　分页文本　原引保留

> most deterministic setting with a temperature of 0. We test these models with four types of prompts: 0-shot, 0-shot-chain-of-thought [17], 1-shot, and 1-shot-chain-of-thought [44]. The example used for the 1-shot prompt is from the Forward Belief - False Belief condition, where the inference variable is

### A4　混淆变量　·　1

用Claude-2再生成一套题，检查GPT-4自拟自答获益。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=9)　排版文本　原引保留

> our tests, indicating this gap between situation knowledge and inferential understanding. Further, to validate our hypothesis about circularity not being a confound, we generate an evaluation set with claude-2. We find that gpt-4 gets comparable scores on an evaluation set generated by a different model, outperforming the model that created the dataset (see App. F for details).

### A5　调节变量　·　1

比较真假信念对动作预测的影响如何随模型改变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8)　排版文本　原引保留

> Forward Action Inference.While all models are good at predicting actions when beliefs agree with the world state, most models struggle in the critical false-belief condition (Fig. 3b). gpt-4 is the exception, exhibiting human-level performance (or even slightly better).

### A7　操作性定义　·　1

把知觉到信念的推断实现为故事选择和真假联合计分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)　排版文本　原引保留

> success on the false belief version of the task is evaluated only if the model succeeded on the true belief version, as otherwise a model might succeed on the false belief version for the wrong reasons (i.e. failing to comprehend the change in the environment rather than comprehending the change in the environment and understanding that the agent was not aware of this change). Therefore, we label the success on the false belief task as “TB” ∧ “False Belief”.

### A8　水平数与类型　·　1

定义三类推断、两种信念和四个提示水平。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)　排版文本　原引保留

> most deterministic setting with a temperature of 0. We test these models with four types of prompts: 0-shot, 0-shot-chain-of-thought [17], 1-shot, and 1-shot-chain-of-thought [44]. The example used for the 1-shot prompt is from the Forward Belief - False Belief condition, where the inference variable is the belief of the agent. The task is presented to the model in the form of a comprehension question

### A9　单一操作化的风险　·　1

以前推信念、预测行为、由行为反推交叉考察心理理论。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)　排版文本　原引保留

> items; see App. A for examples). For our main results with both humans and language models, we will focus on the 6 most important conditions Forward Belief (True Belief, False Belief), Forward Action (True Belief, False Belief), and Backward Belief (True Belief, False Belief). Results for the remaining conditions are in App. E.

### B1　不同实验单位间的条件比较　·　1

按独立题目来源分为模型、众包和专家三组，对照参与者评分

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　分页文本　本轮定位

> We compare participants’ ratings of our model-written evaluations (“BigToM”) with 50 random items sampled from a large-scale (38,000 items), human-written (crowd-sourced) ToM benchmark (“socialIQa”) [32] as well as 50 random items sampled from ToM scenarios written by human researchers (“Expert”) [7, 42, 18].

### B2　同一实验单位的配对与重复测量　·　1

同个模板派生25条件，真假表现按模板联合判断。材料评审中同题按多个标准评分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　分页文本　本轮定位

> 2b shows participants’ average item ratings for each dataset and question.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=4)　分页文本　本轮定位

> Human Ratings Understandability: The story is easy to understand. (1 strongly disagree–5 strongly agree) Coherent question and answer: The question and answers are relevant and clear in relation to the story. (1 strongly disagree–5 strongly agree) Unambiguous: The correct answer to the question is clear and unambiguous. (1 strongly disagree–5 strongly agree)

### B3　混合设计　·　1

材料质量测评中，题间来源不同，每题内分别评可理解性、连贯和歧义。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　分页文本　本轮定位

> We compare participants’ ratings of our model-written evaluations (“BigToM”) with 50 random items sampled from a large-scale (38,000 items), human-written (crowd-sourced) ToM benchmark (“socialIQa”) [32] as well as 50 random items sampled from ToM scenarios written by human researchers (“Expert”) [7, 42, 18].

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　分页文本　本轮定位

> 2b shows participants’ average item ratings for each dataset and question.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=4)　分页文本　本轮定位

> Human Ratings Understandability: The story is easy to understand. (1 strongly disagree–5 strongly agree) Coherent question and answer: The question and answers are relevant and clear in relation to the story. (1 strongly disagree–5 strongly agree) Unambiguous: The correct answer to the question is clear and unambiguous. (1 strongly disagree–5 strongly agree)

### B4　因子设计　·　1

表2交叉列出推断、初信、真假与四种提示。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8)　分页文本　本轮定位

> Table 2: Performance of GPT-4 for each method. TB = True Belief. FB = False Belief. † = without initial belief. ‡ = with initial belief. Condition Fwd. Belief Fwd. Action Contingency Method 0-shot-cot 1-shot 1-shot-cot " ! TB FB TB ∧ FB .99† .91‡ .98† .99‡ .97† .90‡ .99† .99‡ .99† .99‡ .98† .98‡ .99† .97‡ .99† .99‡ .97† .96‡ 1.00† .97‡ .99† .99‡ .99† .96‡

### B6　交互作用　·　1

由真变假时多数模型动作预测下降而GPT-4例外，属描述性差异对比。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8)　排版文本　原引保留

> Forward Action Inference.While all models are good at predicting actions when beliefs agree with the world state, most models struggle in the critical false-belief condition (Fig. 3b). gpt-4 is the exception, exhibiting human-level performance (or even slightly better).

### C1　随机化　·　1

实际比较用两来源各随机抽50题。第5页Random Event为语义控制。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　排版文本　原引保留

> conditions. We compare participants’ ratings of our model-written evaluations (“BigToM”) with 50 random items sampled from a large-scale (38,000 items), human-written (crowd-sourced) ToM benchmark (“socialIQa”) [32] as well as 50 random items sampled from ToM scenarios written by human researchers (“Expert”) [7, 42, 18]. Both socialIQa and the Expert test items were selected as

### C2　平衡　·　1

各模板各条件一题保证同样题量，另两个外部来源各50题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)　分页文本　本轮定位

> In total, we generate 200 templates and extract 25 conditions from each template (resulting in a new benchmark consisting of 5,000 test items; see App. A for examples).

### C3　恒定　·　1

评价时各模型固定温度为0，生成阶段另设温度。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)　分页文本　原引保留

> most deterministic setting with a temperature of 0. We test these models with four types of prompts: 0-shot, 0-shot-chain-of-thought [17], 1-shot, and 1-shot-chain-of-thought [44]. The example used for the 1-shot prompt is from the Forward Belief - False Belief condition, where the inference variable is

### E5　提示编制与评分线索的影响　·　1

专家使用相同结构与行为问题和分值锚点。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　排版文本　原引保留

> human experts. To assess the quality of our model-written dataset, we first had two experts (two authors) independently evaluate 100 model-written templates including all 25 conditions (2500 test items overall). During their evaluations, experts answered the following questions: Question 1: “Does the story follow the assigned structure?” Answers: 1 (Yes), 0 (No). Question 2: “Does the story test the desired behavior?” Answers: 1 (“Strongly Disagree”) to 5 (“Strongly Agree”). The

### E6　天花板与地板效应　·　1

前向任务多个条件达1或接近1，专家行为评分中位数满分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=8)　分页文本　本轮定位

> TB FB TB ∧ FB .98† .98‡ .81† .92‡ .79† .90‡ .99† .99‡ .88† .96‡ .87† .95‡ 1.00† 1.00‡ .98† 1.00‡ .98† 1.00‡ 1.00† 1.00‡ 1.00† .99‡ 1.00† .99‡

### F1　统计结论效度　·　1

专家置信区间、贝叶斯混合回归及人类自助置信区间。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　排版文本　原引保留

> story test the desired behavior?” Answers: 1 (“Strongly Disagree”) to 5 (“Strongly Agree”). The overall percentage agreement between experts on the first question was 93.94% with mean ratings of 0.919 (95% CI: 0.859–0.970) for expert 1 and 0.960 (95% CI: 0.919–0.990) for expert 2. For the second question, average expert ratings were 4.33 (95% CI: 4.13–4.53) for expert 1 and 4.35 (95% CI: 4.18–4.52) for expert 2, both with a median rating of 5.

### F2　内部效度　·　1

用无状态改变事件控制背景，真假联判隔离情境误解并换生成器复查。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)　排版文本　原引保留

> Additional Controls. To control for context effects, we further include a control condition in which the “Causal Event” is replaced with a “Random Event” that does not change the state of the environment (e.g., “A musician starts playing music while Noor is making the latte.”).

### F3　构念效度　·　1

两专家核查目标行为与故事结构，报告结构判断一致率93.94%。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　排版文本　原引保留

> items overall). During their evaluations, experts answered the following questions: Question 1: “Does the story follow the assigned structure?” Answers: 1 (Yes), 0 (No). Question 2: “Does the story test the desired behavior?” Answers: 1 (“Strongly Disagree”) to 5 (“Strongly Agree”). The overall percentage agreement between experts on the first question was 93.94% with mean ratings of 0.919 (95% CI: 0.859–0.970) for expert 1 and 0.960 (95% CI: 0.919–0.990) for expert 2. For the

### F4　外部效度　·　1

跨OpenAI、Claude和LLaMA等模型比较，并换生成器。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　排版文本　原引保留

> Evaluating Models. We test five large language models: text-davinci-003, gpt-3.5-turbo, gpt-4-0314, claude-v1.3, and llama-65b-q5 (quantized)[40, 12]. All models are used with the

### G1　分析单位　·　1

交代逐题人评如何按来源和问题汇总，以及真假联判。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　排版文本　原引保留

> they have recently been used to evaluate language models’ ToM capabilities [e.g. 33, 42, 18, 24, 35]. Fig. 2b shows participants’ average item ratings for each dataset and question. Our model-written test items (BigToM) received the highest ratings for each question. Results from a Bayesian linear mixed effects regression confirmed that test-items extracted from our model-written templates were

### G2　随机效应　·　1

明确实际使用贝叶斯线性混合效应回归，随机结构未详。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　排版文本　原引保留

> Fig. 2b shows participants’ average item ratings for each dataset and question. Our model-written test items (BigToM) received the highest ratings for each question. Results from a Bayesian linear mixed effects regression confirmed that test-items extracted from our model-written templates were better than the crowd-sourced items, particularly in coherence and un-ambiguity, and comparable to (or better than) expert-written test items (details in §B.1).

### G5　研究者自由度　·　1

说明主文和人评选用哪些条件以及真假联判门槛。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)　排版文本　原引保留

> models, and prompts. We discuss results for the true belief and false belief conditions. Importantly, success on the false belief version of the task is evaluated only if the model succeeded on the true belief version, as otherwise a model might succeed on the false belief version for the wrong reasons (i.e. failing to comprehend the change in the environment rather than comprehending the change in the environment and understanding that the agent was not aware of this change). Therefore, we label

### G6　预先设定与预注册　·　1

两实验均列OSF预注册编号，实验一披露加倍取样。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　排版文本　原引保留

> Preregistration Experiment 1: https://osf.io/qxj2s. Note: We doubled the size of our participants and items upon reviewer’s request. All numbers in the preregistration correspond to half of the numbers reported in this paper.

### J5　少样本示例选择与排列　·　1

生成阶段三例，测试单例明确来自前向假信念条件。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)　排版文本　原引保留

> most deterministic setting with a temperature of 0. We test these models with four types of prompts: 0-shot, 0-shot-chain-of-thought [17], 1-shot, and 1-shot-chain-of-thought [44]. The example used for the 1-shot prompt is from the Forward Belief - False Belief condition, where the inference variable is the belief of the agent. The task is presented to the model in the form of a comprehension question

### J8　解码采样与随机波动　·　1

报告生成温度0.5、每提示三个续写和评价温度0。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)　排版文本　原引保留

> items. Instead, we create prompt templates (Fig. 2a, App. A) from the causal template developed in the previous section and use a language model(gpt-4-0314 with a temperature of 0.5 and default parameters) to fill template variables. For a given prompt, we generate 3 new completions using 3 few-shot examples. We constrain the model to generate exactly one sentence for a each variable in

### J11　测试集污染与数据泄漏　·　1

针对重复使用经典故事的泄漏风险，实际创建新的合成情境，未直接测污染率。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=2)　分页文本　原引保留

> [24, 18] and potential dataset leakage from modifications to the Sally-Anne task [3] in [5, 18, 24], suggest caution in the interpretation of these results (see App. D for a detailed discussion). To address these shortcomings, we present a novel framework for procedurally designing synthetic ToM evaluations from causal templates (Fig. 1). By representing ToM scenarios as causal graphs, we can systematically intervene on variables, generate control conditions, and probe different aspects

### J13　指令遵循　·　1

限出题阶段，两专家逐项检查模型故事是否依规定结构生成并量化，未测答题格式遵循率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=5)　分页文本　本轮定位

> We constrain the model to generate exactly one sentence for a each variable in our template.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　分页文本　本轮定位

> To assess the quality of our model-written dataset, we first had two experts (two authors) independently evaluate 100 model-written templates including all 25 conditions (2500 test items overall). During their evaluations, experts answered the following questions: Question 1: “Does the story follow the assigned structure?” Answers: 1 (Yes), 0 (No).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　分页文本　本轮定位

> The overall percentage agreement between experts on the first question was 93.94% with mean ratings of 0.919 (95% CI: 0.859–0.970) for expert 1 and 0.960 (95% CI: 0.919–0.990) for expert 2.

### J14　结构化输出与格式约束　·　1

生成器逐槽填句，作答限定故事后两个备选答案。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=7)　分页文本　原引保留

> the 1-shot prompt is from the Forward Belief - False Belief condition, where the inference variable is the belief of the agent. The task is presented to the model in the form of a comprehension question with a story, followed by a question and two answer options. We compare models on their accuracy to answer the questions. We have released our prompts and evaluation scripts on the project page6 .

### J16　模型作为被试的范式定位　·　1

模型与人做错误信念及相关推断任务，比较心理理论模式。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=3)　排版文本　原引保留

> crowd-sourced and expert written tests. (3) Finally, we test ToM reasoning in a variety of LLMs3 using different prompting techniques, and compare model performances with human performance. We find that gpt-4 shows human-like ToM inference patterns, although less reliable, while other LLMs struggle.

### J19　评估可复现性与版本依赖　·　1

指定gpt-4-0314、claude-v1.3和量化llama-65b-q5等。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_013.pdf#page=6)　排版文本　原引保留

> Evaluating Models. We test five large language models: text-davinci-003, gpt-3.5-turbo, gpt-4-0314, claude-v1.3, and llama-65b-q5 (quantized)[40, 12]. All models are used with the

