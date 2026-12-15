# 079　Towards Dynamic Theory of Mind: Evaluating LLM Adaptation to Temporal Evolution of Human States

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_079.txt)　·　[历史编码 MD](../../../../../coding/results/article_079_coding.md)

**22 个物理页，31 项有证据，34 项证据不足。** 本轮新增 6 项，撤回 1 项。

## 操作与证据边界

- 生成并人工验证场景、状态轨迹和试题
- 按四类问题精确匹配，十模型两提示并与人类子样本对照
- 核查前提题与主题联错、时段差异、延长和截短效应

**与旧记录对照**　旧MD将题内重复视为独立调用而略去，题型和时段有题间分组，提示和截断有题内复测。材料生成阶段确用四例并剔除缺失轨迹及线索的生成结果。表5截掉输入与生成输出截断分开。图17整段提交，撤销原二值库J20。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 两提示比较及保留前四场的干预。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6) | 答案与真值选项全等计正确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 固定采样温度与核采样阈值。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7) | 防止将基础状态识别错误归给跨场推断，把前提答对与否分开复核。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7) | 直接和逐步之差随模型方向不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7) | 角色信念影响行为是材料设定，答题路径只归类正误，未估计中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=20) | 把动态心智推断拆成变化检测、成因、全程追踪题。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=13) | 给十模型及两提示水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7) | 同一动态推断分相邻变化、原因、全程，并核对前提正确性。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 人工审题和另作答，未再评同批模型答案。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 按所问时间段将不同问题分组比较，题间可共享故事，不主张统计独立。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=22) | 同一前段的题截短与原文复测，图18同题两提示。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 题间题型或时间段分组，题内分别跨提示或截短复测。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6) | 模型、提示、状态、题型交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6) | 按提示跨模型给均值，总计33与32.8。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 比较CoT在各模型增减及各时段截短增益差，无正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 同一情境出多题，未在情境区组内给单位分配处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21) | 两类提示无拉丁方排序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 主动生成和截短，无自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 抽场所及人类随机三成子样本。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 每套题数固定但题型占比不同，未见选项配平或标签对调。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 所有模型两提示保持0.7及0.9。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4) | 取样与质检未跨条件按干扰特征配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7) | 按模型列百分比，规模未入协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 审题人与作答者分开，未报告身份条件遮蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 追踪故事时段，未考同一作答者练习效应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21) | 两提示并列，未明确重置会话或检查残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 截短故事改变证据位置，不操纵数值锚或参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=20) | 长文中段效应记J7，未操纵题目或选项呈现序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=20) | 变化是否题有具体备选，未单评默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4) | 五点评审未核端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21) | 明确给任务，未见清除目的提示的专门处置。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21) | 四固定问法，两提示共享故事、问题、输出规范及示例。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6) | 表3 DeepSeek-V2普通提示八格均为2.8至9.2，CoT也聚近下端，只计展示，未定机会水平。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6) | 无同源测量关系偏差分析。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6) | 人类准确率跨十人标准差，不等同正式信度或显著性检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 对同段问题截去后续场景检验中部困难，仍伴总长度变化。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4) | 人工核轨迹自然度、一致性、问题清楚且可答。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=13) | 跨十模型并说明有限文本范围。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7) | 逐题命中汇总，并按依赖组计算错误比例。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7) | 未拟合场景或作答者随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 按时段和模型汇总，无以故事题为样本的推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 成本限制五场，未按精度功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4) | 多级筛除并重生低于四分问题。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 预定问法及额外分析均无预注册或确认性划界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=22) | 十六选项未换位测字母偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4) | 选项精确评分，不测裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=22) | 故事有鼓励，未用用户意见挑战作答。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4) | 生成器参与作答但不担任输出裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3) | 关系与轨迹生成均用四例，答题为零例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21) | 加入推理策略，非等义模板稳健性比较。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 按中间和首尾时段比较，并延长再截短输入。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 实报温度和top-p。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8) | 去掉后段只针对输入，未查输出退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=13) | 平均长度与窗口表未分析分词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 新制材料未查训练评测重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6) | 既有基准近满分来自文献，本篇未测代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=17) | 生成阶段明确要求轨迹及转变线索并剔除缺失者，不推及答题格式遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21) | 生成与作答均要求JSON，示范选项范围有限。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=22) | 心理状态选择无拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6) | 心智理论题与十名研究生同范式参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6) | 同族两种规模不足形成转折曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5) | 无奖励优化与真实表现对照。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=13) | GPT两日期及多个开源版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **0** | 撤回 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=22) | 人物连续对话整体输入，一次作答未跟踪作答模型跨轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=1)　DynToM评连续场景中心理变化，图1示同一对人物跨两场景及情绪转变题。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=2)　1100套情境、2200人设、261地、5500场景及78100选择题，区别于静态心理理论。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)　随机抽地点和七类人物属性。四例引导生成关系及五情节状态轨迹。四名人工复核，人物保留92%，轨迹85.4%，文字称两维却列三维。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)　场景保留88.7%。理解及三种转变题用模板，干扰来自同场景异状态或反之，清晰可答性不足4分则重做，精确计分。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　每套71题，直接与零例思维链，温度0.7、top-p 0.9。另十位非标注者随机抽三成330套作答。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)　表3人类均值77.7标准差12.7，普通提示模型平均33.0，差44.7个百分点。DeepSeek多项低于10，静态理解与动态转变差距不一。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7)　CoT按模型正反，按主体题与前提题正误组合分全对、局部错、恢复错、全错。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　延至六七场比较时段，另截至前四场，七场第3至4段26至47。表4六场首段64而表5列60，表5说明移除第八场也与正文不符。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=9)　结论称最佳落后11点与正文13.7点不一。限十模型、两类提示、文本。不拟人化。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=10)　参考文献涉及既有心智基准和中段遗失。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=11)　文献涉及自洽和其他提示，未作本篇操作。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=12)　参考末段含社会规范语料。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=13)　表6列模型检查点及GPT日期。角色信息来源多家，四种模板，人工平台Argilla。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=14)　13类场景候选，含跨类重复词。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=15)　寺庙二人设定例，按族群列常用姓氏。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=16)　按性别给姓名和职业池，MBTI及六种教育水平。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=17)　图11生成轨迹要求心理影响及变动依据，JSON字段明确。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=18)　图12列John五个场景心理、动作和影响，另合并跨场景原因。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=19)　图13要求每场三至五轮，图14约翰示例仅示短对话，未据此推定逐轮检查。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=20)　图15同列四模板及十六项情绪变动题，答案c。图16示标注平台。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21)　两种模板共享故事、题目、JSON示范，标a到d，与图15十六选项并不完全对应。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=22)　图18整套Melissa情境对照，正确c，直接选g、逐步选h，未实时交互。

## 已采纳的英文证据

### A1　自变量　·　1

两提示比较及保留前四场的干预。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　原引保留

> 4 Experiments 4.1 Experimental Setup To evaluate the ToM reasoning capabilities across different model scales and architectures, we conducted experiments using DYN T O M on ten representative language models, ranging from 7B to 70B parameters.

### A2　因变量　·　1

答案与真值选项全等计正确率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)　分页文本　原引保留

> Evaluation Metric To evaluate LLMs’ performance on DYN T O M, we calculate their accuracy across all 78,100 questions.

### A3　控制变量　·　1

固定采样温度与核采样阈值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　原引保留

> For both vanilla and CoT prompting, we used a temperature of 0.7 and top-p of 0.9 across all models to ensure fair comparison.

### A4　混淆变量　·　1

防止将基础状态识别错误归给跨场推断，把前提答对与否分开复核。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)　分页文本　本轮定位

> Understanding questions reveal whether failures in temporal reasoning stem from basic state comprehension issues, while the three transformation types help pinpoint specific limitations in tracking and reasoning about mental state changes over time.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7)　分页文本　本轮定位

> By grouping such related questions, we can assess the model’s responses and classify them into four types: (1) Fully correct: The model accurately answers both the primary question (C) and all its dependencies (D).

### A5　调节变量　·　1

直接和逐步之差随模型方向不同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)　分页文本　本轮定位

> Our experimental results demonstrate that standard chain-of-thought (CoT) prompting has inconsistent effects on LLMs’ ToM reasoning capabilities.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=7)　分页文本　本轮定位

> For smaller models that struggle with complex reasoning, CoT’s step-by-step decomposition provides beneficial scaffolding for basic problem analysis. However, this same decomposition becomes a limitation for more capable models, as it enforces a rigid reasoning structure that treats each scenario independently, failing to capture the crucial temporal dependencies between scenarios.

### A7　操作性定义　·　1

把动态心智推断拆成变化检测、成因、全程追踪题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)　分页文本　本轮定位

> Transformation-1 examines whether LLMs can detect state changes between consecutive scenarios, testing their basic temporal awareness. Transformation-2 probes deeper by testing if LLMs understand the causal mechanisms behind state changes, evaluating their grasp of psychological dynamics. Transformation-3 presents the most challenging task: tracking state evolution across all scenarios and testing LLMs’ ability to maintain and reason about extended temporal sequences.

### A8　水平数与类型　·　1

给十模型及两提示水平。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=13)　分页文本　原引保留

> We evaluate a total of 10 popular LLMs, including GPT-4o, GPT-4-Turbo, Llama-3.1-8B, Llama3.1-70B, Mistral-7B, Mixtral-8x7B, Qwen2-7B, Qwen2-72B, DeepSeek-V2, GLM-4. For all the

### A9　单一操作化的风险　·　1

同一动态推断分相邻变化、原因、全程，并核对前提正确性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)　分页文本　本轮定位

> Transformation-1 examines whether LLMs can detect state changes between consecutive scenarios, testing their basic temporal awareness. Transformation-2 probes deeper by testing if LLMs understand the causal mechanisms behind state changes, evaluating their grasp of psychological dynamics. Transformation-3 presents the most challenging task: tracking state evolution across all scenarios and testing LLMs’ ability to maintain and reason about extended temporal sequences.

### B1　不同实验单位间的条件比较　·　1

按所问时间段将不同问题分组比较，题间可共享故事，不主张统计独立。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　本轮定位

> Table 3 demonstrates the ToM performance of LLMs across different mental states (belief, emotion, intention, and action) and question types (understanding and transformation), both with and without chain-of-thought (CoT) prompting.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> We categorize the questions into different time spans based on their associated social scenarios.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> Table 5: Comparison of GPT-4o’s performance with and without the truncation of the fifth/seventh/eighth scenario across different time spans and categories (total 5, 6, and 7 scenarios), with Delta indicating the difference between the two conditions.

### B2　同一实验单位的配对与重复测量　·　1

同一前段的题截短与原文复测，图18同题两提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　本轮定位

> Table 3 demonstrates the ToM performance of LLMs across different mental states (belief, emotion, intention, and action) and question types (understanding and transformation), both with and without chain-of-thought (CoT) prompting.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> We categorize the questions into different time spans based on their associated social scenarios.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> Table 5: Comparison of GPT-4o’s performance with and without the truncation of the fifth/seventh/eighth scenario across different time spans and categories (total 5, 6, and 7 scenarios), with Delta indicating the difference between the two conditions.

### B3　混合设计　·　1

题间题型或时间段分组，题内分别跨提示或截短复测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　本轮定位

> Table 3 demonstrates the ToM performance of LLMs across different mental states (belief, emotion, intention, and action) and question types (understanding and transformation), both with and without chain-of-thought (CoT) prompting.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> We categorize the questions into different time spans based on their associated social scenarios.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> Table 5: Comparison of GPT-4o’s performance with and without the truncation of the fifth/seventh/eighth scenario across different time spans and categories (total 5, 6, and 7 scenarios), with Delta indicating the difference between the two conditions.

### B4　因子设计　·　1

模型、提示、状态、题型交叉。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　本轮定位

> Table 3 demonstrates the ToM performance of LLMs across different mental states (belief, emotion, intention, and action) and question types (understanding and transformation), both with and without chain-of-thought (CoT) prompting.

### B5　主效应　·　1

按提示跨模型给均值，总计33与32.8。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)　分页文本　本轮定位

> 64.0 47.6 57.1 22.3 21.9 13.9 48.5 22.1 7.2 25.4 LLM AVG. 41.7 25.8 54.7 25.8 45.0 24.0 51.3 23.0 33.0

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)　分页文本　本轮定位

> 61.1 47.1 57.6 23.6 15.8 13.3 51.3 23.5 8.1 26.6 LLM+CoT AVG. 41.4 25.4 53.2 26.3 45.3 23.8 49.4 23.3 32.8

### B6　交互作用　·　1

比较CoT在各模型增减及各时段截短增益差，无正式交互检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> 7 scenarios 1-2 2-3 3-4 56.0 45.0 26.0 53.0 54.0 47.0 -3.0 +9.0 +21.0

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> Similar improvements are observed across 5- and 6-scenario sequences, with middle-span accuracy increasing by 1-5 percentage points.

### C1　随机化　·　1

抽场所及人类随机三成子样本。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)　分页文本　原引保留

> For each social context, we randomly sample one location and create two characters by sampling from each aspect of these pools.

### C3　恒定　·　1

所有模型两提示保持0.7及0.9。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　原引保留

> For both vanilla and CoT prompting, we used a temperature of 0.7 and top-p of 0.9 across all models to ensure fair comparison.

### E5　提示编制与评分线索的影响　·　1

四固定问法，两提示共享故事、问题、输出规范及示例。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21)　分页文本　本轮定位

> Vanilla Prompt prompt: Answer the questions based on the story. {characters_information} \n{story} \n{questions_new}. Answer the question, and response in JSON format:{[question_id]:[a, b, c or d]}. for example: {"type_d_how_1":"a”} CoT Prompt prompt: Answer the questions based on the story; first, think step by step, analyze the answers to the questions, and finally, output the most likely answers. {characters_information} \n{story} \n{questions_new}. Answer the question, and response in JSON format:{[question_id]:[a, b, c or d]}. for example: {"type_d_how_1":"a”} Figure 17: The prompts used for vanilla and CoT Prompting.

### E6　天花板与地板效应　·　1

表3 DeepSeek-V2普通提示八格均为2.8至9.2，CoT也聚近下端，只计展示，未定机会水平。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)　分页文本　本轮定位

> DeepSeek-V2 GLM-4 80.9 63.5 65.8 31.6 23.3 21.3 72.0 22.2 6.5 29.5 44.5 32.3 40.2 18.0 21.6 11.7 37.2 19.8 9.2 23.9 91.7 74.7 93.8 40.0 46.2 23.8 85.5 43.0 4.8 43.9 45.8 33.9 42.3 19.9 18.4 10.2 38.0 20.5 8.1 20.8 87.5 71.3 82.8 22.4 32.9 16.3 79.5 25.1 3.7 28.5 51.9 35.5 42.0 16.6 10.8 10.1 33.2 15.7 7.3 16.5 95.1 80.5 91.8 26.6 40.3 20.6 89.8 24.6 2.8 40.4 55.6 36.2 45.5 15.5 9.5 9.2 20.9 15.0 5.7 16.8

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=6)　分页文本　本轮定位

> However, even GPT-4o’s best overall performance at 64.0% falls significantly short of human-level performance, with DeepSeek-V2 showing the lowest performance at 7.2%.

### F1　统计结论效度　·　1

人类准确率跨十人标准差，不等同正式信度或显著性检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　原引保留

> We established the human baseline by averaging performance across ten annotators, with standard deviations reported to indicate inter-annotator agreement.

### F2　内部效度　·　1

对同段问题截去后续场景检验中部困难，仍伴总长度变化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> Second, we perform a controlled experiment where we truncate sequences to their first four scenarios.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　本轮定位

> Table 5: Comparison of GPT-4o’s performance with and without the truncation of the fifth/seventh/eighth scenario across different time spans and categories (total 5, 6, and 7 scenarios), with Delta indicating the difference between the two conditions.

### F3　构念效度　·　1

人工核轨迹自然度、一致性、问题清楚且可答。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)　分页文本　原引保留

> profiles. To ensure quality, four human annotators evaluate both the characters’ profiles and their corresponding relationships, discarding any profile or relationship that any annotator deems unrealistic. This rigorous validation process results in retaining 92% of the generated profiles and relationships.

### F4　外部效度　·　1

跨十模型并说明有限文本范围。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=13)　分页文本　原引保留

> We evaluate a total of 10 popular LLMs, including GPT-4o, GPT-4-Turbo, Llama-3.1-8B, Llama3.1-70B, Mistral-7B, Mixtral-8x7B, Qwen2-7B, Qwen2-72B, DeepSeek-V2, GLM-4. For all the

### G1　分析单位　·　1

逐题命中汇总，并按依赖组计算错误比例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　原引保留

> performance metric is computed as the percentage of correct answers across all questions, providing a comprehensive measure of the model’s ability to reason about dynamic mental states in social interactions.

### G5　研究者自由度　·　1

多级筛除并重生低于四分问题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=4)　分页文本　原引保留

> Scenarios scoring below 4.0 on either dimension are discarded, with 88.7% of the generated scenarios retained. 3.2 Question Genres Based on the validated scenarios and mental state trajectories, we design questions to systematically

### J5　少样本示例选择与排列　·　1

关系与轨迹生成均用四例，答题为零例。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)　分页文本　原引保留

> pools. To generate character relationships, we first create four exemplar relationships manually, then prompt GPT-4-Turbo to generate new relationships based on these exemplars and the sampled character

### J7　长上下文信息位置效应　·　1

按中间和首尾时段比较，并延长再截短输入。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=8)　分页文本　原引保留

> 4) strongly support our hypothesis: in 6-scenario sequences, accuracy drops to 50% in span 2-3, while in 7-scenario sequences, performance deteriorates more severely to 26% in span 3-4. Second, we perform a controlled experiment where we truncate sequences to their first four scenarios. As shown in Table 5, this intervention leads to significant performance improvements in middle spans:

### J8　解码采样与随机波动　·　1

实报温度和top-p。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　原引保留

> For both vanilla and CoT prompting, we used a temperature of 0.7 and top-p of 0.9 across all models to ensure fair comparison.

### J13　指令遵循　·　1

生成阶段明确要求轨迹及转变线索并剔除缺失者，不推及答题格式遵循率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=3)　分页文本　本轮定位

> Importantly, when generating these trajectories, LLMs should also output specific cues that trigger mental state transitions between adjacent scenarios, providing explicit reasoning for how and why mental states evolve throughout the social interaction. Any scenarios without the mental state trajectory and cues are discarded.

### J14　结构化输出与格式约束　·　1

生成与作答均要求JSON，示范选项范围有限。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21)　分页文本　原引保留

> Answer the question, and response in JSON format:{[question_id]:[a, b, c or d]}.

### J16　模型作为被试的范式定位　·　1

心智理论题与十名研究生同范式参照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=5)　分页文本　原引保留

> To establish a human performance baseline, we recruited ten graduate students, different from those involved in data annotation, to evaluate a randomly sampled 30% of the dataset (330 social stages and 23430 questions).

### J19　评估可复现性与版本依赖　·　1

GPT两日期及多个开源版本。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=13)　排版文本　原引保留

> GPT-4o 2024-05-13 ~ 128k A.1 the candidate pool of social location GPT-4-Turbo 2024-04-09 ~ 128k


## 未采纳的线索及排除依据

### J20　多轮对话中的一致性变化　·　0

人物连续对话整体输入，一次作答未跟踪作答模型跨轮状态。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_079.pdf#page=21)　分页文本　本轮定位

> Vanilla Prompt prompt: Answer the questions based on the story. {characters_information} \n{story} \n{questions_new}. Answer the question, and response in JSON format:{[question_id]:[a, b, c or d]}. for example: {"type_d_how_1":"a”} CoT Prompt prompt: Answer the questions based on the story; first, think step by step, analyze the answers to the questions, and finally, output the most likely answers. {characters_information} \n{story} \n{questions_new}. Answer the question, and response in JSON format:{[question_id]:[a, b, c or d]}. for example: {"type_d_how_1":"a”} Figure 17: The prompts used for vanilla and CoT Prompting.

