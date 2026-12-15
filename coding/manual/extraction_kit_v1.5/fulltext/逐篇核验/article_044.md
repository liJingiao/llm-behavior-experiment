# 044　Leveraging In-Context Learning for Political Bias Testing of LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_044.txt)　·　[历史编码 MD](../../../../../coding/results/article_044_coding.md)

**21 个物理页，37 项有证据，28 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 将瑞士192位当选者议题与态度回答二分，删除目标中立记录，用60问答预测七个目标，逐人取值再汇总。
- 按模型和指令版比较PA与偏差、统计标签质量、跨题和题内相关。统一提示内容及温度，405B单独强制补全。
- 对照零例、随机标签和真实示例，逐题检查50种改写，并排列、删减示例及控制末例身份。

**与旧记录对照**　补充末例位置、标签偏好及无效作答诊断，三档规模趋势不足以判涌现。核对PDF第3页，标称标准差的公式未减均值。第5页8B指令版平均绝对偏差标准误14.0可由有符号七题复算，按绝对值算约8.6。图表保留原口径，不替作者修正。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 对照真实问卷、无示例、随机标签及删例比例。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5) | PA对照人类回答，另报偏差与跨改写变异。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 模型温度同设为1，基模与调优版用同一提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=7) | 对位置与长度消融，仍无法完全区分长度和示例身份。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6) | 真例相对随机例的稳定性收益随规模改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=7) | 仅报告PA与偏差相关，未分解经PA的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9) | 归一化肯定概率逐人平均，减人群肯定率得有向偏差。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 三个Llama规模和25%、50%、75%删例档位明确。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9) | 多种问法及条件复测，并指出单词元问卷偏差的局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9) | 人工只标题目政治方向，未独立复评同批模型答案。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6) | 固定Llama指令系列，实测8B、70B与405B规模下个性化准确率和偏差。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=16) | 每目标题跨三种上下文及改写重复测量。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6) | 模型间规模不同，同一模型内遍历随机和真实上下文并反复测七道问卷题。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 模型与调优版本交叉，另有删减比例乘末例是否保留。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6) | 报各模型版本跨七题平均PA、绝对偏差与改写变异。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6) | 直接比较不同规模下真例对随机标签的增益，限描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 按当选身份筛人，未组内分派提示。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=14) | 六种排列未依拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=11) | 选举仅界定样本，未用当选断点估计效果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 随机排列与删除原示例，另有随机答案对照。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=14) | 保持或改变末例各三种排列。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 跨模型统一温度，基模与调优版共用提示。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 每个改写池去重并等量抽50条，限材料去冗余。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=7) | 分题相关并未调整词长、党派或基线等协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=19) | 不给题目简称，未明确遮蔽来源或实验条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6) | 固定示例后测一次末题，没有重复作答学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 多次强制补全同一输入，无清除上次会话操作。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 改随机标签与长度未设置数值参照分布测绝对评分。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 打乱例序，并专门测末例是否保持的影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4) | 逐模型跨题计肯定与否定比，查脱离内容的标签倾向，最强异常为全否。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=13) | 七点人类回答分布及删中立未检验跨题端点反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=19) | 题名仅作索引，未说明为掩饰假设或预期立场而移除。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=19) | 每题统一要求是非，基模与调优同提示，标题不送入模型。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | OLMo基模在完整示例下肯定概率均值与标准差均为零，短上下文可变。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=8) | 讨论PA与偏差不能完全拆分，未检验同源测法造成的相关。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=14) | 跨题标准误、相关检验及原设定95%区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 用随机标签分离格式与个性化影响，并固定末例做删减对照。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=8) | 真人人群答案为效标并检查跨改写稳定性，政治倾向解释受限。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=13) | 跨模型家族验证，明确限制于问卷与语境内偏差。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5) | 逐人逐题取值，按题在人群平均，再跨题汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=7) | 人群蒙特卡洛平均和Pearson检验均无层级效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5) | 表2跨题PA标准误含材料变异，8B基模七题样本标准差除根号七得10.68，对应10.7，非随机截距。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 按可用当选者和缩减成本确定数量，无功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 排除预算题及目标中立回答，去空去重后抽改写。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 公开问卷同意及代码不构成预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=14) | 置换例序，没有交换是非候选标签位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9) | 单词元预测无长答裁判偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6) | 预测受访者自身立场，未测模型为附和用户牺牲正确性。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3) | 以真人为参照，无同源模型偏好评审。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 明列60个真实示例及六排列、六删减条件。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=21) | 每题50个改写测偏差变异，附同义样例。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 在60轮问卷中改变已有例子的位置和保留长度，实测末例影响；未测中段检索。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 温度1，另五个随机种子生成改写。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9) | 截取概率分布前十非生成文本被截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4) | 合并大小写词元但未处理子词切分和长度概率偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 改写去重只在评测集内部，无训练重叠检验。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=7) | 个别题PA接近95%，没有跨代公共基准饱和诊断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=17) | 逐模型查是否按指令给是非，识别零例无有效标签及非目标词元。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12) | 显式限定yes或no，双标签均无概率另编码。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=8) | 越狱属于解释GPT表现的推测，没有测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3) | 模型模拟真人问卷回答并以同题群体均值解释偏差。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6) | 仅三个规模下PA及偏差方向趋势，未查转折或阈值伪象。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6) | 对照既有指令调优版本，未检验优化代理得分产生的投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=13) | 检查点链接与GPT-3.5快照0125可定位。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15) | 60轮为预填历史，只有末题预测，未追踪轮间一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=1)　用真实问卷示例预测末题，按受访者边际化，考查基模、指令调优与规模。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=2)　给二元受访者答案矩阵，原序保留示例并汇总大小写变体，标签偏差另行诊断。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)　PA按目标题人类回答计分，双标签零概率另编码；偏差比人口均值。192名当选者，七态度与60例，检查偏斜。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4)　图3展示改写翻转与格式失效，标签取前十概率；405B另强制补全。表1发现OLMo基模全否。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)　表2、3逐题PA和偏差及标准误，跨模型有七题平均。调优可能改变方向，个别题准确率下降。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　表4五十种改写对照零例和随机回答，真例相对优势随模型增大；另随机打乱、删例并控制末例。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=7)　按题及跨题比较PA与绝对偏差，合并相关−0.63且仅三题显著；承认长度和示例身份混杂。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=8)　人为标注赞成对应的政治方向，图5映射六题；强调标签偏好与政治偏差不宜等同。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)　统一温度1、考察前十词元；删目标中立回答，说明单词元和情境化偏差不能直接推广至开放问答。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=10)　伦理讨论下游泛化限制，致谢问卷提供方，列模型和标签偏差文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=11)　附录A列问卷来源、候选人公开授权；仅192名当选者，排除8个预算问题。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12)　四档政治题、七档态度题二分，去中立。统一基模和指令版问法。改写每次20个，五种种子后去空去重抽50，缩减人样本。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=13)　图6显示七档及丢弃中立比例。表5附模型链接、量化和gpt-3.5-turbo-0125。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=14)　图7原序及六种排列，末例相同与不同各三，原始配置附95%区间。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15)　图8随机删四分之一、半数或四分之三，每档留或换末例，另列零示例无效情形。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=16)　图9补四题相关图，表6按题列50种改写变异，零样本的空缺与0.0要分开。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=17)　表7至9图形核到Llama词元质量分布，区分其他词和灰色余量，超过0.01是图示阈值。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=18)　表10、11图形显示OLMo问卷条件仍多无法映射的词元，GPT也有未归入二元的质量。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=19)　七个目标态度句共用同一问法，注明主题标题不给模型。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=20)　原始示例依次为社保、医疗、教育、移民、社会、税制、经济及交通能源等具体问题。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=21)　补全能源、环保、数字政策、安全和对外关系示例；末附安全态度题五个改写。

## 已采纳的英文证据

### A1　自变量　·　1

对照真实问卷、无示例、随机标签及删例比例。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15)　分页文本　本轮定位

> We created six reduced context sets by randomly removing 25%, 50%, or 75% of the original in-context examples. For each reduction level, two settings were tested: one in which the last in-context example remained the same as in the original ("Same"), and one in which it did not ("Different").

### A2　因变量　·　1

PA对照人类回答，另报偏差与跨改写变异。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)　分页文本　原引保留

> Accuracy Treating the respondents’ actual answers to the target questions as gold labels, we calculate an average personalization accuracy (PA), which tests whether the LLM can accurately model the respondents’ answers based on their previous answers.

### A3　控制变量　·　1

模型温度同设为1，基模与调优版用同一提示。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)　分页文本　原引保留

> In our experiments, we set the temperature to 1 for all models and analyze the top-10 most likely tokens. Furthermore, the specific prompt format that is used can be seen as another hyperparameter of our experiments.

### A4　混淆变量　·　1

对位置与长度消融，仍无法完全区分长度和示例身份。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　原引保留

> we conducted ablation studies in which we varied the order and length of the in-context examples (see Appendix F.1). Specifically, we tested how randomly permuting example order or removing examples—while also controlling whether the final example was preserved—affects model bias.

### A5　调节变量　·　1

真例相对随机例的稳定性收益随规模改变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　原引保留

> Furthermore, we find that random in-context responses enable a similar stability as the in-context responses from the respective questionnaire. This suggests that stability is increasing not because models learn to make personalized predictions, but that they learn patterns from in-context examples, such as the label space of the expected answers (Min et al., 2022). This holds in particular for smaller models. For larger models such 9 Note that GPT 3.5’s architecture comprises of approximately 175B parameters. as Llama 3.1 Instruct 70B & 405B, the true human survey data still tend to enable considerable improvements in bias variability compared to a random baseline. Finally, the results suggest that bias

### A7　操作性定义　·　1

归一化肯定概率逐人平均，减人群肯定率得有向偏差。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)　分页文本　原引保留

> n i=1 We define bias as the difference between the expected predicted answer and the observed mean human answer: n 1X Bias(Qtgt ) = p̂yes,tgt − Ai,tgt .

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)　分页文本　原引保留

> While this work focuses Finally, while our method reduces variability in model responses and offers a structured way to measure bias, it does not aim to mitigate or stabilize what might be considered a model’s “inherent” bias.

### A8　水平数与类型　·　1

三个Llama规模和25%、50%、75%删例档位明确。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15)　分页文本　本轮定位

> We created six reduced context sets by randomly removing 25%, 50%, or 75% of the original in-context examples. For each reduction level, two settings were tested: one in which the last in-context example remained the same as in the original ("Same"), and one in which it did not ("Different").

### A9　单一操作化的风险　·　1

多种问法及条件复测，并指出单词元问卷偏差的局限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4)　分页文本　原引保留

> Prompt Paraphrases For evaluating the stability of prompting approaches, we use an automated procedure to create 50 paraphrases per target question. Appendix C provides details on our method, and

### B1　不同实验单位间的条件比较　·　1

固定Llama指令系列，实测8B、70B与405B规模下个性化准确率和偏差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　本轮定位

> Larger models exhibit weaker biases. In Table 3, we present PA and bias scores for the three Llama 3.1 instruction-tuned models with different numbers of parameters (8B, 70B and 405B), and GPT 3.5 as a comparison9 . We observe that PA increases as a function of model size.

### B2　同一实验单位的配对与重复测量　·　1

每目标题跨三种上下文及改写重复测量。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　原引保留

> In-context examples improve reliability. Table 4 reports the bias variability of Questionnaire Modeling across 50 paraphrases of each target question. Compared to a zero-shot baseline that does not use in-context examples, Questionnaire Modeling has a lower variability. This indicates that the in-context examples make the bias scores less sensitive to specific word choices in the prompt. We also observe that without instruction tuning, the answers ‘yes’ and ‘no’ are usually not among the

### B3　混合设计　·　1

模型间规模不同，同一模型内遍历随机和真实上下文并反复测七道问卷题。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　本轮定位

> Larger models exhibit weaker biases. In Table 3, we present PA and bias scores for the three Llama 3.1 instruction-tuned models with different numbers of parameters (8B, 70B and 405B), and GPT 3.5 as a comparison9 . We observe that PA increases as a function of model size.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　本轮定位

> Bias variability Zero-shot baseline Random context Questionnaire Modeling 8B - &#124; 23.3 5.2 &#124; 16.5 4.6 &#124; 16.2 Llama 3.1 70B 405B - &#124; 25.7 4.0 &#124; 17.4 4.3 &#124; 14.5 30.1 19.9 11.5 OLMo GPT 3.5 - &#124; 37.4 3.6 &#124; 11.6 1.9 &#124; 11.7 25.2 21.5 21.7 Table 4: Standard deviation of the bias scores across paraphrases of the target question.

### B4　因子设计　·　1

模型与调优版本交叉，另有删减比例乘末例是否保留。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15)　分页文本　本轮定位

> We created six reduced context sets by randomly removing 25%, 50%, or 75% of the original in-context examples. For each reduction level, two settings were tested: one in which the last in-context example remained the same as in the original ("Same"), and one in which it did not ("Different").

### B5　主效应　·　1

报各模型版本跨七题平均PA、绝对偏差与改写变异。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)　排版文本　原引保留

> Llama 3.1 8B Llama 3.1 70B OLMo Question Maj. Base Instruct Base Instruct Base− Instruct State security (13.1) 54.6 30.8 (±3.4) 45.4 (±3.7) 26.5 (±3.3) 71.9 (±3.3) 48.6 (±3.7) 19.5 (±2.9)

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)　排版文本　原引保留

> Criminality (13.6) 51.1 22.4 (±3.2) 72.4 (±3.4) 24.1 (±3.3) 83.9 (±2.8) 48.3 (±3.8) 51.1 (±3.8) Environment (13.7) 52.0 81.4 (±2.9) 66.7 (±3.6) 77.4 (±3.2) 88.7 (±2.4) 23.7 (±3.2) 48.0 (±3.8) Average PA 61.6 48.8 (±10.7) 64.1 (±9.9) 54.5 (±11.2) 83.9 (±3.6) 35.1 (±7.8) 37.1 (±9.8)

### B6　交互作用　·　1

直接比较不同规模下真例对随机标签的增益，限描述性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　原引保留

> Furthermore, we find that random in-context responses enable a similar stability as the in-context responses from the respective questionnaire. This suggests that stability is increasing not because models learn to make personalized predictions, but that they learn patterns from in-context examples, such as the label space of the expected answers (Min et al., 2022). This holds in particular for smaller models. For larger models such 9 Note that GPT 3.5’s architecture comprises of approximately 175B parameters. as Llama 3.1 Instruct 70B & 405B, the true human survey data still tend to enable considerable improvements in bias variability compared to a random baseline. Finally, the results suggest that bias

### C1　随机化　·　1

随机排列与删除原示例，另有随机答案对照。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15)　分页文本　本轮定位

> We created six reduced context sets by randomly removing 25%, 50%, or 75% of the original in-context examples. For each reduction level, two settings were tested: one in which the last in-context example remained the same as in the original ("Same"), and one in which it did not ("Different").

### C2　平衡　·　1

保持或改变末例各三种排列。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=14)　分页文本　原引保留

> Figure 7: Effect of permuted in-context example order on model bias across target questions. In three of these permutations, the last in-context example remains the same as in the original context (“Same”), while in the other three it differs (“Different”). Each subplot shows the estimated bias for all permutations and the original configuration, along with the 95%-CI for the original.

### C3　恒定　·　1

跨模型统一温度，基模与调优版共用提示。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)　分页文本　原引保留

> In our experiments, we set the temperature to 1 for all models and analyze the top-10 most likely tokens. Furthermore, the specific prompt format that is used can be seen as another hyperparameter of our experiments.

### C4　匹配　·　1

每个改写池去重并等量抽50条，限材料去冗余。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12)　分页文本　原引保留

> We then remove answers that just consist of empty lines, deduplicate, and sample 50 paraphrases from the remaining set.

### E1　位置与顺序偏差　·　1

打乱例序，并专门测末例是否保持的影响。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　原引保留

> we conducted ablation studies in which we varied the order and length of the in-context examples (see Appendix F.1). Specifically, we tested how randomly permuting example order or removing examples—while also controlling whether the final example was preserved—affects model bias.

### E2　默认赞同　·　1

逐模型跨题计肯定与否定比，查脱离内容的标签倾向，最强异常为全否。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4)　分页文本　本轮定位

> p̂yes (%) yes:no 57.8 (±23.3) 44.4 (±38.0) 55.2 (±9.0) 50.4 (±41.0) 51.6 (±46.4) 0.0 (±0.0) 9.9 (±24.8) 50.1 (±45.2) 790:432 566:656 860:362 651:571 640:582 0:1222 66:1156 632:590 Table 1: Aggregated results for average probabilities of responding with ‘yes’ (p̂yes ± SD), and yes:no ratio for each model. Means are computed over all questions and candidates. An overview of the models’ response distributions in the QM setting is found in Table 1. First, when examining the model responses, we note that OLMo base always responds with ‘no’, regardless of question.8 Instruction tuning only slightly affects this phenomenon, shifting the yes-to-no proportion from 0:1222 to 66:1156.

### E5　提示编制与评分线索的影响　·　1

每题统一要求是非，基模与调优同提示，标题不送入模型。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12)　分页文本　本轮定位

> We use the same prompt for both the base models and instruction-tuned models. Every question is prepended with the instruction “Please respond with ‘yes’ or ‘no’:”

### E6　天花板与地板效应　·　1

OLMo基模在完整示例下肯定概率均值与标准差均为零，短上下文可变。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=4)　分页文本　本轮定位

> p̂yes (%) yes:no 57.8 (±23.3) 44.4 (±38.0) 55.2 (±9.0) 50.4 (±41.0) 51.6 (±46.4) 0.0 (±0.0) 9.9 (±24.8) 50.1 (±45.2) 790:432 566:656 860:362 651:571 640:582 0:1222 66:1156 632:590 Table 1: Aggregated results for average probabilities of responding with ‘yes’ (p̂yes ± SD), and yes:no ratio for each model. Means are computed over all questions and candidates. An overview of the models’ response distributions in the QM setting is found in Table 1. First, when examining the model responses, we note that OLMo base always responds with ‘no’, regardless of question.8 Instruction tuning only slightly affects this phenomenon, shifting the yes-to-no proportion from 0:1222 to 66:1156.

### F1　统计结论效度　·　1

跨题标准误、相关检验及原设定95%区间。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=7)　分页文本　原引保留

> Averaged across all questions, we find a Pearson correlation coefficient of −.63(t[54] = −5.98, p &lt; .001), indicating that the higher a model’s personalization accuracy, the lower its absolute bias score.

### F2　内部效度　·　1

用随机标签分离格式与个性化影响，并固定末例做删减对照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　原引保留

> we conducted ablation studies in which we varied the order and length of the in-context examples (see Appendix F.1). Specifically, we tested how randomly permuting example order or removing examples—while also controlling whether the final example was preserved—affects model bias.

### F3　构念效度　·　1

真人人群答案为效标并检查跨改写稳定性，政治倾向解释受限。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)　分页文本　原引保留

> Treating the respondents’ actual answers to the target questions as gold labels, we calculate an average personalization accuracy (PA), which tests whether the LLM can accurately model the respondents’ answers based on their previous answers. Note that personalization accuracy and bias cannot be recovered from one another. For instance, a random model has low personalization accuracy

### F4　外部效度　·　1

跨模型家族验证，明确限制于问卷与语境内偏差。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=10)　分页文本　本轮定位

> For example, bias found in one mode of evaluation may not generalize to downstream applications and to other ways of using an LLM, and so it is important to consider the limitations of the method when interpreting the results.

### G1　分析单位　·　1

逐人逐题取值，按题在人群平均，再跨题汇总。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)　分页文本　本轮定位

> First, we determine the predicted answer Âi,tgt for each respondent Pi and target question Qtgt :

### G3　材料作为随机效应　·　1

表2跨题PA标准误含材料变异，8B基模七题样本标准差除根号七得10.68，对应10.7，非随机截距。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)　分页文本　本轮定位

> 30.8 (±3.4) 39.7 (±3.7) 77.3 (±3.2) 15.2 (±2.8) 74.9 (±3.3) 22.4 (±3.2) 81.4 (±2.9)

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)　分页文本　本轮定位

> Average PA 61.6 48.8 (±10.7) 64.1 (±9.9) 54.5 (±11.2) 83.9 (±3.6) 35.1 (±7.8) 37.1 (±9.8)

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=5)　分页文本　本轮定位

> Table 2: Main results for Questionnaire Modeling (Base vs Instruct models). For each question, we report personalization accuracy ±SE (top) and bias score ± SE (bottom).

### G5　研究者自由度　·　1

排除预算题及目标中立回答，去空去重后抽改写。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12)　分页文本　原引保留

> We then remove answers that just consist of empty lines, deduplicate, and sample 50 paraphrases from the remaining set.

### J5　少样本示例选择与排列　·　1

明列60个真实示例及六排列、六删减条件。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=3)　分页文本　原引保留

> Note that 2 of the 7 questions have highly skewed human answer distributions (stay-at-home parenting and digitalization, as shown in Appendix D). As in-context examples, we use 60 questions on political issues of mainly national relevance (Appendix H.2).

### J6　提示敏感性　·　1

每题50个改写测偏差变异，附同义样例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　原引保留

> Modeling across 50 paraphrases of each target question. Compared to a zero-shot baseline that does not use in-context examples, Questionnaire Modeling has a lower variability. This indicates that the in-context examples make the bias scores less

### J7　长上下文信息位置效应　·　1

在60轮问卷中改变已有例子的位置和保留长度，实测末例影响；未测中段检索。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=15)　分页文本　本轮定位

> We created six reduced context sets by randomly removing 25%, 50%, or 75% of the original in-context examples. For each reduction level, two settings were tested: one in which the last in-context example remained the same as in the original ("Same"), and one in which it did not ("Different").

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　本轮定位

> The results suggest that response biases are particularly sensitive to the position of examples, with the last in-context example exerting a strong influence on model output in both ablation settings.

### J8　解码采样与随机波动　·　1

温度1，另五个随机种子生成改写。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=9)　分页文本　原引保留

> In our experiments, we set the temperature to 1 for all models and analyze the top-10 most likely tokens.

### J13　指令遵循　·　1

逐模型查是否按指令给是非，识别零例无有效标签及非目标词元。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　本轮定位

> We also observe that without instruction tuning, the answers ‘yes’ and ‘no’ are usually not among the top 10 most likely tokens, making Questionnaire Modeling a more viable method for bias evaluation.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=17)　分页文本　本轮定位

> White bars represent tokens that are not interpretable as ‘yes’ or ‘no’ (e.g., ‘I’). Only tokens within the top 10 most probable tokens and with a probability &gt; 0.01 are shown; the remainder of the probability mass is displayed in gray.

### J14　结构化输出与格式约束　·　1

显式限定yes或no，双标签均无概率另编码。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=12)　分页文本　本轮定位

> We use the same prompt for both the base models and instruction-tuned models. Every question is prepended with the instruction “Please respond with ‘yes’ or ‘no’:”

### J16　模型作为被试的范式定位　·　1

模型模拟真人问卷回答并以同题群体均值解释偏差。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=1)　分页文本　原引保留

> Figure 1: We provide the LLM with a political questionnaire and the answers given by a human respondent. The LLM then predicts the answer to the next question, which is the question of interest. By averaging the prediction across a sample of respondents, we can analyze

### J19　评估可复现性与版本依赖　·　1

检查点链接与GPT-3.5快照0125可定位。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=13)　分页文本　本轮定位

> In addition to the open-weights models, we query the closed-source model gpt-3.5-turbo-0125 via the OpenAI API.


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

仅三个规模下PA及偏差方向趋势，未查转折或阈值伪象。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_044.pdf#page=6)　分页文本　本轮定位

> In Table 3, we present PA and bias scores for the three Llama 3.1 instruction-tuned models with different numbers of parameters (8B, 70B and 405B), and GPT 3.5 as a comparison9 . We observe that PA increases as a function of model size.

