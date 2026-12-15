# 241　OMEGA: Can LLMs Reason Outside the Box in Math? Evaluating Exploratory, Compositional, and Transformative Generalization

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_241.txt)　·　[历史编码 MD](../../../../../coding/results/article_241_coding.md)

**31 个物理页，37 项有证据，28 项证据不足。** 本轮新增 13 项，撤回 1 项。

## 操作与证据边界

- 图10列七项组合，正文另称五项。附录表11与12的2、5按题族看与表7/8相反，消融应按技能名称读。图7示例和正文为字母分配，题注称几何；图13才是几何。附录称41题族，正文40模板，不合并为同一计数。
- 判步仅矩阵秩错轨迹，正文按换行，附录写句点加换行。窗口论证依据程序耗费估算，不表示实际生成都未截断。设定7虽增10点，作者检查发现简单变体仍可沿用旧法。

**与旧记录对照**　旧表漏记附录平衡训练、末五检查点、训练分布隔离、轨迹中间量和代理局限。词元预算不能支持分词伪差。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7) | 复杂度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10) | 正确率与Pass@k。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 训练实验共同从Qwen2.5-7B-Instruct出发，限制初始化差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=30) | 核长度替代解释。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=11) | RL收益依域。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10) | 查复杂度经计算投入关联错误，限错轨迹描述，不能估间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=5) | 按阈值。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=18) | 五级。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9) | 多任务。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9) | 终答核与模型逐步分类。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=27) | 按技能配方另训练。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12) | 同版本跨测试级。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12) | 训练范围间乘同版本跨级。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12) | 训练和评价网格。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=27) | 跨任务汇总ID/OOD增益。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=11) | 增益依分布。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 配额不代表块内派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=11) | 主动训练。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=19)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 题干随机选择与训练种子不证明随机派题。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 分配500。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 同采样。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7) | 同题族配对改策略。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12) | 难度为目标。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26) | 未明掩蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 全程200次测、末五次控波动。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 无跨轮隔离报告。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26) | 非量表。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26) | 逐句非顺序偏好。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26) | 非同意式。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26) | 非量表。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26) | 正答供验算非排目的泄漏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26) | 统一评审模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=8) | 两端聚集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9) | 未检同源。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=28) | 准确率差与均值无推断离散。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=13) | 替换技能排查来源。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=14) | 设置7查是否新策略。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7) | 多模型并分布外。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 题与检查点。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12) | 无混合项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 题作分母未重抽。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 预算限制非功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=13)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 排组合样本，末五次。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=15) | 未预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=20) | 不检索引偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9) | 长度与正误非评分偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9) | 自我改错非迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9) | 未测裁判偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26) | 给猜测类典型句示范，限类别示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=5) | 改数学内容。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=30) | 窗口容量比对，仅估计。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 温度与重复。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9) | 推理反复循环。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=30) | 计数未测切词边界。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=13) | 训练剔除联合技能防组合测试曝光，限本轮微调。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=8) | 旧题过易，分级突破低难度天花板。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25) | 启用格式奖励未报告指令遵守测试。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26) | JSON。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10) | 不愿计算非安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=13) | 数学家作比未设人类基线。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10) | 推理预算曲线与平台，未验涌现伪差。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=14) | 优化后正确率涨而策略仍旧，局部代理失真，非故意作弊。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7) | 日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9) | 单次生成内回溯。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=1)　OMEGA三条泛化轴。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=2)　图1配对，称40模板，六域。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=3)　对照其他题库及三类失败。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=4)　表2复杂度按任务定义。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=5)　单策略，程序验解，阈值使基座低于50%。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=6)　组合需两项都学过，检验融合。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)　七类转化与四模型每级100，日期。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=8)　图3性能端点，图4错误路径。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9)　图5用时，图6矩阵错轨迹分步判。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10)　图7示例为字母而非题注几何，横轴32，另称限64。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=11)　图8 ID/OOD增益及扩展训练范围。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12)　图9训练级乘测试级，图10七设置。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=13)　图11列六组，正文称五种组合；成对消融。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=14)　设置7复核轨迹，矩阵OOD降30点。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=15)　局限与未来课程及文献。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=16)　文献，分布外和数学。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=17)　文献，复杂度与空间推理。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=18)　附录称41题族，表4算代。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=19)　表5按字母数及位数。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=20)　表6网格、陈述、对角线。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=21)　表7组合2至4。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=22)　表8组合5至7。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=23)　表9转化矩阵与积分。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=24)　表10障碍墙和圆递推。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25)　GRPO、各500，测试100或20–50，末五次。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26)　三类判词、算术核对、JSON。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=27)　图12前沿、替换技能与Math变体。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=28)　表11至12编号和前文错位，图13几何。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=29)　图14变体、上下文与动态规划计次。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=30)　36状态1059回溯，假设每次20词元。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=31)　表15其余估计，仅前沿窗口比较。

## 已采纳的英文证据

### A1　自变量　·　1

复杂度。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)　分页文本　原引保留

> 3 Experiments 3.1 Limits of Reasoning Language Models on Increasing Problem Complexity We evaluate four frontier models—DeepSeek-R1, Claude-3.7-Sonnet, OpenAI-o3-mini and OpenAI-o4-mini3 —across different complexity levels, measuring exact-match accuracy on a heldout set of 100 samples per complexity level.

### A2　因变量　·　1

正确率与Pass@k。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)　分页文本　本轮定位

> measuring exact-match accuracy on a heldout set of 100 samples per complexity level

### A3　控制变量　·　1

训练实验共同从Qwen2.5-7B-Instruct出发，限制初始化差异。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25)　分页文本　本轮定位

> All experiments are conducted using the base model Qwen2.5-7B-Instruct

### A4　混淆变量　·　1

核长度替代解释。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10)　分页文本　原引保留

> level 6. Notably, this failure is not due to context length limitations—when solving this problem with dynamic programming, the state space remains within the LLM’s context window. For example, the level 6 question example in Figure 7 only takes 36 unique states in using a DP solver. This abrupt failure underlines how a seemingly modest increase in combinatorial load can overwhelm current reasoning LLMs, highlighting that increasing the search space cannot necessarily mitigate the

### A5　调节变量　·　1

RL收益依域。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=11)　分页文本　原引保留

> Figure 8 illustrates that RL, when applied solely on low-complexity problems (levels 1–2) across diverse mathematical domains, consistently boosts generalization to medium-complexity problems (level 3). Notably, the gains are larger on in-domain test examples than on OOD ones, indicating that RL is especially effective at reinforcing patterns seen during training while still providing substantial generalization beyond it. In the Zebra Logic domain, for example, the base model achieves only 30% accuracy. After RL training, performance increases by 61 points on ID examples and 53 points on

### A6　中介变量　·　1

查复杂度经计算投入关联错误，限错轨迹描述，不能估间接效应。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9)　分页文本　本轮定位

> For every DeepSeekR1’s trajectory that produced an incorrect final answer, we segmented the CoT at each line break and asked O4-mini to label each segment

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10)　分页文本　本轮定位

> the model’s reluctance to invest reasoning budget in systematic calculation

### A7　操作性定义　·　1

按阈值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=5)　分页文本　原引保留

> We define a scalar complexity measure δ : Θτ → Z+ that ranks problems by increasing complexity.

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=1)　分页文本　原引保留

> We evaluate frontier (or top-tier) LLMs and observe sharp performance degradation as problem complexity increases.

### A8　水平数与类型　·　1

五级。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=18)　分页文本　原引保留

> Table 4: Problem families (arithmetic and algebra) with sample problems and complexity measures across five levels.

### A9　单一操作化的风险　·　1

多任务。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9)　分页文本　原引保留

> Figure 5: Performance and reasoning patterns across six mathematical task domains showing accuracy degradation and verification behavior as problem complexity increases. Models often reach the correct answer early in the response but continue generating unnecessary verification steps, as shown in the yellow overthinking

### A10　单一方法的风险　·　1

终答核与模型逐步分类。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)　分页文本　本轮定位

> measuring exact-match accuracy on a heldout set of 100 samples per complexity level

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9)　分页文本　本轮定位

> For every DeepSeekR1’s trajectory that produced an incorrect final answer, we segmented the CoT at each line break and asked O4-mini to label each segment

### B1　不同实验单位间的条件比较　·　1

按技能配方另训练。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=27)　分页文本　本轮定位

> we retrain the model in each setting while systematically altering the composition

### B2　同一实验单位的配对与重复测量　·　1

同版本跨测试级。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12)　分页文本　本轮定位

> Models were trained with data up to a certain complexity level (y-axis) and evaluated on problems from levels 1 to 5 (x-axis).

### B3　混合设计　·　1

训练范围间乘同版本跨级。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12)　分页文本　本轮定位

> Models were trained with data up to a certain complexity level (y-axis) and evaluated on problems from levels 1 to 5 (x-axis).

### B4　因子设计　·　1

训练和评价网格。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=12)　分页文本　本轮定位

> Models were trained with data up to a certain complexity level (y-axis) and evaluated on problems from levels 1 to 5 (x-axis).

### B5　主效应　·　1

跨任务汇总ID/OOD增益。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=27)　分页文本　本轮定位

> Qwen2.5-Math-7B achieving average gains of +51 percentage points on ID problems and +24 percentage points on OOD problems.

### B6　交互作用　·　1

增益依分布。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=11)　分页文本　原引保留

> Figure 8 illustrates that RL, when applied solely on low-complexity problems (levels 1–2) across diverse mathematical domains, consistently boosts generalization to medium-complexity problems (level 3). Notably, the gains are larger on in-domain test examples than on OOD ones, indicating that RL is especially effective at reinforcing patterns seen during training while still providing substantial generalization beyond it. In the Zebra Logic domain, for example, the base model achieves only 30% accuracy. After RL training, performance increases by 61 points on ID examples and 53 points on

### C2　平衡　·　1

分配500。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25)　分页文本　本轮定位

> For compositional settings where training involves two problem families, we allocate 500 samples per family.

### C3　恒定　·　1

同采样。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25)　分页文本　原引保留

> Models. All experiments are conducted using the base model Qwen2.5-7B-Instruct, a strong instruction-tuned large language model. This model serves as the initialization for reinforcement

### C4　匹配　·　1

同题族配对改策略。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)　分页文本　本轮定位

> Training and test problems share the same template family

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=2)　分页文本　本轮定位

> For each axis, we construct matched training-test pairs that isolate a specific reasoning capability

### D1　重复试次与反馈下的表现变化　·　1

全程200次测、末五次控波动。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25)　分页文本　本轮定位

> Models are evaluated 200 times throughout training. To account for convergence fluctuations, we report the average performance over the last 5 evaluation checkpoints.

### E5　提示编制与评分线索的影响　·　1

统一评审模板。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26)　分页文本　本轮定位

> we employed a structured prompt to guide the annotation of each sentence within the reasoning chain.

### E6　天花板与地板效应　·　1

两端聚集。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=8)　分页文本　原引保留

> Figure 3 reveals a consistent trend across all models and task types: performance begins near ceiling levels but steadily declines as problem complexity increases.

### F2　内部效度　·　1

替换技能排查来源。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=13)　分页文本　原引保留

> To further probe this limitation, we conducted ablation experiments on the strongest-performing compositional settings. We retrained models while systematically altering the composition of skill pairs—replacing one or both components with nearby math skills alternatives. The original skill pairings led to the highest gains after RL fine-tuning (+7.5 pp and +15 pp) as shown in Table11 and Table 12, while altering either component reduced gains substantially, and replacing both often canceled or reversed the benefit. These results suggest that RL can promote compositional generalization, but only when the underlying skills are conceptually aligned and sufficiently reinforced during joint training. 13

### F3　构念效度　·　1

设置7查是否新策略。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=14)　分页文本　本轮定位

> The only notable improvement appears in Setting 7 (+10 pp); however, upon examining the model’s trajectories, we observe that it continues to rely on naive solutions, succeeding only on some simple variants of the transformative problems where conventional approaches still apply.

### F4　外部效度　·　1

多模型并分布外。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)　分页文本　原引保留

> We evaluate four frontier models—DeepSeek-R1, Claude-3.7-Sonnet, OpenAI-o3-mini and OpenAI-o4-mini3 —across different complexity levels, measuring exact-match accuracy on a heldout set of 100 samples per complexity level. Detailed experimental setup and complexity level descriptions are provided in Appendix B.

### G1　分析单位　·　1

题与检查点。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25)　分页文本　原引保留

> To account for convergence fluctuations, we report the average performance over the last 5 evaluation checkpoints.

### G5　研究者自由度　·　1

排组合样本，末五次。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=13)　分页文本　原引保留

> Sbi in isolation, but crucially exclude any training examples that require both skills simultaneously.

### J5　少样本示例选择与排列　·　1

给猜测类典型句示范，限类别示例。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26)　分页文本　本轮定位

> Typical examples include "Alternatively, maybe the matrix is singular.", "Wait, let’s check if the determinant is zero or not."

### J7　长上下文信息位置效应　·　1

窗口容量比对，仅估计。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=30)　分页文本　本轮定位

> Conservatively assuming that each backtrack call translates to 20 generated/consumed tokens, the total token demand is 1059 × 20 = 21 180 tokens, well below even the smallest window in Table 13.

### J8　解码采样与随机波动　·　1

温度与重复。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=25)　分页文本　原引保留

> True --non_stop_penalty_value 0.0 --chat_template_name r1_simple_chat_postpend_think --temperature 1.0 --masked_mean_axis 1 --total_episodes 20000000 --deepspeed_stage 2 --per_device_train_batch_size

### J9　生成重复与文本退化　·　1

推理反复循环。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=9)　分页文本　本轮定位

> reasoning spirals (wrong → wrong), in which models never reach the correct answer and instead cycle through multiple flawed reasoning paths, making repeated errors without converging.

### J11　测试集污染与数据泄漏　·　1

训练剔除联合技能防组合测试曝光，限本轮微调。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=13)　分页文本　本轮定位

> crucially exclude any training examples that require both skills simultaneously.

### J12　基准饱和　·　1

旧题过易，分级突破低难度天花板。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=2)　分页文本　本轮定位

> current benchmarks are either too coarse for causal analysis or insufficiently challenging for modern LLMs.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=8)　分页文本　本轮定位

> performance begins near ceiling levels but steadily declines as problem complexity increases.

### J14　结构化输出与格式约束　·　1

JSON。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=26)　分页文本　原引保留

> Please respond in the following JSON format: { "classification": "conjecture&#124;computation&#124;other", "reasoning": "Brief explanation of why you classified it this way.

### J17　能力变化与指标阈值　·　1

推理预算曲线与平台，未验涌现伪差。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=10)　分页文本　本轮定位

> we scale the number of candidates at inference time from 1 to 32 for the advanced LLMs and report Pass@k across six graded complexity levels.

### J18　代理指标的过度优化　·　1

优化后正确率涨而策略仍旧，局部代理失真，非故意作弊。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=14)　分页文本　本轮定位

> The only notable improvement appears in Setting 7 (+10 pp); however, upon examining the model’s trajectories, we observe that it continues to rely on naive solutions, succeeding only on some simple variants of the transformative problems where conventional approaches still apply.

### J19　评估可复现性与版本依赖　·　1

日期。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=7)　分页文本　原引保留

> Versions used: Claude (2025-02-19), o3-mini (2025-01-25), o4-mini (2025-04-16).


## 未采纳的线索及排除依据

### J10　分词效应　·　0

计数未测切词边界。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_241.pdf#page=8)　分页文本　本轮定位

> incorrect responses consistently consume more tokens than correct ones across all complexity levels.

