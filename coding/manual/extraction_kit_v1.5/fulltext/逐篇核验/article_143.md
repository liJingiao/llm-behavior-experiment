# 143　How do Language Models Bind Entities in Context?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_143.txt)　·　[历史编码 MD](../../../../../coding/results/article_143_coding.md)

**23 个物理页，32 项有证据，33 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 每任务取100语境，逐个查询实体，以正确属性对数概率和校准准确率测绑定。源语境激活局部替换目标，冻结其余激活，另改位置编码。
- 用500样本估绑定差向量，单换双换与等幅随机对照，抹除绑定再加线性组合。轮移三实体，在多任务跨模型测迁移及规模曲线。
- 附录倒序影评MCQ改用tulu分析后缀，另做多步推理、三项绑定，补充局部位置及多词元失败图。

**与旧记录对照**　旧MD以缺传统路径系数否决中介，此处按中间激活替换记入。补三词角色配平、擦除核验及并列模板。附录标签和ONEHOP描述有错位。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8) | 改实体、属性激活或两者。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12) | 平均正确词对数概率及中位校准准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 干预时冻结其余上下文，随机向量等幅。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14) | 改并列句破句法混淆，检查属性近因。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8) | 干预有效性随规模变，且单换作用在另侧交换时反转。 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4) | 替换中间激活看语境到查询行为路径，非传统间接效应估计。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4) | 给定实体检索对应属性，以干预后对应变化检验绑定。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8) | 不换、只换实体或属性、两者换，泛化另有三条件。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8) | 可分解、位置独立及跨任务移植检验。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12) | 两指标同源于词概率。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8) | 跨Pythia和LLaMA不同规模检查点考察绑定干预效果随规模的趋势。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4) | 每语境多实体查询，不同激活干预。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8) | 模型规模在检查点间，每个模型任务组合内有控制、实体与属性三种干预。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 两类激活换与不换交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16) | 干预类型按正反轮移平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 单独换使原准确率近零，双换抵消复原，对照明确。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 估向量和评估样本无区组分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16) | 轮移是绑定变换，未作试序拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3) | 激活人为干预无自然断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 对照随机取方向。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=20) | 两向轮移，三词角色全六排列。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14) | 其余激活不变，水果沿用姓名。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 等幅匹配不同方向干预向量。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=13) | 先求跨查询基线再从对数概率扣除，限预测校准，未在分析模型中另纳入位置控制项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=13) | 校准不需知道真值不等于盲评。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3) | 无跨查询练习或反馈。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8) | 激活移植是干预，未验先前试次残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=17) | 变化向量间距非背景取值范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=13) | 干预位置测较晚属性偏高，作概率校准。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15) | 短答无赞同检查。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12) | 正确率无量表风格分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15) | 选项先行使提前绑定，未筛目的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15) | 多任务共用按上下文短答脚本。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=20) | 端点聚集与抹除后机会水平为预期操纵后果。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12) | 两读数同源未检共同方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12) | 表格与图仅概率和准确率均值，无推断或误差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 其余激活冻结，加等幅不同方向排强度解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=17) | 以近机会检验擦除是否奏效，双换复原复核。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=20) | 跨模型任务，传记及倒序选择作边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12) | 逐语境逐实体求值再按查询汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12) | 语境聚合未估层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12) | 材料抽样后仅均值无推广推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 100与500未作功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16) | 单词元筛选，规模图因算力排65b；倒序任务换可解模型。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4) | 有假说和代码链接无预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16) | 交换字母测绑定迁移，无偏选位置诊断。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14) | 无裁判长度评价。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15) | 情感题未操纵用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2) | 无模型裁判自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15) | 语境给事实，无作答示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=20) | 相同首都问答改并列句检验句法稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=13) | 短语境内位置嵌入干预无长文深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 样取语境和干预向量不涉及随机解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2) | 概率读取无输出退化检查。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=20) | 单词元限制，传记多词元只换首个时失败。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15) | 校准防真值泄露未查预训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=20) | 端点为机制试验非公开基准代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14) | 未查是否遵循简短要求。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16) | 句末填槽，影评限定单字母标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15) | 无安全边界测验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3) | 联系心理学但无对应人类实验范式，信念仅简称。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=9) | 规模曲线并称大模型才有绑定ID。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7) | 无代理奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16) | 使用原LLaMA 30b及具名指令微调tulu-13b，未给提交哈希。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14) | 分开查询无对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=1)　提出内在绑定ID，检验可分解与位置独立性；绑定关联存于激活。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)　CAPITALS单词元姓名国家，100上下文逐个实体查平均对数概率和中位校准正确率。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3)　源和目标各跑，替换单位置激活，保持其余不变测输出。信念仅为符号简称。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4)　冻结下游上下文。二对实体，交换实体/属性/二者/不换，问四实体。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=5)　图3局部化，默认30b，实体还取紧随词元。图4干预实体位置变化小、属性渐变。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=6)　两实体交换位置嵌入，属性越后概率越高。加性假说用均值差向量切换绑定。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)　500例估差；单换反转双换复原，等幅随机方向无效。13b插值先抹除再恢复，近距机会。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　图6三实体按预期轮移后计分，有规模趋势。跨任务移植至CAPITALS，零与随机近机会。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=9)　区别语境绑定与预训练知识，讨论跨家族规模收敛属推测。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=10)　致谢及文献含Pythia与因果抽象等背景。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=11)　续列中介、RoPE、情感语料等文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=12)　附录明确每次100，按属性跨查询中位数校准，继以必要性论证。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=13)　RoPE换位细节；讨论平均校准与同位置替代，不能假定两种均实测。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)　同名国家改并列句破除一一同句混淆。水果沿用姓名，形色限单词元。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=15)　形色倒换名形角色，BIOS属性为句。SST2倒序选择先呈标签再看题。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16)　tulu-13b复制后缀激活测直接绑定。示例实际C/A对调，说明却写A/B。三元轮移双向均测。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=17)　图8整行至仅空白再到不换，转移渐降。几何实验以差向量为基，近距退至机会验证抹除。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=18)　ONEHOP改65b，同首都语境另推喜欢的颜色。表3单换下降双换恢复。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=19)　图10只测对照和交换邻域；三词绑定将人名国家爱好置于六种角色分配。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=20)　表4六组对照全满、单换近零、双换恢复。段中称ONEHOP只需复制国家与前页任务不符。图11并列句。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=21)　图12–14形状水果与传记，传记只替首词元不能完整转属性。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=22)　图15–16并列及形状，仅看原位和对调附近各五位置。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=23)　图17–18水果与传记同局部位置干预，属性趋势各异。

## 已采纳的英文证据

### A1　自变量　·　1

改实体、属性激活或两者。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　原引保留

> and tasks. For a (model, task) pair, we compute the median-calibrated accuracy on the n = 3 context under three conditions: (1) the control condition in which no interventions are performed, and the (2) entity and (3) attribute conditions in which entity or attribute mean interventions (§4.1) are performed. We use the mean interventions to permute binding pairs by a cyclic shift and measure accuracy according to this shift (see §F). As shown in Figure 6, the interventions induce the expected behavior on most tasks; moreover, their effectiveness increases with model scale, suggesting that larger models have more robust structured representations.

### A2　因变量　·　1

平均正确词对数概率及中位校准准确率。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)　分页文本　本轮定位

> To evaluate a model’s behavior on a binding task, we sample N = 100 contexts. For each context c, we query the LM with every entity mentioned in the context, which returns a vector of log probabilities over every token in the vocabulary. The mean log prob metric measures the mean of the log probability assigned to the correct attribute token.

### A3　控制变量　·　1

干预时冻结其余上下文，随机向量等幅。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)　分页文本　本轮定位

> Finally, to show that the specific directions obtained by the difference vectors matter, we sample random vectors with the same magnitude but random directions, and perform the same mean interventions with the random vectors.

### A4　混淆变量　·　1

改并列句破句法混淆，检查属性近因。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)　分页文本　本轮定位

> This prompt format breaks the confounder in the CAPITALS task that entity always appear in the same sentence as attributes, suggesting binding ID is not merely a syntactic property.

### A5　调节变量　·　1

干预有效性随规模变，且单换作用在另侧交换时反转。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)　分页文本　本轮定位

> Table 1 shows agreement with additivity: the accuracies are above 99% for Control, and below 3% for Attribute and Entity. As a further check, we perform both attribute and entity mean interventions simultaneously, which should cancel out and thus restore accuracy. Indeed, Table 1 shows that accuracy for Both is above 97%.

### A6　中介变量　·　1

替换中间激活看语境到查询行为路径，非传统间接效应估计。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=3)　分页文本　本轮定位

> Given a causal graph, causal mediation analysis determines the role of an intermediate node by experimentally intervening on the value of the node and measuring the model’s output on various queries.

### A7　操作性定义　·　1

给定实体检索对应属性，以干预后对应变化检验绑定。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)　分页文本　本轮定位

> Given a context c, we are interested in the model’s behavior when queried with each of the n entities present in c. For any k ∈ [0, n − 1], when queried with the entity Ek the model should place high probability on the answer matching Ak .

### A8　水平数与类型　·　1

不换、只换实体或属性、两者换，泛化另有三条件。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　原引保留

> and tasks. For a (model, task) pair, we compute the median-calibrated accuracy on the n = 3 context under three conditions: (1) the control condition in which no interventions are performed, and the (2) entity and (3) attribute conditions in which entity or attribute mean interventions (§4.1) are performed. We use the mean interventions to permute binding pairs by a cyclic shift and measure accuracy according to this shift (see §F). As shown in Figure 6, the interventions induce the expected behavior on most tasks; moreover, their effectiveness increases with model scale, suggesting that larger models have more robust structured representations.

### A9　单一操作化的风险　·　1

可分解、位置独立及跨任务移植检验。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=4)　分页文本　本轮定位

> In this section, we first describe our hypothesized binding ID mechanism. Then, we identify two key predictions of the mechanism, factorizability and position independence, and verify them experimentally.

### B1　不同实验单位间的条件比较　·　1

跨Pythia和LLaMA不同规模检查点考察绑定干预效果随规模的趋势。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　本轮定位

> Figure 6: Left: models in Pythia and LLaMA on CAPITALS.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　本轮定位

> As shown in Figure 6, the interventions induce the expected behavior on most tasks; moreover, their effectiveness increases with model scale, suggesting that larger models have more robust structured representations.

### B2　同一实验单位的配对与重复测量　·　1

每语境多实体查询，不同激活干预。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)　分页文本　本轮定位

> To evaluate a model’s behavior on a binding task, we sample N = 100 contexts. For each context c, we query the LM with every entity mentioned in the context, which returns a vector of log probabilities over every token in the vocabulary. The mean log prob metric measures the mean of the log probability assigned to the correct attribute token.

### B3　混合设计　·　1

模型规模在检查点间，每个模型任务组合内有控制、实体与属性三种干预。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　本轮定位

> Figure 6: Left: models in Pythia and LLaMA on CAPITALS.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　本轮定位

> As shown in Figure 6, the interventions induce the expected behavior on most tasks; moreover, their effectiveness increases with model scale, suggesting that larger models have more robust structured representations.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　本轮定位

> For a (model, task) pair, we compute the median-calibrated accuracy on the n = 3 context under three conditions: (1) the control condition in which no interventions are performed, and the (2) entity and (3) attribute conditions in which entity or attribute mean interventions (§4.1) are performed.

### B4　因子设计　·　1

两类激活换与不换交叉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)　分页文本　本轮定位

> The Control test has no interventions, and the accuracy reflects model’s base performance. The Attribute and Entity tests perform the attribute and entity mean interventions, which should lead to a complete switch in model beliefs so that the accuracy is near 0.

### B5　主效应　·　1

干预类型按正反轮移平均。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16)　分页文本　本轮定位

> We perform the intervention using both cyclic shifts over 3 elements, (i.e. π and π −1 ), and report the mean results over these two shifts.

### B6　交互作用　·　1

单独换使原准确率近零，双换抵消复原，对照明确。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)　分页文本　本轮定位

> Table 1 shows agreement with additivity: the accuracies are above 99% for Control, and below 3% for Attribute and Entity. As a further check, we perform both attribute and entity mean interventions simultaneously, which should cancel out and thus restore accuracy. Indeed, Table 1 shows that accuracy for Both is above 97%.

### C1　随机化　·　1

对照随机取方向。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)　分页文本　原引保留

> 97%. Finally, to show that the specific directions obtained by the difference vectors matter, we sample random vectors with the same magnitude but random directions, and perform the same mean interventions with the random vectors. These random vectors have no effect on the model behavior.

### C2　平衡　·　1

两向轮移，三词角色全六排列。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16)　分页文本　本轮定位

> We perform the intervention using both cyclic shifts over 3 elements, (i.e. π and π −1 ), and report the mean results over these two shifts.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=20)　分页文本　本轮定位

> We then report the median-calibrated accuracy for the mean interventions under all 6 assignments (Table 4).

### C3　恒定　·　1

其余激活不变，水果沿用姓名。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)　分页文本　原引保留

> FRUITS The FRUITS task uses the same set of names, but for attributes it uses a set of common fruits and food that are one-token wide. The prompt format is:

### C4　匹配　·　1

等幅匹配不同方向干预向量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)　分页文本　本轮定位

> Finally, to show that the specific directions obtained by the difference vectors matter, we sample random vectors with the same magnitude but random directions, and perform the same mean interventions with the random vectors.

### E1　位置与顺序偏差　·　1

干预位置测较晚属性偏高，作概率校准。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=6)　分页文本　原引保留

> Results are shown in Fig. 4. As predicted under position independence, position interventions result in little change in model behavior. Consider the swapped condition at the green line. Had the binding information been entirely encoded in position, we expect a complete switch in beliefs compared to the control condition. In reality, we observe almost no change in mean log probs for entities and a small change in mean log probs for attributes that seems to be part of an overall gradual trend. We interpret this gradual trend as an artifact of position-dependent bias, and not as evidence against position independence. We view it as a bias because it affects all attributes regardless of how they are bound—attributes that are shifted to later positions always have higher log probs. We provide further discussion of this bias, as well as other experimental details, in §C.

### E5　提示编制与评分线索的影响　·　1

多任务共用按上下文短答脚本。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)　分页文本　原引保留

> Construct a list of one-token names and a list of country-capital pairs that are also each one-token wide. Then, apply the following template: Answer the question based on the context below. Keep the answer short. Context: {E_0} lives in the capital city of {A_0}. {E_1} lives in the capital city of {A_1}. Question: Which city does {qn_subject} live in? Answer: {qn_subject} lives in the city of The LM is expected to answer with the capital of the country that is bound to the queried entity. Note that the LM is expected to simultaneously solve the factual recall task of looking up the capital

### E6　天花板与地板效应　·　1

端点聚集与抹除后机会水平为预期操纵后果。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)　分页文本　本轮定位

> Table 1 shows agreement with additivity: the accuracies are above 99% for Control, and below 3% for Attribute and Entity. As a further check, we perform both attribute and entity mean interventions simultaneously, which should cancel out and thus restore accuracy. Indeed, Table 1 shows that accuracy for Both is above 97%.

### F2　内部效度　·　1

其余激活冻结，加等幅不同方向排强度解释。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=7)　分页文本　本轮定位

> Finally, to show that the specific directions obtained by the difference vectors matter, we sample random vectors with the same magnitude but random directions, and perform the same mean interventions with the random vectors.

### F3　构念效度　·　1

以近机会检验擦除是否奏效，双换复原复核。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=17)　分页文本　本轮定位

> We find that near the green circle, the model is completely confused, responding with near-chance accuracy. This verifies that the erasure step works as intended.

### F4　外部效度　·　1

跨模型任务，传记及倒序选择作边界。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　原引保留

> We evaluate the generality of binding vectors across models and tasks.

### G1　分析单位　·　1

逐语境逐实体求值再按查询汇总。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)　分页文本　本轮定位

> To evaluate a model’s behavior on a binding task, we sample N = 100 contexts. For each context c, we query the LM with every entity mentioned in the context, which returns a vector of log probabilities over every token in the vocabulary. The mean log prob metric measures the mean of the log probability assigned to the correct attribute token.

### G5　研究者自由度　·　1

单词元筛选，规模图因算力排65b；倒序任务换可解模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　本轮定位

> Figure 6: Left: models in Pythia and LLaMA on CAPITALS. LLaMA-65b not present for computational reasons.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16)　分页文本　本轮定位

> It turns out that the reversed MCQ format is too out of distribution for LLaMA-30b to solve. However, we find that the instruction finetuned tulu-13b model (Wang et al., 2023) is able to solve this task.

### J6　提示敏感性　·　1

相同首都问答改并列句检验句法稳定性。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)　分页文本　本轮定位

> The PARALLEL task uses the same country capital setup, but with the prompt template: Answer the question based on the context below. Keep the answer short. Context: {E_0} and {E_1} live in the capital cities of {A_0} and {A_1} respectively. Question: Which city does {qn_subject} live in? Answer: {qn_subject} lives in the city of This prompt format breaks the confounder in the CAPITALS task that entity always appear in the same sentence as attributes, suggesting binding ID is not merely a syntactic property.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=20)　分页文本　本轮定位

> This section contains the experiments for factorizability (Fig. 3) and position independence (Fig. 4) reproduced for the other binding tasks, namely PARALLEL (Fig. 11, 15), SHAPES (Fig. 12, 16), FRUITS (Fig. 13, and BIOS (Fig. 14).

### J10　分词效应　·　1

单词元限制，传记多词元只换首个时失败。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=2)　分页文本　原引保留

> In the CAPITALS task, which is the main task we study for most of the paper, E is a set of single-token names, and A is a set of single-token countries.

### J14　结构化输出与格式约束　·　1

句末填槽，影评限定单字母标签。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=14)　分页文本　原引保留

> Answer: {qn_subject} lives in the city of The LM is expected to answer with the capital of the country that is bound to the queried entity.

### J17　能力变化与指标阈值　·　1

规模曲线并称大模型才有绑定ID。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=8)　分页文本　原引保留

> and tasks. For a (model, task) pair, we compute the median-calibrated accuracy on the n = 3 context under three conditions: (1) the control condition in which no interventions are performed, and the (2) entity and (3) attribute conditions in which entity or attribute mean interventions (§4.1) are performed. We use the mean interventions to permute binding pairs by a cyclic shift and measure accuracy according to this shift (see §F). As shown in Figure 6, the interventions induce the expected behavior on most tasks; moreover, their effectiveness increases with model scale, suggesting that larger models have more robust structured representations.

### J19　评估可复现性与版本依赖　·　1

使用原LLaMA 30b及具名指令微调tulu-13b，未给提交哈希。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=16)　分页文本　本轮定位

> It turns out that the reversed MCQ format is too out of distribution for LLaMA-30b to solve. However, we find that the instruction finetuned tulu-13b model (Wang et al., 2023) is able to solve this task.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=5)　分页文本　本轮定位

> We use LLaMA 30-b here and elsewhere unless otherwise stated.


## 未采纳的线索及排除依据

### C5　纳入为变量　·　0

先求跨查询基线再从对数概率扣除，限预测校准，未在分析模型中另纳入位置控制项。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_143.pdf#page=13)　分页文本　本轮定位

> Because the position dependent bias modifies the log probs for A0 (or A1 ) regardless of which entity is being queried, we can estimate this effect by averaging the log probs for A0 (or A1 ) for both queries E0 and E1 . Then, when making a prediction, we can subtract this average from the log probs for A0 (or A1 ). This corresponds to the median calibrated accuracy metric discussed earlier.

