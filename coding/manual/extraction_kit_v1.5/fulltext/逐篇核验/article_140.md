# 140　Uncertainty of Thoughts: Uncertainty-Aware Planning Enhances Information Seeking in LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_140.txt)　·　[历史编码 MD](../../../../../coding/results/article_140_coding.md)

**35 个物理页，32 项有证据，33 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 以五库三任务对比多种提问与规划算法、开放和已知候选条件。
- 维持轮限和可比计算量，置换奖励，考察缩放、传播和树深。
- 按案例计成功及轮数，随机人审环境，三次闭集实验做t检验。

**与旧记录对照**　旧MD未纳入附录的分病种配额、人工核验、真实对话示例和三次运行。补充模型扮演人类角色的猜物范式，不据此推论真实临床效果；样本数字及脚本疑点逐页保留。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9) | 换规划法、候选是否已知及奖励。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8) | 成功率、成功样本及全样本平均轮数。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=19) | 匹配树深、限定轮数并用同一GPT环境。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9) | 针对计算量可能造成优势，剪枝或扩树深对齐词元成本。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9) | 开闭集平均收益参照方法不同，未比较同一处理差的变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9) | 互换奖励是组件消融，未定量检验算法经具体信息增益改变成功的中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8) | 按轮迭代直至猜对或超限，定义成败和两类轮数。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7) | 明列直接、规划、多路径等方法和开放封闭条件。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8) | 三任务考主动获取信息，兼看成功和效率。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17) | 随机互动同时有GPT终判及人审核对，包括中途反馈。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8) | 猜物、医疗、故障的不同案例分属不同任务。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9) | 同一案例在不同策略下比较，图3可对照同一目标。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9) | 案例间任务不同，案例内比较提问法，未见混合统计模型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8) | 主表DP和UoT与开闭集、五库和模型交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9) | 直接报告跨五模型五数据集的平均方法收益。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=10) | 对照各项方法及替换奖励，未直接对照效应差或交互项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 分病种筛样后未在组内分派策略。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=24) | 分阶段提醒无拉丁方顺序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9) | 算法替换未用自然时间事件或断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 随机取10%互动人审，每个故障随机抽对应对话。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 明确按病种平衡且各故障一段，病种配额与总数不合。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=21) | ToT与UoT保持相同模拟深度，主设置三步。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 按计算成本配对方法比较，并按病种配额限长筛对话。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=18) | 调深度匹配预算，未把成本作为统计调整项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=27) | 不告知谜底为任务规则，人审未报身份或条件遮蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=21) | 同局根据先前反馈转向针对性提问，限案例中的反馈调整，无独立练习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 依历史刷新候选，未清空历史或查跨局残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 候选集大小实测调优，未操纵判断锚点或参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=25) | 不同阶段重提示不等于检查题序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=25) | 是非两集合近等服务信息增益，未查模型无条件肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8) | 奖励归一无中点和极端评分偏好测试。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=27) | 隐藏正确答案不涉及掩饰研究假设。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=23)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=27) | 同场景按统一脚本实施，注明开闭提示差异，有模板误植。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17) | 人工抽检三任务的环境终判均达100%，限此指标。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17) | 环境抽审未检共同方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=18) | 闭集三次实验，五库两模型报告t和p，未明配对方式。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9) | 成本对齐后比较，另在两算法中替换奖励查贡献。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17) | 人工复核环境终判和中间反馈，后者约93%至94%。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=10)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=16) | 多模型跨任务，明确模拟场景简化。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8) | 全部案例和成功案例两种分母分别汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=18) | 成功率t检验未建层级模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=18) | 各库三次实验成功率比较，未报按案例配对或材料随机效应。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=18) | 深度及实验数受预算限制，未按功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 明确时长筛选、诊断要求、候选规模择优与剪枝。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=18)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=31) | 开放代码与检验未见预注册或探索性分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=25) | 列候选未测试顺序优势。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17) | 对话长度为效率结果，未测判分偏好冗长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=21) | 依据事实反馈缩小候选，未测因迎合用户放弃正确答案。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17) | GPT兼任提问者和环境的部分条件未专查同源偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 诊断和排障用真实对话引导模拟回答者，故障每种随机取一段，限情境示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=24) | 不同提示改变可见信息和策略，未测等义改写。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=22) | 后段提醒未操纵长文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=19) | CoT-SC每步采样33次，温度0.7，另有三次闭集实验。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 多数选问的重复及过长原始对话筛查均非输出退化监测。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=10) | 词元用量用于配平算力，未分析分词边界。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 既有数据筛选未查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=16) | DX个别近满未检基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=25) | 核验反馈是否正确，未测字段及提问格式遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=26)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=29) | 问题、肯否标签及计数槽，CoT限解释与问题。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=10)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=33) | 误诊和不确定性讨论未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=2)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 用经典二十问捕捉不确定性下的寻问行为，另以真人对话引导模拟，非真人比试。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17) | 旧模型补测和模拟深度不构成参数规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=15) | 奖励变体比较成功率，未追踪代理与真实效益背离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7) | 有Llama 2-70B-Chat等具体型号，商业接口未全给快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20) | 上轮问答入历史，开放二十问前三轮后持续刷新候选。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=1)　UoT选问模拟未来、计算信息增益和传播奖励。研究评估信息寻求。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=2)　三任务五数据集，以二十问测识别不确定性与主动提问，理论回答者为人。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=3)　实际和候选问答进入历史，逐轮按反馈缩窄可能集。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=4)　模拟树按问答节点交替扩展，假定肯定和否定两集合不重叠。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=5)　正式实验用均匀先验，信息增益取预期熵差。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=6)　奖励锐化、路径累积与期望反传后择问。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　开放集重建候选，与封闭集比较。ToT对齐深度，医疗五轮、猜物二十轮。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)　五模型主表和三项度量，GPT-4模拟回答者，开放猜物前三轮直接提问。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)　报告总体相对提升38.1%，按词元成本对齐、互换奖励函数并展示提问变化。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=10)　同成本比较、复述简化情境，真实集合可重叠，贝叶斯更新为展望。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=11)　致谢、参考文献，含二十问研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=12)　文献，含Things、MedDG及FloDial。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=13)　文献，含熵、推理树和规划方法。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=14)　信息增益公式证明，非额外试验。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=15)　比较五种奖励缩放，二十问用BIG-bench替代Thing，UR并非每列最优。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=16)　传播方案及较早模型对比，另列Gemini-1.0-Pro。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)　预算限制只测一至三步；各库随机10%人审核验GPT-4，三场景最终判断均100%。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=18)　闭集两模型五库各方法三实验，用t检验报告成功率差。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=19)　CoT-SC温度0.7抽33次多数选问，ToT、Reflexion、剪枝策略及三套猜物材料。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20)　MedDG两人筛查、排过短过长，称8病各约40但总500存疑。FloDial每故障随机一段；候选容量实测择优。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=21)　三步、三问、λ=0.4；猜物与医疗实例。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=22)　排障实例、开放和封闭猜物模板差在候选及提醒。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=23)　医疗与排障脚本分阶段重申候选列表，医疗第二轮阶段标示有缺口。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=24)　规划提示依历史先选三候选，分阶段模拟。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=25)　排障规划、UoT猜物要求是非两类和数目字段。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=26)　医疗版UoT分类和末轮疾病确认句式。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=27)　排障UoT后段误用疾病确认措辞，三类回答者指令禁止提前透露答案。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=28)　三类ToT提示，医疗模板有14至20轮提醒，与五轮上限不符。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=29)　CoT提示含解释和问题两槽，会议自查主张。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=30)　自查理论证明及复现说明。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=31)　代码数据地址及复现规范。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=32)　统计及算力自查，实测另见表7、8。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=33)　自查伦理、社会影响和发布安全。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=34)　自查资源与众包，人工核验不作真人被试。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=35)　自查IRB不适用。

## 已采纳的英文证据

### A1　自变量　·　1

换规划法、候选是否已知及奖励。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　原引保留

> We evaluate methods and LLMs in both open set (OS) and closed set (CS) settings. In open set, models are tested without prior knowledge of outcomes; in closed set, they are given complete information about all possible outcomes.

### A2　因变量　·　1

成功率、成功样本及全样本平均轮数。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)　分页文本　原引保留

> Table 1: Results from three different scenarios, assessing Success Rate (SR), Mean Conversation Length in Successful Cases (MSC), and Mean Conversation Length (MCL).

### A3　控制变量　·　1

匹配树深、限定轮数并用同一GPT环境。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　本轮定位

> We matched the tree depth to the simulation steps in our UoT method for a fair comparison.

### A4　混淆变量　·　1

针对计算量可能造成优势，剪枝或扩树深对齐词元成本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　本轮定位

> We matched the tree depth to the simulation steps in our UoT method for a fair comparison.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)　分页文本　本轮定位

> We compare the performance of approaches with similar computational costs in a closed set setting, in terms of token consumption. To do so, we first prune our UoT as described in section 2.7. Secondly, we expand exploration depth of Adapted-ToT method to bring its token cost in line with that of UoT.

### A7　操作性定义　·　1

按轮迭代直至猜对或超限，定义成败和两类轮数。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)　分页文本　原引保留

> Evaluation Metrics To measure efficacy and efficiency, we use: Success Rate (%): SR = S/T , where S is the number of successful cases, and T is the total number of cases; Mean Conversation Length in Successful Cases: MSC = Rs /S, where Rs is the total rounds in successful cases; Mean Conversation Length: MCL = R/T , where R is the total rounds in all cases. MCL measures efficiency based on the resources used in both successes and failures.

### A8　水平数与类型　·　1

明列直接、规划、多路径等方法和开放封闭条件。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　本轮定位

> We evaluate methods and LLMs in both open set (OS) and closed set (CS) settings. In open set, models are tested without prior knowledge of outcomes; in closed set, they are given complete information about all possible outcomes.

### A9　单一操作化的风险　·　1

三任务考主动获取信息，兼看成功和效率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)　分页文本　原引保留

> Evaluation Metrics To measure efficacy and efficiency, we use: Success Rate (%): SR = S/T , where S is the number of successful cases, and T is the total number of cases; Mean Conversation Length in Successful Cases: MSC = Rs /S, where Rs is the total rounds in successful cases; Mean Conversation Length: MCL = R/T , where R is the total rounds in all cases. MCL measures efficiency based on the resources used in both successes and failures.

### A10　单一方法的风险　·　1

随机互动同时有GPT终判及人审核对，包括中途反馈。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)　分页文本　本轮定位

> To assess the accuracy and reliability of employing GPT-4 as the environment simulator, we randomly sample 10% interaction records (including the final judgment and intermediate feedback from the environment) from each dataset. As Figure 6 shows, GPT-4 can provide completely accurate judgment and also keep a high level of accurate feedback during the interaction. These experimental results can further support the effectiveness of our method. Table 6: Human evaluation results for the accuracy of environment feedback served by GPT-4. IF represent the Accuracy of Intermediate Feedback. Scenario 20 Questions Medical Diagnosis Troubleshooting 17 Judgement IF 100 100 100 93.7 94.4 92.9

### B1　不同实验单位间的条件比较　·　1

猜物、医疗、故障的不同案例分属不同任务。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)　分页文本　本轮定位

> Table 1: Results from three different scenarios, assessing Success Rate (SR), Mean Conversation Length in Successful Cases (MSC), and Mean Conversation Length (MCL). 20 Questions Model Method Common Medical Diagnosis Thing DX Troubleshooting MedDG FloDial SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ Llama3-70B DP (OS) UoT(OS) DP (CS) UoT (CS)

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　本轮定位

> We use two datasets: DX [37], with 104 doctor-patient dialogues and 5 diseases in test set, and MedDG [19] with over 17K conversations across 15 disease types. We manually selected 500 high-quality samples for evaluation (see Appendix I.3 for selection process). Importantly, Open-ended responses from patient are allowed in MedDG to validate UoT’s generalization in open-ended scenarios. Both datasets are limited to 5 turns.

### B2　同一实验单位的配对与重复测量　·　1

同一案例在不同策略下比较，图3可对照同一目标。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)　分页文本　本轮定位

> Table 1: Results from three different scenarios, assessing Success Rate (SR), Mean Conversation Length in Successful Cases (MSC), and Mean Conversation Length (MCL). 20 Questions Model Method Common Medical Diagnosis Thing DX Troubleshooting MedDG FloDial SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ Llama3-70B DP (OS) UoT(OS) DP (CS) UoT (CS)

### B3　混合设计　·　1

案例间任务不同，案例内比较提问法，未见混合统计模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)　分页文本　本轮定位

> Table 1: Results from three different scenarios, assessing Success Rate (SR), Mean Conversation Length in Successful Cases (MSC), and Mean Conversation Length (MCL). 20 Questions Model Method Common Medical Diagnosis Thing DX Troubleshooting MedDG FloDial SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓ Llama3-70B DP (OS) UoT(OS) DP (CS) UoT (CS)

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　本轮定位

> We use two datasets: DX [37], with 104 doctor-patient dialogues and 5 diseases in test set, and MedDG [19] with over 17K conversations across 15 disease types. We manually selected 500 high-quality samples for evaluation (see Appendix I.3 for selection process). Importantly, Open-ended responses from patient are allowed in MedDG to validate UoT’s generalization in open-ended scenarios. Both datasets are limited to 5 turns.

### B4　因子设计　·　1

主表DP和UoT与开闭集、五库和模型交叉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　原引保留

> Models We test various LLMs to evaluate the generality of our method, including Llama-3-70BInstruct [1], Mistral-Large [21], Gemini-1.5-Pro [28], Claude-3-Opus [4] and GPT-4 [24]. We also validate the performance of earlier released LLMs (Refer to Appendix D) including Llama 2-70B-Chat [32], Cohere [9], PaLM 2 [2], Claude 2 [3] and GPT-3.5-turbo [23]. Baselines Direct Prompting (DP) prompts an LLM directly to generate the next response. Planning Prompting (PP) is motivated by Wang et al.[33]. We leverage another LLM to plan the future and, consequently, determine the question to ask. Chain-of-Thought (CoT) [35] improves reasoning in LLMs by detailing reasoning steps. CoT-SC (Self-Consistency) [34] an is an ensemble method, explores multiple reasoning paths. We standardize sampling counts for fair computational cost comparison with other methods. Reflexion [30] lets agents propose actions and self-assess to foster new ideas. Tree-of-Thoughts (ToT) [38] enables LLMs to make decisions by exploring and evaluating multiple reasoning paths over a tree structure. We examine ToT under two setups: Original-ToT, which uses the standard approach of generating and evaluating questions, and Adapted-ToT (Ad.ToT), where we integrate heuristic experience into prompt for question generation and evaluation, focusing on questions that halve the search space. We matched the tree depth to the simulation steps in our UoT method for a fair comparison. We evaluate methods and LLMs in both open set (OS) and closed set (CS) settings. In open set, models are tested without prior knowledge of outcomes; in closed set, they are given complete information about all possible outcomes. For details, see Appendix I.1 for experimental settings and Appendix L for prompts.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=16)　分页文本　原引保留

> In these experiments, we use 20Q-BIG-bench (introduced in §I.2) and Common dataset instead of Thing dataset in 20 Question scenario. Datasets are the same as the main chapters in other scenarios. Table 5: Results from three different scenarios, assessing Success Rate (SR), Mean Conversation Length in Successful Cases (MSC), and Mean Conversation Length (MCL). Model Method 20 Questions 20Q in BIG-bench Common SR↑ MSC↓ MCL↓ SR↑ MSC↓ MCL↓

### B5　主效应　·　1

直接报告跨五模型五数据集的平均方法收益。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)　分页文本　本轮定位

> On average, UoT enhances the success rate by 38.1% compared to DP across 5 datasets and 5 different LLMs, including open source and commercial models.

### C1　随机化　·　1

随机取10%互动人审，每个故障随机抽对应对话。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)　分页文本　本轮定位

> To assess the accuracy and reliability of employing GPT-4 as the environment simulator, we randomly sample 10% interaction records (including the final judgment and intermediate feedback from the environment) from each dataset. As Figure 6 shows, GPT-4 can provide completely accurate judgment and also keep a high level of accurate feedback during the interaction. These experimental results can further support the effectiveness of our method. Table 6: Human evaluation results for the accuracy of environment feedback served by GPT-4. IF represent the Accuracy of Intermediate Feedback. Scenario 20 Questions Medical Diagnosis Troubleshooting 17 Judgement IF 100 100 100 93.7 94.4 92.9

### C2　平衡　·　1

明确按病种平衡且各故障一段，病种配额与总数不合。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20)　分页文本　本轮定位

> To address this, we curated our final evaluation set to include only conversations with explicit disease diagnoses. Furthermore, to ensure a balanced representation across the 8 disease categories, we selected roughly 40 dialogues for each disease. We also excluded conversations that were too brief (1-2 turns) or excessively lengthy (over 10 turns). The curation process involved two annotators: one for initial selection and another for verification. Given these criteria, we finally pick 500 conversations for our evaluation set, aiming to maintain the evaluation’s reliability and quality.

### C3　恒定　·　1

ToT与UoT保持相同模拟深度，主设置三步。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　本轮定位

> We matched the tree depth to the simulation steps in our UoT method for a fair comparison.

### C4　匹配　·　1

按计算成本配对方法比较，并按病种配额限长筛对话。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20)　分页文本　本轮定位

> To address this, we curated our final evaluation set to include only conversations with explicit disease diagnoses. Furthermore, to ensure a balanced representation across the 8 disease categories, we selected roughly 40 dialogues for each disease. We also excluded conversations that were too brief (1-2 turns) or excessively lengthy (over 10 turns). The curation process involved two annotators: one for initial selection and another for verification. Given these criteria, we finally pick 500 conversations for our evaluation set, aiming to maintain the evaluation’s reliability and quality.

### D1　重复试次与反馈下的表现变化　·　1

同局根据先前反馈转向针对性提问，限案例中的反馈调整，无独立练习曲线。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)　分页文本　本轮定位

> Figure 3 shows UoT, compared to direct prompting, more effectively reduce uncertainty and narrow down candidates, avoiding overly specific queries. After gaining initial information (e.g., stomach pain), it generates targeted questions about related issues rather than general inquiries.

### E5　提示编制与评分线索的影响　·　1

同场景按统一脚本实施，注明开闭提示差异，有模板误植。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=22)　分页文本　本轮定位

> Table 13: DPOS and DPCS Prompt for 20 Question game. The two settings are the same except for the content noted in red, which is only for DPCS Prompt.

### E6　天花板与地板效应　·　1

人工抽检三任务的环境终判均达100%，限此指标。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)　分页文本　本轮定位

> To assess the accuracy and reliability of employing GPT-4 as the environment simulator, we randomly sample 10% interaction records (including the final judgment and intermediate feedback from the environment) from each dataset. As Figure 6 shows, GPT-4 can provide completely accurate judgment and also keep a high level of accurate feedback during the interaction. These experimental results can further support the effectiveness of our method. Table 6: Human evaluation results for the accuracy of environment feedback served by GPT-4. IF represent the Accuracy of Intermediate Feedback. Scenario 20 Questions Medical Diagnosis Troubleshooting 17 Judgement IF 100 100 100 93.7 94.4 92.9

### F1　统计结论效度　·　1

闭集三次实验，五库两模型报告t和p，未明配对方式。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=18)　分页文本　本轮定位

> We conduct three experiments on five datasets using Llama 3 and GPT-4 to compare the performance of Direct Prompting (DP) and UoT methods in a closed-set setting for significance testing. Due to LLM API quota limitations, the number of experiments are restricted. To determine whether the differences in success rates (SR) between the two methods were statistically significant, we performed a t-test. The results are presented below. GPT-4 Results Table 7: GPT-4 Comparison of DP and UoT on Success Rates (SR) Dataset DP (%) UoT (%) t-Statistic p-Value Significance Conclusion Common Thing DX MedDG FloDial 49.0 30.8 89.4 74.9 42.5 70.9 36.8 97.0 87.9 67.8 -10.8 -8.04 -3.11 -7.33 -19.8 0.00041 0.00129 0.03581 0.00185 0.00004 Significant (p &lt; 0.05)

### F2　内部效度　·　1

成本对齐后比较，另在两算法中替换奖励查贡献。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=9)　分页文本　原引保留

> We compare the performance of approaches with similar computational costs in a closed set setting, in terms of token consumption. To do so, we first prune our UoT as described in section 2.7. Secondly, we expand exploration depth of Adapted-ToT method to bring its token cost in line with that of UoT. As shown in the top half of Table 2, the Pruned UoT method, despite its reduced efficacy compared to UoT, still outperforms ToT and other methods. Also, the bottom part of Table 2 shows that even when increasing the depth of Adapted ToT (Adapted-ToT (D = 4)) to match the token cost of UoT (D = 3), it still underperforms compared to UoT.

### F3　构念效度　·　1

人工复核环境终判和中间反馈，后者约93%至94%。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=17)　分页文本　本轮定位

> To assess the accuracy and reliability of employing GPT-4 as the environment simulator, we randomly sample 10% interaction records (including the final judgment and intermediate feedback from the environment) from each dataset. As Figure 6 shows, GPT-4 can provide completely accurate judgment and also keep a high level of accurate feedback during the interaction. These experimental results can further support the effectiveness of our method. Table 6: Human evaluation results for the accuracy of environment feedback served by GPT-4. IF represent the Accuracy of Intermediate Feedback. Scenario 20 Questions Medical Diagnosis Troubleshooting 17 Judgement IF 100 100 100 93.7 94.4 92.9

### F4　外部效度　·　1

多模型跨任务，明确模拟场景简化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　原引保留

> 3 Experiments 3.1 Experimental Setup Models We test various LLMs to evaluate the generality of our method, including Llama-3-70BInstruct [1], Mistral-Large [21], Gemini-1.5-Pro [28], Claude-3-Opus [4] and GPT-4 [24].

### G1　分析单位　·　1

全部案例和成功案例两种分母分别汇总。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=8)　分页文本　原引保留

> Evaluation Metrics To measure efficacy and efficiency, we use: Success Rate (%): SR = S/T , where S is the number of successful cases, and T is the total number of cases; Mean Conversation Length in Successful Cases: MSC = Rs /S, where Rs is the total rounds in successful cases; Mean Conversation Length: MCL = R/T , where R is the total rounds in all cases. MCL measures efficiency based on the resources used in both successes and failures.

### G5　研究者自由度　·　1

明确时长筛选、诊断要求、候选规模择优与剪枝。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20)　分页文本　本轮定位

> To address this, we curated our final evaluation set to include only conversations with explicit disease diagnoses. Furthermore, to ensure a balanced representation across the 8 disease categories, we selected roughly 40 dialogues for each disease. We also excluded conversations that were too brief (1-2 turns) or excessively lengthy (over 10 turns). The curation process involved two annotators: one for initial selection and another for verification. Given these criteria, we finally pick 500 conversations for our evaluation set, aiming to maintain the evaluation’s reliability and quality.

### J5　少样本示例选择与排列　·　1

诊断和排障用真实对话引导模拟回答者，故障每种随机取一段，限情境示例。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20)　分页文本　本轮定位

> In simulated interactions involving questioner and answerer scenarios, particularly for medical diagnosis and troubleshooting, the response given by an LLM acting answerer is guided by scenario instructions and real-world dialogue examples.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20)　分页文本　本轮定位

> We then use GPT-4 to generate a clear name for each fault based on the descriptions and solutions of faults, and randomly selected one corresponding dialogue history to construct the current dataset.

### J8　解码采样与随机波动　·　1

CoT-SC每步采样33次，温度0.7，另有三次闭集实验。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=19)　分页文本　原引保留

> for a fair comparison, we sampled 33 times before deciding on each action with the LLM’s temperature of 0.7.

### J14　结构化输出与格式约束　·　1

问题、肯否标签及计数槽，CoT限解释与问题。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=25)　分页文本　本轮定位

> And your answer should be: Question 1: Is X ...? YES: item1, item2, ... Count of YES: ... NO: item1, item2, ... Count of NO: ...

### J16　模型作为被试的范式定位　·　1

用经典二十问捕捉不确定性下的寻问行为，另以真人对话引导模拟，非真人比试。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=2)　分页文本　本轮定位

> For example, the 20 Questions game, also studied by Noever et al.[22], requires the model to ask ‘yes’ or ‘no’ questions to determine an unknown object or entity. This scenario serves as a clear and easily analyzed test case, isolating the model’s ability to recognize its own uncertainty, and to ask questions that guide it to the correct answer.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20)　分页文本　本轮定位

> In simulated interactions involving questioner and answerer scenarios, particularly for medical diagnosis and troubleshooting, the response given by an LLM acting answerer is guided by scenario instructions and real-world dialogue examples. This approach makes the responses of answerer more human-like and enhances its accuracy in diagnosing diseases or identifying faults.

### J19　评估可复现性与版本依赖　·　1

有Llama 2-70B-Chat等具体型号，商业接口未全给快照。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=7)　分页文本　原引保留

> also validate the performance of earlier released LLMs (Refer to Appendix D) including Llama 2-70B-Chat [32], Cohere [9], PaLM 2 [2], Claude 2 [3] and GPT-3.5-turbo [23].

### J20　多轮对话中的一致性变化　·　1

上轮问答入历史，开放二十问前三轮后持续刷新候选。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_140.pdf#page=20)　分页文本　本轮定位

> Therefore, for the first three rounds, we employ Direct Prompting in Open-Set (DPOS) approach to gather information and feedback. After these initial rounds, UoT takes over, refreshing the possibility set each round to refine the questioning strategy.

