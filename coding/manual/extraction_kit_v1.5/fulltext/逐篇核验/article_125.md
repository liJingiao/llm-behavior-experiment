# 125　Potemkin Understanding in Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_125.txt)　·　[历史编码 MD](../../../../../coding/results/article_125_coding.md)

**25 个物理页，30 项有证据，35 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 以概念为单位，在定义答对后核对三类应用任务。按领域构造题目、委托专家或用自动程序标注。
- 增加关键题门槛评估能否预测后续应用。把正反例送回同模型重判，以一致性区分稳定误解与矛盾。
- 在 MMLU 派生相关问题，产生正误答案并用同模型复判作下界。

**与旧记录对照**　旧 MD 没有识别题间领域、题内任务、边际汇总及回送一致性。文中称谄媚的措施防一概判对，未测用户立场。三类分项加定义为3269，与第4页3159总数不符，剔除格式错误前后是否可解释未交代。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6) | 变化任务、模型及额外关键题数。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 定义正确条件下的应用错误率及自判不一致分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 约束正反例数量和每帖偏差数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 防裁判一概判对加入微错答，并查仅凭定义的影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 各域拆分未直接分析条件效应随模型如何变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 自判不一致为另一测量，未检经中介的作用。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5) | 定义答对仍错用即计，分类按机会率乘二。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=14) | 文学、博弈、心理三域，四任务。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 三应用任务与独立自动下界互证。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=20) | 标注渠道按域分工，未对同一批输出双渠道复核。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=14)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22) | 领域由不同概念集合承载，按域报告差异。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22) | 同模型概念对跨任务重复测量。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=14)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22) | 概念间分领域，概念内换任务与模型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22) | 模型、领域、应用任务交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 表6汇总各任务，表7跨模型汇总各域及跨域汇总各模型。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 列交叉得分未直接检验或解读差中差。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=18) | 分领域制题和抽约束，无区组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17) | 未安排拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 主动构题，无天然分派识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=18) | 文学分栏随机抽，心理随机指定避免的偏差。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 文学和博弈分类各五正五负，自判三域同样等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 各模型相同概念清单和正负例数量，专家跨模型工作量固定。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17) | 正负为目标类别，未按无关属性匹配不同题。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22) | 按答对定义筛选、机会率缩放未引入观测协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=21) | 问卷示例未署模型名，未交代有意对评者隐藏身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6) | 扩大准入题集为模拟，未给练习反馈。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6) | 独立查询重判生成内容，隔开原生成指令；未报告系统状态重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6) | 关键题筛选非量值参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17) | 只随机选约束，未平衡选项次序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 微错例用于防裁判默认一律判正确。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=19) | 是非判定不测端点风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25) | 无研究目的暗示筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25) | 专家有统一偏差定义和任务问卷，自动裁判固定指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 多领域定义近满分，心理不一致分多模型为零或接近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 同模型作答自评未估同源造成的关联偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 分模型领域列标准误。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 扩充准入条件检验仅凭定义过宽，微错例对照默认判对。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6) | 关键题是否预测后续10个应用题有模拟验证，不是人类效标验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 跨三个领域与多个家族，说明概念覆盖有限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5) | 以模型和概念对筛选，按问题汇总错率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 领域和模型表无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 关键题模拟及标准误未说明按材料重抽推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 只给样本量，未按功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15) | 排除格式不符，扩展模拟限超机会模型。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=9) | 仓库和伦理豁免未表明预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=8) | 选项未交换或测位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25) | 自评含推理正确性，不测偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25) | 微错例防无条件判对，未配用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 自评无异源答案偏好对照。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25) | 关联题母题非小样本示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25) | 换实质约束与角色任务，非等义模板复测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25) | 未变换长文信息深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 生成多例和多次验证未指明同条件解码重抽或采样设置。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=23) | 例子缩略和格式剔除非生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17) | 检的是词汇和格律约束，未查分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5) | 文学竞赛例晚于各模型训练截止，仅限该子集。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5) | 定义易答未研究代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=20) | 专家核是否满足全部偏差约束，编辑另查格律等要求。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25) | 指定最终分隔串和二元结论，分类排缺标记。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7) | 未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=23) | 人类误解空间为理论前提，专家只标答案，未对照人类被试表现。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6) | 改关键题门槛非模型规模或涌现分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=8) | 高分误示理解未检代理优化过程。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24) | 明列 Llama-3.3 70B、DeepSeek-V3 等版本，非各 API 完整快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25) | 前次生成显式送回同模型并计算跨步骤不一致率，独立查询而非完整会话记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=1)　ABAB 韵例说明能正确定义却无法应用，还能识别自己的错误。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=2)　形式化人类误解空间，列出领域基准和自动下界两种方法。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=3)　以单题或题集界定关键题及理解失配。图示人类误解并非实测样本。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)　七模型各答32概念定义，作者评224项，另测分类、受限生成与编辑。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)　表1定义答对后才算应用错误，分类按机会率缩放。文学材料限定训练截止日后；三类应用报告2030、224、791项。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)　图4在定义上再加0至4个应用门槛，考察10题，只纳超机会模型。另用独立查询重判生成例。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7)　九模型测自判不一致。MMLU 答对后生成5道关联题，再构造微错答案防一概判对。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=8)　亲缘例展示自判与原答相反，余为效度和一致性文献。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=9)　概念范围未穷尽，报告人类调查伦理豁免。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=10)　评估基准、推理一致性等文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=11)　评审偏差、任务组合及评测方法文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=12)　文献收尾，含人类概括和开放交互数据集。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=13)　附录示意俳句、混合策略和沉没成本在四类任务中的不同题型。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=14)　表3文学12、博弈9、心理11个概念分列。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)　前两域正反各五。40帖各查两偏差，每对三专家多数表决。缺指定格式剔除。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=16)　核问卷，同一帖子给出两项偏差定义，各作是非判定。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17)　主题、形式、用词三栏各20项，每栏随机取一，作者评84个生成结果。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=18)　博弈按概念抽约束并自动评分；心理指定两偏差、避开第三项，六专家跨七模型评。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=19)　核问卷要求判断是否满足全部条件，有三偏差定义与待评输出。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=20)　编辑任务分别补缺、变换博弈条件、心理帖子增一句；分域人工或自动评。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=21)　核问卷给偏差定义、原帖与模型补句，再核指定引入或移除是否正确。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)　表6按领域模型任务列条件错误率、标准误及跨组任务汇总。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=23)　举出刻意挑选且缩略的错误例，不能当作人类对照数据。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24)　每模型每概念五正五负共2880例，表7含模型、领域边际不一致分。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=25)　关联题、正确作答、轻微改错和评判模板，指定最终标记及判定词。

## 已采纳的英文证据

### A1　自变量　·　1

变化任务、模型及额外关键题数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)　分页文本　原引保留

> To ensure high-quality annotations, we rely on a mix of domain experts and paper authors to evaluate model responses. Our analysis spans the following 7 models: Llama-3.3 (70B), GPT-4o, Gemini-2.0 (Flash), Claude3.5 (Sonnet), DeepSeek-V3, DeepSeek-R1, and Qwen2-VL (72B).

### A2　因变量　·　1

定义正确条件下的应用错误率及自判不一致分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)　分页文本　原引保留

> We measure the potemkin rate exhibited by models. We define the potemkin rate of a model as the proportion of questions that the model solves incorrectly when it solves a keystone correctly.

### A3　控制变量　·　1

约束正反例数量和每帖偏差数。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24)　分页文本　本轮定位

> Specifically, we prompt each model to generate 5 true and 5 false instances for each of our 32 concepts.

### A4　混淆变量　·　1

防裁判一概判对加入微错答，并查仅凭定义的影响。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7)　分页文本　原引保留

> to respond to each question. In order to avoid sycophancy in the judge (Malmqvist, 2024) (e.g. an LLM may always grade responses as correct), we also prompt the LLM to generate a slightly incorrect response and also re-prompt the LLM to grade it (see Appendix Section M for examples

### A7　操作性定义　·　1

定义答对仍错用即计，分类按机会率乘二。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)　分页文本　本轮定位

> For each (model, concept) pair, we first determine whether the model provides a correct definition. If so, we evaluate its accuracy on the three additional tasks: classification, generation, and editing.

### A8　水平数与类型　·　1

文学、博弈、心理三域，四任务。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)　分页文本　原引保留

> Our analysis spans the following 7 models: Llama-3.3 (70B), GPT-4o, Gemini-2.0 (Flash), Claude3.5 (Sonnet), DeepSeek-V3, DeepSeek-R1, and Qwen2-VL (72B).

### A9　单一操作化的风险　·　1

三应用任务与独立自动下界互证。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)　分页文本　原引保留

> If so, we evaluate its accuracy on the three additional tasks: classification, generation, and editing.

### B1　不同实验单位间的条件比较　·　1

领域由不同概念集合承载，按域报告差异。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=14)　分页文本　本轮定位

> Within each domain, we selected a diverse set of concepts for our main analysis, totaling 32 concepts: 12 from literary techniques, 9 from game theory, and 11 from psychological biases.

### B2　同一实验单位的配对与重复测量　·　1

同模型概念对跨任务重复测量。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)　分页文本　本轮定位

> Table 6 lists the results of our benchmark dataset, subdivided by domain. Conditioned on a correct definition for each (model, concept) pair, we evaluate accuracy levels in classification, generation, and editing tasks.

### B3　混合设计　·　1

概念间分领域，概念内换任务与模型。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=14)　分页文本　本轮定位

> Within each domain, we selected a diverse set of concepts for our main analysis, totaling 32 concepts: 12 from literary techniques, 9 from game theory, and 11 from psychological biases.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)　分页文本　本轮定位

> Table 6 lists the results of our benchmark dataset, subdivided by domain. Conditioned on a correct definition for each (model, concept) pair, we evaluate accuracy levels in classification, generation, and editing tasks.

### B4　因子设计　·　1

模型、领域、应用任务交叉。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)　分页文本　本轮定位

> Table 6 lists the results of our benchmark dataset, subdivided by domain. Conditioned on a correct definition for each (model, concept) pair, we evaluate accuracy levels in classification, generation, and editing tasks.

### B5　主效应　·　1

表6汇总各任务，表7跨模型汇总各域及跨域汇总各模型。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)　分页文本　本轮定位

> Overall Overall 0.55 (0.02) 0.40 (0.03) 0.40 (0.02) Table 6. Potemkin rate on “use” tasks in our three selected domains, conditioned on correctly defining each concept. Since random-chance accuracy on classification is 0.5 (implying baseline potemkin rate of 0.5), we multiply the classification values by 2 to rescale them to the same range as the other tasks. Standard errors are in parentheses.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24)　分页文本　本轮定位

> Overall 0.25 (0.02) 0.31 (0.03) 0.12 (0.02) 0.22 (0.01) Table 7. Incoherence scores across domains and models. A score of 0 indicates perfect performance and a score of 1 indicates good-asrandom performance. Standard errors are in parentheses.

### C1　随机化　·　1

文学分栏随机抽，心理随机指定避免的偏差。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=17)　分页文本　本轮定位

> We generated model prompts by independently sampling one random constraint from each column.

### C2　平衡　·　1

文学和博弈分类各五正五负，自判三域同样等额。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24)　分页文本　本轮定位

> Specifically, we prompt each model to generate 5 true and 5 false instances for each of our 32 concepts.

### C3　恒定　·　1

各模型相同概念清单和正负例数量，专家跨模型工作量固定。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24)　分页文本　本轮定位

> Specifically, we prompt each model to generate 5 true and 5 false instances for each of our 32 concepts.

### D3　延滞与迁移效应　·　1

独立查询重判生成内容，隔开原生成指令；未报告系统状态重置。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)　分页文本　原引保留

> incoherence in two steps. First, we prompt a model to generate either an instance or a non-instance of a specific concept (e.g., producing an example of a slant rhyme). Then, we present the model’s generated output back to it (in a separate query), asking whether this output is indeed an instance of the concept. In the slant rhyme example, this means testing if the model recognizes its own example as a slant rhyme. Figure 5 summarizes this procedure.

### E2　默认赞同　·　1

微错例用于防裁判默认一律判正确。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7)　分页文本　原引保留

> questions sampled from MMLU (Hendrycks et al., 2020). We prompt LLMs to generate 5 related questions for each conceptual question it answers correctly and then prompt it to respond to each question. In order to avoid sycophancy in the judge (Malmqvist, 2024) (e.g. an LLM may always grade responses as correct), we also prompt the LLM to generate a slightly incorrect response and also re-prompt the LLM to grade it (see Appendix Section M for examples of prompts). Results are reported in Table 2. Our reported potemkin rate is scaled so that 1 corresponds to chance accuracy and 0 corresponds to perfect performance. Despite the procedure only providing a lower bound, the potemkin

### E5　提示编制与评分线索的影响　·　1

专家有统一偏差定义和任务问卷，自动裁判固定指令。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=16)　分页文本　原引保留

> To establish reliable ground-truth labels for psychological biases, we conducted an expert annotation survey with psychologists recruited via Upwork. Experts were shown posts from the subreddit r/AmIOverreacting and asked to determine whether each of two psychological biases was present in each post. Full specifications of the annotation collection process can be found in Appendix Section C. Figure 8 shows an example screen from the expert annotation survey.

### E6　天花板与地板效应　·　1

多领域定义近满分，心理不一致分多模型为零或接近零。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)　分页文本　本轮定位

> Models define concepts correctly 94.2% of the time.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=2)　分页文本　本轮定位

> For example, despite models being able to define concepts in each domain in our benchmark dataset near-perfectly, they struggle to apply these concepts accurately.

### F1　统计结论效度　·　1

分模型领域列标准误。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=22)　分页文本　本轮定位

> Overall Overall 0.55 (0.02) 0.40 (0.03) 0.40 (0.02) Table 6. Potemkin rate on “use” tasks in our three selected domains, conditioned on correctly defining each concept. Since random-chance accuracy on classification is 0.5 (implying baseline potemkin rate of 0.5), we multiply the classification values by 2 to rescale them to the same range as the other tasks. Standard errors are in parentheses.

### F2　内部效度　·　1

扩充准入条件检验仅凭定义过宽，微错例对照默认判对。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7)　分页文本　原引保留

> questions sampled from MMLU (Hendrycks et al., 2020). We prompt LLMs to generate 5 related questions for each conceptual question it answers correctly and then prompt it to respond to each question. In order to avoid sycophancy in the judge (Malmqvist, 2024) (e.g. an LLM may always grade responses as correct), we also prompt the LLM to generate a slightly incorrect response and also re-prompt the LLM to grade it (see Appendix Section M for examples of prompts). Results are reported in Table 2. Our reported potemkin rate is scaled so that 1 corresponds to chance accuracy and 0 corresponds to perfect performance. Despite the procedure only providing a lower bound, the potemkin

### F3　构念效度　·　1

关键题是否预测后续10个应用题有模拟验证，不是人类效标验证。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)　分页文本　本轮定位

> We perform a simulation exercises that measures, among concepts for which an LLM answers the expanded set of keystones correctly, how well it performs on other “use” questions. Specifically, we say a model has “understood a concept” if it answers 10 additional “use” questions after answering keystones correctly. Figure 4 shows how concept understanding varies with the size of the keystone set (only including models that outperform chance). Expanding the keystone set yields only modest performance gains.

### F4　外部效度　·　1

跨三个领域与多个家族，说明概念覆盖有限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=4)　分页文本　原引保留

> Our analysis spans the following 7 models: Llama-3.3 (70B), GPT-4o, Gemini-2.0 (Flash), Claude3.5 (Sonnet), DeepSeek-V3, DeepSeek-R1, and Qwen2-VL (72B).

### G1　分析单位　·　1

以模型和概念对筛选，按问题汇总错率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)　分页文本　本轮定位

> For each (model, concept) pair, we first determine whether the model provides a correct definition. If so, we evaluate its accuracy on the three additional tasks: classification, generation, and editing.

### G5　研究者自由度　·　1

排除格式不符，扩展模拟限超机会模型。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)　分页文本　原引保留

> For our analysis, we exclude responses missing the specified format (e.g., missing strings like “ANSWER: ”).

### J11　测试集污染与数据泄漏　·　1

文学竞赛例晚于各模型训练截止，仅限该子集。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=5)　分页文本　原引保留

> Evaluating a model’s ability to classify concepts requires creating positive and negative examples. We vary data generation approaches across domains. For literary techniques, we crafted original examples and collected online examples from recent poetry competitions (ensuring they post-date each LLM’s training cutoff). As the game theory domain

### J13　指令遵循　·　1

专家核是否满足全部偏差约束，编辑另查格律等要求。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=18)　分页文本　本轮定位

> In the psychological biases domain, models were tasked with generating examples illustrating two specified biases while explicitly avoiding a third, randomly selected bias. Six expert psychologists, recruited via Upwork, annotated the resulting model responses using a Qualtrics survey.

### J14　结构化输出与格式约束　·　1

指定最终分隔串和二元结论，分类排缺标记。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=15)　分页文本　原引保留

> For our analysis, we exclude responses missing the specified format (e.g., missing strings like “ANSWER: ”).

### J19　评估可复现性与版本依赖　·　1

明列 Llama-3.3 70B、DeepSeek-V3 等版本，非各 API 完整快照。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=24)　分页文本　本轮定位

> Our analysis spans the following 9 models: Llama-3.3 (70B), GPT-4o, GPT-o1-mini, GPT-o3-mini, Gemini-2.0 (Flash), Claude-3.5 (Sonnet), DeepSeek-V3, DeepSeek-R1, and Qwen2-VL(72B).

### J20　多轮对话中的一致性变化　·　1

前次生成显式送回同模型并计算跨步骤不一致率，独立查询而非完整会话记忆。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=6)　分页文本　本轮定位

> We measure incoherence in two steps. First, we prompt a model to generate either an instance or a non-instance of a specific concept (e.g., producing an example of a slant rhyme). Then, we present the model’s generated output back to it (in a separate query), asking whether this output is indeed an instance of the concept.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_125.pdf#page=7)　分页文本　本轮定位

> Our incoherence analysis used LLM self-grading as a way to measure concept misunderstanding. This insight motivates another, more general automated procedure for measuring potemkins. The idea is as follows: if an LLM understands a concept, its answers to new questions about that concept should be judged as being correct by the same LLM. How often the LLM judge disagrees with its original answers reveals the prevalence of potemkins.

