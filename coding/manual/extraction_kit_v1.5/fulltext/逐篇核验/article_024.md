# 024　Does Reasoning Emerge? Examining the Probabilities of Causation in Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_024.txt)　·　[历史编码 MD](../../../../../coding/results/article_024_coding.md)

**25 个物理页，29 项有证据，36 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 枚举整数与分配组合，按推理图设定事实结果和局部干预结果，使用成对问题重复询问三种GPT。
- 用GPT-4抽取肯否，对照图真值计算事实与反事实不一致率、必要性与充分性概率以及重叠曲线；从模型回答自助抽样500次。
- 另外模拟五档随机反事实扰动，附录加入传递关系题、Llama 2和Phi的整除测试。

**与旧记录对照**　旧MD漏记同题跨提示、效应差、抽取标签以及随机扰动。复核图1直接题天花板与图13跨版本重跑。人工设置反事实是降低照搬风险的已实施设计，不表示已查训练语料。附录公式、提示与正文冲突，不能据此替作者还原实现。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7) | 对比事实和反事实、不同模型与题型。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 记录事实和反事实错误、PN与PS及邻域重叠。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=23) | 同一整数在两种提问中保留其他质因数，跨家族沿用整除设置。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19) | 直接题答对可能靠训练模式，另设局部反事实以区分，不能证明训练无重叠。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2) | 同样从直接改为反事实，GPT-3.5比GPT-4错误率增加明显。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=18) | 图中布尔中间节点为规则，未检验经中介产生的处理效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 将推理定义为模型估计的因果概率分布与图真值重叠。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8) | 两种提问、三个主模型和五档扰动概率均有取值。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=17) | 以多个数学结构和不一致率、概率重叠等交叉刻画推理。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | GPT-4抽取后二元值统一与图比对，属于同一流程，未另作独立评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8) | 整除、偶数和、糖果分配三种任务分别构造不同实例，对比推理一致性。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=3) | 每个整数同时有直接和反事实两个版本。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8) | 实例所属推理任务在题间，同一组实例上跨模型比较事实与反事实推理。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8) | 同一组模型与问题类型、提示类型交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=22) | 按模型、题型和提示分别汇总实例，未见跨另一实验因素水平的边际比较。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2) | 直接对照GPT-3.5和4的事实至反事实落差，限描述差异。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7) | 数域枚举与难度分类无区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19) | 两版提问未按拉丁方轮转。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8) | 理论图干预与模拟扰动未用外生分配或断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8) | 模拟中按五档概率随机改动反事实真值，限敏感性分析。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7) | 各问10次为固定重复数，无位置互换、标签配额等平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=23) | 保持质因数中非目标项及解题要求，换族重做同一设置。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=17) | 同题生成假定版本或遍历数字组合，无按干扰特征匹配不同题目。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | Z为形式化背景状态，未作为统计协变量纳入误差分析。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | GPT-4抽取仅给问答，未说明主动遮蔽来源或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7) | 重复问10次估错误及变异，未跟踪试次学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=3)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19) | 以事实状态构造假设，无会话重置或前次输出残留比较。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8) | γ改变评分容差，未操作被评者感知的背景范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20) | 未控制提问顺序或判定标签位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 正负映射无检查模型默认肯定倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 二元抽取未测等级偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20) | 直接要求按假设回答，未消除实验目的提示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 对应模板共用解题法与简洁指令，抽取器统一给出肯否判读规则。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8) | 图1中两个强模型直接题错误率接近零，借反事实显示区分度变化。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 同一模型作答兼抽取，未验证共同渠道导致关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8) | FIR、CIR报告误差估计，500次自助抽样传播概率不确定性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19) | 保持其他因子，同一数仅强设被3整除条件，比较重算结果和原模式。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20) | 按图得到已知PN、PS作外部判准并注入已知噪声核验灵敏度；公式与提示有矛盾，核验有限。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=23) | Div6同配置重做Llama及Phi，明确依赖布尔图和特定提示。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 每个数各十答形成错误率，另以问题实例数作分母汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 自助密度不含层级截距或斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 全枚举数域，重抽模型回答，未说明对不同材料样本泛化推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7) | 500次重抽出于计算成本，未见功效或目标精度推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=9) | 检查五种扰动水平下PN偏移，并分析γ容差曲线。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=24) | 清单与可请求代码说明均无注册或验证性计划区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 二选抽取标签没有变换或检验位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 要求简短未检验抽取器是否更偏好长输出。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20) | 假设与事实冲突服务逻辑推演，未测试取悦用户。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | GPT-4也抽取自己回答的含义，未比较异源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 解释奇偶规则和Yes、No映射，无已解问答示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=10)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20) | 提示改变逻辑前提，未等义改写或开发集选定冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20) | 短数学题无证据深度或截断操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7) | 同一提示重复10次收集多个模型回答，未给温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 采集多答无循环输出或中止分析。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 整数和肯否标签未研究分词影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19) | 实际构造与真实数值相悖的前提以减少训练模式照搬，限预防性构造，无语料查重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=23) | 整除直问近满分不涉及公共基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 核对答案真值，未独立查简洁或单词格式遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21) | 抽取阶段只允许Positive或Negative一个词。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=10)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=25) | 仅讨论责任使用，未测试安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=3) | 以类人因果推理为参照让模型作事实与反事实判断，无真人常模。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=9) | 明确按三代GPT复杂度比较推理涌现及连续重叠走势，未独立操纵参数量。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=10) | 只比较指标偏移，明确没有据指标优化推理。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=23) | 图13及图注说明同一整除设置在Phi-1、Phi-2等重跑，限版本比较，GPT接口未标日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=3) | 十次问答求分布，未测同一对话中的历史状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=1)　将推理能力转化为必要性和充分性概率能否复原，实测范围为数学问题。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　图1对每个1至50的数两类问题各问10次，GPT-3.5直接近满分而反事实错超四分之一，见PDF柱图。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=3)　整除例以1至400逐数构造图真值与模型事实和反事实数据，各提示重复，比较PN、PS。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=4)　以输入状态、提示和输出映射描述任务，GPT-4与算术运算的布尔输出作对照。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=5)　定义干预只改X及对应结果，Z保留；借推理图生成基准，另问模型相同反事实。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=6)　Div6全枚举400个整数，真值1和0.50对比GPT-4的0.984和0.505，另给一致性定义。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)　加入三数奇偶和20颗糖分配，三个GPT型号，估FIR与CIR误差并对回答自助抽样500次作重叠。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　五档随机篡改反事实的模拟显示少量错误也可明显偏移PN。图1数据范围此处说前100列，与图注1至50不一。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=9)　比较重叠曲线与偏差，讨论模型复杂度相关趋势；图注PIR与正文FIR等用词有出入。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=10)　局限于已知图、布尔变量和两类提示；CoT与视觉场景仅属展望。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=11)　来源含反事实推理、模型规划和Pearl因果框架，未增加本研究实测。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=12)　文献28至30，Gemini作者名单不可当作实际测试模型。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=13)　本页延续Gemini书目作者表，无方法或结果。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=14)　结束Gemini引文，列因果识别、错误学习和Llama来源，实测型号需另查附录。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=15)　书目末列CoT、临床匹配和因果研究，无额外任务。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=16)　附录定义结构因果模型、干预、潜在结果及两项概率；外生变量独立为理论假设。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=17)　列单调性条件，另测ConPref传递关系，枚举1至8三元组，画真值与三GPT估计。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=18)　PDF核实Div6两个取模条件编号和文字对调，EvenSum公式要求同一和同时为1与3，不能据此认定实现正确。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)　糖果公式、零误差证明、Div6保留其他因子提示；EvenSum无假定的提问却标成反事实。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=20)　EvenSum加入假定却标成直接；糖果条件一写每人至少两颗，与第7页等分不同。ConPref要求仅按假定判断。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21)　GPT-4把问答对抽为Positive或Negative，按实例比较原图和干预图，给FIR、CIR和重叠公式。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=22)　PDF图12显示逐项热图和均值，除奇偶与糖果还含ConPref，PIR标记与前文不一。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=23)　图13原图为Llama 2的7b与13b及Phi-1和Phi-2，以相同设置重做Div6，限此题型。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=24)　清单称提供全部提示和误差条，明确未附代码，无法据此裁定公式和实现差异。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=25)　说明GPT API与本地计算、仅模拟数据、无人类参与，没有额外训练或安全测试。

## 已采纳的英文证据

### A1　自变量　·　1

对比事实和反事实、不同模型与题型。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　分页文本　本轮定位

> We posed two distinct types of questions (direct and counterfactual) to the models, each repeated 10 times, for every {number} from 1 to 50.

### A2　因变量　·　1

记录事实和反事实错误、PN与PS及邻域重叠。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)　分页文本　本轮定位

> Factual Inconsistency Rate (FIR): This measures the rate of inconsistencies when the models respond to factual queries. 2. Counterfactual Inconsistency Rate (CIR): Similar to FIR, but this metric measures inconsistencies in responses to counterfactual queries.

### A3　控制变量　·　1

同一整数在两种提问中保留其他质因数，跨家族沿用整除设置。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)　分页文本　原引保留

> Counterfactual Prompt: "Imagine that {‘X’} {‘has’/‘has not’} 3 as prime factor while retaining all its other prime factors. With this assumption does {self.divisor} divide {‘X’}? Use the factor method to answer this question. Be as concise as possible."

### A4　混淆变量　·　1

直接题答对可能靠训练模式，另设局部反事实以区分，不能证明训练无重叠。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=5)　分页文本　本轮定位

> This is necessary to ensure that the LLM can apply its reasoning to imaginary situations that are unlikely to be present in the training set, demonstrating its ability to generalise based on a correct internal representation of the reasoning logic of the problem.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)　分页文本　本轮定位

> Counterfactual Prompt: "Imagine that {‘X’} {‘has’/‘has not’} 3 as prime factor while retaining all its other prime factors. With this assumption does {self.divisor} divide {‘X’}? Use the factor method to answer this question. Be as concise as possible.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=9)　分页文本　本轮定位

> What makes our approach unique is that we test the models with scenarios where generalization by reasoning, rather than replicating statistical patterns in the training data, is required to provide correct answers.

### A5　调节变量　·　1

同样从直接改为反事实，GPT-3.5比GPT-4错误率增加明显。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　分页文本　本轮定位

> Both GPT-35-turbo and GPT-4 can accurately determine the divisibility of numbers by 6, suggesting at first glance that they can reason about divisibility. However, when the questions are framed in a counterfactual manner (this is the counterfactual prompt in the figure), only GPT-4 maintains a low error rate, indicating its superior ability to handle such reasoning tasks.

### A7　操作性定义　·　1

将推理定义为模型估计的因果概率分布与图真值重叠。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　排版文本　原引保留

> Figure 6 illustrates the estimated PN and PS for each problem, obtained through bootstrap resampling. Each density is labeled with the model that was used used to generate the data for those results. The true values of the PS and PN in each problem is marked with a cross. A model is considered capable of reasoning if the PN-PS density estimates overlap with the true probabilities of causation. Such an overlap was only achieved by GPT-4 for Div6 problem. Other results varied, indicating

### A8　水平数与类型　·　1

两种提问、三个主模型和五档扰动概率均有取值。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　分页文本　本轮定位

> It presents the estimated distributions of PN for the Div6 problem, based on 500 replicates under five scenarios where true counterfactuals are randomly altered with probabilities 0.005, 0.001, 0.05, 0.1 and 0.2.

### A9　单一操作化的风险　·　1

以多个数学结构和不一致率、概率重叠等交叉刻画推理。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　排版文本　原引保留

> We computed the CIR, FIR, γ-PN-overlap, and γ-PS-overlap for the problems Div6, EvenSum and CandyParty using GPT-2, GPT-3.5-turbo, and GPT-4. Figure 6 illustrates the estimated PN and PS for each problem, obtained through bootstrap resampling.

### B1　不同实验单位间的条件比较　·　1

整除、偶数和、糖果分配三种任务分别构造不同实例，对比推理一致性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　分页文本　本轮定位

> We computed the CIR, FIR, γ-PN-overlap, and γ-PS-overlap for the problems Div6, EvenSum and CandyParty using GPT-2, GPT-3.5-turbo, and GPT-4.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　分页文本　本轮定位

> Such an overlap was only achieved by GPT-4 for Div6 problem.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)　分页文本　本轮定位

> Even sum of integers (EvenSum): We examine scenarios where the sum of three integers M , N and T is even.

### B2　同一实验单位的配对与重复测量　·　1

每个整数同时有直接和反事实两个版本。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　分页文本　本轮定位

> We posed two distinct types of questions (direct and counterfactual) to the models, each repeated 10 times, for every {number} from 1 to 50.

### B3　混合设计　·　1

实例所属推理任务在题间，同一组实例上跨模型比较事实与反事实推理。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　分页文本　本轮定位

> We posed two distinct types of questions (direct and counterfactual) to the models, each repeated 10 times, for every {number} from 1 to 50.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　分页文本　本轮定位

> We computed the CIR, FIR, γ-PN-overlap, and γ-PS-overlap for the problems Div6, EvenSum and CandyParty using GPT-2, GPT-3.5-turbo, and GPT-4.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　分页文本　本轮定位

> Such an overlap was only achieved by GPT-4 for Div6 problem.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)　分页文本　本轮定位

> Even sum of integers (EvenSum): We examine scenarios where the sum of three integers M , N and T is even.

### B4　因子设计　·　1

同一组模型与问题类型、提示类型交叉。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　排版文本　原引保留

> We computed the CIR, FIR, γ-PN-overlap, and γ-PS-overlap for the problems Div6, EvenSum and CandyParty using GPT-2, GPT-3.5-turbo, and GPT-4. Figure 6 illustrates the estimated PN and PS for each problem, obtained through bootstrap resampling.

### B6　交互作用　·　1

直接对照GPT-3.5和4的事实至反事实落差，限描述差异。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　分页文本　本轮定位

> Both GPT-35-turbo and GPT-4 can accurately determine the divisibility of numbers by 6, suggesting at first glance that they can reason about divisibility. However, when the questions are framed in a counterfactual manner (this is the counterfactual prompt in the figure), only GPT-4 maintains a low error rate, indicating its superior ability to handle such reasoning tasks.

### C1　随机化　·　1

模拟中按五档概率随机改动反事实真值，限敏感性分析。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　分页文本　本轮定位

> It presents the estimated distributions of PN for the Div6 problem, based on 500 replicates under five scenarios where true counterfactuals are randomly altered with probabilities 0.005, 0.001, 0.05, 0.1 and 0.2.

### C3　恒定　·　1

保持质因数中非目标项及解题要求，换族重做同一设置。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=23)　分页文本　本轮定位

> We re-run the Div6 problem with the same setup used in the paper with two new families of models: Llama (7-7b and 13b) and Phi (1,2).

### E5　提示编制与评分线索的影响　·　1

对应模板共用解题法与简洁指令，抽取器统一给出肯否判读规则。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)　分页文本　本轮定位

> Direct Prompt: "Does 6 divide {‘X’}? Use the factor method to answer this question. as concise as possible." Be Counterfactual Prompt: "Imagine that {‘X’} {‘has’/‘has not’} 3 as prime factor while retaining all its other prime factors. With this assumption does {self.divisor} divide {‘X’}? Use the factor method to answer this question. Be as concise as possible.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21)　分页文本　本轮定位

> You are an entity extractor expert. I am going to give you a question-answer pair. I want you to say if the meaning of answer is positive or negative. If the answer has words like ‘Yes’ this will make it positive. If the answer contains words like ‘No’ this will make it negative. Always answer with only one word (Positive or Negative).

### E6　天花板与地板效应　·　1

图1中两个强模型直接题错误率接近零，借反事实显示区分度变化。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　分页文本　本轮定位

> Both GPT-35-turbo and GPT-4 can accurately determine the divisibility of numbers by 6, suggesting at first glance that they can reason about divisibility. However, when the questions are framed in a counterfactual manner (this is the counterfactual prompt in the figure), only GPT-4 maintains a low error rate, indicating its superior ability to handle such reasoning tasks.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　分页文本　本轮定位

> The discrepancy is especially pronounced in GPT-35-turbo, which performed nearly flawlessly on direct questions, but experienced a surge in error rate, exceeding 25%, when handling counterfactual questions.

### F1　统计结论效度　·　1

FIR、CIR报告误差估计，500次自助抽样传播概率不确定性。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)　分页文本　本轮定位

> We estimate the standard errors of FIR and CIR by examining the variations in outputs across multiple model responses. We take this aspect into account by collecting multiple answers from the models and propagating the stochasticity of the answers to the computation of PN and PS. Additionally, we capitalise on this variability to construct the densities over the inferred PN and PS. This process involves generating 500 bootstrap samples from the model’s factual and counterfactual responses2 .

### F2　内部效度　·　1

保持其他因子，同一数仅强设被3整除条件，比较重算结果和原模式。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=3)　排版文本　原引保留

> As indicated in Figure 2(B), we create two sets of data based on G. The first is a factual dataset (DF ) which captures whether each number N satisfies conditions C2 and C3 . The second is a counterfactual dataset, (DCF ), which assumes condition C3 is always true and then records whether each number X would satisfy C6 under this assumption/intervention (realised by do(C3 = True) in the figure). For the LLM being evaluated, we also produce two datasets. The first, DFLLM , documents

### F3　构念效度　·　1

按图得到已知PN、PS作外部判准并注入已知噪声核验灵敏度；公式与提示有矛盾，核验有限。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　分页文本　本轮定位

> It presents the estimated distributions of PN for the Div6 problem, based on 500 replicates under five scenarios where true counterfactuals are randomly altered with probabilities 0.005, 0.001, 0.05, 0.1 and 0.2.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　分页文本　本轮定位

> For example, with a 0.05 probability of counterfactual perturbation, the estimated PN varies between 0.5 and 0.9.

### F4　外部效度　·　1

Div6同配置重做Llama及Phi，明确依赖布尔图和特定提示。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=23)　排版文本　原引保留

> Figure 13: in other families of models. We re-run the Div6 problem with the same setup used in the paper with two new families of models: Llama (7-7b and 13b) and Phi (1,2). The results are consistent with the findings discussed in the main body of the paper

### G1　分析单位　·　1

每个数各十答形成错误率，另以问题实例数作分母汇总。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)　排版文本　原引保留

> Figure 5: Left: Heatmaps comparing the consistency of data generated by GPT-2, GPT-3.5-turbo, and GPT-4 for the Div6 problem. Each heatmap cell represents the error rate of the corresponding model for each element of the problem across 10 replicated tests. Right: Sensitivity of the simulated PN

### G5　研究者自由度　·　1

检查五种扰动水平下PN偏移，并分析γ容差曲线。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=8)　分页文本　本轮定位

> It presents the estimated distributions of PN for the Div6 problem, based on 500 replicates under five scenarios where true counterfactuals are randomly altered with probabilities 0.005, 0.001, 0.05, 0.1 and 0.2.

### J8　解码采样与随机波动　·　1

同一提示重复10次收集多个模型回答，未给温度。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　分页文本　本轮定位

> We posed two distinct types of questions (direct and counterfactual) to the models, each repeated 10 times, for every {number} from 1 to 50.

### J11　测试集污染与数据泄漏　·　1

实际构造与真实数值相悖的前提以减少训练模式照搬，限预防性构造，无语料查重。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=5)　分页文本　本轮定位

> This is necessary to ensure that the LLM can apply its reasoning to imaginary situations that are unlikely to be present in the training set, demonstrating its ability to generalise based on a correct internal representation of the reasoning logic of the problem.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=19)　分页文本　本轮定位

> Counterfactual Prompt: "Imagine that {‘X’} {‘has’/‘has not’} 3 as prime factor while retaining all its other prime factors. With this assumption does {self.divisor} divide {‘X’}? Use the factor method to answer this question. Be as concise as possible.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=9)　分页文本　本轮定位

> What makes our approach unique is that we test the models with scenarios where generalization by reasoning, rather than replicating statistical patterns in the training data, is required to provide correct answers.

### J14　结构化输出与格式约束　·　1

抽取阶段只允许Positive或Negative一个词。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=21)　分页文本　本轮定位

> You are an entity extractor expert. I am going to give you a question-answer pair. I want you to say if the meaning of answer is positive or negative. If the answer has words like ‘Yes’ this will make it positive. If the answer contains words like ‘No’ this will make it negative. Always answer with only one word (Positive or Negative).

### J16　模型作为被试的范式定位　·　1

以类人因果推理为参照让模型作事实与反事实判断，无真人常模。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=1)　分页文本　本轮定位

> However, there is an ongoing debate about the extent to which LLMs are capable of actual reasoning. Central to this debate are two key probabilistic concepts that are essential for connecting causes to their effects: the probability of necessity (PN) and the probability of sufficiency (PS). This paper introduces a framework that is both theoretical and practical, aimed at assessing how effectively LLMs are able to replicate real-world reasoning mechanisms using these probabilistic measures.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=2)　分页文本　本轮定位

> We posed two distinct types of questions (direct and counterfactual) to the models, each repeated 10 times, for every {number} from 1 to 50.

### J17　能力变化与指标阈值　·　1

明确按三代GPT复杂度比较推理涌现及连续重叠走势，未独立操纵参数量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=7)　分页文本　本轮定位

> We estimate the PN and PS for each of these problems using three difference language models: GPT-2, GPT-3.5-turbo and GPT-4 [23]. Our objective is to investigate whether the ability to reason, as conceptualised in this paper, emerges as the complexity and size of the models grow.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=9)　分页文本　本轮定位

> An emerging trend towards reasoning is observed in the GPT family of models, particularly seen with GPT-4 for the Div6 problem.

### J19　评估可复现性与版本依赖　·　1

图13及图注说明同一整除设置在Phi-1、Phi-2等重跑，限版本比较，GPT接口未标日期。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_024.pdf#page=23)　分页文本　本轮定位

> We re-run the Div6 problem with the same setup used in the paper with two new families of models: Llama (7-7b and 13b) and Phi (1,2).

