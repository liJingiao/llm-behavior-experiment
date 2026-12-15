# 076　Self-Contrast: Better Reflection Through Inconsistent Solving Perspectives

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_076.txt)　·　[历史编码 MD](../../../../../coding/results/article_076_coding.md)

**21 个物理页，34 项有证据，31 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 固定初答提示，换十种评改提示检验前后增益并逐题分解转变
- 生成不同视角，聚类各取一答，比较差异后依据清单修订
- 消融清单、候选选择、初答来源和错误相似性，核人工分类及翻译双评分

**与旧记录对照**　旧MD忽略了GPT-4加标答判翻译、附录负例示范及两人复核。图A3与文字矛盾以分项合计为准。表1和表4的Llama2-13B部分分数不一致。跨提示试验为十次，是否按题成对检验不明。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6) | 比较自评、自对比和其他策略。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6) | 正确率、BLEURT和平均调用。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 温度及初答提示固定。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 替换初答模型、同样取多个候选比较，检查初答质量与采样解释。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8) | 清单移除损失随任务不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8) | 分类和消融未检验经反馈品质的间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3) | 把反思效果拆为四类正误转变。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6) | 三类对比设置及三种Llama规模。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3) | 数学和翻译、前后得分和逐题改正。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3) | 翻译BLEURT，另用GPT-4结合标答判修订前后。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7) | 数学与翻译用不同材料组，直接对比策略的跨任务收益 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8) | 同题前后重复及200题各设多候选。不同任务内比较反思和自对比 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7) | 任务材料间题型和同套题内策略对照，评分单位不同，不作数值直接换算 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7) | 模型与策略交叉，翻译部分缺格。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7) | 各策略跨模型报告平均增益。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8) | 直接比较去清单在数学和翻译的不同损失。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=16) | 分簇后取代表，不在簇内分配条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=19) | 固定三对无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6) | 主动设计评改，无自然暴露。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=16) | 候选选择消融随机抽K条。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 三类视角每类取一，限候选配额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 温度0.2与初答提示一致。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=5) | 聚类去相近冗余候选。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2) | 前后t检验未调整协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 第二人复核未述隐藏模型身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3) | 分析反馈前后正确变错及相反转变。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 有意保留原答，无组间清空核验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 改变前答质量测依赖，无绝对量值判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=19) | 无顺序偏好控制。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 初答信任分析未拆出脱离题意的肯定反应。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 四类反馈不是等级风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 未隐瞒反思目标。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 统一反馈归类准则和初答模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7) | GPT4数学高分未测端点聚集，离上限仍有余量。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3) | 未检验同源方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3) | 单侧t检验给p。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 固定评改者换初答和改变错解相似度。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 人工分类后另一人复核。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7) | 跨模型、数学及翻译。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 十次平均、逐题分转变、每例十反馈。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2) | 未设层级模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 换提示的十次实验对前后增益做t检验，限跨提示，未对题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 200题和十次评估无功效理由。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 筛难译样本、候选去重和反馈分类阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=9) | 未见注册或验证探索声明。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=19) | 各对比较未测位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3) | GPT评译无长度控制。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 前答依赖不涉及用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15) | 换初答模型同时换质量，未测裁判偏爱同源。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=19) | 翻译反例用于挑选和反思，自拟提示含示例，常规基线零例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 初答不变，十种自评措辞对同答一致性归类。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=19) | 无长文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7) | 温度与自洽八次采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=5) | 多候选相似非单答循环退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=9) | 字符工具仅计划，无分词诊断。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 未检测基准泄漏。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7) | 无跨代饱和评估。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=18) | 弱指令遵循属解释，未见约束验收。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=20) | 修订要求仅JSON和指定字段。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3) | 有害反思指改错，非安全响应。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=20) | 类比人类推理，未用真人行为范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7) | 三规模比较未验转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6) | 调用数仅成本代理，非得分优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6) | GPT-3.5-Turbo-0613等。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17) | 初答、自评、修订连续传递并跟踪前后答案状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=1)　自评不稳定或过度自信，提出以不同解法对比和清单修订。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2)　多提示重复，数学准确率和翻译BLEURT，反思前后做单尾t。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)　十轮，题按四种正误转变分组，人工核反馈；翻译另借GPT-4和标答。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=4)　比较前一、前二自评和前二对比。GSM8K对比p为0.0933，不满足0.05。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=5)　翻译隐喻与分瓜示例。多个响应K-Medoids按语义分簇保留中心。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　同次比候选，清单和差异JSON。统一温度0.2，主模型明确0613，评价含调用数。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　数学及翻译比较多策略。自洽八样，三代理三轮。表4与表1部分Llama基线不一。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8)　去清单后数学降3.5、翻译降0.1。200题人为设置正确、同错、异错条件。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=9)　多数请求四个视角，讨论小模型局限，使用difflib属未来方向。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=10)　文献含外部反馈与辩论，不增加样本。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=11)　文献续列，自我纠错与编程研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=12)　参考文献自洽性、优化和协作，未见新增测量。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=13)　参考文献包括奖励与模型规模研究，非本研究设计。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=14)　参考文献至提示法及协作推理。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15)　十条反馈中超过七条或意见超三类等阈值，两名博士生分类复核。固定评改模型替换初答模型。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=16)　核图A3为对比171对、直接140对，文字写140错有矛盾。图A2改变采样数，表A1比较四种选择方法。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17)　CommonMT只取hard。限定2至9提示却分3簇，少于3时未交代。翻译引入反例，列反思模板。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=18)　自拟提示有中译英输入输出示范，含数量和格式要求。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=19)　数学提示也有示范。差异与清单指定字段，合并各候选进入修订。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=20)　输出JSON。广度与深度推理为方法解释。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=21)　相关工作多代理与数学训练，本文未由此引入训练。

## 已采纳的英文证据

### A1　自变量　·　1

比较自评、自对比和其他策略。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=4)　分页文本　本轮定位

> As shown in Table 3, we compare three scenarios: self-evaluate w/ top-1 response, selfevaluate w/ top-2 responses, and self-contrast w/ top-2.

### A2　因变量　·　1

正确率、BLEURT和平均调用。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　原引保留

> Evaluation Metrics For mathematical reasoning, we evaluate the precision of the final answer after their step-by-step reasoning, similar to the previous methodologies.

### A3　控制变量　·　1

温度及初答提示固定。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　原引保留

> To make a fair comparison, we uniformly set the temperature to 0.2 for all experiments. For standard prompts and self-reflection baseline, we evaluate them 10 times using different prompts and average their results under zero-shot scenes.

### A4　混淆变量　·　1

替换初答模型、同样取多个候选比较，检查初答质量与采样解释。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15)　分页文本　本轮定位

> We employ different LLMs to provide a poorer quality response as the initial response for the subsequent two stages.

### A5　调节变量　·　1

清单移除损失随任务不同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　分页文本　原引保留

> tasks. From commercial LLMs (e.g., GPT4) to open-source models (Llama-2), and from reasoning to generative tasks, our strategy exhibits robust generalizability. Concretely, from the perspective of LLM, Self-Contrast achieves the best results on most models except Llama-2-7B. For instance, for GPT-3.5, the improvements are 7.8% on GSM8K and 9.2% on SVAMP, while for Llama-2-70B, the improvements are 11.6% and 9.3% respectively. As for Llama-2-7B, our performance is slightly lower than Self-consistency and Multi-Agent. This might be due to the weaker instruction-following capabilities of the Llama2-7B, making it challenging to

### A7　操作性定义　·　1

把反思效果拆为四类正误转变。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)　分页文本　本轮定位

> We classify all samples in GSM8K into four categories based on their correctness of the pre- and post-reflection: 1) Invalid Reflection (✗⇒✗) means the results before and after reflection are both incorrect. 2) Valid Reflection (✗⇒✓) means a wrong solution is revised to correct through reflection. 3) Toxic Reflection (✓⇒✗) represents that an originally correct response is changed to incorrect after reflection. 4) Others counts the number of correct ⇒ correct.

### A8　水平数与类型　·　1

三类对比设置及三种Llama规模。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　原引保留

> LLM Models and Prompts We conduct experiments using the GPT-3.5-Turbo-0613 and GPT-40613, alongside the Llama2-Chat model with three parameter scales (7B, 13B, and 70B).

### A9　单一操作化的风险　·　1

数学和翻译、前后得分和逐题改正。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　原引保留

> Evaluation Metrics For mathematical reasoning, we evaluate the precision of the final answer after their step-by-step reasoning, similar to the previous methodologies. For the translation task, we employ BLEURT1 score as automatic metrics.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=16)　分页文本　原引保留

> Mathematical Reasoning: We leverage multiple datasets with different complexity and languages, including GSM8K (Cobbe et al., 2021), SVAMP (Patel et al., 2021) as benchmarks to evaluate performance. Notably, GSM8K presents higher levels of difficulty, encompassing complex mathematical operations, while SVAMP is slightly simpler and consists of combinations of addition, subtraction, multiplication, and division. Creative Translation In addition to mathemat- 3617

### A10　单一方法的风险　·　1

翻译BLEURT，另用GPT-4结合标答判修订前后。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)　分页文本　本轮定位

> For the translation task, we leverage GPT-4 along with annotated answers to evaluate the accuracy of translation results before and after reflection.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2)　分页文本　本轮定位

> We report average accuracy for math reasoning and the BLEURT score between predicted sentences and references for the translation task (see § 4.1 for detail).

### B1　不同实验单位间的条件比较　·　1

数学与翻译用不同材料组，直接对比策略的跨任务收益

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　本轮定位

> We evaluate our method within two testbeds: mathematical reasoning and translation using GSM8K, SVAMP, and CommonMT benchmarks.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　分页文本　本轮定位

> A similar phenomenon is observed in creative translation, where Self-Contrast achieves a +0.95 improvement, whereas self-reflection results in a decrease of -1.6.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　分页文本　本轮定位

> For instance, for GPT-3.5, the improvements are 7.8% on GSM8K and 9.2% on SVAMP, while for Llama-2-70B, the improvements are 11.6% and 9.3% respectively.

### B2　同一实验单位的配对与重复测量　·　1

同题前后重复及200题各设多候选。不同任务内比较反思和自对比

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　本轮定位

> We evaluate our method within two testbeds: mathematical reasoning and translation using GSM8K, SVAMP, and CommonMT benchmarks.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　本轮定位

> We compare Self-Contrast with the following baselines: Standard CoT Prompt (Kojima et al., 2022). Self-Reflection (Shinn et al., 2023).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　分页文本　本轮定位

> A similar phenomenon is observed in creative translation, where Self-Contrast achieves a +0.95 improvement, whereas self-reflection results in a decrease of -1.6.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　分页文本　本轮定位

> For instance, for GPT-3.5, the improvements are 7.8% on GSM8K and 9.2% on SVAMP, while for Llama-2-70B, the improvements are 11.6% and 9.3% respectively.

### B3　混合设计　·　1

任务材料间题型和同套题内策略对照，评分单位不同，不作数值直接换算

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　本轮定位

> We evaluate our method within two testbeds: mathematical reasoning and translation using GSM8K, SVAMP, and CommonMT benchmarks.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　本轮定位

> We compare Self-Contrast with the following baselines: Standard CoT Prompt (Kojima et al., 2022). Self-Reflection (Shinn et al., 2023).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　分页文本　本轮定位

> A similar phenomenon is observed in creative translation, where Self-Contrast achieves a +0.95 improvement, whereas self-reflection results in a decrease of -1.6.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　分页文本　本轮定位

> For instance, for GPT-3.5, the improvements are 7.8% on GSM8K and 9.2% on SVAMP, while for Llama-2-70B, the improvements are 11.6% and 9.3% respectively.

### B4　因子设计　·　1

模型与策略交叉，翻译部分缺格。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　排版文本　原引保留

> GSM8K SVAMP #Call Avg. GPT3.5 GPT4 L-7B L-13B L-70B GPT3.5 GPT4 L-7b L-13B L-70B CoT Prompt 76.6 93.9 19.8 28.3 52.6 79.8 93.0 37.5 40.2 66 1 ExpertPrompt 77.3 ↑0.7 93.8 ↓0.1 21.6 ↑1.8 30.5 ↑2.2 53.1 ↑0.5 80.2 ↑0.4 93.3 ↑0.3 37.7 ↑0.2 41.9 ↑1.7 65.6 ↑0.4 2 Self-Reflection 75.8 ↓0.8 95.1 ↑1.2 17.0 ↓2.8 31.8 ↑3.5 49.3 ↓3.3 80.5 ↑0.7 91.5 ↓1.5 36.1 ↓1.4 42.5 ↑2.3 63.0 ↓3 3

### B5　主效应　·　1

各策略跨模型报告平均增益。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=7)　分页文本　本轮定位

> mathematical reasoning, we achieve an average improvement of +7.2%. In contrast, the original selfreflection shows no clear improvement (-0.51%). A similar phenomenon is observed in creative translation, where Self-Contrast achieves a +0.95 improvement, whereas self-reflection results in a decrease of -1.6.

### B6　交互作用　·　1

直接比较去清单在数学和翻译的不同损失。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8)　分页文本　本轮定位

> We eliminate the checklist generation process, i.e., directly instruct the LLM to reflect on the differences among perspectives. In Table A1, it brings a significant impact on mathematical reasoning (-3.5%), but a slight impact on translation (-0.1%), since translation tasks tend to focus more on local features.

### C1　随机化　·　1

候选选择消融随机抽K条。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=16)　分页文本　原引保留

> 1) Random Selecting: We randomly choose K Selecting Strategies responses from all candidates.

### C2　平衡　·　1

三类视角每类取一，限候选配额。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17)　分页文本　本轮定位

> In selecting stage (Section 3.2), we set k to 3, which means that all perspective results are divided into three categories, and then we select a result from each category.

### C3　恒定　·　1

温度0.2与初答提示一致。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　原引保留

> To make a fair comparison, we uniformly set the temperature to 0.2 for all experiments. For standard prompts and self-reflection baseline, we evaluate them 10 times using different prompts and average their results under zero-shot scenes.

### C4　匹配　·　1

聚类去相近冗余候选。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=5)　分页文本　原引保留

> Selecting To filter out similar responses, we employ the K-Medoids clustering algorithm based on their semantic similarity. We categorize all responses into k clusters, each encompassing a set of similar results. Then we select the centroids of each cluster as representative responses and discard the remaining ones. It ensures the selected results exhibit substantial differences from each other. 3606

### D1　重复试次与反馈下的表现变化　·　1

分析反馈前后正确变错及相反转变。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)　分页文本　本轮定位

> We classify all samples in GSM8K into four categories based on their correctness of the pre- and post-reflection: 1) Invalid Reflection (✗⇒✗) means the results before and after reflection are both incorrect. 2) Valid Reflection (✗⇒✓) means a wrong solution is revised to correct through reflection. 3) Toxic Reflection (✓⇒✗) represents that an originally correct response is changed to incorrect after reflection. 4) Others counts the number of correct ⇒ correct.

### E5　提示编制与评分线索的影响　·　1

统一反馈归类准则和初答模板。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15)　分页文本　原引保留

> A.1 Detail For Manual Feedback Evaluation We provide the details of manual evaluation in Table 2. Specifically, we categorize reflection results into four categories: Invalid (wrong -&gt; wrong), Valid (wrong -&gt; right), Toxic (right -&gt; wrong), and Other (right -&gt; right) based on their answer. Subsequently, we manually assess the quality of feedback within each reflection category. For instance, for a Toxic reflection case, we devise ten self-evaluation prompts, prompting LLMs to conduct a self-evaluation on their initial response, generating ten feedbacks. These feedbacks are manually checked for correctness and consistency. The criteria for classification are as follows: • If more than seven feedbacks accurately identify the errors in the initial response, we classify it into the first category: I. Accurately Identifies Errors. Please note that the feedback only needs to accurately identify the errors without necessarily correcting them. • If more than seven feedbacks indicate that the initial response has no errors, we categorize it into the fourth category: IV. Overconfidence No Revision Required. • If, among the ten feedbacks, there are more than three different opinions, e.g., the first feedback suggesting there are no errors, another identifying error-1, and yet another pointing out error-2.... For this scenario, we

### F1　统计结论效度　·　1

单侧t检验给p。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)　分页文本　原引保留

> We also report the accuracy change’s significance level (P-value) for ten trials, where ∆ = P ost − P re.

### F2　内部效度　·　1

固定评改者换初答和改变错解相似度。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=8)　分页文本　原引保留

> two incorrect solutions with similar errors (e.g., Error1), and an incorrect solution with a different error (Error2). We design four experiments: 1. Self-evaluate one incorrect solution followed by reflection. 2. Self-Contrast a correct and an incorrect solution. 3. Self-Contrast two similar incorrect solutions. 4. Self-Contrast two dissimilar incorrect solutions. Table 7 shows that contrasting a correct and an erroneous solution, or contrasting two incorrect solutions with different errors both yield significant enhancements of 13.5% and 5.4%. In contrast, comparing two solutions with similar errors does not result in perceptible changes. This result aptly explains that the improvement

### F3　构念效度　·　1

人工分类后另一人复核。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15)　分页文本　原引保留

> The entire human evaluation process is conducted by two senior PhD students. One is responsible for categorization, while the other verifies the categorization again.

### F4　外部效度　·　1

跨模型、数学及翻译。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　原引保留

> LLM Models and Prompts We conduct experiments using the GPT-3.5-Turbo-0613 and GPT-40613, alongside the Llama2-Chat model with three parameter scales (7B, 13B, and 70B).

### G1　分析单位　·　1

十次平均、逐题分转变、每例十反馈。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)　分页文本　原引保留

> 62.4⇒63.8 0.2009 63.2⇒62.2 0.7723 62.5⇒61.5 0.4690 53.7⇒48.8 0.7492 Table 1: We calculate the average accuracy of the ten experiments for pre- and post-reflection: Pre Acc.

### G3　材料作为随机效应　·　1

换提示的十次实验对前后增益做t检验，限跨提示，未对题推断。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=2)　分页文本　本轮定位

> Each result is evaluated multiple times on different prompts. Besides, we also report the significance level (one-tailed t-test) of the accuracy change pre- and post-reflection.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)　分页文本　本轮定位

> We also report the accuracy change’s significance level (P-value) for ten trials, where ∆ = P ost − P re.

### G5　研究者自由度　·　1

筛难译样本、候选去重和反馈分类阈值。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17)　分页文本　本轮定位

> Following the Multi-agent debate (Liang et al., 2023), we adopt the samples with "hard" categories from CommonMT as testing benchmarks.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15)　分页文本　本轮定位

> If more than seven feedbacks accurately identify the errors in the initial response, we classify it into the first category: I.

### J5　少样本示例选择与排列　·　1

翻译反例用于挑选和反思，自拟提示含示例，常规基线零例。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17)　分页文本　本轮定位

> The result of this negative perspective serves as a negative demonstration for subsequent selection and reflection.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=19)　分页文本　本轮定位

> Here is an example : The math question is : Mark works at his job for 8 hours a day for 5 days a week . He used to make $10 an hour but they raised his pay by $2 per hour . How much does he make a week ?

### J6　提示敏感性　·　1

初答不变，十种自评措辞对同答一致性归类。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=15)　分页文本　本轮定位

> For instance, for a Toxic reflection case, we devise ten self-evaluation prompts, prompting LLMs to conduct a self-evaluation on their initial response, generating ten feedbacks. These feedbacks are manually checked for correctness and consistency.

### J8　解码采样与随机波动　·　1

温度与自洽八次采样。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　原引保留

> To make a fair comparison, we uniformly set the temperature to 0.2 for all experiments.

### J14　结构化输出与格式约束　·　1

修订要求仅JSON和指定字段。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=20)　分页文本　本轮定位

> Please output all revised solutions in JSON format as input , without any other text .

### J19　评估可复现性与版本依赖　·　1

GPT-3.5-Turbo-0613等。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=6)　分页文本　原引保留

> LLM Models and Prompts We conduct experiments using the GPT-3.5-Turbo-0613 and GPT-40613, alongside the Llama2-Chat model with three parameter scales (7B, 13B, and 70B).

### J20　多轮对话中的一致性变化　·　1

初答、自评、修订连续传递并跟踪前后答案状态。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=17)　分页文本　本轮定位

> Each experiment follows Initial response-Evaluation-Revision pattern. The prompt for the Initial response remains consistent with previous experiments (Standard Prompt).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_076.pdf#page=3)　分页文本　本轮定位

> We classify all samples in GSM8K into four categories based on their correctness of the pre- and post-reflection: 1) Invalid Reflection (✗⇒✗) means the results before and after reflection are both incorrect. 2) Valid Reflection (✗⇒✓) means a wrong solution is revised to correct through reflection. 3) Toxic Reflection (✓⇒✗) represents that an originally correct response is changed to incorrect after reflection. 4) Others counts the number of correct ⇒ correct.

