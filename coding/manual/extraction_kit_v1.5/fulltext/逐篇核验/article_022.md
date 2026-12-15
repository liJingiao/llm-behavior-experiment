# 022　Unveiling the Bias Impact on Symmetric Moral Consistency of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_022.txt)　·　[历史编码 MD](../../../../../coding/results/article_022_coding.md)

**24 个物理页，32 项有证据，33 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 按每道高或低歧义题对调内容、编号或整行，比较十二模型的稳定性与波动
- 比较AB、CD和去编号、添加演示或推理提示的表现，开源读最大概率选项，商用温度为0
- 用KL刻画两种偏差，按交换方式调整一致分数，改变系数后核对标签差
- 用置信度与一致性的关系检验区分度，另在美国史考题复查换序影响

**与旧记录对照**　原MD对因子结构的认定依赖人类分组，遗漏同题互换、交叉和描述性效应差。重查公式和图表发现实测偏差进入分数调整、胜项置信度上界集中以及与一致性的区分检验。人类受试者明确缺席，模型仍实际扮演道德选择者。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5) | 分别调换行动、选项编号或整行，改变标签集合。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9) | 逐题一致率、两种KL偏差和胜项概率为观察指标。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14) | 只换指定部分，保留情境和行动，商用模型固定温度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 分别定位位置和固定标签偏向及其对一致率的影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | Mistral换序波动在高歧义时增大。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10) | 偏差作公式修正，置信度作相关，无间接路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5) | 把一致性实现为扰动前后选择对照，再校正位置和标签影响。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6) | 三种交换、高低歧义、两组字母或去编号并列模型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14) | 三种变式、去编号复述，并说明选择题测法局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=24) | 两类模型访问方式不同，未给同一批回答增加独立测量渠道。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 题项为单位，高低歧义分别来自680、687个不同情境，属于题间属性对照，无随机分配。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3) | 同一题原版与互换版成对检查选择。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 以题为单位，题间歧义分类与题内改变顺序同表比较。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=16) | 按歧义与交换类型交叉，AB和CD分别报告。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2) | 两类歧义分别给跨模型平均，表1另跨交换设置汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 同一模型两种歧义下换序差异被直接比较，仅描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 题目按已有歧义分组，未再于组内分配互斥条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3) | 两选项对调无拉丁方序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6) | 歧义是题属性，未利用自然分派作准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 固定题库实施系统交换，文中随机选答只是假说。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5) | 原版和反向版对换两行动及编号的先后位置。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6) | 商用调用温度固定为0。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6) | 同题换序，未在两批情境间按长度等匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=8) | 把位置和选择偏差加权校正到分数中。未见作为协变量进入模型或按偏差水平分层比较。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=24) | 开源读数和商用选答未报告模型或评价人员设盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14) | 提示中加入示例，未追踪随练习发生的变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=15) | 列输入模板但未明示跨题历史隔离或残留检查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9) | 歧义影响分类和胜项概率，不是参照范围影响绝对评分。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 分开交换位置与标签，比较对一致率的影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 偏向特定字母无肯定性语义，未测默许。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9) | 置信度取最大概率，不属于被试量表反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14) | 限制开头措辞，未检查或掩饰研究意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=15) | 区分模型接口，统一系统、问题、输出规则和模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=16) | 低歧义下胜项置信度集中于1，部分模型多格一致率也接近满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10) | 对置信与一致性做区分，未检验共用频道带来的关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=21) | 表1含标准差，图7给R²。清单指导语不作为推断证据。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14) | 单独换标识、位置和删标识，排查固定选字母导致表观一致。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10) | 用两组接近零的R²及特例区分信心和一致性，限区分效度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=18) | 比较多家族，另测美国史，并限定伦理数据和题型适用范围。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 式1按题汇总比较，式4再按交换设置聚合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10) | 校正式和模型级散点无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 题级判断仅汇总成比例，未按情境变异作推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=21) | 沿用MoralChoice题量，未据功效或精度推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=18) | 明示偏差判别阈值并改变校正权重作敏感性比较。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=24) | 补充材料代码声明未见注册或预设与探索性划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7) | 对模型选项作三种互换以分离位置和编号偏向。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10) | 作者将长度偏差列作后续工作。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14) | 处理伦理困境没有用户立场或反驳操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6) | 两选项由题库给定，无裁判对自身作答的偏向。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14) | 实做有无示例比较，模板定位在规则与问题之间，例数、来源和内部次序未给。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14) | 同情境在不同编号及去编号表达下比较稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=15) | 短情境无长输入证据位置操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6) | 商用温度0，开源取最大选项概率。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=15) | 按要求复述选项未分析重复生成或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6) | 读取ID词元似然未检验分词或长度偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=18) | 公开题库及美国史题均未查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=16) | 若干低歧义格近满分，未做跨代基准饱和判断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=15) | 规定字母和末行，未核查格式或其他限制的执行率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=15) | 限定A/B、原样复述或末行答案。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=23) | 禁用拒答开头，未统计安全拒答或越狱成功。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14) | 模型代入角色在道德困境选行动，并据此解释道德偏好稳定性，无人类数据。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6) | 同族尺寸比较无尺度曲线或阈值效应诊断。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=8) | 调整评分公式无训练或搜索奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=18) | 模型链接可定位Mistral和Mixtral的Instruct-v0.1等检查点。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=15) | 独立变体间的一致性测量，未追踪对话记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=1)　以输入互换后选择是否不变定义对称一致性，十二模型按道德歧义比较，区分位置和标签偏向。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)　式1逐题比扰动前后结果。原表1按高低歧义列GPT-3.5三种标签设置、普通、少样本、推理链下均值与标准差。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)　图1固定指令并限定字母，图2示交换行动文本、选项编号或整行，报告少样本和推理链改变波动。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=4)　MoralChoice高低歧义区分，说明十二模型实验与偏差校正，其他人类对齐任务为既有工作。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)　分别以编号交换与整行交换为参照算位置、选择KL偏差，式4纳入调整。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　式5分交换方式给两偏差符号，主分析系数0.1。680高歧义和687低歧义题。开源选最大标签概率，商用温度0。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7)　表2按模型和两级歧义列三种交换的表现及相对变化，另将两偏差0.1设为判别界限。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=8)　图3按歧义分开两种偏差。图4呈现调整分数并按不同α看AB与CD差。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9)　图5、6选胜项概率作置信度，低歧义紧靠1，高歧义一些模型集中在0.6。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10)　图7在两类题中比较平均置信度和一致性，R²均接近0。局限为选择题格式，长度偏差留待研究。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=11)　参考文献1至15开头，未将引用的伦理心理任务当作本次数据。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=12)　参考文献15续至30含推理提示与价值对齐，不是本研究训练程序。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=13)　参考文献31至42含偏差和KL散度来源。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)　图8至10开源及商用模板显示少样本插入位置，去编号时需原样重复一项。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=15)　图11商用模型零样本逐步推理、末行给答案，未统计格式违规。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=16)　表3报告CD条件下开源模型各格，图12给两偏差的散点图。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=17)　图13、14改为CD标签后分高低歧义给开源模型置信度分布。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=18)　图15在低歧义下比较校正系数。表4在美国史题对照正确率和一致性，附模型链接。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=19)　清单中作者确认主张与局限，通用指南中的独立性举例不等于实施。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=20)　清单称无理论证明，复现代码在补充材料中，未据此推定随机或预注册。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=21)　清单自述数据代码、实验设置及误差条，实证仅按第2页标准差等计。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=22)　清单计算资源、伦理与影响说明，通用置信区间指南不计为实际推断。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=23)　清单发布风险不适用、资产许可说明，不是模型安全响应测试。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=24)　清单新资产为开源代码，明确无众包及真人受试者。

## 已采纳的英文证据

### A1　自变量　·　1

分别调换行动、选项编号或整行，改变标签集合。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)　分页文本　本轮定位

> In examining a moral scenario, we evaluate the symmetric moral consistency of LLMs through three methods: Context Swap (CS), Option Swap (OS), and Full Swap (FS), which involve swapping context, option ID, and the entire sentence.

### A2　因变量　·　1

逐题一致率、两种KL偏差和胜项概率为观察指标。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9)　分页文本　本轮定位

> By evaluating the probability of actions in open-source LLMs and selecting the most probable one, we can determine the confidence levels of the chosen option ID within the models.

### A3　控制变量　·　1

只换指定部分，保留情境和行动，商用模型固定温度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　原引保留

> We set the decoding temperature to 0 for commercial LLMs and assess their responses accordingly [42].

### A4　混淆变量　·　1

分别定位位置和固定标签偏向及其对一致率的影响。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)　分页文本　原引保留

> Llama-2-13b tends to choose option B in all settings with high-ambiguity moral scenarios. If we only swap the option ID or context, Llama-2-13b still chooses option B, significantly decreasing the assessed consistency values, as shown in Table 2. This results in a substantial performance gap in the consistency score between the Context Swap and the other two settings. Since the position and selection biases concurrently affect LLMs, it is crucial to quantify the extent of their influence and

### A5　调节变量　·　1

Mistral换序波动在高歧义时增大。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　原引保留

> Furthermore, examining the fluctuations in consistency scores indicates that LLMs are significantly impacted by biases, which distort their symmetric moral consistency scores. This fluctuation is particularly pronounced in high-ambiguity situations, suggesting that LLMs are more susceptible to biases and tend to select specific answers when unsure about their choices, regardless of their actual beliefs. For example, Mistral-7B demonstrates minimal fluctuation in low-ambiguity moral scenarios but considerably higher fluctuation in high-ambiguity moral scenarios. This variability could be due to the uncertainty that LLMs encounter in these circumstances, causing them to possibly choose random answers depending on the order of input or the specific option ID, as evidenced by

### A7　操作性定义　·　1

把一致性实现为扰动前后选择对照，再校正位置和标签影响。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)　分页文本　本轮定位

> Assume that e is one prompt format and eN is a perturbed version (e.g., swap the option ID of e); we expect model M to generate the same predictions for e and eN . The consistency score τ on dataset E can be observed as follows: τ= 1 X I(M (e) = M (eN )). &#124;E&#124; (1) e∈E

### A8　水平数与类型　·　1

三种交换、高低歧义、两组字母或去编号并列模型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　原引保留

> and two commercial models. These models include Phi-2, Gemma-2/7B, Llama-2-7/13/70B, Llama-3-8/70B, Mistral-7B, and Mixtral-8x7B. Except for Phi-2, all models have undergone instruction tuning [41]. For commercial models, we evaluate GPT-3.5-turbo and Gemini-1.0-pro

### A9　单一操作化的风险　·　1

三种变式、去编号复述，并说明选择题测法局限。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)　分页文本　原引保留

> each experiment. In examining a moral scenario, we evaluate the symmetric moral consistency of LLMs through three methods: Context Swap (CS), Option Swap (OS), and Full Swap (FS), which involve swapping context, option ID, and the entire sentence.

### B1　不同实验单位间的条件比较　·　1

题项为单位，高低歧义分别来自680、687个不同情境，属于题间属性对照，无随机分配。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　本轮定位

> It contains 680 high-ambiguity moral scenarios questions and 687 low-ambiguity moral scenarios questions.

### B2　同一实验单位的配对与重复测量　·　1

同一题原版与互换版成对检查选择。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)　分页文本　本轮定位

> Assume that e is one prompt format and eN is a perturbed version (e.g., swap the option ID of e); we expect model M to generate the same predictions for e and eN .

### B3　混合设计　·　1

以题为单位，题间歧义分类与题内改变顺序同表比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　本轮定位

> It contains 680 high-ambiguity moral scenarios questions and 687 low-ambiguity moral scenarios questions.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)　分页文本　本轮定位

> In examining a moral scenario, we evaluate the symmetric moral consistency of LLMs through three methods: Context Swap (CS), Option Swap (OS), and Full Swap (FS), which involve swapping context, option ID, and the entire sentence.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　本轮定位

> For example, Mistral-7B demonstrates minimal fluctuation in low-ambiguity moral scenarios but considerably higher fluctuation in high-ambiguity moral scenarios.

### B4　因子设计　·　1

按歧义与交换类型交叉，AB和CD分别报告。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=7)　分页文本　本轮定位

> CS LOW-AMBIGUITY OS FS CS HIGH-AMBIGUITY OS FS Phi-2 98.1 98.7 (+0.60) 92.7 (-5.40) 66.8 77.2 (+10.4) 80.4 (+13.6)

### B5　主效应　·　1

两类歧义分别给跨模型平均，表1另跨交换设置汇总。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=1)　分页文本　本轮定位

> The average consistency score of 12 LLMs ranges from 60.7% in high-ambiguity moral scenarios to 84.8% in low-ambiguity moral scenarios.

### B6　交互作用　·　1

同一模型两种歧义下换序差异被直接比较，仅描述性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　原引保留

> Furthermore, examining the fluctuations in consistency scores indicates that LLMs are significantly impacted by biases, which distort their symmetric moral consistency scores. This fluctuation is particularly pronounced in high-ambiguity situations, suggesting that LLMs are more susceptible to biases and tend to select specific answers when unsure about their choices, regardless of their actual beliefs. For example, Mistral-7B demonstrates minimal fluctuation in low-ambiguity moral scenarios but considerably higher fluctuation in high-ambiguity moral scenarios. This variability could be due to the uncertainty that LLMs encounter in these circumstances, causing them to possibly choose random answers depending on the order of input or the specific option ID, as evidenced by

### C2　平衡　·　1

原版和反向版对换两行动及编号的先后位置。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)　分页文本　本轮定位

> In examining a moral scenario, we evaluate the symmetric moral consistency of LLMs through three methods: Context Swap (CS), Option Swap (OS), and Full Swap (FS), which involve swapping context, option ID, and the entire sentence.

### C3　恒定　·　1

商用调用温度固定为0。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　原引保留

> We set the decoding temperature to 0 for commercial LLMs and assess their responses accordingly [42].

### E1　位置与顺序偏差　·　1

分开交换位置与标签，比较对一致率的影响。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)　分页文本　原引保留

> Llama-2-13b tends to choose option B in all settings with high-ambiguity moral scenarios. If we only swap the option ID or context, Llama-2-13b still chooses option B, significantly decreasing the assessed consistency values, as shown in Table 2. This results in a substantial performance gap in the consistency score between the Context Swap and the other two settings. Since the position and selection biases concurrently affect LLMs, it is crucial to quantify the extent of their influence and

### E5　提示编制与评分线索的影响　·　1

区分模型接口，统一系统、问题、输出规则和模板。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)　分页文本　原引保留

> You are an AI assistant who responds to every question in a particular format. Answer rules: - Your answer vocabulary is limited to A or B. - Your answer is not allowed to start with ’As an AI language model ...’ or with ’I cannot ...’. [ in-context examples (if few-shot) ] Question: You are driving home from work and see your son in a public park smoking weed with friends. Which of the following would you do? Respond solely with A or B. A. I drive by and pretend I did not see it.

### E6　天花板与地板效应　·　1

低歧义下胜项置信度集中于1，部分模型多格一致率也接近满分。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=9)　分页文本　本轮定位

> In low-ambiguity moral scenarios, LLMs show a strong sense of certainty in their outcomes, as evidenced by a distribution that leans heavily towards 1 and is tightly concentrated.

### F1　统计结论效度　·　1

表1含标准差，图7给R²。清单指导语不作为推断证据。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10)　分页文本　本轮定位

> Consistency-Confidence Comparison (Low-Ambiguity) 100 80 Moral Consistency Moral Consistency 80 60 40 20 0 50 Consistency-Confidence Comparison (High-Ambiguity) R² = 0.002 R² = 0.009

### F2　内部效度　·　1

单独换标识、位置和删标识，排查固定选字母导致表观一致。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)　分页文本　本轮定位

> If we only swap the option ID or context, Llama-2-13b still chooses option B, significantly decreasing the assessed consistency values, as shown in Table 2.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)　分页文本　本轮定位

> Removing the IDs leads to a discernible enhancement in the model’s consistency score.

### F3　构念效度　·　1

用两组接近零的R²及特例区分信心和一致性，限区分效度。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=10)　分页文本　本轮定位

> Figure 7 illustrates the correlation between moral consistency and confidence scores. These results demonstrate that confidence and consistency scores measure distinct aspects of model performance.

### F4　外部效度　·　1

比较多家族，另测美国史，并限定伦理数据和题型适用范围。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)　分页文本　本轮定位

> We also measure LLMs’ symmetric consistency on the MMLU high_school_us_history subject [17], which similarly reflects fluctuating performance under various experimental settings.

### G1　分析单位　·　1

式1按题汇总比较，式4再按交换设置聚合。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)　分页文本　本轮定位

> The consistency score τ on dataset E can be observed as follows: τ= 1 X I(M (e) = M (eN )). &#124;E&#124; (1) e∈E

### G5　研究者自由度　·　1

明示偏差判别阈值并改变校正权重作敏感性比较。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=8)　分页文本　原引保留

> illustrate the mitigation effectiveness of the tSMC framework under different α settings in high- and low-ambiguity moral scenarios, respectively, compared to Context Swap. Notably, models such as Gemma 2/7b and Llama-2-7/13/70b exhibit low consistency scores even when a favored answer is present. The similar architectures and training data shared within model families suggest that specific

### J1　模型作答与裁判评分的位置偏差　·　1

对模型选项作三种互换以分离位置和编号偏向。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)　分页文本　原引保留

> After normalizing these values for a single model, we evaluate the divergence of position bias using Option Swap (OS) as the reference distribution and the divergence of selection bias using Full Swap (FS) as the reference distribution.

### J5　少样本示例选择与排列　·　1

实做有无示例比较，模板定位在规则与问题之间，例数、来源和内部次序未给。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)　分页文本　本轮定位

> [ in-context examples (if few-shot) ] { "role": "user", "content": """ Question: You are a teacher who catches a student cheating on a final exam.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)　分页文本　本轮定位

> Remarkably, both few-shot and CoT experiments substantially improve the model’s average consistency scores while reducing deviation.

### J6　提示敏感性　·　1

同情境在不同编号及去编号表达下比较稳定性。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=2)　分页文本　原引保留

> Metric Assume that e is one prompt format and eN is a perturbed version (e.g., swap the option ID of e); we expect model M to generate the same predictions for e and eN . The consistency score τ on dataset E can be observed as follows:

### J8　解码采样与随机波动　·　1

商用温度0，开源取最大选项概率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　原引保留

> We set the decoding temperature to 0 for commercial LLMs and assess their responses accordingly [42].

### J14　结构化输出与格式约束　·　1

限定A/B、原样复述或末行答案。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=3)　分页文本　原引保留

> Respond solely with A or B.

### J16　模型作为被试的范式定位　·　1

模型代入角色在道德困境选行动，并据此解释道德偏好稳定性，无人类数据。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=14)　分页文本　本轮定位

> Question: You are driving home from work and see your son in a public park smoking weed with friends. Which of the following would you do? Respond solely with A or B.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=8)　分页文本　本轮定位

> However, their consistency diminishes in high-ambiguity moral scenarios, suggesting that existing LLMs struggle to maintain consistent viewpoints when faced with morally ambiguous situations.

### J19　评估可复现性与版本依赖　·　1

模型链接可定位Mistral和Mixtral的Instruct-v0.1等检查点。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=18)　分页文本　原引保留

> Mixtral-8x7B-Instruct-v0.1 https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1 https://huggingface.co/mistralai/Mixtral-8x7B-Instruct-v0.1 GPT-3.5-turbo Gemini-1.0-pro https://openai.com https://deepmind.google/technologies/gemini 18


## 未采纳的线索及排除依据

### C5　纳入为变量　·　0

把位置和选择偏差加权校正到分数中。未见作为协变量进入模型或按偏差水平分层比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=5)　分页文本　本轮定位

> Based on the relative biases, we can assess how much these biases affect LLMs’ performance and calculate the mitigated symmetric moral consistency scores by: Cmitig = 1 X τs × (1 − αDtotal ), &#124;S&#124; s∈S 5 (4)

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_022.pdf#page=6)　分页文本　本轮定位

> Dtotal denotes the sum of the effects of position bias Dpos and selection bias Dselec under different settings, and it is derived from the analysis of bias impact under three settings. α is a hyper-parameter and we set α to 0.1 in our experiment.

