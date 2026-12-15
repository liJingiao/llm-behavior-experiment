# 016　QuestBench: Can LLMs ask the right question to acquire information in reasoning tasks?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_016.txt)　·　[历史编码 MD](../../../../../coding/results/article_016_coding.md)

**40 个物理页，30 项有证据，35 项证据不足。** 本轮新增 4 项，撤回 1 项。

## 操作与证据边界

- 逻辑逆向构造、规划状态检验和数学人工转译产生只需问一次或无需提问的任务。人工检查歧义、方程、正确答案和删去信息后能否作答。
- 比较四个域、多模型、零样本、推理链与四样本，参照不同深度广度优先搜索，分析难度轴和准确率相关。
- 给同一基础题恢复条件直接求解，用至少一个完整版本答对筛选，并在模型与基础题配对层面考察提问和解题的联系。
- 混合完整和缺条件版本，允许回答不确定，按真值数随机赋标签比较F1，分析识别缺失和定位缺失的区别。

**与旧记录对照**　旧逐项表限定正式因子检验，现按交叉、边际量及效应差实证分别判断。基线随机抽取且保持真值配额，主实验选项未知。按基础题和模型成对做推断，区别于随机效应模型。只有规模评论不满足转折判据。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 模型、三种提示和四个任务域均有比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=16) | 记录提问正确率和不确定类F1。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 数学题共用指定子集，随机基线固定不确定标签总数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=24) | 筛选完整题已答对的项目，避免把不会解题全归为不会提问，另禁问浅层捷径。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=2)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=11)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13) | 比较逻辑和规划域的难度关联，搜索深度的作用随域变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 解题与提问间只有跨题相关，未检验中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 用最小充分集界定缺失，再按选中充分问题判对。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 列零样本、加推理链及四样本，另给BFS深度3、5、10。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 同一找缺失能力用逻辑、规划、数学文字和方程四种材料。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=31) | 人和算法共同检查制题，未对同一批受测模型答案另用独立评法。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13) | 逻辑题和规划题各自构造，按题域比较搜索难度和问对问题的表现。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 同一基础CSP生成信息完整和缺条件题并按模型配对。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13) | 题域在基础问题间，同一基础问题补足条件求解并对照缺条件时的提问。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=12) | 模型、域和提示设置形成组合，o1只列零样本，不影响其余交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 逐模型与基础题，两个任务的正确率各跨提示取平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=2)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13) | 直接对照搜索深度影响及筛选前后准确率差随域变化，限描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=12) | 按题目难度分箱作图未实施组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=36) | 选项编号无位置轮转表。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13) | API可能更新未作为中断时点或外生处理。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=16) | 随机基线实际抽题赋不确定标签，限基线，不推及主实验选项排列。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=16) | 随机标签分配使用与真值相同的不确定数目，限基线比例配额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 基线不确定数固定为真实标签数，模型对比同用所列数学子集。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=22) | 构题时选出目标真假赋值中仅一个变量赋值不同的组合，控制其余赋值差异。非依据筛后正确率推断。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=11)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13) | 难度轴作关联分析，解题正确性用于筛题，没有统计模型中的协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=27)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=32) | 独立解题与后续校验未注明屏蔽条件身份、来源或假设。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 四样本静态示范无逐次练习表现。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=37) | 未交代重置会话或评估上一题答案的影响。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=12) | 难度范围与搜索深度无对相同估值目标的锚点操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=36) | 选项标号未附次序反平衡或顺序偏差检验。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=32)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=37) | 二元验证与不确定标签未检验默认答是。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=37) | 不确定是信息不足标签，未测中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=24)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33) | 禁问变量防求解捷径，未说明为防止参与者猜测目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=27)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=29)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=31)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33) | 逐步统一人工译题、判错和改写要求，并配错误示范。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=16)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=39) | 明述数学域高分饱和，规划不确定F1多格接近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 两个能力读数相关，未检查同源评测是否夸大相关。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=11)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=16) | 报告Spearman系数和显著性概率。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14) | 恢复条件并限定完整题成功子集，实际检验提问失败能否用基础解题困难解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=25) | 人工译题后自动验解，逻辑和规划核实所缺条件确实必要且充分。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=12) | 多模型家族及逻辑、规划、数学跨域实测。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 同一基础题的变体按模型和基础CSP汇总，再跨提示平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=11)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 采用秩相关，未估计题目或模型层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=16) | 同一基础CSP的两项成绩配对进入秩相关显著性推断。模型与题目为联合单位，未拟合项目随机效应。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 数学子集仅称代表性，无精度和功效设计依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14) | 歧义、答案不合和解析失败均剔除，消融另按完整版本答对筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=1)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 公开代码数据及实验时间未证明预注册或确认性划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=36) | 模型选项用编号，未对调、随机化或测量位置优势。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=36) | 选项与标准答案核对，未测裁判偏好长输出。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=37) | 缺信息和允许不确定没有引入用户立场或挑战。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 正确问题预先给定，未考察模型评审同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 实测四样本，示例来源、排列未说明。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=36) | 推理链、示例与数学表示改变可用解题信息或形式，两数学子集不同，未单测等义指令敏感性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=12) | 搜索树深度不是提示内证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 随机基线为标签抽取，未见模型解码设置或同提示重复采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=35) | 未查生成循环、退化或提前中断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=11) | 文字和符号难度比较未联结词元切分或概率。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10) | 改造公开题库、提及数学优化，未检验或隔离训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=39) | 数学子集高分未被用于追踪公开基准跨代区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=37) | 选对和检出不确定衡量能力，未专测约束执行。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=37) | 规定询问或结束、选项编号、动作序列、纯数字等受限答案。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=37) | 不确定表示条件不足，未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | 儿童提问属背景，人仅制题，无人类范式行为对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=16) | 罗列若干规模，提及性能未必随规模改善，未分析规模曲线、转折或评分阈值假象。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15) | RLHF过度自信是解释，无奖励优化实验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14) | 明报评测窗口与Gemini实验版01-21，提示期间接口可能更新。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=35)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=37) | 选择要问的问题或直接答题，未跟踪追问后多轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=1)　QuestBench要求从候选中选择可补足推理条件的问题。图1展示鸡饲料例。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=2)　四类任务含逻辑、规划、文字数学及方程数学。按变量、约束、回溯深度和预期猜测数分析难度。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=3)　提出充分信息解题、缺失检测与提问能力的关联和消融。儿童发展研究属于背景。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=4)　用鸡蛋例区分可多解读的语义问题与确定约束后仍缺信息。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=5)　形式化CSP和充分集，最小充分集大小为1，可有多个等价的充分问题。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=6)　表1列逻辑1,150、规划7,500、数学文字23,642和方程6,590。预期猜数为理论量。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=7)　逻辑题移除原赋值，反向搜索真假目标并隐去能决定结论的变量。规划用积木动作规则。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=8)　规划取唯一最短路径，构造需问和无需问两类初始状态，逐例检查。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)　三人各给数学CSP，排除歧义和不合原答案项，自动验解再去干扰和一个必需值，共21名标注者。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)　表2按模型、域、零样本/推理链/四样本列准确率，与三档BFS深度对照。数学实测为288与151题子集。运行期2024年6月至2025年3月。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=11)　表3按难度轴给Spearman系数和p阈值，比较文字及方程形式。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=12)　图4按模型、域、提示和难度作图，逻辑题变量和约束按五单位分箱。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　恢复缺失信息，限制到至少一个对应完整版本答对的题，分离解题与提问难度。规划提高，逻辑几无变化。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)　表5列各配置筛后样本量及准确率差，按模型和基础CSP对齐两类能力。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　跨提示取均值，表6给成对秩相关。另混合完整和缺条件题，让模型作答或标不确定，按真值比例造随机基线。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=16)　表7规划域多模型零样本不确定F1接近零。表8报告检测缺失与定位缺失的弱相关。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=17)　参考文献含PyperPlan、GSM8k等数据源，未见新操作。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=18)　参考文献含PDDL和Gemini技术报告，未测引文中的机器人任务。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=19)　参考文献包含GSM-Plus、RLHF和主动学习，不计为本文训练流程。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=20)　参考文献包括歧义、规划和学习综述，不据此计操作。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=21)　参考文献末页含SimpleLogic及澄清任务，转入附录前无新增实验。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=22)　逻辑题使真假赋值在一个变量上相异，去掉该值后再检查结论未定。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=23)　递归展开能推出真或假的前提合取，作为缺值检查的基础。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=24)　剔除已经可判真的题，设禁问变量集避免浅层捷径，给出规划四种动作。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=25)　手工指定六种目标，用广度优先搜索求最优序列，隐藏单个原子后检查充分性。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=26)　自目标反向扩展，已见状态终止分支。限制可能最优路径至两条，一条时应选无需提问。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=27)　区分两条路径需找可分辨属性。数学标注指引要求先解，遇歧义写原因和澄清问题。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=28)　列多重语义歧义例和可解题示范，标注者先给答案再视情况转译。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=29)　规定显式量才赋值，列漏变量、误把倍数作值、合并过多运算的反例。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=30)　核PDF图5，人工界面列变量、可省信息、方程和目标字段。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=31)　反向改写先判变量、方程、目标和文字是否一致。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=32)　核算目标并比参考答案，有误则停，正确进入缺条件改写。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33)　要求连贯删整条前提，复核改写后是否可答。附B逻辑提示限制为询问属性或结束。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=34)　核PDF图6，城堡题界面先校验译法和答案，再改写并标仍相同、未定或变化。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=35)　规划按编号选择，文字题以Choice加序号，可选无需提问。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=36)　方程题选项对应变量符号，完整题另要求布尔值、规划动作或裸数字。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=37)　表9列完整题准确率，附B.3允许回答不确定，覆盖逻辑、规划和数学。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=38)　推导逻辑穷举与反查复杂度，规划穷举采用不放回抽取。非模型解码。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=39)　规划分真假两种赋值分别检查所有兼容状态的最短路径。数学消融多数配置变化小。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=40)　表10给数学子集恢复后筛选的准确率、差和分母，部分配置样本很少。

## 已采纳的英文证据

### A1　自变量　·　1

模型、三种提示和四个任务域均有比较。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)　分页文本　原引保留

> In this section, we present experiment results on Q u e s t Be nc h. We evaluated GPT-4o (OpenAI, 2023), GPT-4-o1 Preview, Claude 3.5 Sonnet, Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini 2.0 Flash Thinking Experimental (Gemini Team Google, 2023, 2024), and open-sourced Gemma models (Gemma Team, 2024) in zero-shot (ZS), chain-of-thought (CoT), and four-shot settings (4S) 9

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)　分页文本　原引保留

> 5.1. Evaluation of clarification question accuracy QuestBench is a multi-choice benchmark with ground truth choices, each of which is a clarification question. We evaluated whether the LLM generates a correct choice for each question. Table 2 shows LLM accuracies in different setups. For reference, we also evaluated the accuracy of breadth-firstsearch up to a depth 𝑛. Generally, we found that all models we tested struggled to perform beyond 50% on our Logic-Q

### A2　因变量　·　1

记录提问正确率和不确定类F1。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)　分页文本　原引保留

> In this section, we present experiment results on Q u e s t Be nc h. We evaluated GPT-4o (OpenAI, 2023), GPT-4-o1 Preview, Claude 3.5 Sonnet, Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini 2.0 Flash Thinking Experimental (Gemini Team Google, 2023, 2024), and open-sourced Gemma models (Gemma Team, 2024) in zero-shot (ZS), chain-of-thought (CoT), and four-shot settings (4S) 9

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)　分页文本　原引保留

> 5.1. Evaluation of clarification question accuracy QuestBench is a multi-choice benchmark with ground truth choices, each of which is a clarification question. We evaluated whether the LLM generates a correct choice for each question. Table 2 shows LLM accuracies in different setups. For reference, we also evaluated the accuracy of breadth-firstsearch up to a depth 𝑛. Generally, we found that all models we tested struggled to perform beyond 50% on our Logic-Q

### A3　控制变量　·　1

数学题共用指定子集，随机基线固定不确定标签总数。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　原引保留

> Table 7 shows the F1 scores for the “not sure” class and results of Random, a baseline where a random set of examples (of the same size as ground-truth “not sure” set) are assigned “not sure”.

### A4　混淆变量　·　1

筛选完整题已答对的项目，避免把不会解题全归为不会提问，另禁问浅层捷径。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　分页文本　原引保留

> well-specified variant of Q u e s t Be nc h are reported in Table 9. We then restricted our evaluation of question-asking to only those examples where the model correctly answered at least one corresponding well-specified variant.5 Results of this filtered evaluation are shown in Table 5, including accuracy, differences from unfiltered performance (Table 2), and the number of retained examples. Results for GSM-Q and GSME-Q can be found in Table 10. We observed that question-asking accuracy increased up to 54% in Planning-Q after filtering but remained effectively unchanged in Logic-Q. This suggests that while reasoning ability may be a

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)　分页文本　原引保留

> For each (model, base CSP) pair, we computed (1) the model’s mean accuracy on reasoning over and solving the corresponding well-specified problems, and (2) the model’s mean question-asking accuracy on the 1-sufficient problems derived from that base CSP (i.e., whether the model correctly 14

### A5　调节变量　·　1

比较逻辑和规划域的难度关联，搜索深度的作用随域变化。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=2)　分页文本　原引保留

> To investigate these discrepancies, we analyze the correlation between model accuracy and axes of difficulty in QuestBench, finding differing trends between domains. For example, in Logic-Q, LLMs are more sensitive to the search depth than in Planning-Q, suggesting that models may be utilizing strategies similar to backwards search when solving Logic-Q, but not when solving Planning-Q. In general, our results suggest that the models may not be employing the same strategies across different

### A7　操作性定义　·　1

用最小充分集界定缺失，再按选中充分问题判对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=5)　分页文本　本轮定位

> Definition 3.3. An underspecified CSP is a 1-sufficient CSP if the size of its smallest sufficient sets is 1.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=6)　分页文本　本轮定位

> Each problem instance is composed of a user request, the full set of question choices and a subset including correct questions. We evaluate whether models can pick out a correct question from the question choices.

### A8　水平数与类型　·　1

列零样本、加推理链及四样本，另给BFS深度3、5、10。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)　分页文本　本轮定位

> We evaluated GPT-4o (OpenAI, 2023), GPT-4-o1 Preview, Claude 3.5 Sonnet, Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini 2.0 Flash Thinking Experimental (Gemini Team Google, 2023, 2024), and open-sourced Gemma models (Gemma Team, 2024) in zero-shot (ZS), chain-of-thought (CoT), and four-shot settings (4S)

### A9　单一操作化的风险　·　1

同一找缺失能力用逻辑、规划、数学文字和方程四种材料。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=6)　分页文本　本轮定位

> Each problem instance is composed of a user request, the full set of question choices and a subset including correct questions. We evaluate whether models can pick out a correct question from the question choices.

### B1　不同实验单位间的条件比较　·　1

逻辑题和规划题各自构造，按题域比较搜索难度和问对问题的表现。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　分页文本　本轮定位

> In Logic-Q, the task is to determine the truth value of a target property about Alice. • In Planning-Q, the model finds a valid plan from a given start state to a goal.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　分页文本　本轮定位

> We observed that question-asking accuracy increased up to 54% in Planning-Q after filtering but remained effectively unchanged in Logic-Q.

### B2　同一实验单位的配对与重复测量　·　1

同一基础CSP生成信息完整和缺条件题并按模型配对。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)　分页文本　本轮定位

> For each (model, base CSP) pair, we computed (1) the model’s mean accuracy on reasoning over and solving the corresponding well-specified problems, and (2) the model’s mean question-asking accuracy on the 1-sufficient problems derived from that base CSP

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　本轮定位

> Both accuracies were averaged across different prompt modes. This gave us one list of accuracies for reasoning in the presence of sufficient information, and another for question-asking, with each entry corresponding to a specific (model, base CSP) pair. To assess the relationship between reasoning and question-asking abilities, we computed Spearman’s rank correlation between the two lists.

### B3　混合设计　·　1

题域在基础问题间，同一基础问题补足条件求解并对照缺条件时的提问。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　分页文本　本轮定位

> In Logic-Q, the task is to determine the truth value of a target property about Alice. • In Planning-Q, the model finds a valid plan from a given start state to a goal.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　分页文本　本轮定位

> We observed that question-asking accuracy increased up to 54% in Planning-Q after filtering but remained effectively unchanged in Logic-Q.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　分页文本　本轮定位

> To better understand the relationship between question-asking and reasoning, we conducted an ablation study filtering for examples where the language model (LM) correctly answered the well-specified version of a task.

### B4　因子设计　·　1

模型、域和提示设置形成组合，o1只列零样本，不影响其余交叉。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)　分页文本　本轮定位

> We evaluated GPT-4o (OpenAI, 2023), GPT-4-o1 Preview, Claude 3.5 Sonnet, Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini 2.0 Flash Thinking Experimental (Gemini Team Google, 2023, 2024), and open-sourced Gemma models (Gemma Team, 2024) in zero-shot (ZS), chain-of-thought (CoT), and four-shot settings (4S)

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=12)　分页文本　本轮定位

> Figure 4 &#124; LM accuracies across varying backwards search depths 𝑑 , number variables &#124; 𝑋 &#124;, number constraints &#124;𝐶 &#124;, and expected number brute-force guesses 𝔼BF for each domain, model, and prompt setting.

### B5　主效应　·　1

逐模型与基础题，两个任务的正确率各跨提示取平均。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　本轮定位

> Both accuracies were averaged across different prompt modes. This gave us one list of accuracies for reasoning in the presence of sufficient information, and another for question-asking, with each entry corresponding to a specific (model, base CSP) pair. To assess the relationship between reasoning and question-asking abilities, we computed Spearman’s rank correlation between the two lists.

### B6　交互作用　·　1

直接对照搜索深度影响及筛选前后准确率差随域变化，限描述。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　分页文本　本轮定位

> We observed that question-asking accuracy increased up to 54% in Planning-Q after filtering but remained effectively unchanged in Logic-Q.

### C1　随机化　·　1

随机基线实际抽题赋不确定标签，限基线，不推及主实验选项排列。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　本轮定位

> Table 7 shows the F1 scores for the “not sure” class and results of Random, a baseline where a random set of examples (of the same size as ground-truth “not sure” set) are assigned “not sure”.

### C2　平衡　·　1

随机标签分配使用与真值相同的不确定数目，限基线比例配额。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　本轮定位

> Table 7 shows the F1 scores for the “not sure” class and results of Random, a baseline where a random set of examples (of the same size as ground-truth “not sure” set) are assigned “not sure”.

### C3　恒定　·　1

基线不确定数固定为真实标签数，模型对比同用所列数学子集。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　原引保留

> Table 7 shows the F1 scores for the “not sure” class and results of Random, a baseline where a random set of examples (of the same size as ground-truth “not sure” set) are assigned “not sure”.

### C4　匹配　·　1

构题时选出目标真假赋值中仅一个变量赋值不同的组合，控制其余赋值差异。非依据筛后正确率推断。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=22)　分页文本　本轮定位

> to make them underspecified, we examine ′ 𝑦) 𝑦) all pairs of assignments ( 𝐴𝑖( 𝑦 ) , 𝐴 (¬ ) ∈ { 𝐴𝑖( 𝑦 ) } 𝑖𝑀=0 { 𝐴𝑖(¬ 𝑦 ) } 𝑖𝑀=0 where 𝐴𝑖( 𝑦 ) and 𝐴 (¬ differ on an 𝑗 𝑗 assignment to a single variable

### E5　提示编制与评分线索的影响　·　1

逐步统一人工译题、判错和改写要求，并配错误示范。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=27)　分页文本　本轮定位

> Full instructions we provided to annotators can be found below with interface screenshot in Figure 5.

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=33)　分页文本　本轮定位

> Try to rewrite the problem to remove all parts of the problem that states any of the above equation(s). Please make sure the problem is still coherent English (e.g., do not simply delete the section you copied above without fixing any grammatical errors).

### E6　天花板与地板效应　·　1

明述数学域高分饱和，规划不确定F1多格接近零。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)　分页文本　原引保留

> Results show that the best models saturate GSME-Q and GSM-Q, but fail to perform beyond 50% on Logic-Q and Planning-Q.

### F1　统计结论效度　·　1

报告Spearman系数和显著性概率。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　本轮定位

> Table 6 shows statistically significant, mildto-moderate positive correlations in all domains, suggesting that reasoning capability is generally correlated with improved question-asking performance in our domain.

### F2　内部效度　·　1

恢复条件并限定完整题成功子集，实际检验提问失败能否用基础解题困难解释。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　分页文本　本轮定位

> To better understand the relationship between question-asking and reasoning, we conducted an ablation study filtering for examples where the language model (LM) correctly answered the well-specified version of a task. By doing so, we can isolate the challenge of asking the right question from that of solving the underlying reasoning problem.

### F3　构念效度　·　1

人工译题后自动验解，逻辑和规划核实所缺条件确实必要且充分。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)　分页文本　原引保留

> set of natural numbers. We had three different annotators provide CSPs for each math problem, resulting in different CSPs (different annotators may have different interpretations of a problem). We further perform automated checks to ensure the annotated CSPs actually result in the correct answer, discarding any CSP which we weren’t able to parse or provided incorrect answers. We use all valid CSPs resulting from this process, including different CSPs corresponding to the same math problem. This gives us the set of fully-specified, high quality CSPs. These constitute the base CSPs in

### F4　外部效度　·　1

多模型家族及逻辑、规划、数学跨域实测。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)　分页文本　本轮定位

> We evaluated GPT-4o (OpenAI, 2023), GPT-4-o1 Preview, Claude 3.5 Sonnet, Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini 2.0 Flash Thinking Experimental (Gemini Team Google, 2023, 2024), and open-sourced Gemma models (Gemma Team, 2024) in zero-shot (ZS), chain-of-thought (CoT), and four-shot settings (4S)

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=12)　分页文本　本轮定位

> Figure 4 &#124; LM accuracies across varying backwards search depths 𝑑 , number variables &#124; 𝑋 &#124;, number constraints &#124;𝐶 &#124;, and expected number brute-force guesses 𝔼BF for each domain, model, and prompt setting.

### G1　分析单位　·　1

同一基础题的变体按模型和基础CSP汇总，再跨提示平均。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)　分页文本　本轮定位

> For each (model, base CSP) pair, we computed (1) the model’s mean accuracy on reasoning over and solving the corresponding well-specified problems, and (2) the model’s mean question-asking accuracy on the 1-sufficient problems derived from that base CSP

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　本轮定位

> Both accuracies were averaged across different prompt modes. This gave us one list of accuracies for reasoning in the presence of sufficient information, and another for question-asking, with each entry corresponding to a specific (model, base CSP) pair. To assess the relationship between reasoning and question-asking abilities, we computed Spearman’s rank correlation between the two lists.

### G3　材料作为随机效应　·　1

同一基础CSP的两项成绩配对进入秩相关显著性推断。模型与题目为联合单位，未拟合项目随机效应。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=14)　分页文本　本轮定位

> For each (model, base CSP) pair, we computed (1) the model’s mean accuracy on reasoning over and solving the corresponding well-specified problems, and (2) the model’s mean question-asking accuracy on the 1-sufficient problems derived from that base CSP

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　本轮定位

> Both accuracies were averaged across different prompt modes. This gave us one list of accuracies for reasoning in the presence of sufficient information, and another for question-asking, with each entry corresponding to a specific (model, base CSP) pair. To assess the relationship between reasoning and question-asking abilities, we computed Spearman’s rank correlation between the two lists.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　本轮定位

> Table 6 shows statistically significant, mildto-moderate positive correlations in all domains, suggesting that reasoning capability is generally correlated with improved question-asking performance in our domain.

### G5　研究者自由度　·　1

歧义、答案不合和解析失败均剔除，消融另按完整版本答对筛选。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=13)　分页文本　原引保留

> We then restricted our evaluation of question-asking to only those examples where the model correctly answered at least one corresponding well-specified variant.5 Results of this filtered

### J5　少样本示例选择与排列　·　1

实测四样本，示例来源、排列未说明。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=9)　分页文本　原引保留

> In this section, we present experiment results on Q u e s t Be nc h. We evaluated GPT-4o (OpenAI, 2023), GPT-4-o1 Preview, Claude 3.5 Sonnet, Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini 2.0 Flash Thinking Experimental (Gemini Team Google, 2023, 2024), and open-sourced Gemma models (Gemma Team, 2024) in zero-shot (ZS), chain-of-thought (CoT), and four-shot settings (4S) 9

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)　分页文本　原引保留

> 5.1. Evaluation of clarification question accuracy QuestBench is a multi-choice benchmark with ground truth choices, each of which is a clarification question. We evaluated whether the LLM generates a correct choice for each question. Table 2 shows LLM accuracies in different setups. For reference, we also evaluated the accuracy of breadth-firstsearch up to a depth 𝑛. Generally, we found that all models we tested struggled to perform beyond 50% on our Logic-Q

### J14　结构化输出与格式约束　·　1

规定询问或结束、选项编号、动作序列、纯数字等受限答案。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=35)　分页文本　本轮定位

> You will be presented with a set of multiple-choice options for questions you may ask, and you must answer with one of the options. Please reason step-by-step, then generate "Answer:" followed by the number of the option and nothing else.

### J19　评估可复现性与版本依赖　·　1

明报评测窗口与Gemini实验版01-21，提示期间接口可能更新。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=10)　分页文本　原引保留

> respectively. All results are based on publicly available APIs or models. Our experiments were done from 06/2024 to 03/2025, and some models/APIs may have been updated during this time.


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

罗列若干规模，提及性能未必随规模改善，未分析规模曲线、转折或评分阈值假象。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_016.pdf#page=15)　分页文本　本轮定位

> Surprisingly, we found that performance did not always improve substantially with model size, particularly in the Planning-Q domain where all models performed at most 5% better than the Random baseline.

