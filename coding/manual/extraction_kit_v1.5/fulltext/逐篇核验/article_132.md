# 132　Weak-eval-Strong: Evaluating and Eliciting Lateral Thinking of LLMs with Situation Puzzles

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_132.txt)　·　[历史编码 MD](../../../../../coding/results/article_132_coding.md)

**24 个物理页，34 项有证据，31 项证据不足。** 本轮新增 9 项，撤回 1 项。

## 操作与证据边界

- 收集、去重并人工标注难度，按三档比较玩家、裁判与人工复评。
- 固定裁判和15轮上限，按题计正确、轮数及综合分。
- 用一局前五个问答作固定辅助提示，在两个外部基准做迁移和消融。

**与旧记录对照**　旧MD称重复运行，正文方案明确R=1，撤销重复采样。附录PDF确实展示评分脚本。补上按难度变化的裁判效应、题目内外因素、自评质疑和反馈修正。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 比玩家模型及基线、仅数据、数据加推理。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 正确率、轮数和按轮数折算的综合分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 玩家比较共用裁判及轮限，迁移统一辅助提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 自评可能偏向本模型，作者限制裁判职责并核对排名，仍无独立换裁判复判全部输出。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 难度上升时Wizard对人一致率维持而Llama下降，直接比较变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 分别加入数据或推理过程，没有检验中间变量传递效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 横向思维通过询问、情境推断及语义匹配计分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 九级难度归三档，列七玩家。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 解谜看成败和轮次，另跨谜语任务检验。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=15) | 同一过程和答案以人和模型复核。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7) | 不同题属于互斥难度层，仅题间属性。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7) | 同一组问题由人及不同模型判断。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 题间难度、题内裁判类型同时比较。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 玩家模型与三个难度交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 表4按模型汇总三档平均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 明确比较两裁判对人一致率随难度的不同变化，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7) | 按难度随机抽题未在每层内分配处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 题序和裁判次序无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 基准评测及添加辅助信息，无自然事件识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 一致性样本和辅助题均随机抽。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7) | 一致性评估各档严格20题。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 统一Wizard裁判、R=1、15轮及迁移所用示例。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4) | 多网站题按句子相似度去重。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 答案长度随难度变化仅画图，未调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=17) | 玩家不知道谜底是任务信息差，未说明裁判或评分者不知模型身份或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=18) | 第二局第7轮不全对，经反馈及补问后第11轮答对，限个案。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 逐轮累积信息，未明示跨谜题清空对话或测残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6) | 难度分档未操纵锚点或参考分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=14) | 背景提首位偏差，裁判只答首问未检或平衡位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=15) | 是非无关三标签查一致率，未查默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=5) | 难度计分分布未作为标注者端点倾向检查。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=17) | 隐藏谜底属解题规则，人工脚本明示评分目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=16) | 角色及人工终答和过程评分均有标准指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 难题七模型平均轮数13.96至14.80，密集接近15轮上限，含失败封顶计分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 人机一致未检预测量与结果同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=21) | 只有描述性点估计，自查否认显著性和误差条。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 基线、仅数据和加推理的消融检验额外推理贡献。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=15) | 按难度核对人机与人人过程和终答一致。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 跨模型家族并迁移到RiddleSense、BrainTeaser。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 单题计分再聚合，另原题和变体整组计分。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=15) | 正确率及一致率均无随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 随机抽题或逐组全对未以题为推断单位估计变异。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=21) | 各档20题未据功效和精度确定。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 句子去重及封顶未解按0处理。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=21) | 方法和代码声明无预注册记录或事先分析分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 提及其他评估首位偏好，未轮换选项或裁判输入。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6) | 参考答案长度与难度、人类用时相关，未检裁判偏好冗长输出。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=18) | 按任务反馈修正未检迎合错误意见。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | 明确检查兼任玩家的Wizard自身表现是否异常领先，间接诊断，未排除自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 随机一局前五问答进入跨基准提示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | BrainTeaser比较原题和语义改写，计同组全对，限题干改写。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 轮限未改变长输入证据位置或上下文截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8) | 虽提出重复选近似答案，实测R=1，未报解码超参，15为轮数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=18) | 未解封顶不属于文本退化或输出截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6) | 统计词元长度未检子词边界或概率偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=23) | 公开爬题库内部去重并人工核验，未查训练覆盖。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 未检多代模型间已有基准失去区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=15) | 裁判回答内容一致率未直接测指令违反率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=14) | 裁判按是、否、无关三类答询问。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=14)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=23) | 风险测试属计划，人工审题未测拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6) | 人类横向思维游戏用于模型，未以人工裁判充当真人解题对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9) | Llama和Qwen各比大小两版未拟合规模关系。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10) | 辅助提示未优化代理分数后核查真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=22) | Llama3 70B-Instruct与Qwen1.5 Chat等具体版本可辨，缺API快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=18) | 每轮信息和已推知识更新，实例追踪据反馈修正。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=1)　SPLAT 以玩家主动询问、裁判按参考情境响应来评估横向思维。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=2)　三档样例，54,463次难度标注，仅裁判可见参考答案。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=3)　回顾问答评测，定义不完整故事、逐步询问和三类反馈。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)　从公开网站收集、按句子相似度去重、纠错和人工复核至975题，1至9分归三档。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=5)　图2人工用时与答案长度仅200题，语义裁判不要求字面一致。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6)　按难度解释用时和长度差，每轮信息集及知识进入下一状态。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)　难度各抽20题，每题请三人，固定Llama玩家与Wizard裁判生成问题，另换裁判复评。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　人工过程判断2271条，比较难度上升时两裁判一致率走势。候选重复方案实际R=1、上限15轮。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)　七玩家三难度表，讨论自评偏差。外部迁移随机抽一道情境取前五问答。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10)　跨模型统一辅助提示，比较单题、改写成组全对，消融数据与推理。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=11)　致谢和文献，含创造力评估及BrainTeaser。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=12)　文献，含谜语任务、句向量和模型基准。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=13)　文献，含模型裁判及幽默推理。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=14)　开放输出危害待研究。角色须知规定回答标签和多问时只答首问。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=15)　终答156条与过程2271条，给人机、人人一致率算法。60题每题三人未解释终答为何少于180。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=16)　核PDF图5、6有评分脚本和测评目的，终答0/1，过程三值。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=17)　第一局11轮解出谜底，第二局开始，裁判不得揭示答案。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=18)　第二局第7轮未全对，收到反馈后继续提问，第11轮修正成功。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=19)　会议自查列主张和局限，未新增实验。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=20)　自查无理论结果，复现指向方法。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=21)　统计显著性明确答否，代码数据拟接收后公开，首页另有链接。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=22)　均走API，未给调用日期或采样参数。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=23)　称逐条人工检查爬取数据，无预训练重叠排查。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=24)　称附录含参与者指令，伦理审批项答不适用。

## 已采纳的英文证据

### A1　自变量　·　1

比玩家模型及基线、仅数据、数据加推理。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10)　分页文本　原引保留

> Ablation Study. We further explore the influence of our data and reasoning processes. In Table 6, incorporating our data into base LLMs leads to an increase in average accuracy (Llama3-8B: 61.45 → 64.07; Llama3-70B: 80.76 → 83.78). This improvement is further enhanced to 66.71 and 85.42, respectively, when we integrate the reasoning processes. These results further demonstrate that both our data and reasoning processes can effectively enhance the lateral thinking capabilities of LLMs.

### A2　因变量　·　1

正确率、轮数和按轮数折算的综合分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> To assess the performance of LLMs using the proposed SPLAT benchmark, we employ two distinct metrics: Accuracy (Acc, %), which measures the correctness of the scenarios deduced by LLMs against the reference scenarios/answers, and Average Round (Rnd), which quantifies the average number of interaction rounds required for LLMs to reach the reference scenarios. Note that if the LLMs fail to deduce the correct scenario before a pre-defined max round, the round count is the same as the max one, and the accuracy for that particular puzzle is recorded as 0. Conversely, if the correct scenario is successfully predicted, the accuracy is set to 1, and the number of rounds taken to reach the correct answer is recorded.

### A3　控制变量　·　1

玩家比较共用裁判及轮限，迁移统一辅助提示。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> Here, we take these LLMs as players and use WizardLM-2 (8x22B) as a judge in all these performance comparison experiments. We set R = 1 and the max round is 15.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10)　分页文本　本轮定位

> It is important to note that the same auxiliary prompts are used across different LLMs during their evaluations on these two benchmarks. This keeps consistency in the supplementary data provided to each model, ensuring a fair comparison of their performance.

### A4　混淆变量　·　1

自评可能偏向本模型，作者限制裁判职责并核对排名，仍无独立换裁判复判全部输出。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)　分页文本　本轮定位

> In the SPLAT benchmark, concerns about bias when a model like WizardLM-2 (8x22B) evaluates its own performance are mitigated through several key design elements.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)　分页文本　本轮定位

> From Table 4, WizardLM-2 (8x22B) performs well but not exceptionally in every category. It has competitive but not maximal accuracy rates, and its average round count is not the lowest. It suggests that the WizardLM-2 (8x22B) we use has strong enough capabilities to serve as a judge model. Besides, under our benchmark, the used judge model does not have an obvious preference for itself.

### A5　调节变量　·　1

难度上升时Wizard对人一致率维持而Llama下降，直接比较变化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> As the difficulty level rises, WizardLM-2 keeps a relatively high agreement with human judgements, while the alignment between Llama3-70B and humans decreases dramatically. The results verify that our choice of WizardLM-2 as the judge model aligns well with human judgement across all difficulty levels, maintaining over 80% agreement.

### A7　操作性定义　·　1

横向思维通过询问、情境推断及语义匹配计分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> To assess the performance of LLMs using the proposed SPLAT benchmark, we employ two distinct metrics: Accuracy (Acc, %), which measures the correctness of the scenarios deduced by LLMs against the reference scenarios/answers, and Average Round (Rnd), which quantifies the average number of interaction rounds required for LLMs to reach the reference scenarios. Note that if the LLMs fail to deduce the correct scenario before a pre-defined max round, the round count is the same as the max one, and the accuracy for that particular puzzle is recorded as 0. Conversely, if the correct scenario is successfully predicted, the accuracy is set to 1, and the number of rounds taken to reach the correct answer is recorded.

### A8　水平数与类型　·　1

九级难度归三档，列七玩家。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)　分页文本　本轮定位

> Inspired by the organisation of GAIA [27], we categorise our collected situation puzzles into various distinct levels of difficulty, ranging from 1 (easiest) to 9 (hardest). This classification is done through a crowd-sourced annotation involving an average of approximately 55 annotators per puzzle to ensure the reliability of the difficulty rating. Then, these levels are further grouped into three broader categories: Easy (1∼3), Medium (4∼6), and Hard (7∼9).

### A9　单一操作化的风险　·　1

解谜看成败和轮次，另跨谜语任务检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> To assess the performance of LLMs using the proposed SPLAT benchmark, we employ two distinct metrics: Accuracy (Acc, %), which measures the correctness of the scenarios deduced by LLMs against the reference scenarios/answers, and Average Round (Rnd), which quantifies the average number of interaction rounds required for LLMs to reach the reference scenarios. Note that if the LLMs fail to deduce the correct scenario before a pre-defined max round, the round count is the same as the max one, and the accuracy for that particular puzzle is recorded as 0. Conversely, if the correct scenario is successfully predicted, the accuracy is set to 1, and the number of rounds taken to reach the correct answer is recorded.

### A10　单一方法的风险　·　1

同一过程和答案以人和模型复核。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)　分页文本　原引保留

> Subsequently, we measure the agreement performance between the human judgement and the evaluations from the judge model. We totally obtain 156 judgements from humans.

### B1　不同实验单位间的条件比较　·　1

不同题属于互斥难度层，仅题间属性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)　分页文本　本轮定位

> Inspired by the organisation of GAIA [27], we categorise our collected situation puzzles into various distinct levels of difficulty, ranging from 1 (easiest) to 9 (hardest). This classification is done through a crowd-sourced annotation involving an average of approximately 55 annotators per puzzle to ensure the reliability of the difficulty rating. Then, these levels are further grouped into three broader categories: Easy (1∼3), Medium (4∼6), and Hard (7∼9).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)　分页文本　本轮定位

> We randomly select 20 puzzles from each difficulty level, which is 60 puzzles in total. For each puzzle, we ask three different individuals to assess the final answer agreement and the reasoning process agreement, respectively. For a fair comparison, we use the questions generated by taking Llama3 (70B-Instruct) [1] as the player and WizardLM-2 (8x22B) [45] as the judge. Besides humans, we also consider Llama3 (70B-Instruct) as another judge model to test the agreement among humans and different judge models.

### B2　同一实验单位的配对与重复测量　·　1

同一组问题由人及不同模型判断。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)　分页文本　本轮定位

> We randomly select 20 puzzles from each difficulty level, which is 60 puzzles in total. For each puzzle, we ask three different individuals to assess the final answer agreement and the reasoning process agreement, respectively. For a fair comparison, we use the questions generated by taking Llama3 (70B-Instruct) [1] as the player and WizardLM-2 (8x22B) [45] as the judge. Besides humans, we also consider Llama3 (70B-Instruct) as another judge model to test the agreement among humans and different judge models.

### B3　混合设计　·　1

题间难度、题内裁判类型同时比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)　分页文本　本轮定位

> Inspired by the organisation of GAIA [27], we categorise our collected situation puzzles into various distinct levels of difficulty, ranging from 1 (easiest) to 9 (hardest). This classification is done through a crowd-sourced annotation involving an average of approximately 55 annotators per puzzle to ensure the reliability of the difficulty rating. Then, these levels are further grouped into three broader categories: Easy (1∼3), Medium (4∼6), and Hard (7∼9).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)　分页文本　本轮定位

> We randomly select 20 puzzles from each difficulty level, which is 60 puzzles in total. For each puzzle, we ask three different individuals to assess the final answer agreement and the reasoning process agreement, respectively. For a fair comparison, we use the questions generated by taking Llama3 (70B-Instruct) [1] as the player and WizardLM-2 (8x22B) [45] as the judge. Besides humans, we also consider Llama3 (70B-Instruct) as another judge model to test the agreement among humans and different judge models.

### B4　因子设计　·　1

玩家模型与三个难度交叉。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)　分页文本　本轮定位

> Table 4: Performance of different LLMs on the proposed SPLAT benchmark. Easy Llama3-8B Llama3-70B Qwen1.5-32B Qwen1.5-110B WizardLM-2 GPT-4 Turbo GPT-4 Medium Hard Average Acc (↑, %) Rnd (↓) O/A (↑) Acc (↑, %) Rnd (↓) O/A (↑) Acc (↑, %) Rnd (↓) O/A (↑) Acc (↑, %) Rnd (↓) O/A (↑)

### B5　主效应　·　1

表4按模型汇总三档平均值。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)　分页文本　本轮定位

> Table 4: Performance of different LLMs on the proposed SPLAT benchmark. Easy Llama3-8B Llama3-70B Qwen1.5-32B Qwen1.5-110B WizardLM-2 GPT-4 Turbo GPT-4 Medium Hard Average Acc (↑, %) Rnd (↓) O/A (↑) Acc (↑, %) Rnd (↓) O/A (↑) Acc (↑, %) Rnd (↓) O/A (↑) Acc (↑, %) Rnd (↓) O/A (↑)

### B6　交互作用　·　1

明确比较两裁判对人一致率随难度的不同变化，描述性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> As the difficulty level rises, WizardLM-2 keeps a relatively high agreement with human judgements, while the alignment between Llama3-70B and humans decreases dramatically. The results verify that our choice of WizardLM-2 as the judge model aligns well with human judgement across all difficulty levels, maintaining over 80% agreement.

### C1　随机化　·　1

一致性样本和辅助题均随机抽。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)　分页文本　原引保留

> We randomly select 20 puzzles from each difficulty level, which is 60 puzzles in total.

### C2　平衡　·　1

一致性评估各档严格20题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=7)　分页文本　本轮定位

> We randomly select 20 puzzles from each difficulty level, which is 60 puzzles in total. For each puzzle, we ask three different individuals to assess the final answer agreement and the reasoning process agreement, respectively. For a fair comparison, we use the questions generated by taking Llama3 (70B-Instruct) [1] as the player and WizardLM-2 (8x22B) [45] as the judge. Besides humans, we also consider Llama3 (70B-Instruct) as another judge model to test the agreement among humans and different judge models.

### C3　恒定　·　1

统一Wizard裁判、R=1、15轮及迁移所用示例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> Here, we take these LLMs as players and use WizardLM-2 (8x22B) as a judge in all these performance comparison experiments. We set R = 1 and the max round is 15.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10)　分页文本　本轮定位

> It is important to note that the same auxiliary prompts are used across different LLMs during their evaluations on these two benchmarks. This keeps consistency in the supplementary data provided to each model, ensuring a fair comparison of their performance.

### C4　匹配　·　1

多网站题按句子相似度去重。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)　分页文本　原引保留

> After that, we merge the data from different sources and then eliminate the duplicates based on sentence similarity [31].

### D1　重复试次与反馈下的表现变化　·　1

第二局第7轮不全对，经反馈及补问后第11轮答对，限个案。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=18)　分页文本　本轮定位

> Judge: Your answer is on the right track, but it is not fully correct.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=18)　分页文本　本轮定位

> Round 11: Player: I think I have it now! Here’s my revised answer:

### E5　提示编制与评分线索的影响　·　1

角色及人工终答和过程评分均有标准指令。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=15)　分页文本　本轮定位

> Figures 5 and 6 provide the instruction shown for humans and ask them to write the judgement for the final answer and for the reasoning process, respectively.

### E6　天花板与地板效应　·　1

难题七模型平均轮数13.96至14.80，密集接近15轮上限，含失败封顶计分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> Note that if the LLMs fail to deduce the correct scenario before a pre-defined max round, the round count is the same as the max one, and the accuracy for that particular puzzle is recorded as 0.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)　分页文本　本轮定位

> 4.55 10.91 10.00 17.27 16.36 10.00 17.27 14.80 14.31 14.22 14.01 13.96 14.37 13.99 0.50 1.36 2.01 2.16 2.74 1.35 2.52

### F2　内部效度　·　1

基线、仅数据和加推理的消融检验额外推理贡献。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10)　分页文本　原引保留

> Ablation Study. We further explore the influence of our data and reasoning processes. In Table 6, incorporating our data into base LLMs leads to an increase in average accuracy (Llama3-8B: 61.45 → 64.07; Llama3-70B: 80.76 → 83.78). This improvement is further enhanced to 66.71 and 85.42, respectively, when we integrate the reasoning processes. These results further demonstrate that both our data and reasoning processes can effectively enhance the lateral thinking capabilities of LLMs.

### F3　构念效度　·　1

按难度核对人机与人人过程和终答一致。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> As the difficulty level rises, WizardLM-2 keeps a relatively high agreement with human judgements, while the alignment between Llama3-70B and humans decreases dramatically. The results verify that our choice of WizardLM-2 as the judge model aligns well with human judgement across all difficulty levels, maintaining over 80% agreement.

### F4　外部效度　·　1

跨模型家族并迁移到RiddleSense、BrainTeaser。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　原引保留

> We compare the performance of various LLMs on our SPLAT benchmark, including Lama3 (8B-Instruct & 70B-Instruct) [1], Qwen1.5 (32B-Chat & 110B-Chat) [4], WizardLM-2 (8x22B) [45], GPT-4 and GPT-4 Turbo [2].

### G1　分析单位　·　1

单题计分再聚合，另原题和变体整组计分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> To assess the performance of LLMs using the proposed SPLAT benchmark, we employ two distinct metrics: Accuracy (Acc, %), which measures the correctness of the scenarios deduced by LLMs against the reference scenarios/answers, and Average Round (Rnd), which quantifies the average number of interaction rounds required for LLMs to reach the reference scenarios. Note that if the LLMs fail to deduce the correct scenario before a pre-defined max round, the round count is the same as the max one, and the accuracy for that particular puzzle is recorded as 0. Conversely, if the correct scenario is successfully predicted, the accuracy is set to 1, and the number of rounds taken to reach the correct answer is recorded.

### G5　研究者自由度　·　1

句子去重及封顶未解按0处理。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=4)　分页文本　原引保留

> After that, we merge the data from different sources and then eliminate the duplicates based on sentence similarity [31].

### J4　自我偏好　·　1

明确检查兼任玩家的Wizard自身表现是否异常领先，间接诊断，未排除自偏。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)　分页文本　本轮定位

> In the SPLAT benchmark, concerns about bias when a model like WizardLM-2 (8x22B) evaluates its own performance are mitigated through several key design elements.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)　分页文本　本轮定位

> From Table 4, WizardLM-2 (8x22B) performs well but not exceptionally in every category. It has competitive but not maximal accuracy rates, and its average round count is not the lowest. It suggests that the WizardLM-2 (8x22B) we use has strong enough capabilities to serve as a judge model. Besides, under our benchmark, the used judge model does not have an obvious preference for itself.

### J5　少样本示例选择与排列　·　1

随机一局前五问答进入跨基准提示。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=9)　分页文本　本轮定位

> We randomly select m situation puzzles (we set m = 1 in our experiment) from our benchmark dataset and engage both the player and the judge in these selected puzzles using our multi-turn player-judge framework. From each puzzle, we gather the first 5

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10)　分页文本　本轮定位

> question-answer pairs to form an auxiliary reasoning prompt set U, comprising a total of 5 × m pairs. This auxiliary prompt set U is then integrated into the original prompts P used by various LLMs.

### J6　提示敏感性　·　1

BrainTeaser比较原题和语义改写，计同组全对，限题干改写。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10)　分页文本　原引保留

> Table 5: Performance of LLMs on BrainTeaser. Models with ‘*’ mean with our auxiliary reasoning prompts. ‘Ori’, ‘Sem’, and ‘Con’ are ‘Original’, ‘Semantic’, and ‘Context’, respectively. ‘OS’ means ‘Ori&Sem’ while ‘OSC’ is ‘Ori&Sem&Con’. ‘Overall’ is the average of ‘Ori’, ‘Sem’, and ‘Con’.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=10)　分页文本　原引保留

> individually evaluates each question—whether it is the our data only while with ‘*’ mean using original or a reconstructed version. We present instance- both data and reasoning processes. ‘RS’ based accuracy for both the original puzzles and their se- refers to the results on RiddleSense (Dev). mantic and contextual reconstructions. 2) Group-based ‘BT (S.)’ and ‘BT (W.)’ are the overall reAccuracy: Under this metric, each original puzzle and sults on BrainTeaser (Sentence) and Brainits variants are treated as a group. The model earns a Teaser (Word), respectively. RS BT (S.) BT (W.) Avg.

### J14　结构化输出与格式约束　·　1

裁判按是、否、无关三类答询问。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=14)　分页文本　本轮定位

> Respond to the user’s questions with only “yes”, “no”, or “irrelevant”.

### J16　模型作为被试的范式定位　·　1

人类横向思维游戏用于模型，未以人工裁判充当真人解题对照。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=1)　分页文本　原引保留

> To address these challenges, we introduce SPLAT, a benchmark leveraging Situation Puzzles to evaluate and elicit LAteral Thinking of LLMs. This benchmark, containing 975 graded situation puzzles across three difficulty levels, employs a new multi-turn player-judge framework instead of the traditional model-based evaluation, which often necessitates a stronger evaluation model. This framework simulates an interactive game where the model (player) asks the evaluation model

### J19　评估可复现性与版本依赖　·　1

Llama3 70B-Instruct与Qwen1.5 Chat等具体版本可辨，缺API快照。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> We compare the performance of various LLMs on our SPLAT benchmark, including Lama3 (8B-Instruct & 70B-Instruct) [1], Qwen1.5 (32B-Chat & 110B-Chat) [4], WizardLM-2 (8x22B) [45], GPT-4 and GPT-4 Turbo [2].

### J20　多轮对话中的一致性变化　·　1

每轮信息和已推知识更新，实例追踪据反馈修正。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6)　分页文本　本轮定位

> Upon receiving the response a1 , the player will either attempt to deduce the final answer or, if still uncertain, will ask a subsequent question (i.e., q2 ). This process continues iteratively, with the player refining the understanding based on the judge’s answers.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=6)　分页文本　本轮定位

> At any turn t in the game, the information set It represents all the questions asked and answers received up to that time: It = {(q1 , a1 ), (q2 , a2 ), . . . , (qt , at )}. (1) The game state Γt includes the incomplete story S0 , the information set It and any inferred knowledge Kt about the situation puzzle:


## 未采纳的线索及排除依据

### J8　解码采样与随机波动　·　0

虽提出重复选近似答案，实测R=1，未报解码超参，15为轮数。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_132.pdf#page=8)　分页文本　本轮定位

> We set R = 1 and the max round is 15.

