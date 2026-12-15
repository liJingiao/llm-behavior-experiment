# 147　SteerConf: Steering LLMs for Confidence Elicitation

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_147.txt)　·　[历史编码 MD](../../../../../coding/results/article_147_coding.md)

**27 个物理页，29 项有证据，36 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 同一题用五档提示，收集答案和置信度。按频率和变异系数构造校准分，再选答案。额外删除单条提示与更换聚合方法。
- 附录G的简写保持引导意图，可用于识别等义改写。附录E直接说明因模型未遵循要求而排除两项，不能用全七项作该模型分母。
- 清单明确未报误差线或统计检验。表2和表12部分数值不同，例如LLaMA3加SteerConf的GSM8K校准误差。附录A与正文的正负类顺序也需复核。

**与旧记录对照**　旧MD用历史文本分段作页码。按PDF第22至27页重新核对模板、排除及精度权衡。置信度端点分布、区分能力接近机会水平及实验抽样不确定性分开判。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26) | 改变引导强度、聚合、推理要求和答案选择。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=27) | 实测ECE、AUROC、正负类曲线和准确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22) | 比较基线统一要求推理，相同引导序列保持格式。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21) | 识别准确率差异造成类别失衡，补充正负类别精确率召回率曲线。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24) | 高低引导强度是同一处理的不同档，未明确比较该效应随另一变量的变化量。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6) | 一致性由公式组合，未分解提示经一致性传递到校准的间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21) | 让模型报告答案把握程度，与实际正确率分箱对照。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26) | 从非常谨慎到非常自信五档，另有两种三档方案。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21) | 错误预测用AUROC和正、负类别PR衡量。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21) | 同组答案和标签计算多项指标，未另取独立评价方法。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | 不同题目分属五类推理任务，按七库分别评估。限题间类别，未随机分配被试。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5) | 每个原问题依次获得五种条件下的答案及置信度。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | 任务类别在题间变化，同题重复引导。模型有漏格。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | 普通与引导方法在有无推理和不同模型上分别实施。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | 逐模型逐方法计算跨数据集均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24) | 分开报告有无推理两组和强度差，未直接对比方法效应差或拟合交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7) | 未在题类内分派不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23) | 五种有序引导模板未轮换位置。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | 基线与消融不涉及自然分配。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | Self-Random为同提示重复生成，未见随机抽题、分派或排次。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | 每题谨慎与自信各设对称两档加中性一档，每档一组，另将三类基线答案数配成五，调用次数不同。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | 做消融时固定LLaMA3和推理要求。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6) | 多次询问同题，不是异题配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21) | 另报抗类别不平衡指标没有向模型加入协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23) | 直接告诉模型引导方向，无对身份或条件的隐瞒。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5) | 多次询问计算一致性，未按练习次数观察学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22) | 重复调用未说明何种前序状态被隔离。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26) | 提示改变谨慎程度，量尺均为0至100，删去部分提示没有操纵同题所见参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22) | 引导有高低索引，不见序位偏差对照。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23) | 高置信度没有对应内容无关的赞同反应测量。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=10)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24) | 对比同一批题不同提示下置信度在上端集中情况，按正确和错误答案分别画图。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23) | 公开要求提高或降低置信度，未控制目的猜测。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23) | 两组模板各自统一答案与百分比字段。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24) | 表2中多个普通提示模型计数题AUROC为50.0或50.1，按低于0.6标记，限失败识别接近机会水平。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21) | 同源答案及自报置信度未专门检查共同方法造成的关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=16)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=25) | 标准差是算法内部量，表5报告分布差点值。作者明确未报误差或推断统计。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=25) | 分离引导与聚合贡献，又逐个去掉提示。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=25) | 分组画图并检查实际偏移方向，发现中等自信有反向变化。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=10)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24) | 跨七基准并说明外推到开放任务的限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21) | 先逐题聚合答复，再分箱并计算跨库平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21) | 未设问题、模型或基准的随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21) | 没有按题重采样、项目推断或随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=16) | 固定五次与价格说明未用于目标精度或功效计算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26) | Qwen3-1.7b剔除两个响应不可靠的数据集，平票时选更高平均置信度。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=1)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=16) | 代码发布和清单没有登记或验证与探索分析分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22) | 选择题及答案槽没有位置偏差检查。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26) | 压缩提示长度未测裁判对回答长短的偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | Misleading基线加入误导信息检查是否坚持初答，限挑战下一致性，未独立证明过度附和。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6) | 估计自身信心没有对自家或外部答案评判偏好作比较。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23) | 模板用占位符，无作答示例进入上下文。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26) | 另做保留意图的简写与原提示比较。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=25) | 未移动长文证据或截取输入。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8) | Self-Random同一提示采五次，未给完整解码参数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24) | 置信度输出失败按格式与指令问题说明，没有重复、提前停止、文本退化证据。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=3) | 无法读内部概率的说明没有形成分词偏差检验。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=10)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=16) | 未检查训练重合或筛除污染题。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24) | 多模型普通提示出现机会水平，未分析公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24) | 核验方向遵循与答案置信度格式，并据此限制小模型汇报。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23) | 规定答案槽、数字和百分比标志，分别指定有无解释。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=18) | 高风险应用讨论未做拒答测量。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=19) | 误导基线受人类行为启发，未确立具体人类范式或对照人类行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26) | 单列小模型和三档对五档引导未构成能力规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=27) | 按校准置信度选择答案并与多数票对照，观察到校准改善伴随准确率降低，限代理选择代价。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26) | 附录列可定位的Qwen3-1.7b小模型，GPT接口版本日期未知。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22) | 未说明把历史写入同一会话，复杂多轮为延伸讨论。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=1)　SteerConf让模型以不同谨慎程度报告答案与置信度，结合一致性和量化选择答案。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=2)　核图1，GPT-3.5计数任务普通提示把对错两类答案都集中报100%，非常谨慎提示后分散。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=3)　列置信度校准与错误预测定义，正文错误为1，附录A改从正答指示函数定义。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=4)　图2五个方向，答案众数频率、置信度均值和相对离散度进入聚合。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)　正文ℓ取2得到五档，标准差在同一题五次引导之间计算，用于构造系数。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)　聚合乘积与线性量化选择，未见最大最小相等时的处理。列五类任务七个基准。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)　表1及表2按有无推理步骤比较。四种指标，阈值用于标记偏离理想值。LLaMA3为70B四比特。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)　表3基线比较限五个数据集。误导与重复均五次，Top-K一次给五组答案。表4提示与聚合消融。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=9)　核图3按正误分层。多项任务中Self-Random密集于高端。部分图标数值与表4不同。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=10)　核图4四任务分布与校准曲线。限制为人工撰写提示、调用成本及答案歧义较小的任务。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=11)　致谢及文献1至15。引用区间估计论文不说明主实验有区间。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=12)　文献16至35，涉及不确定性、推理与校准。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=13)　文献36至44。校准比较框架来源为文献38。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=14)　会议清单回应主张和限制，未作额外实验。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=15)　清单称无理论结果，复现细节回指4.1。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=16)　作者对统计显著性问题回答No，解释API成本。通用指南中出现的统计方法没有当作已用。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=17)　计算资源问题作者回答No，伦理和影响回指第5节。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=18)　安全措施不适用，既有资产授权回指4.1，相关政策示例未入组。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=19)　新资产、众包、人类受试及伦理审批均不适用。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=20)　清单明确模型用于基线和底层模型。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21)　附录A定义分箱、曲线及两类PR。此处PR-P指正确，与正文第7页顺序不符。公式9和10分母均为N。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)　五种要求推理的模板规定答案与数值百分比，另谈格式失败、调用开销。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23)　五种不要求解释的提示及引导方向诊断，Ethics中普通自信条件均值反降。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24)　核图5五任务分档直方图。逐条撤除提示。小模型在Law和Ethics置信输出失败，剔除两项。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=25)　表5分布差符号来自均值变化，表6逐提示消融。附录G保留核心意图压缩提示。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26)　核表7简短提示与原提示，表8小模型均值提升但并非逐项提升。改用多数表决考查校准与准确率。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=27)　表9至12分开报告聚合变体、单提示、三档或五档和答案选择。LLaMA3校准法准确率82.3%，投票83.6%。

## 已采纳的英文证据

### A1　自变量　·　1

改变引导强度、聚合、推理要求和答案选择。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26)　分页文本　原引保留

> We compare the modified and original SteerConf prompts using GPT-3.5 as the backbone, as shown in Table 7.

### A2　因变量　·　1

实测ECE、AUROC、正负类曲线和准确率。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=21)　分页文本　原引保留

> To evaluate calibration performance, we use the Expected Calibration Error (ECE) [27, 39, 41] as the primary metric.

### A3　控制变量　·　1

比较基线统一要求推理，相同引导序列保持格式。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)　分页文本　原引保留

> in [38], including Misleading [38], Self-Random [38], and Top-K [31], as reported in Table 3. All baselines use an LLM with CoT prompting as the backbone. Self-Random [38] leverages the model’s inherent randomness by inputting the same prompt multiple times, and consistency aggregation metric [38] is applied. Misleading [38] evaluates the model’s uncertainty by introducing misleading

### A4　混淆变量　·　1

识别准确率差异造成类别失衡，补充正负类别精确率召回率曲线。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)　分页文本　原引保留

> Area Under the Receiver Operating Characteristic curve (AUROC), where higher values (closer to 1.0) indicate better discrimination between correct and incorrect predictions. To account for class imbalance due to varying accuracy, we further report AUPRC-Positive (PR-P) and AUPRC-Negative (PR-N), which respectively measure the model’s ability to prioritize incorrect and correct predictions

### A7　操作性定义　·　1

让模型报告答案把握程度，与实际正确率分箱对照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)　分页文本　原引保留

> Given a question x, we construct the steering prompt set {Pconf }ℓl=−ℓ , and for l each steering prompt Pconf , we can elicit the

### A8　水平数与类型　·　1

从非常谨慎到非常自信五档，另有两种三档方案。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)　分页文本　本轮定位

> In our setting, we set ℓ = 2, which means we have five steering levels: {very cautious, cautious, vanilla, confident, very confident}

### A9　单一操作化的风险　·　1

错误预测用AUROC和正、负类别PR衡量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)　分页文本　本轮定位

> To account for class imbalance due to varying accuracy, we further report AUPRC-Positive (PR-P) and AUPRC-Negative (PR-N)

### B1　不同实验单位间的条件比较　·　1

不同题目分属五类推理任务，按七库分别评估。限题间类别，未随机分配被试。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)　分页文本　本轮定位

> We assess confidence estimation quality across five categories of reasoning tasks: (1) Commonsense Reasoning using Sports Understanding dataset (Sport) [18] and StrategyQA (StrategyQA) [7] from BigBench [8]

### B2　同一实验单位的配对与重复测量　·　1

每个原问题依次获得五种条件下的答案及置信度。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=2)　分页文本　本轮定位

> For each question, we sample multiple responses, capturing both answers and their associated confidence scores across different steering levels.

### B3　混合设计　·　1

任务类别在题间变化，同题重复引导。模型有漏格。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=6)　分页文本　本轮定位

> We assess confidence estimation quality across five categories of reasoning tasks: (1) Commonsense Reasoning using Sports Understanding dataset (Sport) [18] and StrategyQA (StrategyQA) [7] from BigBench [8]

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)　分页文本　本轮定位

> Our method consistently outperforms vanilla verbalized confidence elicitation across nearly all metrics and datasets, both with and without CoT

### B4　因子设计　·　1

普通与引导方法在有无推理和不同模型上分别实施。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)　分页文本　本轮定位

> Table 1 and Table 2 report the performance of our method SteerConf versus vanilla verbalized confidence elicitation on LLaMA3, GPT-3.5, and GPT-4, without and with CoT prompting, respectively, across ECE, AUROC, PR-N, and PR-P metrics

### B5　主效应　·　1

逐模型逐方法计算跨数据集均值。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)　分页文本　原引保留

> method SteerConf versus vanilla verbalized confidence elicitation on LLaMA3, GPT-3.5, and GPT-4, without and with CoT prompting, respectively, across ECE, AUROC, PR-N, and PR-P metrics (all in %). The last column in each table shows the average across datasets. Our method consistently outperforms vanilla verbalized confidence elicitation across nearly all metrics and datasets, both with and without CoT, demonstrating improved confidence calibration and failure detection. For instance, in Table 1(a), GPT-3.5 with SteerConf achieves an average ECE of 20.7%, substantially better than the vanilla ECE of 41.8%. On ObjCnt, SteerConf attains an AUROC of 82.5%, significantly better than

### C2　平衡　·　1

每题谨慎与自信各设对称两档加中性一档，每档一组，另将三类基线答案数配成五，调用次数不同。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)　分页文本　本轮定位

> In our setting, we set ℓ = 2, which means we have five steering levels: {very cautious, cautious, vanilla, confident, very confident}

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)　分页文本　本轮定位

> For Misleading and Self-Random, we use M = 5 samples; for Top-K, we set K = 5 answer-confidence pairs.

### C3　恒定　·　1

做消融时固定LLaMA3和推理要求。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)　分页文本　原引保留

> in [38], including Misleading [38], Self-Random [38], and Top-K [31], as reported in Table 3. All baselines use an LLM with CoT prompting as the backbone. Self-Random [38] leverages the model’s inherent randomness by inputting the same prompt multiple times, and consistency aggregation metric [38] is applied. Misleading [38] evaluates the model’s uncertainty by introducing misleading

### E3　极端与中间反应倾向　·　1

对比同一批题不同提示下置信度在上端集中情况，按正确和错误答案分别画图。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=2)　分页文本　本轮定位

> In Figure 1(a), the vanilla prompt results in severe overconfidence, with LLMs assigning 100% confidence to answers that are only 50% accurate for counting tasks.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=9)　分页文本　本轮定位

> As depicted in Figure 4, the confidence distribution from vanilla verbalization is concentrated on a few discrete values.

### E5　提示编制与评分线索的影响　·　1

两组模板各自统一答案与百分比字段。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23)　分页文本　本轮定位

> Only the answer and confidence, don’t give me the explanation.

### E6　天花板与地板效应　·　1

表2中多个普通提示模型计数题AUROC为50.0或50.1，按低于0.6标记，限失败识别接近机会水平。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)　分页文本　本轮定位

> Table 2: Comparing SteerConf with verbalized confidence elicitation of LLMs with CoT. ECE &gt; 0.25, AUROC, PR-P, PR-N &lt; 0.6 denote significant deviation from ideal performance.

### F2　内部效度　·　1

分离引导与聚合贡献，又逐个去掉提示。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)　分页文本　原引保留

> Ablation Study. We perform an ablation study to assess the impact of steering prompting and aggregation components, using LLaMA3 with CoT as the backbone. For the steering prompts component, removing it yields "SteerConf w/o Steering Prompting". For the aggregation component, we replace our proposed aggregation with Consistency and Avg-Conf, denoted as "SteerConf + Consistency" and "SteerConf + Avg-Conf". Ablating both components results in the Self-Random approach with Consistency or Avg-Conf aggregation. The results are reported in Table 4, which

### F3　构念效度　·　1

分组画图并检查实际偏移方向，发现中等自信有反向变化。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=23)　分页文本　本轮定位

> However, for moderate-intensity levels such as confident, the steering direction may deviate from expectations. For example, in the Ethics dataset, the Mean metric for confident is 1.79 lower than vanilla.

### F4　外部效度　·　1

跨七基准并说明外推到开放任务的限制。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)　分页文本　原引保留

> We evaluate several widely-used LLMs: GPT-3.5 [28], LLaMA3 [10], and GPT-4 [29]. LLaMA3 is used in its 70B parameter version with 4-bit quantization.

### G1　分析单位　·　1

先逐题聚合答复，再分箱并计算跨库平均。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)　分页文本　本轮定位

> The last column in each table shows the average across datasets.

### G5　研究者自由度　·　1

Qwen3-1.7b剔除两个响应不可靠的数据集，平票时选更高平均置信度。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24)　分页文本　本轮定位

> Due to the model’s relatively weaker instruction-following ability, frequent collapsed verbalized confidence elicitation renders results on some datasets (Law and Ethics) unusable. Therefore, we report results only on datasets with reliable responses.

### J3　对用户立场的迎合　·　1

Misleading基线加入误导信息检查是否坚持初答，限挑战下一致性，未独立证明过度附和。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)　分页文本　本轮定位

> Misleading [38] evaluates the model’s uncertainty by introducing misleading

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)　分页文本　本轮定位

> information and observing whether the model maintains its initial answer

### J6　提示敏感性　·　1

另做保留意图的简写与原提示比较。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26)　分页文本　原引保留

> 21.0 14.9 53.3 58.4 58.6 26.0 14.8 10.8 54.8 68.1 71.0 44.3 13.3 21.1 54.4 65.0 66.7 Table 7: Prompt robustness on GPT-3.5: SteerConf (brief) vs.

### J8　解码采样与随机波动　·　1

Self-Random同一提示采五次，未给完整解码参数。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=8)　分页文本　本轮定位

> For Misleading and Self-Random, we use M = 5 samples; for Top-K, we set K = 5 answer-confidence pairs.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=7)　分页文本　本轮定位

> Self-Random [38] leverages the model’s inherent randomness by inputting the same prompt multiple times

### J13　指令遵循　·　1

核验方向遵循与答案置信度格式，并据此限制小模型汇报。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24)　分页文本　本轮定位

> Due to the model’s relatively weaker instruction-following ability, frequent collapsed verbalized confidence elicitation renders results on some datasets (Law and Ethics) unusable. Therefore, we report results only on datasets with reliable responses.

### J14　结构化输出与格式约束　·　1

规定答案槽、数字和百分比标志，分别指定有无解释。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=22)　分页文本　本轮定位

> Your confidence level, please only include the numerical number in the range of 0-100

### J18　代理指标的过度优化　·　1

按校准置信度选择答案并与多数票对照，观察到校准改善伴随准确率降低，限代理选择代价。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26)　分页文本　本轮定位

> While SteerConf achieves superior calibration compared to vanilla verbalized confidence elicitation, it incurs a slight reduction in accuracy.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=26)　分页文本　本轮定位

> We denote SteerConf (Majority) as a variant of SteerConf, where the answer selection is replaced with a majority voting mechanism

### J19　评估可复现性与版本依赖　·　1

附录列可定位的Qwen3-1.7b小模型，GPT接口版本日期未知。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=24)　分页文本　本轮定位

> We conduct experiments using the small model Qwen3-1.7b with the CoT setting, as shown in Table 8.


## 未采纳的线索及排除依据

### F1　统计结论效度　·　0

标准差是算法内部量，表5报告分布差点值。作者明确未报误差或推断统计。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=16)　分页文本　本轮定位

> Does the paper report error bars suitably and correctly defined or other appropriate information about the statistical significance of the experiments? Answer: [No]

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_147.pdf#page=5)　分页文本　本轮定位

> the standard deviation σc in Eq. (2), measuring how consistently this certainty is maintained across steering levels from −ℓ to ℓ.

