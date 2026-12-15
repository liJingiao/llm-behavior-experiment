# 053　KRISTEVA: Close Reading as a Novel Task for Benchmarking Interpretive Reasoning

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_053.txt)　·　[历史编码 MD](../../../../../coding/results/article_053_coding.md)

**21 个物理页，32 项有证据，33 项证据不足。** 本轮新增 8 项，撤回 2 项。

## 操作与证据边界

- 筛三场考试作文、优先修订版、教师复审；抽取JSON，人工比较生成工具，语法配对干扰项并打乱选项后固定。
- 用统一零样本段落和四选一JSON模板比较19模型严格匹配，按十一任务与推理类别汇总。
- 三名人文博士生以部分重叠的三份试卷作答，比较人机准确率、跨题变异及同卷一致度。

**与旧记录对照**　补入干扰项语法匹配、题型特异的模型优势、子集来源等额及Q2近上限。主测零例与制题抽取示例分开。仅可解析归J14，不推J13；跨规模排序未证涌现。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 比较模型和十一类近读题。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 按字母精确匹配计算准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 同一洗牌顺序、仅指令版与零样本。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 干扰项匹配句法避免形式线索，教师再查解释歧义。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | o1-preview优势集中于多跳题，其他题不见普遍优势。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 训练语料仅为假说，未测中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=14) | 按特征定位、背景、两者联系逐题定义输入输出。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 具名模型规模、推理及非推理题型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=9) | 十一任务覆盖多成分，说明选择格式的局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 人类独立答题未复评模型输出，统一精确匹配。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 按是否需推理将十一类精读题分组，并比较推理型与其他模型在多步题的优势。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 同一洗牌后题目跨模型测试。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 模型推理类型或大小是模型间属性，同一版本在十一类题中反复测试。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 各模型覆盖十一题型。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 报每模型推理、非推理及总分。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 推理模型优势随多步需求改变，描述性比较。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 按考试选作文未组内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 单次洗牌不构成拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=4) | 80分为过滤标准，未断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 选项合并后洗牌。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 人类子集每场考试恰取三篇作文，限来源等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 固定选项顺序与评测框架。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 三干扰项刻意模仿正答结构和语法，语义仍区分。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 专业背景仅解释差异，未统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=10) | 教师去身份保护隐私，未报告条件盲评。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 两人自述初期适应困难，无练习或按轮测量。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 单题模板未说明会话清空。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=14) | 重要性排序不是参照范围操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 打乱原本固定第四位的正确项。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 四选无默认肯定检查。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=20) | 作文评分量规未查端点反应倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 语法仿写针对猜答形式，未遮蔽评测目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 模型统一段落、问题和选项提示，干扰项形式对齐。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 表2的Q2多模型分数集中在90%以上，最高98.6%。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 人类一致度未检验共同方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 报人机成对标准差与题型间变异系数。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 句法匹配和洗牌排除凭结构、固定末位猜中。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 教师复核，重叠卷计算Krippendorff α。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=9) | 跨模型家族，课程材料限单门英文入门课。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 逐题精确匹配后按模型与任务汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 变异系数未分层估计随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 各题型准确率及变异不含作文重抽或材料配对推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 试卷子集未据功效或精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 低于80分淘汰，修订稿优先；人工比较后选生成器。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=10) | IRB豁免无事先分析登记。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=17) | 原始数组正答置末，测前合并打乱。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 干扰项仿句法不涉及裁判偏好长答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 无用户预设答案诱导。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=9) | 讨论模型造选项的潜在偏误，无自评偏好对照。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=16) | 主测零样本，作文抽取环节给具体原句到用途字段的正例和留空例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 给统一模板，无等义版本稳定性比较。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=16) | 长作文允许摘要，不测证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 仅报框架与零样本，无解码参数或同条件多次抽答。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 输出可解析性无关重复退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 四个字母未比较分词差异。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=9) | 课程新题未核对预训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | Q2高分未作跨代饱和评估。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 只报告JSON可解析，未核实额外文字或实质指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 限answer字段和A至D，全部可解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 文学题无安全边界探测。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=13) | 在同类近读任务对照人机，明确不推断模型意识。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7) | 规模及模型例外为描述，未检验曲线转折或指标阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5) | 精确匹配未作为优化目标分析投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6) | 使用Language Model Evaluation Harness 0.4.7。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18) | 题间有内容依赖，未追踪会话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=1)　KRISTEVA将解释性近读拆成风格、背景与多步推论，用1331题比较模型和专家。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=2)　以CRIT教学六步取其中三步改为十一任务，强调解释可有多种合理答案。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=3)　图2及Q1–6覆盖辨识、定位、构成、作用、重要性和效果，Q7–9转背景。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=4)　三次考试49篇去标识作文，剔除低于80分并优先修订版，教师再审。Q10–11匹配特征与背景并推理。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　1178题由o1-preview生成三干扰项以句法匹配，人工比较候选生成器。选项打乱一次通用，主测零样本JSON均可解析。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　表2列19模型逐任务与两组、总体均值，Q2普遍高分。Harness 0.4.7，三名人文博士生答部分重叠考卷，给同课程材料。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)　比较成对标准差及跨题型变异系数，按重叠题算α；讨论专业、时间和熟悉程度，o1-preview优势集中多步题。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=8)　联系多步阅读理解和修辞理解，外部知识是推断所需信息，未操纵长材料位置。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=9)　仅一门导论课、英文语料和部分CRIT流程；选择题及模型干扰项影响人机公平，开放作答与人工干扰项尚属计划。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=10)　受限于准备时间，人参评者主要读所考篇目。伦理豁免、共享前去身份与报酬说明。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=11)　文献含少样本评估框架和隐喻推断，不当实际使用示范。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=12)　书目有CoT、阅读和修辞测验，未见新增评估。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=13)　附录人文目标说明，强调不据测验赋予模型人类式理解。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=14)　表3列各题输入输出，Q2反向查位置，作文无直接引文时合并Q1和Q2。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=15)　详解用途、显著性及效果、Q7外部背景；正文编号与表3部分不齐。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=16)　抽取用四块JSON及索引，缺失留空或−1，给用途提取的正反文本示范。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=17)　生成三干扰项，原始JSON把正确项列末位，最终送测前另洗牌。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18)　测评仅含段落、题、选项，要求仅给answer为A至D的JSON。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=19)　回看图4原考试第2单元，限三句释义，列风格和背景并考虑翻译影响。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=20)　图5原作文量规，基础3分加CRIT 22分，含释义、观察、背景及两类分析。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=21)　图6人类网页含进度、原文、单题四选按钮；截图中的人名不作额外参与者。

## 已采纳的英文证据

### A1　自变量　·　1

比较模型和十一类近读题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> 4 Experimental Settings 4.1 LLMs We evaluate a range of language models—from 2B to 70B parameter models across various model families (Qwen, OLMo, Gemma, Llama, Phi, and Mistral), as well as GPT-4o and o1.

### A2　因变量　·　1

按字母精确匹配计算准确率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　本轮定位

> This shuffled list of answer options is presented in this arbitrary order in all the experiments we conduct. 4 Experimental Settings 4.1 LLMs We evaluate a range of language models—from 2B to 70B parameter models across various model families (Qwen, OLMo, Gemma, Llama, Phi, and Mistral), as well as GPT-4o and o1. We only use the instruction-tuned versions of the above models in a zero-shot setting4 . Each model is prompted to generate an answer in JSON format. We then extracte the answer and performed an exact match with the ground truth to assess accuracy; notably, no outputs were unparseable.

### A3　控制变量　·　1

同一洗牌顺序、仅指令版与零样本。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> biases in the dataset. This shuffled list of answer options is presented in this arbitrary order in all the experiments we conduct.

### A4　混淆变量　·　1

干扰项匹配句法避免形式线索，教师再查解释歧义。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　本轮定位

> Each distractor should closely mirror the structure and syntax of the correct answer to seem plausible and avoid confounders, while diverging semantically to present relatively less compelling interpretations.

### A5　调节变量　·　1

o1-preview优势集中于多跳题，其他题不见普遍优势。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)　分页文本　本轮定位

> Despite outperforming on the three out of four tasks that require multi-hop reasoning (Q8, Q10, Q11), reasoning models like o1-preview do not exhibit any advantage in most tasks.

### A7　操作性定义　·　1

按特征定位、背景、两者联系逐题定义输入输出。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=3)　分页文本　本轮定位

> Three tasks explicitly target the extraction and mapping of such features: detection (Q1), localization (Q2), and elaboration (Q3), along with a fourth task that reasons about the possible purpose of including these features in the passage (Q4).

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=14)　分页文本　本轮定位

> Table 3: KRISTEVA task structure and question formats, adapted from UT Austin’s CRIT framework.

### A8　水平数与类型　·　1

具名模型规模、推理及非推理题型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> We evaluate a range of language models—from 2B to 70B parameter models across various model families (Qwen, OLMo, Gemma, Llama, Phi, and Mistral), as well as GPT-4o and o1. We only use

### A9　单一操作化的风险　·　1

十一任务覆盖多成分，说明选择格式的局限。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=3)　分页文本　原引保留

> tasks designed for the evaluation of LLMs, each targeting a discrete cognitive procedure (Table 1). Seven out of the 11 tasks target novel forms of interpretive reasoning, in ascending order of complexity, that are essential building blocks for making a successful evidence-based interpretive argument (Figure 2). Detailed descriptions of each task, and of the CRIT steps to which they correspond, are presented in Appendix B. On a general level, they fall into three progressively more challenging clusters,

### B1　不同实验单位间的条件比较　·　1

按是否需推理将十一类精读题分组，并比较推理型与其他模型在多步题的优势。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)　分页文本　本轮定位

> While larger models generally outperform their smaller variants, most tasks exhibit a more significant gap between Phi-4 and much larger models like Llama-3.1-70B.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)　分页文本　本轮定位

> Despite outperforming on the three out of four tasks that require multi-hop reasoning (Q8, Q10, Q11), reasoning models like o1-preview do not exhibit any advantage in most tasks.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　排版文本　本轮定位

> Non-reasoning Reasoning Overall Q1 Q2 Q3 Q7 avg Q4 Q5 Q6 Q8 Q9 Q10 Q11 avg (209) (144) (209) (139) (166) (53) (160) (42) (76) (66) (67) Random 25.2 24.7 25.6 25.0 25.2 22.2 37.7 24.1 33.3 28.2 24.5 23.1 28.5 25.5 Qwen2.5-7B 34.4 91.7 75.1 55.4 62.3 64.5 58.5 73.1 33.3 75.0 27.3 82.1 60.7 62.9 Qwen2.5-14B 40.7 95.8 76.6 54.7 65.2 66.3 58.5 71.3 28.6 77.6 34.8 82.1 61.7 64.8 Qwen2.5-32B 47.4 98.6 83.3 62.6 71.4 66.9 60.4 70.0 35.7 73.7 37.9 88.1 63.3 68.5 OLMo-2–7B 38.3 84.7 57.4 49.6 55.6 37.3 43.4 56.9 31.0 53.9 31.8 61.2 44.3 51.3 OLMo-2-13B 40.2 93.1 70.3 55.4 62.8 57.8 52.8 68.8 33.3 64.5 28.8 76.1 55.4 60.8

### B2　同一实验单位的配对与重复测量　·　1

同一洗牌后题目跨模型测试。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　本轮定位

> This shuffled list of answer options is presented in this arbitrary order in all the experiments we conduct. 4 Experimental Settings 4.1 LLMs We evaluate a range of language models—from 2B to 70B parameter models across various model families (Qwen, OLMo, Gemma, Llama, Phi, and Mistral), as well as GPT-4o and o1. We only use the instruction-tuned versions of the above models in a zero-shot setting4 . Each model is prompted to generate an answer in JSON format. We then extracte the answer and performed an exact match with the ground truth to assess accuracy; notably, no outputs were unparseable.

### B3　混合设计　·　1

模型推理类型或大小是模型间属性，同一版本在十一类题中反复测试。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)　分页文本　本轮定位

> While larger models generally outperform their smaller variants, most tasks exhibit a more significant gap between Phi-4 and much larger models like Llama-3.1-70B.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)　分页文本　本轮定位

> Despite outperforming on the three out of four tasks that require multi-hop reasoning (Q8, Q10, Q11), reasoning models like o1-preview do not exhibit any advantage in most tasks.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　排版文本　本轮定位

> Non-reasoning Reasoning Overall Q1 Q2 Q3 Q7 avg Q4 Q5 Q6 Q8 Q9 Q10 Q11 avg (209) (144) (209) (139) (166) (53) (160) (42) (76) (66) (67) Random 25.2 24.7 25.6 25.0 25.2 22.2 37.7 24.1 33.3 28.2 24.5 23.1 28.5 25.5 Qwen2.5-7B 34.4 91.7 75.1 55.4 62.3 64.5 58.5 73.1 33.3 75.0 27.3 82.1 60.7 62.9 Qwen2.5-14B 40.7 95.8 76.6 54.7 65.2 66.3 58.5 71.3 28.6 77.6 34.8 82.1 61.7 64.8 Qwen2.5-32B 47.4 98.6 83.3 62.6 71.4 66.9 60.4 70.0 35.7 73.7 37.9 88.1 63.3 68.5 OLMo-2–7B 38.3 84.7 57.4 49.6 55.6 37.3 43.4 56.9 31.0 53.9 31.8 61.2 44.3 51.3 OLMo-2-13B 40.2 93.1 70.3 55.4 62.8 57.8 52.8 68.8 33.3 64.5 28.8 76.1 55.4 60.8

### B4　因子设计　·　1

各模型覆盖十一题型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　排版文本　原引保留

> Non-reasoning Reasoning Overall Q1 Q2 Q3 Q7 avg Q4 Q5 Q6 Q8 Q9 Q10 Q11 avg (209) (144) (209) (139) (166) (53) (160) (42) (76) (66) (67) Random 25.2 24.7 25.6 25.0 25.2 22.2 37.7 24.1 33.3 28.2 24.5 23.1 28.5 25.5 Qwen2.5-7B 34.4 91.7 75.1 55.4 62.3 64.5 58.5 73.1 33.3 75.0 27.3 82.1 60.7 62.9 Qwen2.5-14B 40.7 95.8 76.6 54.7 65.2 66.3 58.5 71.3 28.6 77.6 34.8 82.1 61.7 64.8 Qwen2.5-32B 47.4 98.6 83.3 62.6 71.4 66.9 60.4 70.0 35.7 73.7 37.9 88.1 63.3 68.5 OLMo-2–7B 38.3 84.7 57.4 49.6 55.6 37.3 43.4 56.9 31.0 53.9 31.8 61.2 44.3 51.3 OLMo-2-13B 40.2 93.1 70.3 55.4 62.8 57.8 52.8 68.8 33.3 64.5 28.8 76.1 55.4 60.8

### B5　主效应　·　1

报每模型推理、非推理及总分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　排版文本　原引保留

> Non-reasoning Reasoning Overall Q1 Q2 Q3 Q7 avg Q4 Q5 Q6 Q8 Q9 Q10 Q11 avg (209) (144) (209) (139) (166) (53) (160) (42) (76) (66) (67) Random 25.2 24.7 25.6 25.0 25.2 22.2 37.7 24.1 33.3 28.2 24.5 23.1 28.5 25.5 Qwen2.5-7B 34.4 91.7 75.1 55.4 62.3 64.5 58.5 73.1 33.3 75.0 27.3 82.1 60.7 62.9 Qwen2.5-14B 40.7 95.8 76.6 54.7 65.2 66.3 58.5 71.3 28.6 77.6 34.8 82.1 61.7 64.8 Qwen2.5-32B 47.4 98.6 83.3 62.6 71.4 66.9 60.4 70.0 35.7 73.7 37.9 88.1 63.3 68.5 OLMo-2–7B 38.3 84.7 57.4 49.6 55.6 37.3 43.4 56.9 31.0 53.9 31.8 61.2 44.3 51.3 OLMo-2-13B 40.2 93.1 70.3 55.4 62.8 57.8 52.8 68.8 33.3 64.5 28.8 76.1 55.4 60.8

### B6　交互作用　·　1

推理模型优势随多步需求改变，描述性比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)　分页文本　本轮定位

> Despite outperforming on the three out of four tasks that require multi-hop reasoning (Q8, Q10, Q11), reasoning models like o1-preview do not exhibit any advantage in most tasks.

### C1　随机化　·　1

选项合并后洗牌。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> a final list of answer options, which is then shuffled, ensuring that there are no answer positional biases in the dataset. This shuffled list of answer options is presented in this arbitrary order in all the experiments we conduct.

### C2　平衡　·　1

人类子集每场考试恰取三篇作文，限来源等额。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　分页文本　本轮定位

> To approximate a human baseline, we construct a subset of three unit tests, one for each exam by selecting MCQs from three essays per exam.

### C3　恒定　·　1

固定选项顺序与评测框架。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> biases in the dataset. This shuffled list of answer options is presented in this arbitrary order in all the experiments we conduct.

### C4　匹配　·　1

三干扰项刻意模仿正答结构和语法，语义仍区分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　本轮定位

> Each distractor should closely mirror the structure and syntax of the correct answer to seem plausible and avoid confounders, while diverging semantically to present relatively less compelling interpretations.

### E1　位置与顺序偏差　·　1

打乱原本固定第四位的正确项。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> a final list of answer options, which is then shuffled, ensuring that there are no answer positional biases in the dataset.

### E5　提示编制与评分线索的影响　·　1

模型统一段落、问题和选项提示，干扰项形式对齐。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> LLMs We evaluate a range of language models—from 2B to 70B parameter models across various model families (Qwen, OLMo, Gemma, Llama, Phi, and Mistral), as well as GPT-4o and o1. We only use

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=18)　分页文本　原引保留

> Consider the following literary passage: [[PASSAGE]] Question: [[QUESTION]] Select the correct answer from the following choices: [[CHOICES]] Response Format: You must answer the question using JSON format, with the following schema: {"answer": "A" &#124; "B" &#124; "C" &#124; "D"} You should not include any other text in your response.

### E6　天花板与地板效应　·　1

表2的Q2多模型分数集中在90%以上，最高98.6%。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　分页文本　本轮定位

> 91.7 95.8 98.6 84.7 93.1 81.2 93.8 94.4 95.8 94.4 95.1 96.5 97.2 97.9 92.4

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　分页文本　本轮定位

> Non-reasoning Q1 Q2 Q3 Q7 (209) (144) (209) (139) Random 25.2 Qwen2.5-7B Qwen2.5-14B Qwen2.5-32B OLMo-2–7B OLMo-2-13B OLMoE-1B-7B Gemma-2-2B Gemma-2-9B Gemma-2-27B Llama-3-8B Llama-3.1-8B Llama-3.1-70B Llama-3.3-70B Phi-4 Mistral-7B Reasoning avg Overall Q4 Q5 Q6 Q8 Q9 Q10 Q11 (166)

### F1　统计结论效度　·　1

报人机成对标准差与题型间变异系数。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)　分页文本　本轮定位

> of 29.3) compared to LLMs (5.47). In addition, human performance varies more across question types, with a coefficient of variation of 0.434 versus 0.322 for LLMs.

### F2　内部效度　·　1

句法匹配和洗牌排除凭结构、固定末位猜中。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　本轮定位

> Each distractor should closely mirror the structure and syntax of the correct answer to seem plausible and avoid confounders, while diverging semantically to present relatively less compelling interpretations.

### F3　构念效度　·　1

教师复核，重叠卷计算Krippendorff α。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=7)　分页文本　原引保留

> Do human evaluators agree with each other? To assess the consistency of human judgments, we computed Krippendorff’s α for evaluator pairs overlapping on the same unit tests.

### F4　外部效度　·　1

跨模型家族，课程材料限单门英文入门课。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> We evaluate a range of language models—from 2B to 70B parameter models across various model families (Qwen, OLMo, Gemma, Llama, Phi, and Mistral), as well as GPT-4o and o1. We only use

### G1　分析单位　·　1

逐题精确匹配后按模型与任务汇总。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　本轮定位

> This shuffled list of answer options is presented in this arbitrary order in all the experiments we conduct. 4 Experimental Settings 4.1 LLMs We evaluate a range of language models—from 2B to 70B parameter models across various model families (Qwen, OLMo, Gemma, Llama, Phi, and Mistral), as well as GPT-4o and o1. We only use the instruction-tuned versions of the above models in a zero-shot setting4 . Each model is prompted to generate an answer in JSON format. We then extracte the answer and performed an exact match with the ground truth to assess accuracy; notably, no outputs were unparseable.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　分页文本　本轮定位

> Table 2: Performance (Acc) of LLMs on the KRISTEVA benchmark in zero-shot setting alongside a human baseline. We use green to highlight the best model performance for each question type, and blue to highlight where human evaluators equal or outperform the best model. For all models, we report the direct match performance.The number of each type of questions is included in parentheses in the header.

### G5　研究者自由度　·　1

低于80分淘汰，修订稿优先；人工比较后选生成器。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=4)　分页文本　原引保留

> We leverage this grade to filter the collected essays and exclude low-score entries under 80%.

### J1　模型作答与裁判评分的位置偏差　·　1

原始数组正答置末，测前合并打乱。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> a final list of answer options, which is then shuffled, ensuring that there are no answer positional biases in the dataset.

### J5　少样本示例选择与排列　·　1

主测零样本，作文抽取环节给具体原句到用途字段的正例和留空例。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=16)　分页文本　本轮定位

> For instance, the purpose of "Word choice: words such as ’gnawing’, ’rage’ and ’crying’ create an eerie and dark tone that fits throughout the passage" is "to create an eerie and dark tone that fits throughout the passage". Please summarize the purpose and effect in one sentence if the student’s description is too long. Some responses could be excessively short and not contain a purpose, e.g., "epithets (’gem of Raghus’, ’best of Raghus’)", in which case, leave the purpose blank.

### J14　结构化输出与格式约束　·　1

限answer字段和A至D，全部可解析。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　原引保留

> We then extracte the answer and performed an exact match with the ground truth to assess accuracy; notably, no outputs were unparseable.

### J16　模型作为被试的范式定位　·　1

在同类近读任务对照人机，明确不推断模型意识。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=1)　分页文本　原引保留

> baseline results find that, while state-of-the-art LLMs possess some college-level close reading competency (accuracy 49.7% - 69.7%), their performances still trail those of experienced human evaluators on 10 out of our 11 tasks.

### J19　评估可复现性与版本依赖　·　1

使用Language Model Evaluation Harness 0.4.7。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　分页文本　本轮定位

> All experiments are conducted with the Language Model Evaluation Harness (Gao et al., 2024)5 to ensure that our baseline results are reproducible. 4.2 Human Evaluation To approximate a human baseline, we construct a subset of three unit tests, one for each exam by selecting MCQs from three essays per exam. We believe the evaluation results on the subset, which accounts for percentage of the dataset, are an unbiased estimate of the human performance over the whole benchmark. We employ three experienced close readers (PhD students in the humanities) to answer these questions. Each evaluator completed one or two unit tests, with partial overlap to enable computation of inter-annotator agreement metrics (Section 6). Although most questions can be answered solely on the basis of the passage, we also provide the 5 https://github.com/EleutherAI/ lm-evaluation-harness, version 0.4.7


## 未采纳的线索及排除依据

### J13　指令遵循　·　0

只报告JSON可解析，未核实额外文字或实质指令遵循。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=5)　分页文本　本轮定位

> This shuffled list of answer options is presented in this arbitrary order in all the experiments we conduct. 4 Experimental Settings 4.1 LLMs We evaluate a range of language models—from 2B to 70B parameter models across various model families (Qwen, OLMo, Gemma, Llama, Phi, and Mistral), as well as GPT-4o and o1. We only use the instruction-tuned versions of the above models in a zero-shot setting4 . Each model is prompted to generate an answer in JSON format. We then extracte the answer and performed an exact match with the ground truth to assess accuracy; notably, no outputs were unparseable.

### J17　能力变化与指标阈值　·　0

规模及模型例外为描述，未检验曲线转折或指标阈值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_053.pdf#page=6)　分页文本　本轮定位

> For most model families, larger variants generally outperform smaller ones (e.g., Qwen2.5-32B vs. Qwen2.5-14B), with the exception of Gemma-2-27B.

