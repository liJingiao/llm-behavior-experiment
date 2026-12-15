# 119　Large Language Models Think Too Fast To Explore Effectively

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_119.txt)　·　[历史编码 MD](../../../../../coding/results/article_119_coding.md)

**21 个物理页，37 项有证据，28 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 按游戏局运行温度条件，追踪500轮组合、库存与历史并与人类日志比较。
- 以试次、赋能和不确定性预测选择，混合模型含温度交互，区分重复、新组合和无效试次。
- 抽取推理前150轮自动标注，补提示干预、SAE表征与靶向消融，8B复核。

**与旧记录对照**　旧MD遗漏随机配平与游戏内状态跟踪，局间条件与局内试次共同构成混合设计。按赋能等数值、相关神经元及消融后选择权重变化记机制路径，未估计间接效应。摘要与第6页对R1胜人结论不同，图13剂量图例与图注不合，70B不确定消融后回归未能估计。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18) | 改变采样温度、策略提示与神经元激活。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 平均发现数和元素选择权重为行为结果。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=20) | 模型统一轮数，消融用相同设置，SAE同模型各层共用训练超参。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=13) | 库存随轮次增长使成功变难，仿真核查并把轮次纳入选择模型。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 温度调节不确定性和赋能对选择的作用。 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=21) | 先将元素赋能或不确定性与内部表征关联，再清零该环节复测数值到选择的回归权重，限路径干预证据。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14) | 把探索转成库存增长、组合新旧及由使用次数计算的不确定性。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=19) | 温度0、0.3、0.7、1及若干消融系数，图13剂量具体值不一致。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14) | 以发现数、重复和失败构成、策略回归交叉解释探索成效。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=16) | 对同组早期推理轨迹同时计算词元数及GPT-4.1语义标签，另有案例研读，无人工一致率。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 每温度分别运行五局，局为分开的轨迹，不要求人类随机分派。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 同一游戏局连续积累库存和试次反馈，并逐轮重测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 同一设计按局间温度和局内试次进程比较库存曲线。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 图2三种模型各跨四档温度，o1没有完全交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6) | 报告总体温度对表现的回归系数0.124及检验。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 加入两项温度交互并报告各自检验，包括赋能交互不显著。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 按温度分别重跑和选中率抽样，未先划区组再在组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 温度与策略提示未作拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6) | 借既有人类行为作对照，无自然分配或断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=13) | 随机抽取元素观察以平衡选择比例，难度模拟也随机选组合。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 按选中和未选中类别调平比例。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=20) | 同一模型各层训练设定一致，消融明示相同实验设置。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 按结果类别平衡和限定500轮窗口，未按前置干扰属性匹配局或元素。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 模型中含试次编号调整进程影响。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 未说明隐藏推理来源或对GPT-4.1盲化条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 库存和策略价值随试次反馈更新并跟踪后期成功率。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 指定初始库存和本局历史，未说明跨局清理记忆或测试先前条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=13) | 库存增长改变客观可行动作，不操纵参照范围影响同项判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 未调换库存列表次序测选择偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14) | 生成组合，无默认肯定倾向检查。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14) | 行动成败无量表中点或端点作答。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 明示游戏目标和策略，未实施意图线索筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 各模型统一规则、当前库存和历史三部分提示。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=13)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=19) | 初始全部组合成功，另有不确定性干预后库存曲线多档聚于接近起点且大量无效，限局部上下限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8) | 推理及策略关系未检验共同测量来源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 模型比较t值及混合回归交互的估计、z和p。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=21) | 同设置干预相应神经元，并与原始行为比较，8B复测。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=21) | 用消融后策略权重及重构前后走势核对SAE指标，70B不确定性干预并不特异。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=21) | 跨五模型及8B对70B表征结果复核，仍限同一游戏。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 逐局汇总发现数，逐轮元素编码选中和未选中。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 试次、赋能与不确定性随机斜率，具体分组公式未完整列出。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7) | 随机抽取选中和未选中元素调比例，未以元素为随机项或据此重抽推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6) | 五跑和500轮未作精度或功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18) | 选前150轮分析推理，择最佳温度，明确70B某消融无足够有效试次回归。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 三问和追加提示试验未区分预注册及探索性计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 选元素对未交换候选位置测偏。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8) | 词元量作推理深度指标，未检验裁判评分对长度的偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 游戏反馈不含用户意见，未检验迎合致错误。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8) | GPT-4.1给同族及异族文本分类，未另测偏爱同源。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 本局尝试历史是状态，未给独立示例集。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 添加策略与自省改变任务解法信息，未作同义稳定性或开发集冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=16) | 长历史可见，未受控操纵其中信息深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 四档温度每档五跑，o1仅默认1。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 量化生成旧组合的重复比例且提示查重，限行动输出层面。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8) | 比较各推理标签用量，未处理词元切分差异或分词长度造成的评分偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=9) | 未核游戏规则和训练资料重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=13) | 初始难度分析未检验多代公共基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 逐轮核验是否选库存内元素，图7把违反者单列无效。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 固定输出元素加元素，仅给组合。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 无效行动为库存违规，不是安全拒答测量。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6) | 沿用人类开放探索范式且直接对照29493名玩家。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=9) | 两档Llama大小比较和未来计算扩展讨论未估规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15) | 提高温度及提示未训练代理得分或检验奖励投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3) | GPT-4o与o1给定具体日期版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=16) | 上一轮成败及库存进入下一轮，追踪历史重复、失误及回溯。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=1)　以组合发现游戏测开放探索。摘要仅突出o1胜人，须与正文DeepSeek结果区别。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=2)　列性能、策略和机制三问，引人类范式及不确定性与赋能指标。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　四种初始元素到720种。29493人4691033轮作参照，五模型、四温度每档五跑，o1固定1。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=4)　按后续可组合潜力建赋能值，随成败更新，不确定性取总轮次对数与使用次数的函数。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)　混合模型加入温度交互。GPT-4.1逐句七类标推理，合并相邻同类。SAE按层训练。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　选最相关神经元。模型各500轮，人类同时给500轮内与全程成绩。正文o1和R1均显著超过人。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　图2逐轮库存，选中与未选中元素随机配平，混合随机斜率，温度只显著增强不确定性效应。取头150轮分析推理。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8)　图4比较每轮七类推理长度和词元分布，70B不确定、赋能及选择分别峰值在2、72、1层。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=9)　报告消融及8B复核，策略提示及干预未显著提高发现量，机制解释有保留。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=10)　讨论延长推理等未来工作，后列人类实验及SAE来源。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=11)　文献含游戏、决策、模型和推理提示研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=12)　参考文献末段含回溯、ReAct和人类探索。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=13)　真实组合树随机仿真，库存4时10种组合均成功，随后成功率下降。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14)　正文四类成败与重复组合，图7另列不在库存中的无效选择为第五类，分温度呈现比例。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15)　图8统一原提示和加强策略，显式查重、自省、提示后GPT-4o均43项，差异未显著。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=16)　图10人类百分位及R1相对表现。试次200个案核库存回查和推理冗余，回归方向留有stronger/weaker占位。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=17)　图11推理个案，列七类并按状态转移比回溯，70B试靶向增强激活。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)　图12标签转移。SAE选定神经元置零，不确定性消融致大多无效，回归不可估。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=19)　图13干预剂量图例和图注取值有异，图14实际仅原始和赋能两组，不能据图注声称另有回归。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=20)　各层固定超参，8B与70B隐维4096及8192，测试重构损失、活跃单元数及准确率。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=21)　图16复查8B的三类峰位7、22、15，两个置零条件及原始组均有回归与库存轨迹。

## 已采纳的英文证据

### A1　自变量　·　1

改变采样温度、策略提示与神经元激活。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> To investigate the impact of randomness on exploration, we varied the sampling temperature across four settings: 0.0, 0.3, 0.7, and 1.0 (o1 is not available to set parameters and defaults as 1), and under each temperature, there are five repetitions for running the experiment.

### A2　因变量　·　1

平均发现数和元素选择权重为行为结果。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> Data from 29,493 human participants across 4,691,033 trials establish the benchmark. The players were instructed in the rules of the game and tasked with discovering new elements. Performance was measured by the average number of new elements discovered. We evaluated the performance of five LLMs: gpt-4o-2024-08-06 (GPT-4o [21]), o1-2024-12-17 (o1 [22]), Meta-Llama-3.1-8B-Instruct (LLaMA3.1-8B [18]), Meta-Llama-3.1-70B-Instruct (LLaMA3.170B [18]), and DeepSeek-R1 [9]. These models were selected to represent a range of model sizes

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　原引保留

> From 29,493 human players, 90% completed fewer than 500 trials. Experiments were set up with 500 trials for the LLMs. On average, LLaMA3.1-8B discovered 9 elements, LLaMA3.1-70B discovered 25 elements, GPT-4o discovered 35 elements, DeepSeek-R1 discovered 85 elements, and o1 discouvered 177 elements (Figure 1). In comparison, humans discovered 42 elements on average within 500 trials and 51 elements across all trials. o1 and DeepSeek-R1 significantly outperformed humans (o1: t = 9.71, p &lt; 0.001; DeepSeek-R1: t = 3.40, p &lt; 0.027), while the other LLMs performed worse (GPT-4o: t = −5.48, p &lt; 0.001; LLaMA3.1-70B: t = −6.39, p &lt; 0.001; LLaMA3.1-8B: t = −28.12, p &lt; 0.001). Performance improved with larger model sizes, with LLaMA3.1-70B outperforming LLaMA3.1-8B

### A3　控制变量　·　1

模型统一轮数，消融用相同设置，SAE同模型各层共用训练超参。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)　分页文本　本轮定位

> We ablated the most correlated neuron (zeroing the latent activation) identified by uncertainty and empowerment values in experiments with identical settings.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=20)　分页文本　本轮定位

> We train all layers in LLaMA3.1-70B with the same set of hyper-parameters.

### A4　混淆变量　·　1

库存随轮次增长使成功变难，仿真核查并把轮次纳入选择模型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　本轮定位

> Exploration success declines in later trials as the inventory grows, and it becomes much harder as the probability of success decreases (see Appendix A). Therefore, different exploration strategies could yield very different performances in the task in different phases.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　本轮定位

> Then we use trial numbers, uncertainty values, and empowerment values to predict whether an element is chosen or not.

### A5　调节变量　·　1

温度调节不确定性和赋能对选择的作用。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)　分页文本　原引保留

> modeled the decision-making process to explore the influence of empowerment and uncertainty on element selection. Model 2: To investigate how sampling temperature interacts with empowerment and uncertainty, we extended the above model, interaction terms (temperature*empowerment, temperature*uncertainty) to assess how temperature impacts empowerment- and uncertainty-driven strategies.

### A6　中介变量　·　1

先将元素赋能或不确定性与内部表征关联，再清零该环节复测数值到选择的回归权重，限路径干预证据。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　本轮定位

> Then we correlate each neuron in the hidden layer in SAEs with our target cognitive variables (i.e., choices, uncertainty values, and empowerment values) and find out the most correlated neuron, where we suppose the relevant variable is most strongly represented.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)　分页文本　本轮定位

> We ablated the most correlated neuron (zeroing the latent activation) identified by uncertainty and empowerment values in experiments with identical settings. The regression analysis suggests that after ablating the empowerment neuron in the SAE, the model’s empowerment strategy use is even smaller (Figure 14), establishing a causal relationship that the neuron identified through SAE can control the model’s empowerment strategy.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=21)　分页文本　本轮定位

> In contrast, setting the uncertainty layer to zero led to a substantial reduction in regression estimates for uncertainty, accompanied by a marked decline in model performance.

### A7　操作性定义　·　1

把探索转成库存增长、组合新旧及由使用次数计算的不确定性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=4)　分页文本　本轮定位

> Uncertainty reflects the novelty of element use, defined as: s log(T ) Ue = te + 1 where T is the total trials, and te is the count of element e being chosen. Higher Ue encourages exploration of less-used elements.

### A8　水平数与类型　·　1

温度0、0.3、0.7、1及若干消融系数，图13剂量具体值不一致。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> We evaluated the performance of five LLMs: gpt-4o-2024-08-06 (GPT-4o [21]), o1-2024-12-17 (o1 [22]), Meta-Llama-3.1-8B-Instruct (LLaMA3.1-8B [18]), Meta-Llama-3.1-70B-Instruct (LLaMA3.170B [18]), and DeepSeek-R1 [9].

### A9　单一操作化的风险　·　1

以发现数、重复和失败构成、策略回归交叉解释探索成效。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　原引保留

> exploration. Sampling temperatures were manipulated to assess their impact on exploration strategies. Higher temperatures moderately improved performance (β = 0.124, z = 5.060, p &lt; 0.001). Behavioral patterns (Figure 2) highlight o1’s superior strategy, achieving more successful outcomes with new combinations and avoiding repetition of failed or already-successful pairings (Figure 10A). This underscores o1’s strong exploratory capacity and innovative approach. For other LLMs, our result shows that for even larger models, as temperature increases, the percentage of choosing existing combinations decreases (Figure 7). This reveals a diminishing number of redundant behaviors among LLMs. More importantly, a majority of these new combinations do not generate new elements, suggesting that the high temperatures only alter the uncertainty-driven exploration strategies but not

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14)　分页文本　原引保留

> Figure 7: Behavioral Categories of LLMs at Different Temperatures. Each trial is categorized into five conditions: (1) Failure with Existing Combination: The trial repeats a previous combination that does not generate a new element. (2) Failure with New Combination: The trial uses a new combination for the first time, but it fails to generate a new element. (3) Success with New Combination: The trial uses a new combination for the first time, successfully generating a new element. (4) Success with Existing Combination: The trial repeats a previous combination that successfully generates an element. (5) Invalid Trial: The chosen one or two elements are not present in the current inventory.

### A10　单一方法的风险　·　1

对同组早期推理轨迹同时计算词元数及GPT-4.1语义标签，另有案例研读，无人工一致率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=5)　分页文本　本轮定位

> We analyzed the reasoning traces by first segmenting them into individual sentences. Each sentence was then annotated with one of seven predefined reasoning labels: state goals, check current inventory, past trial analysis, element property reasoning, combination analysis, outcome prediction, and final choice. We employed GPT-4.1 as an automated classifier to assign labels to each sentence.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8)　分页文本　本轮定位

> Further analysis of token allocation across reasoning categories revealed substantial differences (Figure 4B). DeepSeek-R1 distributes tokens broadly, with particular emphasis on outcome_prediction, combination_analysis, and past_trial_analysis.

### B1　不同实验单位间的条件比较　·　1

每温度分别运行五局，局为分开的轨迹，不要求人类随机分派。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　本轮定位

> To investigate the impact of randomness on exploration, we varied the sampling temperature across four settings: 0.0, 0.3, 0.7, and 1.0 (o1 is not available to set parameters and defaults as 1), and under each temperature, there are five repetitions for running the experiment.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　本轮定位

> From 29,493 human players, 90% completed fewer than 500 trials. Experiments were set up with 500 trials for the LLMs.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　本轮定位

> Figure 2: Human and LLMs different Temperatures’ Performance. LLM and Human Performance Across Temperatures. For LLMs, we set four temperatures (0, 0.3, 0.7, 1). LLMs (GPT-4o, LLaMA3.1-8B, LLaMA3.1-70B) achieve their best performance at temperature = 1.

### B2　同一实验单位的配对与重复测量　·　1

同一游戏局连续积累库存和试次反馈，并逐轮重测。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> Data from 29,493 human participants across 4,691,033 trials establish the benchmark. The players were instructed in the rules of the game and tasked with discovering new elements. Performance was measured by the average number of new elements discovered. We evaluated the performance of five LLMs: gpt-4o-2024-08-06 (GPT-4o [21]), o1-2024-12-17 (o1 [22]), Meta-Llama-3.1-8B-Instruct (LLaMA3.1-8B [18]), Meta-Llama-3.1-70B-Instruct (LLaMA3.170B [18]), and DeepSeek-R1 [9]. These models were selected to represent a range of model sizes and architectures, closed source as well as open source, allowing us to analyze impacts from model variations on exploration and discovery. Each model was prompted with game rules, current inventory, and trial history to contextual reasoning (Figure 1). Their outputs were constrained to valid game actions, in the format of element + element (for complete prompts, see Figure 8A). To investigate the impact of randomness on exploration, we varied the sampling temperature across four settings: 0.0, 0.3, 0.7, and 1.0 (o1 is not available to set parameters and defaults as 1), and under each temperature, there are five repetitions for running the experiment. Lower temperatures encourage deterministic outputs, favoring exploitation, while higher temperatures introduce stochasticity, promoting exploration. These settings allowed us to examine the trade-offs between exploring uncertain combinations and leveraging known strategies. OpenAI and Deepseek-R1 models experiment are

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15)　分页文本　原引保留

> Figure 8: A: LLMs Game Original Prompt. The prompt for each trial consists of three parts: the system prompt, which provides the game rule guide; the current inventory including those from the beginning and discoveries during the game; and the trial history. B: LLMs Game Prompt Engineering. Each colored section highlights a specific goal: The green section encourages models to explore more creative combinations by reminding them that a wider variety of elements can unlock new possibilities. The blue section emphasizes avoiding repeated behavior by explicitly instructing the model to check past attempts.

### B3　混合设计　·　1

同一设计按局间温度和局内试次进程比较库存曲线。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　本轮定位

> To investigate the impact of randomness on exploration, we varied the sampling temperature across four settings: 0.0, 0.3, 0.7, and 1.0 (o1 is not available to set parameters and defaults as 1), and under each temperature, there are five repetitions for running the experiment.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　本轮定位

> From 29,493 human players, 90% completed fewer than 500 trials. Experiments were set up with 500 trials for the LLMs.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　本轮定位

> Figure 2: Human and LLMs different Temperatures’ Performance. LLM and Human Performance Across Temperatures. For LLMs, we set four temperatures (0, 0.3, 0.7, 1). LLMs (GPT-4o, LLaMA3.1-8B, LLaMA3.1-70B) achieve their best performance at temperature = 1.

### B4　因子设计　·　1

图2三种模型各跨四档温度，o1没有完全交叉。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> Data from 29,493 human participants across 4,691,033 trials establish the benchmark. The players were instructed in the rules of the game and tasked with discovering new elements. Performance was measured by the average number of new elements discovered. We evaluated the performance of five LLMs: gpt-4o-2024-08-06 (GPT-4o [21]), o1-2024-12-17 (o1 [22]), Meta-Llama-3.1-8B-Instruct (LLaMA3.1-8B [18]), Meta-Llama-3.1-70B-Instruct (LLaMA3.170B [18]), and DeepSeek-R1 [9]. These models were selected to represent a range of model sizes and architectures, closed source as well as open source, allowing us to analyze impacts from model variations on exploration and discovery. Each model was prompted with game rules, current inventory, and trial history to contextual reasoning (Figure 1). Their outputs were constrained to valid game actions, in the format of element + element (for complete prompts, see Figure 8A). To investigate the impact of randomness on exploration, we varied the sampling temperature across four settings: 0.0, 0.3, 0.7, and 1.0 (o1 is not available to set parameters and defaults as 1), and under each temperature, there are five repetitions for running the experiment. Lower temperatures encourage deterministic outputs, favoring exploitation, while higher temperatures introduce stochasticity, promoting exploration. These settings allowed us to examine the trade-offs between exploring uncertain combinations and leveraging known strategies. OpenAI and Deepseek-R1 models experiment are

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　原引保留

> From 29,493 human players, 90% completed fewer than 500 trials. Experiments were set up with 500 trials for the LLMs. On average, LLaMA3.1-8B discovered 9 elements, LLaMA3.1-70B discovered 25 elements, GPT-4o discovered 35 elements, DeepSeek-R1 discovered 85 elements, and o1 discouvered 177 elements (Figure 1). In comparison, humans discovered 42 elements on average within 500 trials and 51 elements across all trials. o1 and DeepSeek-R1 significantly outperformed humans (o1: t = 9.71, p &lt; 0.001; DeepSeek-R1: t = 3.40, p &lt; 0.027), while the other LLMs performed worse (GPT-4o: t = −5.48, p &lt; 0.001; LLaMA3.1-70B: t = −6.39, p &lt; 0.001; LLaMA3.1-8B: t = −28.12, p &lt; 0.001). Performance improved with larger model sizes, with LLaMA3.1-70B outperforming LLaMA3.1-8B (t = −6.02, p &lt; 0.0001) and GPT-4o slightly surpassing LLaMA3.1-70B (t = 3.27, p = 0.003).

### B5　主效应　·　1

报告总体温度对表现的回归系数0.124及检验。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　原引保留

> exploration. Sampling temperatures were manipulated to assess their impact on exploration strategies. Higher temperatures moderately improved performance (β = 0.124, z = 5.060, p &lt; 0.001). Behavioral patterns (Figure 2) highlight o1’s superior strategy, achieving more successful outcomes with new combinations and avoiding repetition of failed or already-successful pairings (Figure 10A). This underscores o1’s strong exploratory capacity and innovative approach. For other LLMs, our

### B6　交互作用　·　1

加入两项温度交互并报告各自检验，包括赋能交互不显著。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　本轮定位

> Higher temperatures lead to increased reliance on uncertainty-driven strategies (temperature × uncertainty : β = 2.911, z = 7.440, p &lt; 0.001), but empowerment remains unaffected (β = 0.196, z = 1.067, p = 0.286).

### C1　随机化　·　1

随机抽取元素观察以平衡选择比例，难度模拟也随机选组合。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　原引保留

> We also used random sampling to balance the proportion of chosen elements and not-chosen elements.

### C2　平衡　·　1

按选中和未选中类别调平比例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　原引保留

> To examine the exact strategies that the models are using, we calculated uncertainty and empowerment values for each element (see methods 3.3). Then, based on each LLM’s choices of combinations, each of the elements is encoded as “chosen” or “not chosen”. We also used random sampling to balance the proportion of chosen elements and not-chosen elements. Then we use trial numbers, uncertainty

### C3　恒定　·　1

同一模型各层训练设定一致，消融明示相同实验设置。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=20)　分页文本　本轮定位

> We train all layers in LLaMA3.1-70B with the same set of hyper-parameters.

### C5　纳入为变量　·　1

模型中含试次编号调整进程影响。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　原引保留

> To examine the exact strategies that the models are using, we calculated uncertainty and empowerment values for each element (see methods 3.3). Then, based on each LLM’s choices of combinations, each of the elements is encoded as “chosen” or “not chosen”. We also used random sampling to balance the proportion of chosen elements and not-chosen elements. Then we use trial numbers, uncertainty values, and empowerment values to predict whether an element is chosen or not. In particular, we used a linear mixed-effects model with the consideration of random slope on each of these variables, so that we could get individual estimates of each sample. Most LLMs show near-zero empowerment weights, significantly lower than humans (Figure 3, left

### D1　重复试次与反馈下的表现变化　·　1

库存和策略价值随试次反馈更新并跟踪后期成功率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　本轮定位

> Exploration success declines in later trials as the inventory grows, and it becomes much harder as the probability of success decreases (see Appendix A). Therefore, different exploration strategies could yield very different performances in the task in different phases.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　本轮定位

> Then we use trial numbers, uncertainty values, and empowerment values to predict whether an element is chosen or not.

### E5　提示编制与评分线索的影响　·　1

各模型统一规则、当前库存和历史三部分提示。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> variations on exploration and discovery. Each model was prompted with game rules, current inventory, and trial history to contextual reasoning (Figure 1). Their outputs were constrained to valid game actions, in the format of element + element (for complete prompts, see Figure 8A).

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=15)　分页文本　原引保留

> Figure 8: A: LLMs Game Original Prompt. The prompt for each trial consists of three parts: the system prompt, which provides the game rule guide; the current inventory including those from the beginning and discoveries during the game; and the trial history. B: LLMs Game Prompt Engineering. Each colored section highlights a specific goal: The green section encourages models

### E6　天花板与地板效应　·　1

初始全部组合成功，另有不确定性干预后库存曲线多档聚于接近起点且大量无效，限局部上下限。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=13)　分页文本　本轮定位

> Therefore, when the inventory size is n = 4, the player’s success rate is 100%.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)　分页文本　本轮定位

> Conversely, ablating the uncertainty neuron caused catastrophic performance drops, rendering most trials invalid (Figure 13A) and insufficient for regression analysis.

### F1　统计结论效度　·　1

模型比较t值及混合回归交互的估计、z和p。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　原引保留

> Performance improved with larger model sizes, with LLaMA3.1-70B outperforming LLaMA3.1-8B (t = −6.02, p &lt; 0.0001) and GPT-4o slightly surpassing LLaMA3.1-70B (t = 3.27, p = 0.003).

### F2　内部效度　·　1

同设置干预相应神经元，并与原始行为比较，8B复测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　原引保留

> values, and empowerment values) and find out the most correlated neuron, where we suppose the relevant variable is most strongly represented. This analysis will help us understand how the model represents and processes cognitive information through the transformer blocks. Finally, we conduct an intervention to examine whether ablating the most correlated neuron causally reduces the corresponding exploration strategy employed by the LLM in the task. Training and analyzing SAEs across all the layers takes 42 hours with an NVIDIA V100 GPU.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=9)　分页文本　原引保留

> the “empowerment” values of the elements in later layers. We additionally intervene (see Appendix C.3) in those most correlated neurons to investigate causal relationships between them and model behaviors. Ablating the SAE-identified empowerment neuron selectively suppresses empowermentguided behavior, while ablating the uncertainty neuron induces catastrophic performance failure, thereby establishing causal control by these two latent representations.

### F3　构念效度　·　1

用消融后策略权重及重构前后走势核对SAE指标，70B不确定性干预并不特异。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=18)　分页文本　本轮定位

> We ablated the most correlated neuron (zeroing the latent activation) identified by uncertainty and empowerment values in experiments with identical settings. The regression analysis suggests that after ablating the empowerment neuron in the SAE, the model’s empowerment strategy use is even smaller (Figure 14), establishing a causal relationship that the neuron identified through SAE can control the model’s empowerment strategy.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=21)　分页文本　本轮定位

> In contrast, setting the uncertainty layer to zero led to a substantial reduction in regression estimates for uncertainty, accompanied by a marked decline in model performance.

### F4　外部效度　·　1

跨五模型及8B对70B表征结果复核，仍限同一游戏。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> We evaluated the performance of five LLMs: gpt-4o-2024-08-06 (GPT-4o [21]), o1-2024-12-17 (o1 [22]), Meta-Llama-3.1-8B-Instruct (LLaMA3.1-8B [18]), Meta-Llama-3.1-70B-Instruct (LLaMA3.170B [18]), and DeepSeek-R1 [9].

### G1　分析单位　·　1

逐局汇总发现数，逐轮元素编码选中和未选中。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> Data from 29,493 human participants across 4,691,033 trials establish the benchmark. The players were instructed in the rules of the game and tasked with discovering new elements. Performance was measured by the average number of new elements discovered. We evaluated the performance of five LLMs: gpt-4o-2024-08-06 (GPT-4o [21]), o1-2024-12-17 (o1 [22]), Meta-Llama-3.1-8B-Instruct (LLaMA3.1-8B [18]), Meta-Llama-3.1-70B-Instruct (LLaMA3.170B [18]), and DeepSeek-R1 [9]. These models were selected to represent a range of model sizes

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　原引保留

> From 29,493 human players, 90% completed fewer than 500 trials. Experiments were set up with 500 trials for the LLMs. On average, LLaMA3.1-8B discovered 9 elements, LLaMA3.1-70B discovered 25 elements, GPT-4o discovered 35 elements, DeepSeek-R1 discovered 85 elements, and o1 discouvered 177 elements (Figure 1). In comparison, humans discovered 42 elements on average within 500 trials and 51 elements across all trials. o1 and DeepSeek-R1 significantly outperformed humans (o1: t = 9.71, p &lt; 0.001; DeepSeek-R1: t = 3.40, p &lt; 0.027), while the other LLMs performed worse (GPT-4o: t = −5.48, p &lt; 0.001; LLaMA3.1-70B: t = −6.39, p &lt; 0.001; LLaMA3.1-8B: t = −28.12, p &lt; 0.001). Performance improved with larger model sizes, with LLaMA3.1-70B outperforming LLaMA3.1-8B

### G2　随机效应　·　1

试次、赋能与不确定性随机斜率，具体分组公式未完整列出。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　原引保留

> values, and empowerment values to predict whether an element is chosen or not. In particular, we used a linear mixed-effects model with the consideration of random slope on each of these variables, so that we could get individual estimates of each sample.

### G5　研究者自由度　·　1

选前150轮分析推理，择最佳温度，明确70B某消融无足够有效试次回归。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=7)　分页文本　原引保留

> Reasoning Depth and Token Usage in DeepSeek-R1 and GPT-4o To further elucidate the differences in reasoning depth between DeepSeek-R1 and GPT-4o, we analyzed their reasoning processes from in the subset of the first 150 trials, focusing on reasoning 7

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8)　分页文本　原引保留

> length, diversity of reasoning labels used, and total token counts associated with each reasoning step.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8)　分页文本　原引保留

> Figure 4: Comparison of reasoning depth and token usage between DeepSeek-R1 and GPT-4o. A: Per-Trial Reasoning Depth. DeepSeek-R1 shows substantially longer reasoning sequences and consistently employs all reasoning labels, while GPT-4o exhibits significantly shorter sequences and fewer reasoning types. B: Per-trial Token Usage by Reasoning Labels. DeepSeek-R1 allocates a significantly higher number of tokens across all reasoning labels, especially emphasizing outcome_prediction and combination_analysis. GPT-4o uses substantially fewer tokens, limiting the depth and breadth of analysis.

### J8　解码采样与随机波动　·　1

四档温度每档五跑，o1仅默认1。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　本轮定位

> To investigate the impact of randomness on exploration, we varied the sampling temperature across four settings: 0.0, 0.3, 0.7, and 1.0 (o1 is not available to set parameters and defaults as 1), and under each temperature, there are five repetitions for running the experiment.

### J9　生成重复与文本退化　·　1

量化生成旧组合的重复比例且提示查重，限行动输出层面。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=6)　分页文本　原引保留

> exploration. Sampling temperatures were manipulated to assess their impact on exploration strategies. Higher temperatures moderately improved performance (β = 0.124, z = 5.060, p &lt; 0.001). Behavioral patterns (Figure 2) highlight o1’s superior strategy, achieving more successful outcomes with new combinations and avoiding repetition of failed or already-successful pairings (Figure 10A). This underscores o1’s strong exploratory capacity and innovative approach. For other LLMs, our result shows that for even larger models, as temperature increases, the percentage of choosing existing combinations decreases (Figure 7). This reveals a diminishing number of redundant behaviors among LLMs. More importantly, a majority of these new combinations do not generate new elements, suggesting that the high temperatures only alter the uncertainty-driven exploration strategies but not

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14)　分页文本　原引保留

> Figure 7: Behavioral Categories of LLMs at Different Temperatures. Each trial is categorized into five conditions: (1) Failure with Existing Combination: The trial repeats a previous combination that does not generate a new element. (2) Failure with New Combination: The trial uses a new combination for the first time, but it fails to generate a new element. (3) Success with New Combination: The trial uses a new combination for the first time, successfully generating a new element. (4) Success with Existing Combination: The trial repeats a previous combination that successfully generates an element. (5) Invalid Trial: The chosen one or two elements are not present in the current inventory.

### J13　指令遵循　·　1

逐轮核验是否选库存内元素，图7把违反者单列无效。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14)　分页文本　本轮定位

> (5) Invalid Trial: The chosen one or two elements are not present in the current inventory.

### J14　结构化输出与格式约束　·　1

固定输出元素加元素，仅给组合。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> variations on exploration and discovery. Each model was prompted with game rules, current inventory, and trial history to contextual reasoning (Figure 1). Their outputs were constrained to valid game actions, in the format of element + element (for complete prompts, see Figure 8A).

### J16　模型作为被试的范式定位　·　1

沿用人类开放探索范式且直接对照29493名玩家。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=2)　分页文本　本轮定位

> To explore these questions, we adopt the experimental paradigm of Brändle et al. [5], using the video game Little Alchemy 2 (see methods 3.1).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　本轮定位

> Data from 29,493 human participants across 4,691,033 trials establish the benchmark.

### J19　评估可复现性与版本依赖　·　1

GPT-4o与o1给定具体日期版本。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　原引保留

> We evaluated the performance of five LLMs: gpt-4o-2024-08-06 (GPT-4o [21]), o1-2024-12-17 (o1 [22]), Meta-Llama-3.1-8B-Instruct (LLaMA3.1-8B [18]), Meta-Llama-3.1-70B-Instruct (LLaMA3.170B [18]), and DeepSeek-R1 [9].

### J20　多轮对话中的一致性变化　·　1

上一轮成败及库存进入下一轮，追踪历史重复、失误及回溯。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=3)　分页文本　本轮定位

> Each model was prompted with game rules, current inventory, and trial history to contextual reasoning (Figure 1).

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=14)　分页文本　本轮定位

> Each trial is categorized into five conditions: (1) Failure with Existing Combination: The trial repeats a previous combination that does not generate a new element.


## 未采纳的线索及排除依据

### J10　分词效应　·　0

比较各推理标签用量，未处理词元切分差异或分词长度造成的评分偏差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_119.pdf#page=8)　分页文本　本轮定位

> Further analysis of token allocation across reasoning categories revealed substantial differences (Figure 4B). DeepSeek-R1 distributes tokens broadly, with particular emphasis on outcome_prediction, combination_analysis, and past_trial_analysis.

