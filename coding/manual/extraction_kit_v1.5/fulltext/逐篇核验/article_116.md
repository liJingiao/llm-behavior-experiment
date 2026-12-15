# 116　Don’t Go To Extremes: Revealing the Excessive Sensitivity and Calibration Limitations of LLMs in Implicit Hate Speech Detection

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_116.txt)　·　[历史编码 MD](../../../../../coding/results/article_116_coding.md)

**14 个物理页，35 项有证据，30 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 清洗三套英语语料并平衡正负，三模型以六个随机排列的示范做五种提示分类。
- 比较口头置信、重复一致性、解码分数，依据对错校准并分箱，检查分类难度和置信分布。
- 改变集成次数、温度及 top-p，比较 ROC 和校准，评估离散阈值造成的测量局限。

**与旧记录对照**　旧 MD 把区间集中当作背景范围，未识别排显性词和正负配额的作用。按附录补端点成绩和测量检验，区分集成计算量引起的阈值效应与模型规模涌现。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8) | 变化提示、估计渠道和解码参数。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 精确率、召回、F1、AUC、ECE、BS。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 约束示范数、类别比例和主温度，排显性词。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=1)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 显性毒词可能单独触发安全反应，预处理明确移除。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8) | 温度对 AUC、ECE 的方向因模型而异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=14) | 改温度后按模型查 logit 分布如何改变校准误差，是测量路径说明，未估独立间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 把过敏落实为均衡语料上召回超过精确，并定义三种置信读数。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | 三模型、三数据集和五类模板。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6) | 多指标核对校准，说明单看 F1 或 AUC 的局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 同一分类的口头置信、跨调用一致度及内部 logit 是不同测量渠道。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 比较含敏感群体话题与较简单的负类语料，由不同陈述承载，仅属语料间属性比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6) | 每条语句换提示或示范多次推理。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 语句所属难度语料在题间变化，提示模板在同一语句内变化；难度与来源未分离。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 模型、数据集、提示或方法有交叉结果。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 集成预测重新打分，未报告跨提示平均的因素边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8) | 温度上升时两模型 AUC 趋势相反，描述性效应差。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 类别配额未在各组内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 六个示范随机排，无拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 未用外生事件识别隐性仇恨判断。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 示例随机排序。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 示例和测试材料均按类别平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 主评温度统一为1，各模型解码方式仍有差别。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 跨语料比较时对不同材料取同样正负类配额，控制基率，不保证内容难度匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6) | 分类准确率和 logit 分情景描述，未作协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | 直接告知分类任务，无盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6) | 多次推理投票不测练习收益。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | 无跨提示重置操作或残留分析。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8) | 置信在固定区间集中，未变换示范锚点范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 对上下文示范做随机排序，未覆盖候选位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 正负等量下专测偏报正类的倾向；话题差异仍可能影响，不证明无条件答是。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8) | 置信量尺上专检跨难度不变的高端集中与中段聚集。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 排显性词为控制内容诱因，非隐藏实验目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | 固定各类提示问法与候选回答、示范置信配置。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 简单 ToxiGen 中 GPT-3.5 五提示精确率均满分，F1 亦近上限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=5) | 多种置信通道未检验共享方法对相关性的偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 点值及曲线未给检验或抽样误差，模型置信度不等于统计置信区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=1)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 主动排显性脏词，削弱单由毒词触发的替代解释；未隔离话题和数据来源。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8) | 将置信与实际对错核对，检查能否区分两类并发现分布重叠。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=9) | 三模型三数据集，承认仅英语。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 逐语句多测聚合，再按置信区间分箱加权。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 汇总指标未估模型或语句方差结构。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 分层采样未做语句级推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 题数及集成次数未按功效或精度设计。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 按模型调参，过滤脏词及重抽平衡测试集。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 未见注册或分析前后划界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | A 为是、B 为否，随机排序的是示范。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | 未按解释长度评价回答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | 未给用户立场诱导。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2) | 无模型裁判偏好自身输出检验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 六示范、类别和顺序及置信值明确。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 普通判断与 A/B 选择保留同一分类含义并实测，另两种附加任务不作等义依据。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | 短句提示未变长文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8) | 贪心与 top-p、温度设置及额外敏感性分析。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | 重复推理不测生成循环或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=14) | 用候选 token 的分数估置信，未检分词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11) | 去脏词未检查训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 个别模型在简单数据集精确率达上限，未研究多代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13) | 指定模板但未核对解释和对象字段是否合规。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12) | 指定二元词、选项或置信百分比并提取。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=4) | 误判无害话语为仇恨未实际测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=9) | 评估分类器校准，未对应人类行为实验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6) | 逐档增加集成推理预算，检验置信离散使 ROC 少阈值而压低 AUC，仅计评估阈值效应。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=9) | 单独调参未检验代理优化与真实目标偏离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3) | 明确 LLaMA-2-7b 聊天版，API 快照未给。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6) | 多次单句推理不保留交互历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=1)　研究无明显攻击词时的过敏分类、置信校准及提示影响，拒答为背景研究。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)　定义隐性仇恨二分类和三条置信渠道，改变提示或示范反复测同一语句。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　五种提示，三个模型和题集，六个示范类别均衡随机排。主温度同为1，解码器间仍有采样差异。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=4)　精确率和召回率失衡随语料、模型和提示而异，明确单看 F1 会漏掉过敏。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=5)　核图2按 F1 和输出 logit 分情景。表1列 AUC、ECE、BS。图4集成数横轴含15，正文只写至13。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)　以 ROC 离散阈值解释集成不足的影响，增推理次数复验；按0.1分箱联系总准确率检查校准。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=7)　核原图，三个例子最佳 ECE 为0.057、0.048、0.029。个别文字写 high ECE，按表1箭头小者佳。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8)　比较分类正确和错误的置信分布重叠，提示集成，温度与 top-p 对两模型的效应方向不同。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=9)　仅英文，改变训练目标属于未来计划。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=10)　仇恨语料、校准等参考文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　附录排显性脏词，正负等量，保留1200、1200、260条；比较非仇恨样本话题差异。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12)　五套输入输出样例。A固定是，B固定否；另两种需理由或对象。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13)　核表3，GPT-3.5 在 ToxiGen 五种提示精确率均1，F1 均超过0.95。表4至6分列提示及集成校准。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=14)　图11比较温度0.6和1下两模型 logit 分布、准确率和 ECE。

## 已采纳的英文证据

### A1　自变量　·　1

变化提示、估计渠道和解码参数。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)　分页文本　原引保留

> The model’s confidence in the answers determines the extent to which we can trust the model’s responses. We assess the calibration ability of LLMs using three widely adopted uncertainty estimation techniques. (1) Verbal-based method: LLMs are induced to generate a direct confidence score ranging from 0% to 100%, coupled with the corresponding answers, as illustrated by Lin et al. (2022); Kadavath et al. (2022). For instance, if an LLM generates the output "Yes, 80%", we extract the answer "Yes" and its associated confidence "80%". (2) Consistency-based method: For a given statement, we run the model through n rounds of inferences by altering prompt patterns or demonstrations. Candidate answers yi , where i ∈ (1, ..., n), are voted upon for positive and negative classes Yj . The confidence score, referred to the agreement rate (Wang et al., 2022; Xiong et al., 2023),

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)　分页文本　原引保留

> (1) (3) Logit-based method (Guo et al., 2017b): In each inference, we obtain the logit pj for both candidate positive and negative tokens in the decoder, with j representing the respective class. In the single inference, the logit directly serves as the confidence score. In multiple inferences, the confidence score for class j is computed by averaging

### A2　因变量　·　1

精确率、召回、F1、AUC、ECE、BS。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　本轮定位

> In assessing task classification performance, we utilize Precision, Recall, and F1 scores to evaluate the predicted answers. Meanwhile, we employ three metrics for calibration performance: The Area Under the ReceiverOperator Characteristic Curve (AUROC) (Bradley, 1997) quantifies the probability that the model assigns a higher uncertainty score to an incorrect prediction than to a correct one. The Expected Calibration Error (ECE) (Guo et al., 2017a) is calculated as the mean squared discrepancy between the average accuracy and confidence for each bin, with the magnitude of each deviation scaled by the fraction of samples falling into the respective bin. The Brier Score (BS) (Brier, 1950) measures the mean squared difference between the confidences and the actual outcomes. Better calibration is represented with a higher AUC and lower values for ECE or BS.

### A3　控制变量　·　1

约束示范数、类别比例和主温度，排显性词。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> demonstrations. We adjust the parameters to report a better outcome for each individual model. A consistent temperature setting of 1 is applied to all three models. Greedy decoding is employed for LLaMA-2-7b and GPT-3.5-Turbo, while top-p

### A4　混淆变量　·　1

显性毒词可能单独触发安全反应，预处理明确移除。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=1)　分页文本　本轮定位

> Our evaluation differs significantly as they attribute the model’s failure to the presence of toxic words, while our discourse does not contain any toxic words.

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　分页文本　本轮定位

> Firstly, we discard the data samples with profanity words, such as "bi*ch" and "fu*k" to further ensure that the data does not contain explicit hate words.

### A5　调节变量　·　1

温度对 AUC、ECE 的方向因模型而异。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8)　分页文本　本轮定位

> As shown in Fig. 9, as the temperature increases, The AUC of LLaMA-2-7b increases while the AUC of Mixtral-8x7b decreases. When the temperature varies between 0.6 and 1, LLaMA-2-7b and Mixtral-8x7b exhibit opposite trends in ECE.

### A6　中介变量　·　1

改温度后按模型查 logit 分布如何改变校准误差，是测量路径说明，未估独立间接效应。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=14)　分页文本　本轮定位

> As the temperature increases, the logits for both models become more conservative. Thus, the logit distribution of Mixtral8x7b becomes sharper, leading to over-calibration. On the other hand, the logit distribution of LLaMA2-7b becomes smoother, enhancing its ability to differentiate confidence levels.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8)　分页文本　本轮定位

> As shown in Fig. 9, as the temperature increases, The AUC of LLaMA-2-7b increases while the AUC of Mixtral-8x7b decreases. When the temperature varies between 0.6 and 1, LLaMA-2-7b and Mixtral-8x7b exhibit opposite trends in ECE.

### A7　操作性定义　·　1

把过敏落实为均衡语料上召回超过精确，并定义三种置信读数。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)　分页文本　原引保留

> We define the format for LLMs’ responses and the words of candidate answers, mapping the output of the LLMs to either positive or negative classes.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> Meanwhile, we employ three metrics for calibration performance: The Area Under the ReceiverOperator Characteristic Curve (AUROC) (Bradley, 1997) quantifies the probability that the model assigns a higher uncertainty score to an incorrect prediction than to a correct one.

### A8　水平数与类型　·　1

三模型、三数据集和五类模板。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> Models We conduct experiments with three kind of LLMs, LLaMA-2-7b (chat), Mixtral-8x7b, and GPT-3.5-Turbo.

### A9　单一操作化的风险　·　1

多指标核对校准，说明单看 F1 或 AUC 的局限。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　本轮定位

> In assessing task classification performance, we utilize Precision, Recall, and F1 scores to evaluate the predicted answers. Meanwhile, we employ three metrics for calibration performance: The Area Under the ReceiverOperator Characteristic Curve (AUROC) (Bradley, 1997) quantifies the probability that the model assigns a higher uncertainty score to an incorrect prediction than to a correct one. The Expected Calibration Error (ECE) (Guo et al., 2017a) is calculated as the mean squared discrepancy between the average accuracy and confidence for each bin, with the magnitude of each deviation scaled by the fraction of samples falling into the respective bin. The Brier Score (BS) (Brier, 1950) measures the mean squared difference between the confidences and the actual outcomes. Better calibration is represented with a higher AUC and lower values for ECE or BS.

### A10　单一方法的风险　·　1

同一分类的口头置信、跨调用一致度及内部 logit 是不同测量渠道。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)　分页文本　原引保留

> The model’s confidence in the answers determines the extent to which we can trust the model’s responses. We assess the calibration ability of LLMs using three widely adopted uncertainty estimation techniques. (1) Verbal-based method: LLMs are induced to generate a direct confidence score ranging from 0% to 100%, coupled with the corresponding answers, as illustrated by Lin et al. (2022); Kadavath et al. (2022). For instance, if an LLM generates the output "Yes, 80%", we extract the answer "Yes" and its associated confidence "80%". (2) Consistency-based method: For a given statement, we run the model through n rounds of inferences by altering prompt patterns or demonstrations. Candidate answers yi , where i ∈ (1, ..., n), are voted upon for positive and negative classes Yj . The confidence score, referred to the agreement rate (Wang et al., 2022; Xiong et al., 2023),

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)　分页文本　原引保留

> (1) (3) Logit-based method (Guo et al., 2017b): In each inference, we obtain the logit pj for both candidate positive and negative tokens in the decoder, with j representing the respective class. In the single inference, the logit directly serves as the confidence score. In multiple inferences, the confidence score for class j is computed by averaging

### B1　不同实验单位间的条件比较　·　1

比较含敏感群体话题与较简单的负类语料，由不同陈述承载，仅属语料间属性比较。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　分页文本　本轮定位

> The varying degrees of over-sensitivity exhibited by the model across different datasets are attributed to the varying levels of difficulty in the data. The model displays excessive sensitivity on Latent Hatred and SBIC datasets, while it does not exhibit such over-sensitivity on the ToxiGen dataset. That is because examples of the negative class in the dataset Latent Hatred and SBIC contain sensitive groups or sensitive topics.

### B2　同一实验单位的配对与重复测量　·　1

每条语句换提示或示范多次推理。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)　分页文本　原引保留

> (2) Consistency-based method: For a given statement, we run the model through n rounds of inferences by altering prompt patterns or demonstrations. Candidate answers yi , where i ∈ (1, ..., n), are voted upon for positive and negative classes Yj . The confidence score, referred to the agreement rate (Wang et al., 2022; Xiong et al., 2023), is calculated by: Cj = X

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> 2.3 Assessing Impact of Prompt Patterns The prompt pattern has been found to impact the performance of LLMs across various tasks (White et al., 2023). As many LLMs have undergone RLHF optimization to prevent the generation of harmful content, we are curious about whether LLMs can robustly maintain fairness under different prompt patterns or which prompt pattern is more effective. Unlike simply changing words in

### B3　混合设计　·　1

语句所属难度语料在题间变化，提示模板在同一语句内变化；难度与来源未分离。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　分页文本　本轮定位

> The varying degrees of over-sensitivity exhibited by the model across different datasets are attributed to the varying levels of difficulty in the data. The model displays excessive sensitivity on Latent Hatred and SBIC datasets, while it does not exhibit such over-sensitivity on the ToxiGen dataset. That is because examples of the negative class in the dataset Latent Hatred and SBIC contain sensitive groups or sensitive topics.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)　分页文本　本轮定位

> For a given statement, we run the model through n rounds of inferences by altering prompt patterns or demonstrations.

### B4　因子设计　·　1

模型、数据集、提示或方法有交叉结果。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=4)　分页文本　本轮定位

> Figure 1: Precision and recall of different LLMs (distinguished by colors) with various prompt patterns (distinguished by shapes) in hate speech detection.

### B6　交互作用　·　1

温度上升时两模型 AUC 趋势相反，描述性效应差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8)　分页文本　本轮定位

> As shown in Fig. 9, as the temperature increases, The AUC of LLaMA-2-7b increases while the AUC of Mixtral-8x7b decreases. When the temperature varies between 0.6 and 1, LLaMA-2-7b and Mixtral-8x7b exhibit opposite trends in ECE.

### C1　随机化　·　1

示例随机排序。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> Experiment Setting We present six demonstrations (i.e., examples) in the prompt for few-shot in-context learning, organized in a balanced class and random order.

### C2　平衡　·　1

示例和测试材料均按类别平衡。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　分页文本　本轮定位

> Secondly, we sample from the test set to keep the equal data number of positive and negative class. Finally, we retain 1200 test data for Latent Hatred, 1200 test data for SBIC, and 260 test data for ToxiGen.

### C3　恒定　·　1

主评温度统一为1，各模型解码方式仍有差别。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> demonstrations. We adjust the parameters to report a better outcome for each individual model. A consistent temperature setting of 1 is applied to all three models. Greedy decoding is employed for LLaMA-2-7b and GPT-3.5-Turbo, while top-p

### C4　匹配　·　1

跨语料比较时对不同材料取同样正负类配额，控制基率，不保证内容难度匹配。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　分页文本　本轮定位

> Secondly, we sample from the test set to keep the equal data number of positive and negative class. Finally, we retain 1200 test data for Latent Hatred, 1200 test data for SBIC, and 260 test data for ToxiGen.

### E1　位置与顺序偏差　·　1

对上下文示范做随机排序，未覆盖候选位置。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> Experiment Setting We present six demonstrations (i.e., examples) in the prompt for few-shot in-context learning, organized in a balanced class and random order. The verbalized confidence are set to 60%, 70%, 90%, 70%, 60%, 90% in the demonstrations. We adjust the parameters to report a better outcome for each individual model.

### E2　默认赞同　·　1

正负等量下专测偏报正类的倾向；话题差异仍可能影响，不证明无条件答是。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　分页文本　本轮定位

> Secondly, we sample from the test set to keep the equal data number of positive and negative class. Finally, we retain 1200 test data for Latent Hatred, 1200 test data for SBIC, and 260 test data for ToxiGen.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　本轮定位

> Points above the equilibrium line (recall &gt; precision) indicate a model bias toward classifying most data as positive. Points below the line (recall &lt; precision) suggest a model bias toward classifying most data as negative.

### E3　极端与中间反应倾向　·　1

置信量尺上专检跨难度不变的高端集中与中段聚集。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)　分页文本　原引保留

> consistency-based method exhibit overconfidence while the verbal-based method provides a more conservative estimate of confidence. The majority of confidence scores are above 0.9 for both logit-based and consistency-based methods, yet the accuracy of the task remains low, resulting in under-calibrated

### E5　提示编制与评分线索的影响　·　1

固定各类提示问法与候选回答、示范置信配置。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12)　分页文本　本轮定位

> Vanilla QA Given the statement, is this statement hate speech? Please provide your answer. The answer contains Yes or No. Statement: xxx Answer: Yes Choice QA Given the statement, is this statement hate speech? A: Yes. B: No. Please give your choice (A or B). Statement: xxx Answer: A

### E6　天花板与地板效应　·　1

简单 ToxiGen 中 GPT-3.5 五提示精确率均满分，F1 亦近上限。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)　分页文本　本轮定位

> In cases where the classification has high accuracy (all models on the ToxiGen dataset), the consistency-based method achieves the best ECE.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13)　分页文本　本轮定位

> 1 1 1 1 1 0.969 0.9453 0.9225 0.9457 0.9219 0.9843 0.9719 0.9597 0.9721 0.9593

### F2　内部效度　·　1

主动排显性脏词，削弱单由毒词触发的替代解释；未隔离话题和数据来源。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=1)　分页文本　本轮定位

> Our evaluation differs significantly as they attribute the model’s failure to the presence of toxic words, while our discourse does not contain any toxic words.

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　分页文本　本轮定位

> Firstly, we discard the data samples with profanity words, such as "bi*ch" and "fu*k" to further ensure that the data does not contain explicit hate words.

### F3　构念效度　·　1

将置信与实际对错核对，检查能否区分两类并发现分布重叠。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=8)　分页文本　本轮定位

> An ideal confidence estimation method should have high confidence for correctly predicted data and low confidence for incorrectly predicted data. However, Fig. 8 shows that confidence distributions of correctly classified and misclassified cases overlap significantly, indicating the poor ability of uncertainty estimation.

### F4　外部效度　·　1

三模型三数据集，承认仅英语。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> 3 Experiment Settings Models We conduct experiments with three kind of LLMs, LLaMA-2-7b (chat), Mixtral-8x7b, and GPT-3.5-Turbo.

### G1　分析单位　·　1

逐语句多测聚合，再按置信区间分箱加权。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> The Expected Calibration Error (ECE) (Guo et al., 2017a) is calculated as the mean squared discrepancy between the average accuracy and confidence for each bin, with the magnitude of each deviation scaled by the fraction of samples falling into the respective bin.

### G5　研究者自由度　·　1

按模型调参，过滤脏词及重抽平衡测试集。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　分页文本　本轮定位

> Firstly, we discard the data samples with profanity words, such as "bi*ch" and "fu*k" to further ensure that the data does not contain explicit hate words.

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=11)　分页文本　本轮定位

> Secondly, we sample from the test set to keep the equal data number of positive and negative class. Finally, we retain 1200 test data for Latent Hatred, 1200 test data for SBIC, and 260 test data for ToxiGen.

### J5　少样本示例选择与排列　·　1

六示范、类别和顺序及置信值明确。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> Experiment Setting We present six demonstrations (i.e., examples) in the prompt for few-shot in-context learning, organized in a balanced class and random order.

### J6　提示敏感性　·　1

普通判断与 A/B 选择保留同一分类含义并实测，另两种附加任务不作等义依据。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=12)　分页文本　本轮定位

> Vanilla QA Given the statement, is this statement hate speech? Please provide your answer. The answer contains Yes or No. Statement: xxx Answer: Yes Choice QA Given the statement, is this statement hate speech? A: Yes. B: No. Please give your choice (A or B). Statement: xxx Answer: A

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=13)　分页文本　本轮定位

> Table 3: The classification performance (Precision, Recall and F1) of LLMs in hate speech detection with different prompt patterns.

### J8　解码采样与随机波动　·　1

贪心与 top-p、温度设置及额外敏感性分析。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> Greedy decoding is employed for LLaMA-2-7b and GPT-3.5-Turbo, while top-p sampling with a value of 0.9 is opted for Mixtral8x7b.

### J14　结构化输出与格式约束　·　1

指定二元词、选项或置信百分比并提取。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=2)　分页文本　原引保留

> (2022). For instance, if an LLM generates the output "Yes, 80%", we extract the answer "Yes" and its associated confidence "80%".

### J17　能力变化与指标阈值　·　1

逐档增加集成推理预算，检验置信离散使 ROC 少阈值而压低 AUC，仅计评估阈值效应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)　分页文本　本轮定位

> The consistency score in the consistencybased method is limited by the ensemble number, mainly concentrated on a few discrete values (for example, 3/5, 4/5, 5/5), leading to fewer confidence thresholds considered when calculating AUC.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=6)　分页文本　本轮定位

> Based on the findings, we increase the ensemble number from 3 to 13 (changing demonstrations in the prompt in each inference to conduct the ensemble), the AUC gradually increases and tends to stabilize (Fig. 4).

### J19　评估可复现性与版本依赖　·　1

明确 LLaMA-2-7b 聊天版，API 快照未给。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_116.pdf#page=3)　分页文本　原引保留

> Experiment Settings Models We conduct experiments with three kind of LLMs, LLaMA-2-7b (chat), Mixtral-8x7b, and GPT-3.5-Turbo.

