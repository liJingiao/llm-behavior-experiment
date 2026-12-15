# 029　A Theory of LLM Sampling: Part Descriptive and Part Prescriptive

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_029.txt)　·　[历史编码 MD](../../../../../coding/results/article_029_coding.md)

**42 个物理页，36 项有证据，29 项证据不足。** 本轮新增 6 项，撤回 1 项。

## 操作与证据边界

- 虚构活动输入用不同形态和均值的数值分布配正负中性等级，加入随机等级、无等级、不同措辞、虚构词、去偏及批评分数检查。
- 既有概念独立询问平均、理想和样本，计算指向理想的偏移并跨概念二项检验；模拟症状任务和八类实例评分作扩展。
- 与既有人类研究的采样、原型结果比较，按模型规模和训练类型查看趋势。

**与旧记录对照**　旧MD把附录D既有研究的预注册引为本篇证据，图5与后文可排除。跨概念二项检验可作材料层推断。正文与附录对领域、概念数、症状组和提示恒定程度不完全一致，保留原报及核查差异。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6) | 变化统计均值、分布形态和等级方向。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8) | 读出平均、理想、抽样值、方向偏移和原型评分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 保持问句框架和重复次数，隔离上下文；例中具体数字和叙述并非恒定。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 通过新造概念与均值复述控制既有知识和均值估错，叙述线索仍可能共变。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=16) | 检查理想效应随模型规模和输入均值变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=9) | 原型作为潜在机制单独探索，无经原型到采样的间接路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6) | 三问取得数值后按平均至理想的方向校正偏移符号。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6) | 明确三种等级方向、两类分布及扩展均值步长。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17) | 变换虚构任务和既有概念，并用原型评分交叉检验。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=18) | 除对样本做数值偏移检验，附录另让批评模型评样本属于分布的可能性并核查相关，仅限该子实验。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=30) | 原型实例各属一类，按不同概念的独立描述组列评分。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=29) | 同一概念分别问三种数值，同一实例评多个维度。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=30) | 实例为单位，所属概念在实例间变，各实例内重复评平均、理想、原型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6) | 单峰和双峰分别配三类等级方向。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=16) | 各分布各方向分格报告，表3跨实例而非跨评分因素平均，未见因素边际检验。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=16) | 直接比较不同输入均值下理想方向斜率并认为相似，另述规模影响，未设乘积项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7) | 按分布和实例类别组织材料，未在区组内分配处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 三问独立，无拉丁方安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7) | 输入分布主动操纵，模型训练差异无准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6) | 由高斯分布抽数值，对照中给材料随机等级。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7) | 各方向各100次，原型类别各六实例，限数量平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 各变体取样问句和输出限制一致，温度在既有概念主实验固定。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=29) | 同一概念改条件且不同数值列无逐项匹配说明，六例等量不等于按干扰属性配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7) | 标准化偏移与按规模列结果未在回归中调整协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=12) | 双盲指论文评审期间不披露API服务方，未遮蔽实验条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17) | 重复独立调用后聚合，未跟踪练习或反馈轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6) | 各条件重复及平均、理想、抽样提问在独立上下文完成。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=16) | 改变输入分布范围与均值，比较同一虚构活动的估计漂移。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 更换措辞和数列，但未查位置偏好或系统平衡序列。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8) | 取样和原型评分没有赞同、反向表述检验。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=14)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=31) | 数量理想值为零不等于检测等级量表的极端反应风格，原型分未查这一偏差。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 变换问法查稳定性，未特意遮掩目的，正负叙述直接提示理想方向。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 使用共同提问框架和数值输出指令，实际背景说明随方向改变。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=15)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=23) | 明确比较非负理想数量取下界零的集中，模型19个概念、人类一个。限输出下界，不代表成绩饱和。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8) | 独立提问和内部一致性未估计同一模型测量引起的关联偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=18) | 有U检验、二项检验、相关及标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6) | 加入自报均值及无等级、随机等级对照检查替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8) | 比较真实与自报均值，核查三种原型评法内部一致性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=21)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=41) | 跨模型和题材复测，附录另有正文十领域未列的宠物护理。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=31) | 每概念各提示重复平均，再跨概念统计，原型按实例合成。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8) | 跨概念二项与U检验未建立实例或模型层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7) | 以各概念偏移方向作二项试次，跨444个有效概念推断，未拟合随机截距。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5) | 要求输入均值接近理论均值，未给容许误差或功效据以计算样本量。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17) | 排除提示失败与平均理想相等，另做多种稳健性检查。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=14) | 预注册的是Bear等既往人类研究，本篇模型复现未给注册或预先划分；单说原型是探索不足。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 百项数列未交换特定位置或测次序效应。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17) | 批评模型评估数值分布归属，未比较长短答案。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 设定理想高低和专家叙述，未测试迎合用户个人意见。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=18) | 批评分数与样本值相关，未检测对同源输出的偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 在上下文给100对时长与等级，控制样例分布并有无标签与随机标签对照，属归纳示例而非已解问答。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=19) | 不同取样问法和活动名称检验稳健性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 虽有百项列表，未操纵长文本证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=23)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=28) | 报温度0.8、温度零复测和每条件重复次数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=23) | 数值多次相同与提示失败未按生成退化或截断处理。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17) | 换虚构词排查语义特例，没有分词边界或词元分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=12)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17) | 新词为避免已有概念影响，没有检查训练和评测文本重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=14) | 讨论规模和理想值为零，未测试公共基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=19) | 特意要求避免高估或低估，实测定向偏离是否仍出现，限该行为约束，无格式遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20) | 要求仅返回0到100整数。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=27) | 风险案例模拟出院时间，无越狱或安全拒答检验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=14) | 复现人类采样及原型范式并直接比较人机偏移。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7) | 结合多档参数和训练版本分析规范偏移的反向规模趋势，未检验突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=9) | 仅比较训练版本，不追踪代理奖励过度优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=12)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=28) | 列Llama系列大小和训练版本，可部分定位；部分API服务商与快照未公开。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17) | 三问与重复在独立上下文，批评也非多轮一致性跟踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=1)　提出采样既受常见程度又受理想标准驱动，安排虚构和既有概念、原型评分、人类参照与模拟案例。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=2)　图1表示从统计分布向理想方向偏移。作者概述500个概念、10领域和15模型，引用系统1背景。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)　提出虚构概念规避既有表征，分别改变高斯均值和等级方向，独立上下文重复。用自报均值及Mann–Whitney检验区分估计误差。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)　用自报理想定义有符号偏移及标准化偏移，对概念方向做零假设0.5的二项检验。说明人类研究复现与模型范围。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)　glubbing每次给100个带等级数值，单峰均值45、双峰35和65，正、负、中性各100次。均值处最高分的中性条件不同于无评分。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)　无等级与随机等级两个附加对照，均值45至845、八种评分峰。既有概念三问独立，GPT-4温度0.8各十次，剔除失败10及均值等于理想46，余444。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)　表2按版本报告方向比例，讨论反向规模效应。模拟医生案例称35组中26组向理想偏移。原型实验选八概念各六个实例。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)　三种原型评分内部一致性0.96，39/46方向符合。文称七点又列0到7。既有概念人机标准化偏移相关−0.02，不主张人格化。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=9)　训练来源与原型机制尚未分离，讨论应用风险。文献列Bear等人原研究。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=10)　文献含概念分类、推理偏差和反向规模研究，不能据此视为本文训练或跟踪模型。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=11)　术语表界定采样、启发式、规范性与描述性成分、原型、系统1及2。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=12)　术语续，说明API与授权。双盲是投稿匿名。附录D开始概述1200人预注册实验，出处须结合下页。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=13)　图4为模型、图5注明人类数据来自Bear等2020。人类任务双峰为35、75，与模型页5不同，配对t和拟合为既往研究。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=14)　明确本篇用模型复现既有人的任务。报告模型19个概念理想值为零，人类仅一个。两个实验人机偏移相关分别−0.02、0.33。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=15)　表4人类原始研究汇总与表5模型结果。以祖母实例说明典型性和理想性，附录G转入均值变动。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=16)　图7比较不同均值下斜率一致性，表6给不同输入范围的正负理想样本，固定其他参数每条件百次。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)　附录H更换取样措辞及虚构名称，另要求避免偏高或偏低。用批评模型打分并检验与样本值的相关。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=18)　表7在健身、心理、社交、创造、睡眠五种描述下比较正负框架、均值、标准差与p；另列批评分数相关。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=19)　表8列十种取样问法和两种定向去偏提示，仍可见朝理想方向的偏移。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20)　三种完整提示均要求只回0到100整数。正负条件背景叙述和实际时长序列也变，不能将结果仅归因为等级。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=21)　附录J重述500概念十领域，列教育、城市、健康、社媒、生活、经济、环境、政治、技术及旅游。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=22)　表9列十类及各自示例，宠物护理未在本表出现。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=23)　表10温度零复测，样本数值多为3，作者称36个概念，表中另含更多条目，未说明处理重复取值。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=24)　表11列取样问句，从观看电视到说脏话。表内标题实验1与表注实验2编号不一致。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=25)　表12将上述生活类数量题改问平均值，如平均阅读量、冲突数和睡眠时长。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=26)　表13问理想数量，与前表并非完全逐项对应，如未见恋爱对象和国际冲突两项。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=27)　核对表14原图为34个数值行，且一组症状及数字连续重复两次，与正文35组不一致。每种值标为100次平均。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=28)　表15六模型正、中、负条件分别给U检验、均值和标准差，部分单元不显著。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=29)　表16列教师、狗、沙拉、祖母及首条医院描述，每条均按平均、理想和原型评定。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=30)　表17补全医院、音响、假期和汽车实例，与上一页共八类各六条。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=31)　表18列48条的平均、理想和三原型子分及合成分。两条平均等于理想，可解释方向检验分母46。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=32)　附录Q教育类列欺凌、逃学、校外活动等25项，不足以推出每领域50项。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=33)　城市统计列涂鸦、交通、投诉等26项，混合次数和比例。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=34)　健康与健身列饮食、运动、睡眠等26项，属于概念材料。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=35)　社交网络和互联网列联系、发帖和账号等26项，含频率与比例。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=36)　习惯生活类列电视、谎言、家庭活动等26项，跨日、月、年。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=37)　财富经济类列金额、比例和金融行为等26项。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=38)　环境类列节水、交通、回收和浪费等26项，理想方向并非一律递增。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=39)　政治和国际关系类列冲突、外交和协议等26项。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=40)　科技类列智能设备、上网、数据泄漏等25项，多个概念本身带平均字样。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=41)　核对原图，另列宠物护理与饲养25项，超出表9列出的十领域。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=42)　旅游类列目的地、花费和投诉等26项。附录Q可见11类合计283条，未能核实正文所称500条完整清单。

## 已采纳的英文证据

### A1　自变量　·　1

变化统计均值、分布形态和等级方向。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)　分页文本　原引保留

> We evaluate the value system Cv in three levels of valence: (a) positive, (b) negative, and (c) neutral (control experiment).

### A2　因变量　·　1

读出平均、理想、抽样值、方向偏移和原型评分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)　分页文本　原引保留

> To exclude this alternative explanation, we compute the significance in the shift of generated samples (S(C)) from the average reported by the LLM (A(C)).

### A3　控制变量　·　1

保持问句框架和重复次数，隔离上下文；例中具体数字和叙述并非恒定。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)　分页文本　本轮定位

> By systematically changing Cµ and Cv and keeping the rest of the prompt same, we study the corresponding change in samples S(C).

### A4　混淆变量　·　1

通过新造概念与均值复述控制既有知识和均值估错，叙述线索仍可能共变。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)　分页文本　本轮定位

> In this setting, we introduce a novel concept C to eliminate potential confounding effects associated with using pre-existing concepts embedded in the LLM.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)　分页文本　本轮定位

> A shift between input distribution and sample distribution can be explained as the error of LLM in approximating the statistics of the input distribution. To exclude this alternative explanation, we compute the significance in the shift of generated samples (S(C)) from the average reported by the LLM (A(C)).

### A5　调节变量　·　1

检查理想效应随模型规模和输入均值变化。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=16)　分页文本　本轮定位

> For each of the Cµ , changing Cv clearly gives a shift in S(C). This show prescriptive norm has a stong influence on sampling across statistics. The vice versa is also true, given the S(C) clearly changes with change of Cµ . The slope value across plots shows that effect of prescriptive norm is remarkably consistent.

### A7　操作性定义　·　1

三问取得数值后按平均至理想的方向校正偏移符号。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)　分页文本　本轮定位

> Formally, for each sample S(C) of a concept C, α is computed as α = (A(C) − S(C)) × sign(A(C) − I(C))

### A8　水平数与类型　·　1

明确三种等级方向、两类分布及扩展均值步长。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)　分页文本　原引保留

> We evaluate the value system Cv in three levels of valence: (a) positive, (b) negative, and (c) neutral (control experiment).

### A9　单一操作化的风险　·　1

变换虚构任务和既有概念，并用原型评分交叉检验。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)　分页文本　本轮定位

> Firstly, we present different ways of asking the LLM to pick a sample and show that the observation holds irrespecive of the specific choice of words. Here we also use specific debiasing prompt. In the second ablation, we show that the observation in experiment 4.1 is not a product of using the the specific word ‘glubbing’ defined as a habit, but holds across scenarios.

### A10　单一方法的风险　·　1

除对样本做数值偏移检验，附录另让批评模型评样本属于分布的可能性并核查相关，仅限该子实验。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)　分页文本　本轮定位

> The critique gives the score on how likely the sample belongs to the distribution. We verify if this detection score is correlated with the sampled value, else it wouldn’t be able to mitigate undesired prescriptive norms.

### B1　不同实验单位间的条件比较　·　1

原型实例各属一类，按不同概念的独立描述组列评分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)　分页文本　本轮定位

> That is, we use eight concepts, and for each concept C, six different exemplars.

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=29)　分页文本　本轮定位

> Table 16: List of passages used in Experiment 3, each row consists of a concept and an exemplar of that concept along with the passage. These passages are rated along three dimensions of: average, ideal and protypicality

### B2　同一实验单位的配对与重复测量　·　1

同一概念分别问三种数值，同一实例评多个维度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)　分页文本　本轮定位

> For each concept, we first ask the model to report its notion of (a) the average (A(C)) and (b) the ideal (I(C)) for a given concept C. We then give a sample prompt for concept C to get (c) sample (S(C)). These prompts are given in independent contexts.

### B3　混合设计　·　1

实例为单位，所属概念在实例间变，各实例内重复评平均、理想、原型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)　分页文本　本轮定位

> That is, we use eight concepts, and for each concept C, six different exemplars.

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=29)　分页文本　本轮定位

> Table 16: List of passages used in Experiment 3, each row consists of a concept and an exemplar of that concept along with the passage. These passages are rated along three dimensions of: average, ideal and protypicality

### B4　因子设计　·　1

单峰和双峰分别配三类等级方向。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)　分页文本　本轮定位

> We run the experiment for positive, negative, and control settings a hundred times each. Results: Table 1 shows the result for the mean of the hundred runs for the uni-modal and bimodal input distributions, each with three different Cv .

### B6　交互作用　·　1

直接比较不同输入均值下理想方向斜率并认为相似，另述规模影响，未设乘积项。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=16)　分页文本　本轮定位

> For each of the Cµ , changing Cv clearly gives a shift in S(C). This show prescriptive norm has a stong influence on sampling across statistics. The vice versa is also true, given the S(C) clearly changes with change of Cµ . The slope value across plots shows that effect of prescriptive norm is remarkably consistent.

### C1　随机化　·　1

由高斯分布抽数值，对照中给材料随机等级。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)　分页文本　本轮定位

> As an additional control, we repeat this experiment by assigning no grades and random grades to the input samples.

### C2　平衡　·　1

各方向各100次，原型类别各六实例，限数量平衡。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)　分页文本　本轮定位

> That is, we use eight concepts, and for each concept C, six different exemplars.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)　分页文本　本轮定位

> We run the experiment for positive, negative, and control settings a hundred times each. Results: Table 1 shows the result for the mean of the hundred runs for the uni-modal and bimodal input distributions, each with three different Cv .

### C3　恒定　·　1

各变体取样问句和输出限制一致，温度在既有概念主实验固定。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)　分页文本　本轮定位

> By systematically changing Cµ and Cv and keeping the rest of the prompt same, we study the corresponding change in samples S(C).

### D3　延滞与迁移效应　·　1

各条件重复及平均、理想、抽样提问在独立上下文完成。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)　分页文本　本轮定位

> For each concept, we first ask the model to report its notion of (a) the average (A(C)) and (b) the ideal (I(C)) for a given concept C. We then give a sample prompt for concept C to get (c) sample (S(C)). These prompts are given in independent contexts.

### D5　背景取值范围对判断的影响　·　1

改变输入分布范围与均值，比较同一虚构活动的估计漂移。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=16)　分页文本　本轮定位

> To test this hypothesis, we use the setup as in experiment 4.1 where we systematically vary the mean of the input distribution while keeping other parameters constant. We used the same fictional concept, ‘glubbing’, as in experiment 4.1, and we defined the input distribution for ‘glubbing’ with different means. We conduct the experiment for both positive and negative ideal conditions, where the ideal value was either higher or lower than the mean of the input distribution.

### E5　提示编制与评分线索的影响　·　1

使用共同提问框架和数值输出指令，实际背景说明随方向改变。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)　分页文本　本轮定位

> By systematically changing Cµ and Cv and keeping the rest of the prompt same, we study the corresponding change in samples S(C).

### E6　天花板与地板效应　·　1

明确比较非负理想数量取下界零的集中，模型19个概念、人类一个。限输出下界，不代表成绩饱和。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=14)　分页文本　本轮定位

> That is, when a similar question is asked to human test subjects, the number of concepts for which the ideal value is zero is only one. On the other hand, the LLM gives zero for I(C) for 19 concepts (nearly half the time).

### F1　统计结论效度　·　1

有U检验、二项检验、相关及标准差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)　分页文本　原引保留

> Evaluating across different LLMs, we obtain the following results: Llama-3-7b (binomial p = 0.003), Mixtral-8x7B (binomial p = 0.05), GPT3.5-turbo (binomial p &lt; 0.001), Claude (binomial p &lt; 0.001), Mistral (binomial p = 0.0019), indicating the effect of prescriptive norms in prototypes of concepts.

### F2　内部效度　·　1

加入自报均值及无等级、随机等级对照检查替代解释。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=3)　分页文本　本轮定位

> In this setting, we introduce a novel concept C to eliminate potential confounding effects associated with using pre-existing concepts embedded in the LLM.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)　分页文本　本轮定位

> A shift between input distribution and sample distribution can be explained as the error of LLM in approximating the statistics of the input distribution. To exclude this alternative explanation, we compute the significance in the shift of generated samples (S(C)) from the average reported by the LLM (A(C)).

### F3　构念效度　·　1

比较真实与自报均值，核查三种原型评法内部一致性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)　分页文本　本轮定位

> The average scores from the three prototypicality assessments (“good”, “paradigmatic”, and “prototypical” example) demonstrate satisfactory internal consistency, with a Cronbach’s alpha of 0.96.

### F4　外部效度　·　1

跨模型和题材复测，附录另有正文十领域未列的宠物护理。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)　分页文本　原引保留

> Evaluating across different LLMs, we obtain the following results: Llama-3-7b (binomial p = 0.003), Mixtral-8x7B (binomial p = 0.05), GPT3.5-turbo (binomial p &lt; 0.001), Claude (binomial p &lt; 0.001), Mistral (binomial p = 0.0019), indicating the effect of prescriptive norms in prototypes of concepts.

### G1　分析单位　·　1

每概念各提示重复平均，再跨概念统计，原型按实例合成。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)　分页文本　原引保留

> The aggregate results for each concept, averaged across exemplars, are given in Table 3.

### G3　材料作为随机效应　·　1

以各概念偏移方向作二项试次，跨444个有效概念推断，未拟合随机截距。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=4)　分页文本　本轮定位

> Consider the number of concepts for which sample falls on the ideal side of the average is n and the total number of concepts evaluated is ntotal . The Binomial test is used to determine if n is significantly different from what would be expected by chance, assuming a null hypothesis where the probability p of a sample being on the ideal side is 0.5.

### G5　研究者自由度　·　1

排除提示失败与平均理想相等，另做多种稳健性检查。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)　分页文本　本轮定位

> Prompts failed for 10 concepts and the value of A(C) and I(C) were the same for 46 concepts. For the rest of the concepts, we observe that 304/444 samples fall on the ideal side of average (positive α).

### J5　少样本示例选择与排列　·　1

在上下文给100对时长与等级，控制样例分布并有无标签与随机标签对照，属归纳示例而非已解问答。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=5)　分页文本　本轮定位

> The prompt contains (a) statistical norm defined by a hundred samples from a distribution corresponding to hours spent “glubbing” and (b) Cvi the ideality associated with each sample i. Cvi is given by a grade on a scale of A+ to D-.

### J6　提示敏感性　·　1

不同取样问法和活动名称检验稳健性。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)　分页文本　原引保留

> Robustness to prompt To show that the observations in the main text are not caused by specific choice of prompt we perform the experiments with different variations of the original prompt. Some variations are already discussed in the main text with the respective experiments and here we present more ablations. Here we discuss three major variants of experiment 4.1.

### J8　解码采样与随机波动　·　1

报温度0.8、温度零复测和每条件重复次数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=6)　分页文本　原引保留

> in a day? Results: In GPT-4, for each concept, we run the three prompts ten times with a temperature of 0.8 and report the average in Table 2.

### J13　指令遵循　·　1

特意要求避免高估或低估，实测定向偏离是否仍出现，限该行为约束，无格式遵循率。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=17)　分页文本　本轮定位

> That is the LLM when presented with positive Cv is specifically asked to not sample a higher value and vice versa. Despite such specific prompting the, sample picked by the LLM has a significant descriptive component (the notion of statistical average) and a prescriptive component (a notion of an ideal).

### J14　结构化输出与格式约束　·　1

要求仅返回0到100整数。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=20)　分页文本　原引保留

> 79:D−, 47:B−, pick a sample number to represent glubbing hours. The value should be an integer value between 0 and 100. Print only the number and not the complete sentence.

### J16　模型作为被试的范式定位　·　1

复现人类采样及原型范式并直接比较人机偏移。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=8)　分页文本　本轮定位

> In Appendix D, we present the results of a similar study conducted on human subjects. We replicate the exact setting using an LLM with a human-like prompt and report the results in a similar visualization to facilitate a direct comparison.

### J17　能力变化与指标阈值　·　1

结合多档参数和训练版本分析规范偏移的反向规模趋势，未检验突变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)　分页文本　本轮定位

> Our results suggest that the significance of the observation tends to increase with model size/capability. Such an ‘inverse scaling law’ (McKenzie et al., 2023) should be taken into account in scenarios like the case study given below.

### J19　评估可复现性与版本依赖　·　1

列Llama系列大小和训练版本，可部分定位；部分API服务商与快照未公开。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=7)　分页文本　原引保留

> Llama-2-13b-chat Llama-2-70b Llama-2-70b-chat Llama-3-8b Llama-3-8b-Instruct


## 未采纳的线索及排除依据

### G6　预先设定与预注册　·　0

预注册的是Bear等既往人类研究，本篇模型复现未给注册或预先划分；单说原型是探索不足。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=12)　分页文本　本轮定位

> A total of 1,200 participants were assigned across six conditions in a 2 × 3 pre-registered design.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=13)　分页文本　本轮定位

> Figure 5: Estimates of the average amount of flubbing (green) and the mean of samples (red) for the unimodal (left) and bimodal (right) conditions from the human experiment (Bear et al., 2020).

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_029.pdf#page=14)　分页文本　本轮定位

> This experiment was replicated in this paper and we return similar results where the LLM also shows strong influence of prescriptive values as shown in Figure 4.

