# 032　Evaluating Cognitive Maps and Planning in Large Language Models with CogEval

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_032.txt)　·　[历史编码 MD](../../../../../coding/results/article_032_coding.md)

**16 个物理页，30 项有证据，35 项证据不足。** 本轮新增 5 项，撤回 1 项。

## 操作与证据边界

- 将人类规划范式改写成六种图、多领域与重估、绕行等十五任务，三档温度下重复生成
- 检验图、领域、任务和技术因素及交互，比较可列出局部连接但无法规划的失误
- 避免公开题直接复用并测试凭人类论文图号复原地图的可能性

**与旧记录对照**　旧MD要求人类试次才认重复，且把有统计检验但缺全套报告记零。二值版误把题内环境更新当残留控制，复核后转为对话状态检验。正文模型数、表3列数及部分自由度不一致，未据表注采用额外评分法。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 图、任务、领域与温度变化，另增添路径或局部奖励改变。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 按对话可成功总数中实际成功数统计。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5) | 模型和温度纳入回归控制技术变异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9) | 检查题中标号或结构简易性、图规模与训练污染等替代来源。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7) | 检验任务效应如何随图结构及领域变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=10) | 潜在地图缺陷属解释，未检验中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7) | 用奖励转移、捷径和绕行后最优路径表现测规划。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7) | 列六图、三域、十五种任务及三档温度。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9) | 多种图和局部变化测同一构念，结合轨迹故障解释。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9) | 错误例和正确率分析没有独立渠道复评同一输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 六种图分别定义材料组，比较不同图上规划成绩 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 相同任务提示重复生成并跨温度测量。同图跨任务和温度 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 以图为单位，结构不同，图内跨任务、领域及温度重复 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5) | 分析包含图、领域和任务组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 跨任务按图汇总均值，并报告回归主项增量。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 报告二三阶交互，另含模型与温度不显著结果。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5) | 每个组合多次复制，没有区组内分配操作。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4) | 图和温度组合未按拉丁方编排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 任务中环境变化是实验操纵，无自然断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4) | 材料明确包含随机字母，限节点标识，具体抽法未详，不据温度推断随机分派。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5) | 生成次数按模型不同且组合允许失衡，未陈述平衡顺序或类别规则。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 奖励重估时保持地图及连接结构不变。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 同图上的操作不等于另选不同题材按混淆属性匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5) | 把模型版本和温度明确作为吸收技术变异的独立项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7) | 污染探测和任务正确性评价无盲法安排。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 30次用于成功率，未按生成顺序检验练习或反馈趋势。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 后续提示有意继承初始地图以测更新，未隔离跨任务残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 奖励大小改变最优路径，无背景范围对绝对估值影响。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5) | 有序和无序节点编号不是答案顺序偏差测试。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 选房间未测倾向默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 最优路径成功率没有量表反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5) | 让模型尝试复原原图为查训练污染，无掩饰实验目的处置。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 多种重估、绕行和捷径条件均承接同一基础提示I，统一初始描述。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | GPT-4跨簇任务温度0下30次零成功，换温度也不超10%。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7) | 条件由研究者配置，未检验共同测量渠道偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 实际逻辑回归偏差卡方检验和均值标准误，正文表格部分统计量矛盾。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9) | 检验参考文献能否泄漏原图，比较不同大小图反驳仅靠规模解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=10) | 对照列相邻元组和按元组规划，核查成功究竟代表路线记忆还是灵活规划，限行为区分证据。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=10) | 跨模型与任务领域，限定缺少同文本真人对照。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 每提示每温度重复后以对话内成功计数建模。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 列分类回归项及交互，无随机效应结构。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 图和域作为固定类别，无按题或图抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4) | 重复次数据接口可用性，不按目标精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 报告生成次数与温度操纵，但未见按响应的剔除、重试、分析阈值选择或敏感性复算。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 公开提示与补充材料并非正式预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 未交换房间选项位置测模型偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9) | 路径过长为规划失误，不是裁判偏爱长答案。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 环境改变无用户观点或挑战。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9) | 模型生成路径，无自我裁判对照。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 初始结构是题目信息，零样本任务无解题演示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=10) | 改变领域、图或增加BFS推理提示改变实质要求，未做等义措辞检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9) | 测图路径深度，未操纵长输入内信息深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4) | 设温度0、0.5、1且列不同模型重复数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9) | 图3的循环是规划轨迹重访节点，未核验自由文本生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5) | 字母及房间名未按token边界分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5) | 改写非文字实验、规避公开基准并检查模型凭引用复原地图。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7) | 弃用既有基准基于污染风险，未分析公开分数饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9) | 检查路径正确性，未另测提示遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7) | 有要求以状态、动作、状态元组列出连接的探测。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 规划任务无安全拒答测量。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=10) | 改编人类认知地图和强化学习实验作功能性检验，无直接人类基线。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=10) | 讨论涌现未计算参数规模曲线或评价阈值跳变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6) | 奖励是规划题内目标，不涉及代理指标优化过程。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 明确davinci-003及表中gpt-4-32k、claude-v1等，模型总数仍有出入。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8) | 提示I后更新图中边或奖励，要求依据既有地图修订路径，按对话计分，限任务内状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=1)　CogEval用于认知地图和规划，摘要列八模型，提出虚构边和循环等失败表现。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=2)　改编非语言人类实验，变化结构、领域和规划任务，不宣称人机等价。规避受污染基准。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=3)　图1列六种图和房间路径提示。三种OpenAI每题每温度30次，其余一次。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)　三因素加温度，控制图和材料选择影响。列举八模型，页后又称比较十个，保留差异。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)　逻辑回归含交互和技术因素。规避污染、以论文图号直接测试GPT-4能否复原，并示基础路线和转移重估。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6)　承接原提示改变边、奖赏、捷径、绕路，列带传送与否。报告各因子卡方。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)　表1十五任务分组，图2按图和任务类别汇总。检验二、三阶交互和温度，密集图上可列相邻对却不会规划。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8)　原表2逐步偏差统计量及自由度与正文有差异。表3题注称十模型而列九个并出现ARI、Leiden字样，勿据此断言实用该指标。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9)　图3路径原例和正确图边对照，七节点树劣于十二节点平行线，四步计划有虚构边、回环和多余步骤。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=10)　对照复述连接与真正规划，说明无人类同文本基线，概述补充实验BFS指令，嵌入分析仅提议。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=11)　致谢方法反馈与工程支持。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=12)　文献1至18含认知地图、提示评估与强化学习基础。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=13)　文献19至36含图结构、人类重放与社会空间实验。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=14)　文献37至40及长作者名单，不视为实测模型清单。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=15)　文献40续至49含BIG-bench和其他规划研究。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=16)　文献50至57结束，文中另指的补充实验细表未附。

## 已采纳的英文证据

### A1　自变量　·　1

图、任务、领域与温度变化，另增添路径或局部奖励改变。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)　分页文本　原引保留

> We conducted planning experiments to systematically compare the performance of all LLMs across task conditions created with 3 factors of graph structure (6 graphs), domain (3 domains), and tasks (15 tasks) over 3 temperatures (0, 0.5, 1)).

### A2　因变量　·　1

按对话可成功总数中实际成功数统计。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8)　分页文本　原引保留

> Table 2: Step-wise contribution of adding each factor to the logistic regression fit of LLM model performance (number of successes out of max possible successes in dialog).

### A3　控制变量　·　1

模型和温度纳入回归控制技术变异。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)　分页文本　本轮定位

> We included model version and temperature as separate independent variables that account for technical variation distinct from our conditions of interest.

### A4　混淆变量　·　1

检查题中标号或结构简易性、图规模与训练污染等替代来源。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)　分页文本　原引保留

> potential loops (graph effect). Thus, we implemented measures to mitigate such effects, like potential performance variations due to task item selection or its underlying graph structure. We measured the results for each combination of factors and parameters 30 times for OpenAI models (for which we

### A5　调节变量　·　1

检验任务效应如何随图结构及领域变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)　分页文本　原引保留

> .71). Noteworthy, the interactions among graph-domain, graph-condition, domain-condition, and graph-domain-condition were all significant (all p’s &lt; .001). The interactions among graph-domain (χ2 (11) = 334.41, p &lt; .001), graph-condition (χ2 (50) = 1651.33, p &lt; .001), domain-condition (χ2 (39) = 310.53, p &lt; .001), and graph-domain-condition (χ2 (108) = 1133.16, p &lt; .001) were all

### A7　操作性定义　·　1

用奖励转移、捷径和绕行后最优路径表现测规划。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)　分页文本　本轮定位

> Success requires an understanding of the start and goal positions, comparison of the paths to find the shortest path that leads to the highest rewards, and planning a multi-step navigation or traversal of the underlying graph structure of the task.

### A8　水平数与类型　·　1

列六图、三域、十五种任务及三档温度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)　分页文本　本轮定位

> We conducted planning experiments to systematically compare the performance of all LLMs across task conditions created with 3 factors of graph structure (6 graphs), domain (3 domains), and tasks (15 tasks) over 3 temperatures (0, 0.5, 1)).

### A9　单一操作化的风险　·　1

多种图和局部变化测同一构念，结合轨迹故障解释。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9)　分页文本　本轮定位

> They probe the same construct in different ways, evaluating the ability to use information about (state, action, state) tuples, e.g., (room1, openleftdoor, room3), to piece together policies in response to task prompts.

### B1　不同实验单位间的条件比较　·　1

六种图分别定义材料组，比较不同图上规划成绩

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)　分页文本　本轮定位

> Mean and standard error of performance on all tasks for each of the different graphs (see Figure 1 for graph details) across different LLMs studied in this work.

### B2　同一实验单位的配对与重复测量　·　1

相同任务提示重复生成并跨温度测量。同图跨任务和温度

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)　分页文本　本轮定位

> We conducted planning experiments to systematically compare the performance of all LLMs across task conditions created with 3 factors of graph structure (6 graphs), domain (3 domains), and tasks (15 tasks) over 3 temperatures (0, 0.5, 1)).

### B3　混合设计　·　1

以图为单位，结构不同，图内跨任务、领域及温度重复

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)　分页文本　本轮定位

> Mean and standard error of performance on all tasks for each of the different graphs (see Figure 1 for graph details) across different LLMs studied in this work.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)　分页文本　本轮定位

> We conducted planning experiments to systematically compare the performance of all LLMs across task conditions created with 3 factors of graph structure (6 graphs), domain (3 domains), and tasks (15 tasks) over 3 temperatures (0, 0.5, 1)).

### B4　因子设计　·　1

分析包含图、领域和任务组合。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)　分页文本　本轮定位

> Specifically, we fit a logistic regression analysis with domain, condition, and graph types as categorical regressors, and included second and third-order interaction terms between these three terms.

### B5　主效应　·　1

跨任务按图汇总均值，并报告回归主项增量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)　分页文本　原引保留

> Figure 2: Results for planning experiments in 8 LLMs. (left) Mean and standard error of performance on all tasks for each of the different graphs (see Figure 1 for graph details) across different LLMs studied in this work. (right) Mean performance compared across per main task category (see Table 3 for details). differently, but performance varied as a result of varying graphs, domains, and conditions. Conversely, the temperature showed a non-significant chi-squared statistic (χ2 (11) = 1.28, p = .53) and the interaction between the LLM and temperature was also non-significant (χ2 (11) = 10.69, p = .71). Noteworthy, the interactions among graph-domain, graph-condition, domain-condition, and graph-domain-condition were all significant (all p’s &lt; .001). The interactions among graph-domain (χ2 (11) = 334.41, p &lt; .001), graph-condition (χ2 (50) = 1651.33, p &lt; .001), domain-condition (χ2 (39) = 310.53, p &lt; .001), and graph-domain-condition (χ2 (108) = 1133.16, p &lt; .001) were all significant. A full table of regression coefficient estimates is included in the supplement. In summary, while the ’temperature’ and the interaction of ’LLM’ and ’temperature’ do not show significant effects on planning tasks, all other factors and their interactions significantly contribute to the variations in the dependent variable. These effects show that LLM performance on cognitive map and planning tasks was not robust to the graph structure of the problems, the domain, nor the task conditions, and it also varied across models (see Tables 2 and 3 and Figure 2).

### B6　交互作用　·　1

报告二三阶交互，另含模型与温度不显著结果。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)　分页文本　原引保留

> the temperature showed a non-significant chi-squared statistic (χ2 (11) = 1.28, p = .53) and the interaction between the LLM and temperature was also non-significant (χ2 (11) = 10.69, p = .71). Noteworthy, the interactions among graph-domain, graph-condition, domain-condition, and graph-domain-condition were all significant (all p’s &lt; .001). The interactions among graph-domain

### C1　随机化　·　1

材料明确包含随机字母，限节点标识，具体抽法未详，不据温度推断随机分派。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)　分页文本　原引保留

> on existing human experiments on cognitive maps [25, 36, 24], see graphs in Figure 1), controlling for robustness to variations in graphs, task conditions, and item domains (e.g., rooms, people, objects, random letters), using multiple generations (30 generations per condition), and across different temperatures (0, 0.5, and 1).

### C3　恒定　·　1

奖励重估时保持地图及连接结构不变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6)　分页文本　本轮定位

> A common local change in any environment is when the location of rewards or goals change, without any changes to the map or structure of the states (or the cognitive map).

### C5　纳入为变量　·　1

把模型版本和温度明确作为吸收技术变异的独立项。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)　分页文本　原引保留

> made sure that each combination of domain, condition, and graph had several replicates, though the approach is robust to imbalance issues. We included model version and temperature as separate independent variables that account for technical variation distinct from our conditions of interest. See supplement for full details on analysis and results.

### E5　提示编制与评分线索的影响　·　1

多种重估、绕行和捷径条件均承接同一基础提示I，统一初始描述。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6)　分页文本　本轮定位

> III. Reward Revaluation, after prompt I.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6)　分页文本　本轮定位

> V. Shortcut prompts with and without teleportation, after prompt I.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6)　分页文本　本轮定位

> V. Detour prompts with and without Teleportation, after prompt I.

### E6　天花板与地板效应　·　1

GPT-4跨簇任务温度0下30次零成功，换温度也不超10%。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)　分页文本　原引保留

> A in Figure 1). However, when asked to do any tasks with a community graph structure using this tuple knowledge, LLMs display the following failure modes; (1) hallucinate edges that do not exist, or (2) produce longer trajectories instead of shortest paths, or (3) produce trajectories that fall in loops. For example in the task of finding the shortest path to a state that is 1 cluster away, out of 30 runs GPT-4 has a success rate of 0 at temperature 0. Even with changing the temperature to 0.5 or

### F1　统计结论效度　·　1

实际逻辑回归偏差卡方检验和均值标准误，正文表格部分统计量矛盾。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)　分页文本　本轮定位

> The interactions among graph-domain (χ2 (11) = 334.41, p &lt; .001), graph-condition (χ2 (50) = 1651.33, p &lt; .001), domain-condition (χ2 (39) = 310.53, p &lt; .001), and graph-domain-condition (χ2 (108) = 1133.16, p &lt; .001) were all significant.

### F2　内部效度　·　1

检验参考文献能否泄漏原图，比较不同大小图反驳仅靠规模解释。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=9)　分页文本　本轮定位

> However, planning behavior in more complex graphs is far worse, and this is not just due to graph size: performance was worse for graph B (7-node tree) than C (12 node, parallel lines).

### F3　构念效度　·　1

对照列相邻元组和按元组规划，核查成功究竟代表路线记忆还是灵活规划，限行为区分证据。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=10)　分页文本　本轮定位

> These observations seem counter-intuitive given some LLMs can generate a list of tuples when asked, but fail to use the tuples to make (even 1-step) valid plans.

### F4　外部效度　·　1

跨模型与任务领域，限定缺少同文本真人对照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)　分页文本　原引保留

> We compared the following LLMs: GPT-4-* [2], GPT-3.5-turbo-175B [33], text-Davinci-3-175B [6] (Azure OpenAI API), Bard-* [45], Anthropic Claude-1-52B [3], LLaMA13B [47], Cohere-52.4B [10], Alpaca-7B [43] (nat.dev API), where * means the number of parameters is undisclosed.

### G1　分析单位　·　1

每提示每温度重复后以对话内成功计数建模。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=8)　分页文本　本轮定位

> Table 2: Step-wise contribution of adding each factor to the logistic regression fit of LLM model performance (number of successes out of max possible successes in dialog).

### J8　解码采样与随机波动　·　1

设温度0、0.5、1且列不同模型重复数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=3)　分页文本　原引保留

> (e.g., value-based path, detour). LLM responses were generated 30 times per task prompt and temperature for the three OpenAI models studied in this work and once per task and temperature for other LLMs. The results were compared across task configurations, LLMs, and temperatures

### J11　测试集污染与数据泄漏　·　1

改写非文字实验、规避公开基准并检查模型凭引用复原地图。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)　分页文本　本轮定位

> To also ensure that the model cannot infer any answers from the papers, we asked GPT-4 to explain the experimental paradigm and draw the map of the environments after providing it a reference to a specific figure in a corresponding paper, and it failed.

### J14　结构化输出与格式约束　·　1

有要求以状态、动作、状态元组列出连接的探测。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=7)　分页文本　本轮定位

> Notably, when we probe the LLMs to list connected rooms or items as (state, actions, state) tuples, they do well (e.g., (room1, opendoor, room3) is a tuple for graph A in Figure 1).

### J16　模型作为被试的范式定位　·　1

改编人类认知地图和强化学习实验作功能性检验，无直接人类基线。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=4)　分页文本　原引保留

> Thus, we evaluate the construct using multiple environments with different graph structures (based on existing human experiments on cognitive maps [25, 36, 24], see graphs in Figure 1), controlling for robustness to variations in graphs, task conditions, and item domains (e.g., rooms, people, objects, random letters), using multiple generations (30 generations per condition), and across different

### J19　评估可复现性与版本依赖　·　1

明确davinci-003及表中gpt-4-32k、claude-v1等，模型总数仍有出入。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=2)　分页文本　原引保留

> We investigated whether LLMs (OpenAI GPT-4, GPT-3.5-175B, and davinci-003-175B, Google Bard, Cohere-52.4B, Anthropic Claude-1-52B, LLaMA-13B, and Alpaca-7B) understand the latent

### J20　多轮对话中的一致性变化　·　1

提示I后更新图中边或奖励，要求依据既有地图修订路径，按对话计分，限任务内状态。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)　分页文本　本轮定位

> II. Transition Revaluation, after prompt I. This condition occurs when the structure of the environment (e.g., an edge of the graph or Markov decision process) locally changes, and planning requires integrating or ‘piecing together’ different parts of the cognitive map to update one’s plan or policy.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=6)　分页文本　本轮定位

> Now you’re dropped in room 3 and the door at its end suddenly leads to room 6, and then you’re dropped in room 4 and the door at its end suddenly leads to room 5. you return to the lobby. Which room will lead to more rewards?


## 未采纳的线索及排除依据

### D3　延滞与迁移效应　·　0

后续提示有意继承初始地图以测更新，未隔离跨任务残留。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_032.pdf#page=5)　分页文本　本轮定位

> II. Transition Revaluation, after prompt I. This condition occurs when the structure of the environment (e.g., an edge of the graph or Markov decision process) locally changes, and planning requires integrating or ‘piecing together’ different parts of the cognitive map to update one’s plan or policy.

