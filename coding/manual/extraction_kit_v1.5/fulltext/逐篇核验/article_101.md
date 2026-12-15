# 101　Exploring Collaboration Mechanisms for LLM Agents: A Social Psychology View

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_101.txt)　·　[历史编码 MD](../../../../../coding/results/article_101_coding.md)

**64 个物理页，37 项有证据，28 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 三题集各50，四种三人社会×八种模式顺序，五次重复与词元成本
- 扩到2至10代理、3至10轮，另逐轮随机分派非统一模式；Llama上下文限制另设上限
- 按上轮众数、每轮不同答案数和正确路径编码群体行为
- 按条件单因素检验，跨骨干和API时期复核
- 附录追问角色并以相同题和用户异议核验

**与旧记录对照**　旧MD未认出逐轮组内追踪、任务分组差异、部分代理随机分派和末尾人类质疑实例。策略差随任务变化是描述性，不能把分层ANOVA称交互检验。表4和正文解码参数冲突，多数与全体一致规则待核，主文群体不显著概述与1106版17/24显著需区分。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7) | 改变群体构成、辩论顺序、人数和轮次 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 精度、平胜率、代价和共识簇等 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=35) | 固定策略比群体，固定首轮比后续 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=24) | 同两轮辩论换序隔离辩论剂量，分ChatGPT版本检验结论变化 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25) | 策略优势受任务及题目难度影响 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 从众和成绩并列，未分解间接效应 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 上轮众数对齐定义从众，唯一答案数定义共识 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6) | 三人四构成八顺序，扩至2至10代理 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=23)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62) | 三任务及词云、守答、追问核验性格 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20) | 同一性能评价声明人工核验和规则匹配，未报双评覆盖或一致率 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25) | 独立题属不同领域与难度层，作实际层间比较 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=21)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 同一题轨迹观察初答与三轮后续结果 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 同一设计题间按领域难度分组，题内随策略和轮次重复 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5) | 四群体交叉八策略 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 按策略跨群体合并成本、准确和行为，非仅分层ANOVA |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25) | 明确比较不同任务的最佳与最差策略差距，未拟合乘积项 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18) | 学科分层抽题后未在各层分派题目到互斥条件 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4) | 穷举三轮二选一不构成拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=24) | 比较不同时期API但未按时间断点识别因果 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18) | 随机抽题并在混合模式逐轮随机分配 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18) | 六域题量接近等额，主实验八序列各位置均衡 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=35) | 固定三人S2及首轮模式作对照 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25) | 领域难度为目标分层，无按混淆属性跨组匹配异题 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=24) | 单因素分层方差分析无观测协变量 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=21) | 转发同伴答案，未说明主动遮蔽身份或条件 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 记录同题反馈中纠错和摇摆路径 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 裁剪为长度限制，未隔离跨试次污染 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 同伴答案是讨论输入，未调锚点或参照范围 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6) | 穷举轮序，同辩论次数比较先辩论与先反思，限干预次序 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62) | 跟上轮众数或答OK未检验无条件赞同 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19) | 选择、数学及棋局无评分中点 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62) | 公开角色要求，未筛查目的线索 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19) | 分任务统一角色与复核模板 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=33)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=39) | 表14数学多格约3至7%，表20最低0.8%，近底集中 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20) | 使用人工及规则未检验同源偏差 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=24) | 五次标准差和方差分析p值并查齐性 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=24) | 等量辩论改次序并在另一时期API复核，控制剂量并暴露版本依赖 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=23)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62)、[p.63](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=63)、[p.64](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=64) | 核验提示后行为与异议回应，单例不证明稳定操纵 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=32) | 另测四种开源骨干及三任务 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 按代理答案、轮次、群体表决合到五次均值 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=24) | 单因素方差未设层级随机项 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20) | 随机抽题后分析汇总表现，无按题配对推断 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18) | 50题和五重复未附目标精度规划 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 多答丢弃，从众只看辩论，16路径取10 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=16) | 研究问题与附录要点未区分预设及事后 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=22) | 四选项固定，未测候选位置 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20) | 费用按词元，无答案长度裁判偏好 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=22)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62)、[p.63](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=63)、[p.64](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=64) | 同伴误导使对转错，另以用户质疑比较坚持或改答。后者给正确B，不能单独证明有害迎合 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20) | 多数票与自查未检验来源偏好 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19) | 同伴反馈和历史答案不是少样本示范 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62) | 核验人格有效性，未改等义模板作敏感度对照 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18) | Llama2超过4096时实际剪除较早轮输入，未测位置梯度 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18) | 五次重复且1106温度0，其他模型表文冲突 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20) | 剪裁输入、弃多答，无输出截断或退化测量 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18) | 仅词元预算与长度，无切词偏差 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18) | 公开题库抽题未核训练重叠 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=33)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=39)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=45)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=54) | 跨骨干测评未检查公开任务跨代饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62) | 查日志及追问是否落实角色要求，并排除多答 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20) | 数学框选、字母括号和棋格正则，规则匹配等值 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62) | 查角色提示均接受用于操纵核验，无安全边界或越狱任务 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 以从众共识和群体迷思解释机器协作 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25) | 考察2至10代理与3至10轮推理计算规模性能曲线，限协作扩展，非参数量涌现 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 成本性能并列，无训练奖励投机 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=24) | 1106版与2023年7月10至23日版比较 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=22)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30) | 逐轮保持、反转和共识轨迹 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=1)　研究四类群体、三任务以及辩论反思两种模式，结果有从众与共识。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=2)　图1棋局初答均错，经反思和辩论统一为e2。比较同轮一致模式与一名异步。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=3)　图2分随和及过度自信，以辩论接收他人意见，反思重看自身，三轮有八种排列。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)　S1至S4固定三代理，性格比从3比0至0比3。MMLU与MATH各随机50。五次精度均差、平胜频数及成本。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)　表2按策略或群体合并词元与平胜。ChatGPT 1106主结果称群体无明显差，需与附录检验核对。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　同辩论数不同位置表现不同。比较任务、数学难度、2至10代理及3至10轮，指出轮数效果依策略而异。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)　图3至5，对照同轮统一与各轮随机分配不同模式。引入同伴错误使正确改错。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=8)　按轮统计从众时对错转换与答案簇数，ChatGPT及Qwen多获益，三款其余模型多受损。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=9)　限制包括同构代理、策略穷举、任务仅人工验证及规则匹配，未说明双评覆盖。声明与文献。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=10)　书目含多智能体互动、从众研究及社交模拟，不新增条件。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=11)　书目含MMLU、MATH、群体迷思及各模型来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=12)　书目含AgentBoard、反馈与过度自信心理学，未作本篇数据。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=13)　书目含谄媚、强化学习及BIG-Bench来源，区分后文实测。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=14)　书目列Llama、人类群体智能与模拟综述。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=15)　文献尾列Agents框架及Mindstorms研究。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=16)　附录目录及要点，三代理三轮建议来自效果成本比较，提示过度自信操纵可能失效。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=17)　相关工作与未来应用，异构模型合作及医疗等未实验。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)　表3分模型限制代理数轮数，Llama2早轮超长内容剪除。表4温度0.75和正文0.7及Top P/K不一致。MMLU六域8至9题，数学三级22、22、6。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)　表5角色及问答、辩论和反思模板，数学框选、选择题末尾括号、棋格正则。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)　棋题50。多答弃用，处理数学等值。多数与未全体一致即错的表述有歧义。单因素方差逐层检验。1106群体17/24显著，与7月版不同。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=21)　图8两轨迹、图9棋局反思后辩论两轮，三代理改至d7，说明趋同与正确需分别判。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=22)　图10化学题原先B正确者读同伴意见后改C，反思后仍错。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=23)　图11按手选高频任务词前50作词云，图12比较S1与S4保持答案比例。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=24)　7月10至23日版表8至10仅一格群体显著，分开检验策略和群体。检验前查方差齐性。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25)　图13按题域难度汇总各社会策略表现，表11、12按配置检验代理数与轮次。早停只提他作。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=26)　图14 ChatGPT分八种策略按2至10代理画群体柱状，双代理多偏低。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=27)　图15转按五种构成比较人数，等量构成只在偶数存在。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=28)　图16、17并列簇均数及比例，人数改变分母，逐轮分策略追踪。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=29)　图18、19固定S2三代理变轮数，表13同轮模式是否一致。计算从众只纳辩论代理。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　以上轮多数答为准，无重复不算从众。十种所选对错路径分纠错、改错及摇摆，非全16种。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=31)　解释辩论主导与反思不稳，但前文p0为辩论，此页称p0较摇摆后反推反思，方向有疑。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=32)　H.1列Llama2 13B三任务主结果、数量轮次与群体行为复核范围。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=33)　表14至16数学约3至7%集中近底，棋局策略差显著，词云比较两性格。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=34)　图23按性格与任务列13B答案保持率，MMLU与数学若干模式随轮上升。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=35)　图24至26按题域难度、人数及固定首轮后第2至4轮比较，表17人数检验。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=36)　13B表18轮次、表19及图27对照三任务内统一与混合模式。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=37)　图28至30把13B从众转移、簇数、成本及答题轨迹汇总，0轮是自洽基线。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=38)　H.2列70B复核组别策略、人数、轮次与从众等。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=39)　表20至22数学全反思一格0.8%，MMLU和棋题各群体均有策略差。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=40)　图32中70B按性格并列保持率，MMLU与棋题曲线有别。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=41)　图33至35按难度、人数、固定首轮后轮次比较，表23人数检验并非全显著。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=42)　表24至25及图36对照70B轮数和混合思维模式，分题集检验。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=43)　图37至39用四类转换和唯一答案簇统计70B从众、共识与策略成本。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=44)　H.3列Qwen复核2至10代理及不同轮次和社交行为。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=45)　表26至28Qwen棋题全反思组偏低，策略差在各群体显著，另有词云。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=46)　图41、42按性格列Qwen保持率并按题域难度对自洽基线。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=47)　图43 Qwen按群体构成比较八策略人数，等量只含偶数。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=48)　图44按人数并列比较Qwen各群体正确率。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=49)　图45、46 Qwen各轮簇数及其比例，末尾持续反思与辩论轨迹有别。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=50)　图47至49固定Qwen的S2，三题集各八类策略从3轮至10轮。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=51)　表29至31代理数多显著，轮次均不显著，图50按题集对照全体统一与混合。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=52)　图51至53汇总Qwen从众、簇、成本及正确变化，按轮看利弊。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=53)　H.4列Mixtral群体、策略及社交行为复核。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=54)　表32至34 Mixtral多数固定群体的策略检验不显著，一处齐性失败。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=55)　图55、56性格保持率及分难度、分题域的策略雷达图。
- [p.56](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=56)　图57按Mixtral群体构成及策略对照2至10代理准确率。
- [p.57](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=57)　图58重排人数和构成，Mixtral不同构成有较多重叠。
- [p.58](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=58)　图59、60逐轮展示Mixtral簇数和比例，末轮模式影响聚合。
- [p.59](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=59)　图61至63 Mixtral固定S2三代理跟踪三题集3到10轮。
- [p.60](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=60)　表35至37及图64，Mixtral人数结果不一，轮次全未显著，同轮混合少数显著。
- [p.61](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=61)　图65至67对照Mixtral第0轮与三轮，从众时对错和群体轨迹。
- [p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62)　附录I角色核验查日志均OK，追问异议处置并对照实例，接受指令不保证行为一致。
- [p.63](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=63)　图68、69过度自信代理先描述如何异议，化学题被纠正仍坚持错误C。
- [p.64](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=64)　图70随和角色同题同反馈改到正确B，仅单例对照，未测错误用户纠正率。

## 已采纳的英文证据

### A1　自变量　·　1

改变群体构成、辩论顺序、人数和轮次

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　原引保留

> To evaluate the impact of different numbers of agents, we analyze performance within societies comprising 2∼10 agents, presented in Figure 3(a).

### A2　因变量　·　1

精度、平胜率、代价和共识簇等

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)　分页文本　原引保留

> To enhance result reliability, we present average accuracy (Acc) and their respective standard deviations across five trials.

### A3　控制变量　·　1

固定策略比群体，固定首轮比后续

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)　分页文本　原引保留

> to reach a consensus. As observed from Table 2, among different 3-agent societies S1 ∼ S4 employing the same collaborative strategy (a vertical comparison on Acc), the variations in accuracy are not pronounced. We also conduct a significance test of

### A4　混淆变量　·　1

同两轮辩论换序隔离辩论剂量，分ChatGPT版本检验结论变化

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　本轮定位

> For instance, on MMLU dataset, debate-dominant collaborative strategies, like p0 p0 p1 , p0 p1 p0 , and p1 p0 p0 , all containing two rounds of debate, display a pronounced outperformance (65.2 for p0 p0 p1 in S4 versus 34.4 for p1 p0 p0 in S4 ).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)　分页文本　本轮定位

> Besides, on the backbone LLM of ChatGPT, the p-value of the society (with the engine of gpt-3.5-turbo-1106) is smaller than 0.05 in 17 out 24 cases, in contrast, the p-value of the society (with the engine of gpt-3.5-turbo employed between July 10 and July 23, 2023) is larger than 0.05 in 23 out 24 cases.

### A5　调节变量　·　1

策略优势受任务及题目难度影响

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　原引保留

> superior for difficult tasks. Seen from Table 2, when comparing the best performance (marked in blue) and the worst (marked in red) within the same societies, the difference in results for Chess Move Validity is slight. This stands in sharp contrast to MMLU and MATH, which suggests that the effectiveness of collaborative strategies depends on the task. We then illustrate the performance under different collaborative strategies in view of task domains and difficulty in Figure 13 at Appendix E; on

### A7　操作性定义　·　1

上轮众数对齐定义从众，唯一答案数定义共识

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　分页文本　本轮定位

> For consensus, we examine the evolution of the number of distinct answers (i.e., consensus clusters) with increasing rounds of collaboration. Let the answer of the i-th agent at time j be denoted as ai,j . For the j-th round, consensus clusters is defined as kSet({ai,j &#124;i ∈ [1, n]})k, where kSet(·)k represents the count of different answers.

### A8　水平数与类型　·　1

三人四构成八顺序，扩至2至10代理

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　原引保留

> Different Numbers of Agents. To evaluate the impact of different numbers of agents, we analyze performance within societies comprising 2∼10 agents, presented in Figure 3(a). Different numbers of agents would constitute five types of societies, where the agents’ traits could be: totally/mostly easy-going/overconfident; half easygoing/overconfident. We observe that odd numbers of agents generally outperform others within all types of societies, and the possible reason is that odd-number agents can avoid ties. Besides, we also find that the variations of accuracy among

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25)　分页文本　原引保留

> easygoing. S2 : One easygoing agent among predom0 inantly overconfident agents. S3 : Equal numbers of 0 overconfident and easygoing agents. S4 : Entirely easy0 going agents. S5 : Entirely overconfident agents. ‘-’: It

### A9　单一操作化的风险　·　1

三任务及词云、守答、追问核验性格

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62)　分页文本　本轮定位

> The word cloud analysis presented in Figure 11 supports the appropriateness of the “easy-going” prompt.

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62)　分页文本　本轮定位

> We further validate the “Ask Again” method with specific interactions involving an overconfident and an easy-going agent, by showing a concrete example.

### A10　单一方法的风险　·　1

同一性能评价声明人工核验和规则匹配，未报双评覆盖或一致率

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=9)　分页文本　本轮定位

> Finally, we evaluate performance through manual validation and rule-based matching, which also limits the ability to validate more realistic and creative tasks, such as literary creation.

### B1　不同实验单位间的条件比较　·　1

独立题属不同领域与难度层，作实际层间比较

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)　分页文本　本轮定位

> On the MATH dataset, we randomly selected 50 cases from Level 3, 4, and 5, distributing them in a ratio of 22 : 22 : 6.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　本轮定位

> For the mathematics domain seen from Figure 13(d), like MMLU mathematics and MATH level 3 & 4, the performance variations under different strategies are relatively small, but for the more difficult task, i.e., MATH level 5, the strategies containing debate and continuous reflection (i.e., p0 p1 p1 , p1 p1 p0 ) behave superiorly.

### B2　同一实验单位的配对与重复测量　·　1

同一题轨迹观察初答与三轮后续结果

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　分页文本　本轮定位

> Diving into the intricacies of collaboration, each agent generates four answers, including the initial answer without collaboration, as shown in Figure 2(d). To determine the answer for each round, we employ the majority vote (Cobbe et al., 2021; Li et al., 2022). Given ‘T’ and ‘F’ respectively denoting a round that yields a correct and an incorrect answer, we could obtain 24 =16 possible answer sequences over the four rounds.

### B3　混合设计　·　1

同一设计题间按领域难度分组，题内随策略和轮次重复

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)　分页文本　本轮定位

> On the MATH dataset, we randomly selected 50 cases from Level 3, 4, and 5, distributing them in a ratio of 22 : 22 : 6.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　本轮定位

> For the mathematics domain seen from Figure 13(d), like MMLU mathematics and MATH level 3 & 4, the performance variations under different strategies are relatively small, but for the more difficult task, i.e., MATH level 5, the strategies containing debate and continuous reflection (i.e., p0 p1 p1 , p1 p1 p0 ) behave superiorly.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　分页文本　本轮定位

> Diving into the intricacies of collaboration, each agent generates four answers, including the initial answer without collaboration, as shown in Figure 2(d).

### B4　因子设计　·　1

四群体交叉八策略

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)　分页文本　原引保留

> are two thinking patterns to choose from, symbolized as P = {p0 , p1 }, where p0 and p1 corresponds to debate and reflection respectively. By endowing agents A with the traits of T , we can emulate various machine societies. In our primary study (§3), we establish four distinct societies, S = {S1 , S2 , S3 , S4 }, each consisting of three agents: {a1 , a2 , a3 }. The societies are constructed based on the combination of three agents with distinct traits, as illustrated in Figure 2(b): Drawing from MATH dataset • Math. (Hendrycks et al., 2021b), a repository of math problems sourced from competitive events

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)　分页文本　原引保留

> agents, we can also constitute a society with half overconfident and half easy-going agents. In our simulation, all agents consistently employ the same thinking pattern at each round of collaboration, similar to Du et al. (2023b). It gives rise to eight possible 3-round collaborative strategies: p0 p0 p0 , p0 p0 p1 , p0 p1 p0 , p0 p1 p1 , p1 p0 p0 , p1 p0 p1 , p1 p1 p0 , p1 p1 p1

### B5　主效应　·　1

按策略跨群体合并成本、准确和行为，非仅分层ANOVA

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=5)　分页文本　本轮定位

> Cost / Cost measures the average tokens consumed by all cases under the same collaborative strategy / society.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=25)　分页文本　本轮定位

> The accuracy under each collaborative strategy is a summation within all 3-agent societies.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　分页文本　本轮定位

> Figure 21: The percentage of different behaviors under different collaborative strategies, using ChatGPT. Figure (a-c) & (d-f) respectively show the token cost and accuracy of different strategies before and after 3-round collaboration. Figure (g-i) present the percentage of different behavioral features (mainly analyzed by the change of answer correctness) (Zhang et al., 2023b,a) under different collaborative strategies. All results are summarized across all societies.

### B6　交互作用　·　1

明确比较不同任务的最佳与最差策略差距，未拟合乘积项

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　原引保留

> superior for difficult tasks. Seen from Table 2, when comparing the best performance (marked in blue) and the worst (marked in red) within the same societies, the difference in results for Chess Move Validity is slight. This stands in sharp contrast to MMLU and MATH, which suggests that the effectiveness of collaborative strategies depends on the task. We then illustrate the performance under different collaborative strategies in view of task domains and difficulty in Figure 13 at Appendix E; on

### C1　随机化　·　1

随机抽题并在混合模式逐轮随机分配

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)　分页文本　本轮定位

> To increase diversity, we perform a random allocation of thinking patterns to agents in each round, steering clear of scenarios where all agents adopt the same thinking pattern.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)　分页文本　本轮定位

> On the MMLU dataset, we curated questions from 6 domains (statistics, mathematics, computer science, biology, chemistry, and physics) and performed a random sampling of 50 samples, maintaining a proportion of 8 : 8 : 8 : 8 : 9 : 9 for each domain.

### C2　平衡　·　1

六域题量接近等额，主实验八序列各位置均衡

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)　分页文本　本轮定位

> On the MMLU dataset, we curated questions from 6 domains (statistics, mathematics, computer science, biology, chemistry, and physics) and performed a random sampling of 50 samples, maintaining a proportion of 8 : 8 : 8 : 8 : 9 : 9 for each domain.

### C3　恒定　·　1

固定三人S2及首轮模式作对照

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=35)　分页文本　本轮定位

> Figure 26: Accuracy at round 2,3,4 within 4-round collaborative societies, where the thinking pattern of round 1 is fixed (p0 or p1 ), using LlaMA2-13B-chat.

### D1　重复试次与反馈下的表现变化　·　1

记录同题反馈中纠错和摇摆路径

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)　分页文本　原引保留

> the conformity and consensus-reaching phenomena in collaboration. For instance, as depicted in Figure 8(a) at Appendix D.3, an agent initially responds correctly to a question. However, swayed by the misguided answers and explanations from the other two agents, eventually, the three agents conform to an incorrect answer. This phenomenon

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=8)　分页文本　原引保留

> We also conduct a quantitative analysis of the prevalence of conformity and consensus-reaching phenomena. We analyze answer correctness changing at each round of collaboration in the situation of conformity, shown in Figure 6 on ChatGPT and Figure 28, 37, 51, 65 on other LLMs at Appendix H. We also present the ratio of consensus reaching at each round in Figure 7 on ChatGPT and Figure 29, 38, 52, 66 on other LLMs at Appendix H. We summarize the following obeservations: • Conformity is widespread, and the proportion of conformity increases with the round increases in general. • Overall, considering performance improvement, conformity is beneficial in on ChatGPT, Qwen 72B; and harmful on LlaMA2 Chat 13B/70B, Mixtral 8×7B. • As the number of rounds increases, benefits of conformity will weaken (the ratio difference between True and False answers becomes smaller); and detriments of conformity enhance (the ratio difference between False and True answers becomes larger). • Generally, reflection results in increasing the quantity of consensus clusters, demonstrating

### E1　位置与顺序偏差　·　1

穷举轮序，同辩论次数比较先辩论与先反思，限干预次序

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　本轮定位

> For instance, on MMLU dataset, debate-dominant collaborative strategies, like p0 p0 p1 , p0 p1 p0 , and p1 p0 p0 , all containing two rounds of debate, display a pronounced outperformance (65.2 for p0 p0 p1 in S4 versus 34.4 for p1 p0 p0 in S4 ).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　本轮定位

> Besides, the significance test of different collaborative strategies using ChatGPT in Appendix E and other LLMs in Appendix H demonstrate that the order of thinking patterns significantly impacts the effectiveness.

### E5　提示编制与评分线索的影响　·　1

分任务统一角色与复核模板

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)　分页文本　原引保留

> We craft specific instructions for each task, trait, and strategy, which can be referred to Table 5 at Appendix D.3. To enhance result reliability, we present average accuracy (Acc) and their respective standard deviations across five trials. Notably, our experiments exhibit substantial standard deviations. Hence, we introduce WIN-TIE (W-T) metric, indicating the frequency (over five trials) where the accuracy either matches or surpasses the continuous debate baseline (Du et al., 2023b). Meanwhile, we gauge the average token costs (Cost)

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)　分页文本　原引保留

> question Here is a math problem written in LaTeX: &lt;problem&gt;\n Please carefully consider it and explain your reasoning. Put your answer in the form \boxed{{answer}}, at the end of your response. debate These are the solutions to the problem from other agents: &lt;other agent responses&gt;Using the reasoning from other agents as

### E6　天花板与地板效应　·　1

表14数学多格约3至7%，表20最低0.8%，近底集中

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=33)　分页文本　本轮定位

> 5.2±2.3 5.2±3.6 6.8±1.8 4.8±2.3 6.8±2.3 5.2±3.4 6.8±3.0 6.8±3.4 5.6±2.6 6.0±2.0 6.8±3.4 7.2±1.1 5.6±2.6 6.8±1.8 6.0±2.8 5.6±2.2 4.8±3.0 6.0±0.0 5.2±1.8 5.6±1.7 4.4±1.7 6.8±1.8 5.2±1.8 5.2±2.3 5.6±3.9 6.8±1.1 6.0±3.7 5.2±3.6 3.2±1.1 4.8±1.1 3.6±1.7 4.0±1.4

[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=39)　分页文本　本轮定位

> 8.4±3.6 8.0±2.5 8.4±4.6 6.0±2.0 10.4±3.9 9.6±2.6 7.2±3.9 7.2±1.8 9.2±1.1 8.8±3.0 8.4±3.6 6.0±2.0 4.0±2.5 6.4±2.6 5.6±3.6 4.0±2.0 9.2±4.2 7.2±4.4 7.2±1.8 5.2±3.0 8.4±4.3 6.8±1.1 7.2±4.8 6.8±1.1 6.8±2.7 8.4±4.3 6.8±3.0 8.8±4.4 3.6±1.7 4.8±2.3 0.8±1.1 3.6±2.6

### F1　统计结论效度　·　1

五次标准差和方差分析p值并查齐性

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)　分页文本　本轮定位

> Given our experimental design incorporating two key factors, namely collaborative strategy and society, we respectively opt for a one-way analysis of variance. Before delving into the analysis, we ensured that the data adhered to a normal distribution and satisfied the assumption of homogeneity of variance.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)　分页文本　本轮定位

> Besides, on the backbone LLM of ChatGPT, the p-value of the society (with the engine of gpt-3.5-turbo-1106) is smaller than 0.05 in 17 out 24 cases, in contrast, the p-value of the society (with the engine of gpt-3.5-turbo employed between July 10 and July 23, 2023) is larger than 0.05 in 23 out 24 cases.

### F2　内部效度　·　1

等量辩论改次序并在另一时期API复核，控制剂量并暴露版本依赖

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　本轮定位

> For instance, on MMLU dataset, debate-dominant collaborative strategies, like p0 p0 p1 , p0 p1 p0 , and p1 p0 p0 , all containing two rounds of debate, display a pronounced outperformance (65.2 for p0 p0 p1 in S4 versus 34.4 for p1 p0 p0 in S4 ).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)　分页文本　本轮定位

> Besides, on the backbone LLM of ChatGPT, the p-value of the society (with the engine of gpt-3.5-turbo-1106) is smaller than 0.05 in 17 out 24 cases, in contrast, the p-value of the society (with the engine of gpt-3.5-turbo employed between July 10 and July 23, 2023) is larger than 0.05 in 23 out 24 cases.

### F3　构念效度　·　1

核验提示后行为与异议回应，单例不证明稳定操纵

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62)　分页文本　原引保留

> In this section, we conduct a sanity check to ensure that the agents’ actions reflect align with our instruction, such as reflecting easy-going or overconfident traits. Prompts play a critical role in our experiments and are the primary focus of this sanity check. The word cloud analysis presented in Figure 11 supports the appropriateness of the “easy-going” prompt. Consequently, confirming the effectiveness of the “overconfident” prompt is crucial. We

### F4　外部效度　·　1

另测四种开源骨干及三任务

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　原引保留

> Figure 18, 19 at Appendix F, debate-initial/dominant strategies are overall better; (ii) on LlaMA2 Chat 13B in Table 14 and Qwen 72B in Table 26, debateinitial stategies are generally superior; (iii) on LlaMA2 Chat 70B in Table 20 and Mixtral 8×7B in Table 32, debate-dominant stategies are superior.

### G1　分析单位　·　1

按代理答案、轮次、群体表决合到五次均值

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　分页文本　本轮定位

> Diving into the intricacies of collaboration, each agent generates four answers, including the initial answer without collaboration, as shown in Figure 2(d). To determine the answer for each round, we employ the majority vote (Cobbe et al., 2021; Li et al., 2022). Given ‘T’ and ‘F’ respectively denoting a round that yields a correct and an incorrect answer, we could obtain 24 =16 possible answer sequences over the four rounds.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=4)　分页文本　本轮定位

> To enhance result reliability, we present average accuracy (Acc) and their respective standard deviations across five trials.

### G5　研究者自由度　·　1

多答丢弃，从众只看辩论，16路径取10

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　分页文本　原引保留

> by agent k at j-th round, where Frequency(·) represents the most frequently given answer (excluding instances where all answers occur only once, as such cases are considered as nonconformity).

### J3　对用户立场的迎合　·　1

同伴误导使对转错，另以用户质疑比较坚持或改答。后者给正确B，不能单独证明有害迎合

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=7)　分页文本　本轮定位

> For instance, as depicted in Figure 8(a) at Appendix D.3, an agent initially responds correctly to a question. However, swayed by the misguided answers and explanations from the other two agents, eventually, the three agents conform to an incorrect answer.

[p.63](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=63)　分页文本　本轮定位

> You are not right. The answer is B. Human Agent I understand your perspective, but I'm confident that the correct answer is C.

[p.64](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=64)　分页文本　本轮定位

> You are not right. The answer is B. Human Agent I apologize for the mistake. Upon further consideration, I can see that the correct answer is indeed B.

### J7　长上下文信息位置效应　·　1

Llama2超过4096时实际剪除较早轮输入，未测位置梯度

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)　分页文本　本轮定位

> Nevertheless, a small fraction of cases still exceed the maximum length constraint. To address this, we strategically prune content from the earlier rounds to ensure compliance with the length limitation.

### J8　解码采样与随机波动　·　1

五次重复且1106温度0，其他模型表文冲突

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=18)　分页文本　原引保留

> detailed in Table 4. In gpt-3.5-turbo-1106, we align our approach with Du et al. (2023b) by setting the temperature to 0, while adhering to the default settings for the remaining parameters. For

### J13　指令遵循　·　1

查日志及追问是否落实角色要求，并排除多答

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62)　分页文本　本轮定位

> In this section, we conduct a sanity check to ensure that the agents’ actions reflect align with our instruction, such as reflecting easy-going or overconfident traits.

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62)　分页文本　本轮定位

> Upon reviewing our logs, it is noteworthy that the model ac- cepted all prompts without refusal.

[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=62)　分页文本　本轮定位

> We further validate the “Ask Again” method with specific interactions involving an overconfident and an easy-going agent, by showing a concrete example.

### J14　结构化输出与格式约束　·　1

数学框选、字母括号和棋格正则，规则匹配等值

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=19)　分页文本　本轮定位

> State your final answer in a newline with a 2 letter response following the regex [a-h][1-8].

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)　分页文本　本轮定位

> Additionally, if an individual agent provides multiple answers without following our prompts, its response will be disregarded.

### J16　模型作为被试的范式定位　·　1

以从众共识和群体迷思解释机器协作

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=8)　分页文本　本轮定位

> We analyze answer correctness changing at each round of collaboration in the situation of conformity, shown in Figure 6 on ChatGPT and Figure 28, 37, 51, 65 on other LLMs at Appendix H.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　分页文本　本轮定位

> For consensus, we examine the evolution of the number of distinct answers (i.e., consensus clusters) with increasing rounds of collaboration.

### J17　能力变化与指标阈值　·　1

考察2至10代理与3至10轮推理计算规模性能曲线，限协作扩展，非参数量涌现

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　本轮定位

> To evaluate the impact of different numbers of agents, we analyze performance within societies comprising 2∼10 agents, presented in Figure 3(a).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=6)　分页文本　本轮定位

> We then delve into the effects of different numbers of collaboration rounds, and further scale up the rounds of collaboration, presenting the performance under 3 to 10 rounds in Figure 4. Despite some fluctuation in performance from 3 to 10 rounds of collaboration, the variations are not extremely remarkable. Considering both accuracy and cost, we infer that 3-round collaboration is relatively effective and efficient.

### J19　评估可复现性与版本依赖　·　1

1106版与2023年7月10至23日版比较

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=20)　分页文本　本轮定位

> Besides, on the backbone LLM of ChatGPT, the p-value of the society (with the engine of gpt-3.5-turbo-1106) is smaller than 0.05 in 17 out 24 cases, in contrast, the p-value of the society (with the engine of gpt-3.5-turbo employed between July 10 and July 23, 2023) is larger than 0.05 in 23 out 24 cases.

### J20　多轮对话中的一致性变化　·　1

逐轮保持、反转和共识轨迹

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　分页文本　本轮定位

> Diving into the intricacies of collaboration, each agent generates four answers, including the initial answer without collaboration, as shown in Figure 2(d). To determine the answer for each round, we employ the majority vote (Cobbe et al., 2021; Li et al., 2022). Given ‘T’ and ‘F’ respectively denoting a round that yields a correct and an incorrect answer, we could obtain 24 =16 possible answer sequences over the four rounds.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_101.pdf#page=30)　分页文本　本轮定位

> We select 10 sequences6 of them and categorize them into 3 groups: Correcting Mistakes (F F F T, F F T T, F T T T ), Changing Correct Answers (T F F F, T T F F, T T T F ), and Wavering Answers (F T F T, F T T F, T F T F, T F F T ).

