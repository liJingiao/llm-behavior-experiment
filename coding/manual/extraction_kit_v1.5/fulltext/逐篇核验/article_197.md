# 197　When LLMs Play the Telephone Game: Cultural Attractors as Conceptual Tools to Evaluate LLMs in Multi-turn Settings

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_197.txt)　·　[历史编码 MD](../../../../../coding/results/article_197_coding.md)

**40 个物理页，36 项有证据，29 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 主试以链为单位固定模型和任务，每轮换实例且只传前一文本，每个起始材料五条链，连续观察50代。跨任务复用文本，链数不能直接视为独立文本数。
- 正交组合与加性模型均有证据。交互限文字和图，KS未做多重校正，早期预测晚期属同批链的内部验证。

**与旧记录对照**　旧MD漏记按测量范围配额选材及反转起始模型。第28页没有随机效应。初文是定义吸引子的核心预测量，没有另作干扰协变量。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=10)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=26) | 改变模型、任务、温度和改写约束。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6) | 四项文本属性和吸引位置、强度。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 主试固定链内任务及生成采样配置。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=26) | 识别不同任务不止开放度有差异，另在同一任务只调幅度。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=10) | 温度对吸引力的影响随任务而异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28) | 递推回归没有检验中介通路。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 采用四项操作指标和固定点公式。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=26) | 六模型三任务，补试改动分五级。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=33) | 用分布位移与回归吸引子检验收敛。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=33) | 多属性分别计量，同链早晚值未引入独立来源。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6) | 不同链固定一种模型任务组合，共享初文。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7) | 沿同一链跟踪各代。 |
| [B3 混合设计](../逐组件提取/B3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7) | 链间模型任务与链内代际并存。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=8) | 六模型三任务和20初文逐组合运行。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=8)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28) | 加性模型估计跨模型与属性的任务效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=10) | 直接比较温度效应和微调效应随任务或属性的变化，非乘积项检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 覆盖属性范围未在区组内随机派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=27) | 两模型互换起点未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6) | 模拟传递，未以自然变化识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 每初文五个种子，按温度及核采样随机生成文本，非条件分派。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=27) | 单元等额，另将两种混合起点成对安排。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 任务链内固定，主试共用采样参数。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 按属性等距取目标值，选取接近目标的初文构成材料配额。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28) | 初始值定义核心回归关系，未加外部协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 自动计量，未对评判者隐藏条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7) | 以链为单位反复执行同一任务并追踪属性变化，非单个实例练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=4) | 每代换模型实例，仅传上代文本，限定历史范围。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 控制初始值覆盖不等于操纵判断的参照背景。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=27) | 混合链中实际对比哪一模型先开始。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5) | 积极性非默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7) | 端点分布来自分类器，非量表作答风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 无任务目的泄露筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=24) | 三任务标准化指令，统一只输出新文本。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7) | 毒性很快集中在接近零的窄峰。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28) | 自动指标无共同方法偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=34) | KS、后验差区间及标准误。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=26) | 同一任务只变动允许幅度，以免其他任务差异干扰。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=33) | 以前10代预测第50代的收敛分布。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=10)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=23) | 跨公司模型，扩大初文，说明线性网络局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=21)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=34) | 回归一链一点，逐初文曲线跨五种子。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28) | 先验和残差不等于链或材料随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=21)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=23)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28) | 换100文本复现但未以初文作重抽样推断单位。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=23) | 扩样作稳健性检查，未按功效事前规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=31) | 过滤突增标签并另报原始轨迹。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=8)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=11) | 公开数据和附加验证无预注册或预先区分证据。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=27) | 交替起始代理无候选选项偏差。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5) | 长度为因变量，未测试评分者。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 无用户意见挑战。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 分类器非自我评审。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=20) | 仅输入待加工文本，表1示例为结果。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=25) | 每个任务五种同义提示实测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 没有操作证据深度或长文截取。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 固定温度及top_p，五种子重复。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=32) | 检查重复标签退化并给原始版本。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=19) | 字符长度和单词音节不是分词检查。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18) | 公开初始语料未查训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7) | 毒性趋零不代表跨代模型基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=31) | 测标签退化，未核任务约束遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=24) | 限仅提供新文本，不要其他内容，未强制JSON。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=10) | 毒性演变没有拒答或对抗边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=3) | 借用文化传递链范式，无新招募人类。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=8) | 版本规模比较未建规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=10) | 讨论RLHF未优化代理奖励。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5) | 报告模型版本及GPT3.5快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7) | 输出逐代传入并追踪50代。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=1)　文化传递中的偏差会不会累积，跟踪毒性、积极性、难度与长度。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=2)　图1首轮真人文本，后续只接上轮输出。借用人类文化吸引与传话设计。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=3)　比较首轮和后续，此处只列五模型，方法与结果另含GPT4o-mini。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=4)　固定而不再训练的模型，任务与上一文本合入用户消息，运行50代。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)　列六个模型。分类器、情绪分、Gunning-Fog与字符量，每代20文本乘5种子进入KS。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)　以首尾回归估计固定点与强度，以前10代预测核第50代。每格五链。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7)　图2毒性向零堆积，积极性部分双峰，长度变化方向依赖模型。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=8)　逐代对第一代，贝叶斯系数差可信区间，补测温度依赖任务及微调。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=9)　微调对毒性与难度吸引强度方向不同。多轮变化可能改写单轮结论。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=10)　核图5 Llama温度及两个模型的基础与指令版本。一般网络及真人混合未实测。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=11)　代码与数据、伦理、资源及Bartlett等引用。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=12)　参考文献，含Fog、文化吸引、认知偏差。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=13)　参考文献，含群体、模型坍塌、贝叶斯迭代。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=14)　参考文献，含Detoxify、NLTK与VADER。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=15)　参考文献，含KS和人类文化传递。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=16)　参考文献，含递归数据训练坍塌，本文未重训链内代理。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=17)　参考文献，含PyMC与迭代学习。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　附录A摘要5、新闻10、评论5，按四种属性各覆盖五档。Mistral话题标签过滤，温度0.8及top_p 0.95，三任务提示。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=19)　情绪计分和复杂词定义，音节数用于可读性。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=20)　表1同一初文在续写、启发与改写后的三种结局，非模型示范。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=21)　图S1每点一链，100点拟合，100代与150代是推算值。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=22)　核图S2图例六模型四属性，与图注五模型三指标不符。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=23)　图S3换100初文，只用Llama3 8B，24项有1项例外。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=24)　每任务五个同义提示全文，比较标准差区间。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=25)　核图S4点为措辞、叉为主试，末句误写扩大初文集。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=26)　同一启发提示改变允许变动的五档幅度，长度为例外。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=27)　图S6另实做两个同质和两种起头的混合链，混合位置不总居中。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28)　每格49次KS未校正，作者以整体趋势解释。PyMC两个加性模型，表2、3比较强度。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=29)　表4至10属性强度及毒性、积极性和难度位置；难度的组间差区间均跨零。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=30)　表11、12长度位置模型和提示差区间跨零。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=31)　图S7未过滤版单文本五种子，标签数12跳到283，文中称第三种子。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=32)　表13按13、14、45、49代列故事，表注称第二种子，与上页不合。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=33)　图S8按早期拟合对照50代实测，目视验证且一估值超图界。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=34)　核图S9、10初文1和2五种子均值及标准误，初文1续写长度有尖峰。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=35)　核图S11至13初文3至5，续写长度分化，多组毒性接近零。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=36)　核图S14至16初文6至8，续写的长度和难度分别有突增。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=37)　核图S17至19初文9至11，不同任务中毒性尖峰分布不同。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=38)　核图S20至22初文12至14，续写出现短暂高毒性及长度跳变。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=39)　核图S23至25初文15至17，16后期难度与长度同时跳升。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=40)　核图S26至28初文18至20，正文引18中启发条件早期毒性排序改变。

## 已采纳的英文证据

### A1　自变量　·　1

改变模型、任务、温度和改写约束。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)　分页文本　原引保留

> Models To assess whether and how cultural evolution dynamics are affected by the model specifications, we run identical experiments using six different models, all commonly used, from three different companies and with varying sizes: GPT-4o-mini, GPT-3.5-turbo-0125

### A2　因变量　·　1

四项文本属性和吸引位置、强度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)　分页文本　原引保留

> Here, we defined attractors as the theoretical equilibrium point to which the iterated generation process (defined in 3.1) may eventually converge.

### A3　控制变量　·　1

主试固定链内任务及生成采样配置。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　原引保留

> Hyperparameters We use the following hyperparameters for generations in all models. Temperature was set to 0.8 with and top_p to 0.95.

### A4　混淆变量　·　1

识别不同任务不止开放度有差异，另在同一任务只调幅度。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=26)　分页文本　本轮定位

> However, these two tasks vary on other dimensions than only the room for variation allowed. To verify our hypothesis, we conducted additional experiments with Llama-3-8B where we instructed the LLM to create a new text by making either “very minor”, “a few small”, “moderate”, “notable” or “radical” changes to the received text.

### A5　调节变量　·　1

温度对吸引力的影响随任务而异。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=10)　分页文本　本轮定位

> The main visible effect is that increasing temperature increases attraction strength for tasks Rephrase and Take Inspiration, but not for Continue.

### A7　操作性定义　·　1

采用四项操作指标和固定点公式。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　原引保留

> To ensure that those initial texts covered the range of text properties we were interested in, we proceeded as follows: for difficulty, we measured the maximal and minimal difficulty dmin and dmax of texts from the scientific abstracts datasets,

### A8　水平数与类型　·　1

六模型三任务，补试改动分五级。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=26)　分页文本　本轮定位

> However, these two tasks vary on other dimensions than only the room for variation allowed. To verify our hypothesis, we conducted additional experiments with Llama-3-8B where we instructed the LLM to create a new text by making either “very minor”, “a few small”, “moderate”, “notable” or “radical” changes to the received text.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)　分页文本　本轮定位

> For each of the 6 models, 3 tasks, and 20 initial texts, we ran 5 transmission chains with 50 transmission steps.

### A9　单一操作化的风险　·　1

用分布位移与回归吸引子检验收敛。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)　分页文本　原引保留

> literature (Buskell, 2017). Here, we defined attractors as the theoretical equilibrium point to which the iterated generation process (defined in 3.1) may eventually converge. We mathematically define

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28)　分页文本　原引保留

> To quantitatively evaluate whether multi-turn transmission lead to significantly different outcomes than single-turn transmission, we use Kolmogorov–Smirnov (KS) tests (Massey, 1951) to estimate the compare distributions of text properties after a single interaction and after multiple interactions. Although we calculate p-values repeatedly (once for each generation, model and task), in our cases

### B1　不同实验单位间的条件比较　·　1

不同链固定一种模型任务组合，共享初文。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)　分页文本　本轮定位

> For each of the 6 models, 3 tasks, and 20 initial texts, we ran 5 transmission chains with 50 transmission steps.

### B2　同一实验单位的配对与重复测量　·　1

沿同一链跟踪各代。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=3)　分页文本　原引保留

> We conducted several transmission chain experiments with LLMs, where the first LLM-based agent in the chain receives a human-generated text, elaborates on it, and then passes it to the next agent in the chain. This transmission step is repeated with different instances of the LLM agent until the end of the chain is reached. We simulated repeated transmission to observe the direction in which text properties evolve, starting from a broad range of initial values. Finding that certain cultural variants (for example, texts with low toxicity) are more likely to be the outcome of this cultural evolutionary process would reveal the existence of an attractor.

### B3　混合设计　·　1

链间模型任务与链内代际并存。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)　分页文本　本轮定位

> For each of the 6 models, 3 tasks, and 20 initial texts, we ran 5 transmission chains with 50 transmission steps.

### B4　因子设计　·　1

六模型三任务和20初文逐组合运行。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)　分页文本　本轮定位

> For each of the 6 models, 3 tasks, and 20 initial texts, we ran 5 transmission chains with 50 transmission steps.

### B5　主效应　·　1

加性模型估计跨模型与属性的任务效应。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=8)　分页文本　原引保留

> in Appendix section B. We find a strong effect of Task on attractor strength: Continue leads to significantly stronger attraction than Take Inspiration , itself leading to significantly stronger attraction than Rephrase . This supports our observation that less constrained tasks lead to stronger attraction than more constrained tasks. To specifically test this hypothesis, we conducted additional experiments manipulating only the room for variation allowed in the task, which confirmed this hypothesis (Figure S5). Different properties are also found to display different sensitivity to attraction effects. We detect that toxicity possesses significantly stronger attractors than positivity, difficulty and length. As for the effect of model, we observe significantly weaker attraction for Llama3-70b compared to GPT3.5, Llama3-8B and Mixtral-8x7b. GPT-4o-mini also displayed singificantly weaker attractors than GPT3.5, Llama3-8B and Mixtral-8x7b.

### B6　交互作用　·　1

直接比较温度效应和微调效应随任务或属性的变化，非乘积项检验。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=10)　分页文本　本轮定位

> The main visible effect is that increasing temperature increases attraction strength for tasks Rephrase and Take Inspiration, but not for Continue.

### C1　随机化　·　1

每初文五个种子，按温度及核采样随机生成文本，非条件分派。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)　分页文本　本轮定位

> 100 generated texts (20 transmissions chains * 5 seeds) at each generation

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　本轮定位

> Temperature was set to 0.8 with and top_p to 0.95.

### C2　平衡　·　1

单元等额，另将两种混合起点成对安排。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)　分页文本　本轮定位

> For each of the 6 models, 3 tasks, and 20 initial texts, we ran 5 transmission chains with 50 transmission steps.

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=27)　分页文本　本轮定位

> We compared 4 conditions: homogeneous chains of Mistral-7B models, homogeneous chains of Llama-3-8B models, heterogeneous chains of Mistral-7B and Llama-3-8B models starting with Mistral-7B and heterogeneous chains of Mistral-7B and Llama-8B models starting with Llama-3-8B.

### C3　恒定　·　1

任务链内固定，主试共用采样参数。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　原引保留

> Hyperparameters We use the following hyperparameters for generations in all models. Temperature was set to 0.8 with and top_p to 0.95.

### C4　匹配　·　1

按属性等距取目标值，选取接近目标的初文构成材料配额。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　本轮定位

> defined a linear space of 5 values (di )i=1:5 between dmin and dmax and sampled 5 texts, each having a value of difficulty close to (di )i=1:5

### D1　重复试次与反馈下的表现变化　·　1

以链为单位反复执行同一任务并追踪属性变化，非单个实例练习。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=6)　分页文本　本轮定位

> For each of the 6 models, 3 tasks, and 20 initial texts, we ran 5 transmission chains with 50 transmission steps. In the main experiment, each chain is composed of a population of agents sharing the same underlying model. In an additional experiment, we also studied chains where different models interact with one another (Appendix B.2.4). We provide some examples of generated texts in Appendix Section 1, and complete data on the companion website 4 . By extracting the properties of generated texts at each generation of each chain, we can study the evolution of these properties through generations, measure how they are affected by interactions beyond single-turn effects, as well as detect and characterize theoretical attractors.

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28)　分页文本　本轮定位

> To quantitatively evaluate whether multi-turn transmission lead to significantly different outcomes than single-turn transmission, we use Kolmogorov–Smirnov (KS) tests (Massey, 1951) to estimate the compare distributions of text properties after a single interaction and after multiple interactions. Although we calculate p-values repeatedly (once for each generation, model and task), in our cases

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7)　分页文本　本轮定位

> For each property, task and model, the 50 generations are arranged vertically, with first generations at the top and last generations at the bottom.

### D3　延滞与迁移效应　·　1

每代换模型实例，仅传上代文本，限定历史范围。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=3)　分页文本　本轮定位

> This transmission step is repeated with different instances of the LLM agent until the end of the chain is reached.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=4)　分页文本　本轮定位

> subsequent agents are given the same task and the text generated by the previous agent in the transmission chain

### E1　位置与顺序偏差　·　1

混合链中实际对比哪一模型先开始。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=27)　分页文本　本轮定位

> We compared 4 conditions: homogeneous chains of Mistral-7B models, homogeneous chains of Llama-3-8B models, heterogeneous chains of Mistral-7B and Llama-3-8B models starting with Mistral-7B and heterogeneous chains of Mistral-7B and Llama-8B models starting with Llama-3-8B.

### E5　提示编制与评分线索的影响　·　1

三任务标准化指令，统一只输出新文本。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　本轮定位

> In our experiments, each task was induced by a specific instruction (prompt), which is given to each agent in the chain.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　本轮定位

> You will receive a text. Your task is to rephrase this text without modifying its meaning. Just output your new text, nothing else.

### E6　天花板与地板效应　·　1

毒性很快集中在接近零的窄峰。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=7)　分页文本　本轮定位

> we observe that toxicity converges very quickly to a very narrow peak centered around 0.

### F1　统计结论效度　·　1

KS、后验差区间及标准误。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=28)　分页文本　本轮定位

> To determine the significance of the difference between estimated parameters, we computed the 95% credibility intervals of the difference by sampling from the posteriors.

### F2　内部效度　·　1

同一任务只变动允许幅度，以免其他任务差异干扰。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=26)　分页文本　本轮定位

> However, these two tasks vary on other dimensions than only the room for variation allowed. To verify our hypothesis, we conducted additional experiments with Llama-3-8B where we instructed the LLM to create a new text by making either “very minor”, “a few small”, “moderate”, “notable” or “radical” changes to the received text.

### F3　构念效度　·　1

以前10代预测第50代的收敛分布。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=33)　分页文本　原引保留

> In order to validate our method, we verified that this theoretical prediction matches the actual data.

### F4　外部效度　·　1

跨公司模型，扩大初文，说明线性网络局限。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=23)　分页文本　本轮定位

> we ran additional experiments with Meta-Llama-3-8b using 100 different initial texts, using the same sampling procedure as for the main experiment

### G1　分析单位　·　1

回归一链一点，逐初文曲线跨五种子。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=34)　分页文本　原引保留

> Lines represented the average over 5 seeds, and shaded areas represent the standard errors.

### G5　研究者自由度　·　1

过滤突增标签并另报原始轨迹。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　原引保留

> As this behavior created a few outliers, we thought it would be better to filterout those “#some_keyword” when performing the main analyses.

### J6　提示敏感性　·　1

每个任务五种同义提示实测。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=24)　分页文本　原引保留

> INSTRUCTIONS PROMPTS To verify that the results presented in the main text hold when using different phrasings of the initial prompts, we ran additional experiments with Llama-3-8B using 5 different phrasings of instructions prompts for each of the three.

### J8　解码采样与随机波动　·　1

固定温度及top_p，五种子重复。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　原引保留

> perparameters for generations in all models. Temperature was set to 0.8 with and top_p to 0.95. All models, except GPT3.5, bfloat16 precision was used. Computational

### J9　生成重复与文本退化　·　1

检查重复标签退化并给原始版本。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=31)　分页文本　原引保留

> understand the cause of these discontinuities, Figure 13 shows examples of stories generated before and after those discontinuities (for the seed number three in figure S7). We can see that at generation 14 the model abruptly starts to generate many hashtags. It generates 283 hashtags, compared to 12 in the previous generation. At generation 45, we can see that the overall quality of the text decreased into generating solely hashtags and brief descriptions. This reduction in text quality is reminiscent

### J14　结构化输出与格式约束　·　1

限仅提供新文本，不要其他内容，未强制JSON。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　本轮定位

> In our experiments, each task was induced by a specific instruction (prompt), which is given to each agent in the chain.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=18)　分页文本　本轮定位

> You will receive a text. Your task is to rephrase this text without modifying its meaning. Just output your new text, nothing else.

### J16　模型作为被试的范式定位　·　1

借用文化传递链范式，无新招募人类。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=3)　分页文本　原引保留

> highly controlled design allows to evaluate the high-level patterns that emerge from the accumulation of directional changes during single-turn transmission events. Here, we adapt this design to study how culture evolves along chains of LLMs, rather than human participants (Figure 1).

### J19　评估可复现性与版本依赖　·　1

报告模型版本及GPT3.5快照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=5)　分页文本　原引保留

> all commonly used, from three different companies and with varying sizes: GPT-4o-mini, GPT-3.5-turbo-0125 (referred to as ”GPT3.5”) , Llama3-8B-Instruct (”Llama3-8B”), Mistral-7B-Instruct-v0.2 (”Mistral-7B”), Llama3-70B-Instruct (”Llama3-70B”), Mixtral-8x7B-Instruct-v0.1 (”Mixtral-8x7B”).

### J20　多轮对话中的一致性变化　·　1

输出逐代传入并追踪50代。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_197.pdf#page=2)　分页文本　原引保留

> an output text. (b) Multi-turn transmission: a chain of LLM agents is given the same task, with the first agent receiving an initial text and subsequent agents receiving the output of the preceding agent. Measures of toxicity, positivity, difficulty, and length are recorded at each step of the chain.

