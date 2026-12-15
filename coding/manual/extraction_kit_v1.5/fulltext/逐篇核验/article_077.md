# 077　In-Context Analogical Reasoning with Pre-Trained Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_077.txt)　·　[历史编码 MD](../../../../../coding/results/article_077_coding.md)

**17 个物理页，31 项有证据，34 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 七类RAVEN各随机500，以视觉特征数字命名、部件或属性分解，比较准图像及随机词命名。八选一按完整矩阵token归一对数概率排序。
- 对OPT及text-davinci-002比较规模、编码与任务结构；分解子提示得分相加。既有人类和监督模型作旁参。
- 对Center加方向干扰，保留末行逐步加完整行评估先验；换I-RAVEN检查候选生成偏差。

**与旧记录对照**　旧MD否定交叉与同题重复，复核区分结构题间、行数题内。恢复按任务定额、逐格防泄题、题内规则示范、长度归一和文本重叠预防。保留人类比较及先验解释局限。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8) | 改抽象层级、行数和方向噪声，跨规模比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9) | 八候选token归一概率选优，按准确率及宏平均计。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=17) | 归一长度，主分析排除旋转，全程选最高概率。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13) | 识别无前行高分可能源于负例分布，换I-RAVEN。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7) | 小模型分解增益更大，大模型序数命名相对优势更大。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=6) | 工作记忆仅解释，未测中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 矩阵编码、分解及末格候选打分落地类推判断。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 三抽象、三行数，附表细化八档规模。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13) | 多种子任务、去行及换负例检验类推解释。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10) | 人类为前人不同子集，无独立渠道判同次作答。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 分结构独立抽题，Center单实体和多成分题互斥，限题间比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9) | 同矩阵逐加完整行、换抽象方式。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 矩阵所属结构为题间维度，行数和编码为题内维度。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 子任务、编码、规模交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 各行数和编码组合报跨子任务宏均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7) | 明指小模型受益更大，描述性差异。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 各类抽500，未分块派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8) | 行数删增，未拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 规模比较未作准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7) | 随机抽题、随机词与随机方向。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10) | 七子任务各取500，定额平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=17) | 所有测评均按最高概率作答。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 同题改编码，未按冗余或难度配不同矩阵。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 长度在评分中归一，未入回归调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3) | 逐格不提示规则，未向评估方遮蔽身份或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8) | 操作单题内示范行，未追踪跨题练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8) | 删前行不等于隔离上题历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8) | 规则样例变化，未变数值参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 逐候选替换，未检验题序或换位。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 八选一无默认肯定测量。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=4) | 数字代表物体特征，未查量表风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3) | 刻意逐格编码，避免直接暗示跨格推理规则，限作答提示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=14) | 属性编码规则固定，同构子任务明确共用模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 3×3达93.2%，未显示整体贴近端点或端点诊断。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8) | 未检同源造成的关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=17) | 仅准确率和均值，检查表明确无误差估计。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13) | 去上下文检先验，改负例检分布捷径。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13) | 实测违背无示范应无法完成的预期，质疑准确率是否纯测关系类推。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13) | 跨OPT及GPT，换I-RAVEN，明示人机感知呈现边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13) | 逐题合并子提示，跨子任务宏平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=17) | 未拟随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 随机抽题只报均值，未按题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10) | 取500为计算预算，无功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10) | 主评排除方向，另作注入干扰检查，缩样有理由。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=16) | 代码及检查表无事前登记。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 末格逐个评分，无位置交换诊断。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 长度归一未评裁判偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 无施压立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 未让裁判评同源模型。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9) | 任务层零样本，但明确将矩阵内完整行当规则示范，操纵0、1、2个完整行，不含外加示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7) | 抽象改变数值依赖与推理分解，噪声为新增属性，未作等义措辞重测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8) | 删整行改信息量，非长文中位置操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=17) | 检查表明示贪心选最高分。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 未生成长答或统计退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 完整矩阵对数概率除以token数，分解后逐项归一相加。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10) | 新造视觉转文本并明确借此防止文本原样预训练重叠，不排除原任务见过。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 规模曲线未检跨代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 候选打分无另验遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 分别打分完整输入，并未要求生成或解析末格输出。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 未测安全响应。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10) | 心理测量瑞文矩阵迁移PLM，人机训练和感知差异明示。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 扩展多尺寸曲线考察是否单调，未检突变显著性。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5) | 候选概率求最大非奖励投机实验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15) | 给OPT规模及Azure端text-davinci-002。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8) | 矩阵多行非多轮对话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=1)　图1将视觉瑞文矩阵以语言特征编码，研究零样本关系类推。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=2)　引入人类语言与类推工作，定义两行推断第三行，公开代码。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3)　七子任务、四种关系和八候选，逐格转换避免直接提示跨格规则。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=4)　数字命名形状大小颜色，布局编码数量占位图，分解成分和独立属性再合并。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)　八个候选各拼整矩阵，以token数归一对数概率，分解时求和。每子任务随机500，明确人类及监督参考不是同一子集。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=6)　准图像ASCII和随机词作基线，单实体隔离命名，较小模型分解增益更大。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)　分成分任务及属性关系准确率。初排方向缩短提示，Center再注入原生或随机方向检干扰。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)　图8至9多成分与细分结果，表2保留末行逐添前行，有模型无完整行仍高于12.5%。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9)　图10宏平均及图11、12比较行数与属性；承认先验贡献，区分感知及推理。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10)　明确假定完美感知、分解可能引入规则知识、人机训练与呈现不同。新转文本与计算约束，未招募被试。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=11)　文献涉及符号化、任务分解、语言认知与视觉推理。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=12)　文献列瑞文原测验、RAVEN、OPT及图像模型。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13)　为检验负例生成偏差换I-RAVEN重测，去前两行仍超随机，另扩OPT规格。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=14)　图14同一矩阵按整题与分属性显示。内外嵌套题此处标I-OG，主表作O-IG。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15)　表3八档、表4四档规模分七子任务及均值，175B对应text-davinci-002。125至350M全面分解均值有下降。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=16)　检查表列两数据集引用及未找到许可，样本量问题指第五节。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=17)　检查表明确全程选最高概率，未给误差统计，无人工评分，调用云与集群。

## 已采纳的英文证据

### A1　自变量　·　1

改抽象层级、行数和方向噪声，跨规模比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)　分页文本　本轮定位

> In our analysis, we compare three representative levels of abstraction: entity attribute naming only (no decomposition into multiple prompts), decomposition of components, and full decomposition of entity and layout attributes and components.

### A2　因变量　·　1

八候选token归一概率选优，按准确率及宏平均计。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9)　分页文本　本轮定位

> Figure 10: Macro average accuracy over all RAVEN sub-tasks as we introduce rows to the matrix during incontext learning, under naming abstractions only (left) and all naming and decomposition abstractions (right). In 1 Row, we include only the incomplete third row.

### A3　控制变量　·　1

归一长度，主分析排除旋转，全程选最高概率。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=17)　分页文本　原引保留

> All evaluations occur in a greedy setting where PLMs choose the most probable answer. Since this

### A4　混淆变量　·　1

识别无前行高分可能源于负例分布，换I-RAVEN。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13)　分页文本　本轮定位

> As the generation strategy for the negative choices in RAVEN can introduce distributional bias that is problematic for supervised learning and leads to artificially high performance (Hu et al., 2021), this could be a possible reason behind PLMs’ strong performance on the task even without any complete rows of context. As such, in Table 4 and Figure 13, we include some supplementary analysis on the Impartial-RAVEN (I-RAVEN) dataset from Hu et al., which introduces more variation in negative choices. However, we observe similar performance trends in I-RAVEN.

### A5　调节变量　·　1

小模型分解增益更大，大模型序数命名相对优势更大。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)　分页文本　原引保留

> up to 77.6%, 78.0%, 82.8%, and 92.6% on L-R, U-D, O-IC, and O-IG respectively, and exceeding humans and nearing supervised baselines on the latter. The performance gain from this decomposition is again even more pronounced for smaller PLMs. Most significantly, OPT 1.3B improves from 20-30% accuracy to over 70% accuracy, nearing human performance. This demonstrates that not only is GPT-3 capable of very complex analogical reasoning tasks, but even PLMs less than 100 times its size can perform quite well here with the proper abstractions.

### A7　操作性定义　·　1

矩阵编码、分解及末格候选打分落地类推判断。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)　分页文本　原引保留

> In the absence of decomposition abstractions, we define L as the mapping of a complete RPM to a text prompt.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3)　分页文本　原引保留

> 4.1 Abstractions in RAVEN We define abstractions for entity-level attributes, layout-level attributes, and component structures which convert the RPM task into one or more text prompts.

### A8　水平数与类型　·　1

三抽象、三行数，附表细化八档规模。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)　分页文本　原引保留

> In our analysis, we compare three representative levels of abstraction: entity attribute naming only (no decomposition into multiple prompts), decomposition of components, and full decomposition of entity and layout attributes and components.

### A9　单一操作化的风险　·　1

多种子任务、去行及换负例检验类推解释。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13)　分页文本　本轮定位

> As the generation strategy for the negative choices in RAVEN can introduce distributional bias that is problematic for supervised learning and leads to artificially high performance (Hu et al., 2021), this could be a possible reason behind PLMs’ strong performance on the task even without any complete rows of context. As such, in Table 4 and Figure 13, we include some supplementary analysis on the Impartial-RAVEN (I-RAVEN) dataset from Hu et al., which introduces more variation in negative choices. However, we observe similar performance trends in I-RAVEN.

### B1　不同实验单位间的条件比较　·　1

分结构独立抽题，Center单实体和多成分题互斥，限题间比较。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3)　分页文本　本轮定位

> Items may also be composed of multiple sub-items or components; RAVEN includes four sub-tasks that introduce this even higher-level challenge: L-R, U-D, and O-IC, each of which consist of two single entities in different configurations, and O-IG, which consists of a 2-by-2 grid inside of a larger entity.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)　分页文本　本轮定位

> Models are evaluated on a random subset of 500 testing examples from each sub-task of RAVEN.

### B2　同一实验单位的配对与重复测量　·　1

同矩阵逐加完整行、换抽象方式。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)　分页文本　原引保留

> 5.5.3 In-Context Learning Over Rows By design, RPM tasks are meant to require minimal background knowledge. They should be impossible to solve without the first two rows of the matrix, which provide essential context to complete the third row of the matrix. To understand whether PLMs capture relations specifically from in-context learning over the first two rows of the matrix (as opposed to using prior knowledge from pre-training), we measure the model performance as we introduce rows to the matrices. As shown in Figure 10, the average model performance increases across all sizes and abstractions as rows are added to the matrix. This suggests that in-context learning indeed contributes significantly to performance, even for smaller models. Larger

### B3　混合设计　·　1

矩阵所属结构为题间维度，行数和编码为题内维度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3)　分页文本　本轮定位

> Items may also be composed of multiple sub-items or components; RAVEN includes four sub-tasks that introduce this even higher-level challenge: L-R, U-D, and O-IC, each of which consist of two single entities in different configurations, and O-IG, which consists of a 2-by-2 grid inside of a larger entity.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)　分页文本　本轮定位

> Models are evaluated on a random subset of 500 testing examples from each sub-task of RAVEN.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)　分页文本　本轮定位

> By design, RPM tasks are meant to require minimal background knowledge. They should be impossible to solve without the first two rows of the matrix, which provide essential context to complete the third row of the matrix. To understand whether PLMs capture relations specifically from in-context learning over the first two rows of the matrix (as opposed to using prior knowledge from pre-training), we measure the model performance as we introduce rows to the matrices.

### B4　因子设计　·　1

子任务、编码、规模交叉。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=15)　排版文本　原引保留

> Abstractions Center 2x2 3x3 L-R U-D O-IC O-IG Avg. Attr. Naming Only 0.376 0.172 0.208 0.246 0.230 0.262 0.202 0.242 125M Comp. Decomp. 0.376 0.172 0.208 0.336 0.344 0.354 0.224 0.288 Comp. + Attr. Decomp. 0.608 0.514 0.602 0.612 0.624 0.638 0.594 0.600

### B5　主效应　·　1

各行数和编码组合报跨子任务宏均值。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9)　分页文本　本轮定位

> Figure 10: Macro average accuracy over all RAVEN sub-tasks as we introduce rows to the matrix during incontext learning, under naming abstractions only (left) and all naming and decomposition abstractions (right). In 1 Row, we include only the incomplete third row.

### B6　交互作用　·　1

明指小模型受益更大，描述性差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)　分页文本　原引保留

> up to 77.6%, 78.0%, 82.8%, and 92.6% on L-R, U-D, O-IC, and O-IG respectively, and exceeding humans and nearing supervised baselines on the latter. The performance gain from this decomposition is again even more pronounced for smaller PLMs. Most significantly, OPT 1.3B improves from 20-30% accuracy to over 70% accuracy, nearing human performance. This demonstrates that not only is GPT-3 capable of very complex analogical reasoning tasks, but even PLMs less than 100 times its size can perform quite well here with the proper abstractions.

### C1　随机化　·　1

随机抽题、随机词与随机方向。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)　分页文本　原引保留

> 13B (Zhang et al., 2022), along with GPT-3 (Brown et al., 2020).9 Models are evaluated on a random subset of 500 testing examples from each sub-task of RAVEN.

### C2　平衡　·　1

七子任务各取500，定额平衡。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)　分页文本　本轮定位

> Models are evaluated on a random subset of 500 testing examples from each sub-task of RAVEN.

### C3　恒定　·　1

所有测评均按最高概率作答。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=17)　分页文本　原引保留

> All evaluations occur in a greedy setting where PLMs choose the most probable answer. Since this

### E4　任务目的线索对回答的影响　·　1

刻意逐格编码，避免直接暗示跨格推理规则，限作答提示。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=3)　分页文本　本轮定位

> Our abstractions are intentionally applied on a per-item basis to tackle the perception problem of the task without giving the PLM explicit hints toward the reasoning problem (which requires capturing patterns over multiple items).

### E5　提示编制与评分线索的影响　·　1

属性编码规则固定，同构子任务明确共用模板。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13)　分页文本　本轮定位

> I-OC are isomorphic to L-R, and therefore share the same prompt format.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=4)　分页文本　本轮定位

> As each of an entity’s attributes is numerical by nature, we assign each attribute an ordinal numerical name; type is named by the number of sides of the associated shape (e.g., “3” for triangle), size is named by a decimal representing its diameter, and color is named based on the darkness of the entity’s shade.

### F2　内部效度　·　1

去上下文检先验，改负例检分布捷径。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13)　分页文本　原引保留

> As the generation strategy for the negative choices in RAVEN can introduce distributional bias that is problematic for supervised learning and leads to artificially high performance (Hu et al., 2021), this could be a possible reason behind PLMs’ strong performance on the task even without any complete rows of context. As such, in Table 4 and Figure 13, we include some supplementary analysis on the Impartial-RAVEN (I-RAVEN) dataset from Hu et al., which introduces more variation in negative choices. However, we observe similar performance trends in I-RAVEN. Performance mostly monotonically increases with model sizes and more abstraction. Further, PLMs achieve above-chance performance again without any rows of context provided, even with no decomposition abstractions.

### F3　构念效度　·　1

实测违背无示范应无法完成的预期，质疑准确率是否纯测关系类推。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)　分页文本　本轮定位

> By design, RPM tasks are meant to require minimal background knowledge. They should be impossible to solve without the first two rows of the matrix, which provide essential context to complete the third row of the matrix. To understand whether PLMs capture relations specifically from in-context learning over the first two rows of the matrix (as opposed to using prior knowledge from pre-training), we measure the model performance as we introduce rows to the matrices.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9)　分页文本　本轮定位

> Surprisingly, we find that even without two complete rows of prior context from the matrix, GPT-3 175B and smaller models can achieve above-chance performance on the task, raising questions about the objectivity and true role of prior knowledge in RPM tasks, which are assumed to require minimal prior knowledge.

### F4　外部效度　·　1

跨OPT及GPT，换I-RAVEN，明示人机感知呈现边界。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)　分页文本　原引保留

> sizes:8 OPT 125M, 1.3B, and 13B (Zhang et al., 2022), along with GPT-3 (Brown et al., 2020).9 Models are evaluated on a random subset of 500 testing examples from each sub-task of RAVEN.

### G1　分析单位　·　1

逐题合并子提示，跨子任务宏平均。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9)　分页文本　本轮定位

> Figure 10: Macro average accuracy over all RAVEN sub-tasks as we introduce rows to the matrix during incontext learning, under naming abstractions only (left) and all naming and decomposition abstractions (right). In 1 Row, we include only the incomplete third row.

### G5　研究者自由度　·　1

主评排除方向，另作注入干扰检查，缩样有理由。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=7)　分页文本　原引保留

> In fact, the RAVEN dataset includes one noise attribute that we excluded from our mapping to avoid unnecessarily increasing prompt lengths: orientation, i.e., the rotation of entities in the RPM.

### J5　少样本示例选择与排列　·　1

任务层零样本，但明确将矩阵内完整行当规则示范，操纵0、1、2个完整行，不含外加示例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=8)　分页文本　本轮定位

> By design, RPM tasks are meant to require minimal background knowledge. They should be impossible to solve without the first two rows of the matrix, which provide essential context to complete the third row of the matrix. To understand whether PLMs capture relations specifically from in-context learning over the first two rows of the matrix (as opposed to using prior knowledge from pre-training), we measure the model performance as we introduce rows to the matrices.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=2)　分页文本　本轮定位

> RPM is a widely used psychometric test for relational reasoning that requires inducing an abstract rule from just two examples of short sequences of groups of shapes, and then applying the rule to complete a new partial sequence (Raven and Court, 1938).

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=9)　分页文本　本轮定位

> Figure 10: Macro average accuracy over all RAVEN sub-tasks as we introduce rows to the matrix during incontext learning, under naming abstractions only (left) and all naming and decomposition abstractions (right). In 1 Row, we include only the incomplete third row.

### J8　解码采样与随机波动　·　1

检查表明示贪心选最高分。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=17)　分页文本　原引保留

> All evaluations occur in a greedy setting where PLMs choose the most probable answer. Since this makes modal predictions consistent, we cannot report such summary statistics. In analyses in Section

### J10　分词效应　·　1

完整矩阵对数概率除以token数，分解后逐项归一相加。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)　分页文本　原引保留

> log Pr (L (m11:32 , y)) where &#124;L&#124; denotes the number of tokens in the prompt. When decomposition is introduced, L instead returns multiple prompts, and the (tokenlength normalized) log-probabilities of all subprompts are summed.7

### J11　测试集污染与数据泄漏　·　1

新造视觉转文本并明确借此防止文本原样预训练重叠，不排除原任务见过。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10)　分页文本　本轮定位

> First, PLMs had no task-specific training for RAVEN, given that experiments were zero-shot and the text data we generate is new and thus impossible to appear directly in PLM pre-training.

### J16　模型作为被试的范式定位　·　1

心理测量瑞文矩阵迁移PLM，人机训练和感知差异明示。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=10)　分页文本　本轮定位

> Second, the task is presented to PLMs in text form, not visually. While the essential information from the task is preserved by our conversion, it is possible that this conversion would affect the difficulty of the task for humans (making it easier or harder). As such, it becomes unclear how to contextualize our results with these past human results.

### J17　能力变化与指标阈值　·　1

扩展多尺寸曲线考察是否单调，未检突变显著性。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=13)　分页文本　本轮定位

> In Table 3, we present additional results with a wider range of OPT model sizes (Zhang et al., 2022). We observe similar mostly monotonic increases of accuracy with model size.

### J19　评估可复现性与版本依赖　·　1

给OPT规模及Azure端text-davinci-002。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_077.pdf#page=5)　分页文本　原引保留

> Specifically, we use the text-davinci-002 variant of InstructGPT (Ouyang et al., 2022) through a Microsoft

