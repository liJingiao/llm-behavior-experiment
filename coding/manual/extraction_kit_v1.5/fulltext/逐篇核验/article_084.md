# 084　Think Twice: Perspective-Taking Improves Large Language Models’ Theory-of-Mind Capabilities

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_084.txt)　·　[历史编码 MD](../../../../../coding/results/article_084_coding.md)

**17 个物理页，34 项有证据，31 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 用四模型做两个基准的同题二选一，控制温度与题型构成，按错误信念及全部题型平均。
- 第一步构造角色视角、第二步仅据其答。将单提示、通用推理、人工替换视角和领域示范与之比较，另查自然情境。

**与旧记录对照**　旧MD遗漏隐藏题干、控制调用次数与规则、标注规范。这里计中间视角替换和两步信息可见性，不推定统计中介或长对话。单模型达人的表现与同代基准消失区分度分开。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6) | 比较是否采用分步取视角以及合为一轮。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 二选一正确率及方法间绝对差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 温度固定，另控制步骤数和其他设置。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17) | 核查增益是否来自多次推理或附加规则，表4部分题型仍有明显差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6) | GPT-3.5获益，GPT-4在BigTOM相对链式微降。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 提示经首步视角文本到选择，实换通用推理、模型或人写的中间文本测下游。限中间环节干预，非间接效应估计。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4) | 视角采择落实为只保留角色所知，再作信念或动作判断。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 四种模型，含直接、链式、分步及消融。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=9) | 两库一二阶及行为信念问题，承认仅隐藏信息的局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 人工提供上游视角，未独立评分同一批选择。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 两基准及题型属于不同题目材料。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 同题重问，只替换提供的故事版本。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 以题为单位，题间分基准与类型，题内变方法，人工子集未必一一配对。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17) | 表1与附录联合列出模型、方法和题型。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 方法内跨细分题型报平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6) | 明比不同模型的改进与下降，限描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 分型抽题，未区组内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 无选项拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 基准比较无自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | ToMI每类随机抽100，BigTOM不另抽。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 各类等额，人工视角集另按题型各100。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 温度全0，通用推理替换中维持其他条件。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6) | 只取结构近ToMI的前向题，并补ToMI二选项以对齐BigTOM。限任务结构匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17) | 分题型不等于协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 人工及模型写视角时隐藏后续问题与选项，限任务信息遮蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=8) | 三示范未跟踪历次练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=14) | 控制本题第二步可见内容，未重置跨题记忆或检验上一条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4) | 角色所知筛选未改变绝对评分锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6) | 提供两选项但未查顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=13) | 是否看见事件未设肯定偏好检验。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 二选一无量表端点倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 写视角时不展示问题与选项，避免由预期答案反推应取信息，限此遮蔽。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 给人工标注者统一提示并明确只取子集，禁止补写。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17) | BigTOM GPT-4接近上限，人工视角错误信念96%，记忆现实列多格满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 无同一来源造成变量关系偏差的检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 只见点准确率和百分点差，无不确定性或检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17) | 通用推理两轮匹配与相同规则对照检验替代解释，后者对部分子类未排尽。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 采用修订基准与人工视角，未核同一视角的标注一致性或独立效标。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=9) | 四模型两库及30条自然材料定性外推，限英语与7B以上。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 按题作选择，报告各类及全部题平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17) | 无模型、材料随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17) | 抽题后仅报均值，没有题目层重抽或配对推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7) | 每类题量为平衡，未作精度设计。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=16) | 排除逆向题、限制指令模型、手选自然题。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=8) | 未登记或标明先验与探索分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6) | 无候选换位检验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=13) | 约束短答未查裁判长文偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4) | 无用户观点或讨好评估。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6) | GPT生成基准的风险不等于裁判偏爱自身答案。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=15) | 领域视角有三例，附录ToMI标三次。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=12)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17) | 异架构格式适配及增补规则均非同义重述稳定性测试。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4) | 筛选事件依角色知情，未操纵长文深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 全模型温度0。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=16) | 未调优模型续写题目是任务不符，未查复读截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | 解析固定第几个词未查子词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6) | 提及泄漏及GPT-4生成材料，无训练集重叠核验。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17) | 仅称单一GPT-4达人的水平，未诊断跨代区分度下降。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=12)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=16) | 实测不选答案、续写而未取视角，并修改指令或排除模型，限定性核查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=14) | 明确单词、选项和两步字段。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=12) | 不选因信息不足，未测安全拒绝边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=12) | 将Sally-Anne人类错误信念任务与模拟理论用于模型。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=9) | 两档Llama规模未研究整体曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6) | 未优化代理奖励并跟踪背离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5) | Llama2-7b-chat和13b-chat可定位，闭源接口未报日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=14) | 分步时下一轮只见上轮筛后故事，单提示可见原文仅要求忽略。限信息可见性操纵，不推断长程一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=1)　图1比较一步链式与先取角色所知再问答，明确Sally-Anne错误信念范式。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=2)　理论与文献，点明GPT-4参与BigTOM生成及潜在训练泄漏争议，尚非实测污染。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=3)　定义正误信念、行为及一二阶题。使用纠错版ToMI和GPT-4生成的BigTOM，以拿铁例说明全知误答。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)　图2显示去掉角色未见事件，只传筛后视角并问相同题，预处理解析角色名。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　表1四模型两库三法，温度全0。BigTOM选两种前向题，每型200。ToMI十类各随机100，注意无选项会误判模糊答。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)　ToMI补两选项。GPT-4在BigTOM被指已达人的水平。GPT-3.5追加自洽及树搜索基线和单提示消融。正文8.6和5.7对应表1全部题差。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　用通用推理替换首步以排查多轮本身；四人写视角，不给问题与选项。各型100，换人工视角后两库错误信念均96%。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=8)　领域示范三例改善，另手选CosmosQA三十题质检，可能补足信息也可能编造。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=9)　局限为隐藏信息不能涵盖全部视角采择，未测7B以下。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=10)　伦理部分限定离线预测，文献含模拟论、错误信念与神经机制。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=11)　文献续，模型涌现和污染属前人争议。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=12)　附录A说明未裁决两种理论，B列ToMI事件规则与缓解Llama不选答案的要求。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=13)　不同模型的答题格式及BigTOM是否看到事件、如何改写的指令。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=14)　单提示要求忽略原故事，以重写为准，明确两步输出，与实际去掉全文的两提示不同。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=15)　领域少例给BigTOM木匠故事与ToMI三例标记，基线要求一行选项。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=16)　链式基线及未指令调优模型初试，续写问题而非取视角，故限制模型。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17)　表3及4分题报，记忆现实题多次100%。作者称加规则不改变表现，但GPT-3.5链式错误信念34至78.75需限定，全部题64.1至66.6。

## 已采纳的英文证据

### A1　自变量　·　1

比较是否采用分步取视角以及合为一轮。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)　分页文本　本轮定位

> Our experiments are intended to investigate the effectiveness of our method by evaluate LLMs 0-shot on ToM benchmarks with and without our S IM T O M prompting framework.

### A2　因变量　·　1

二选一正确率及方法间绝对差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> We include the absolute accuracy difference between S IM T O M and the baselines (0-shot and 0-shot CoT) in parentheses.

### A3　控制变量　·　1

温度固定，另控制步骤数和其他设置。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> We query all models with temperature=0.0 for reproducibility.

### A4　混淆变量　·　1

核查增益是否来自多次推理或附加规则，表4部分题型仍有明显差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　分页文本　本轮定位

> In addition to ablating our method, we were curious whether SimTOM’s strong performance was a result of its multi-turn nature instead of the exact structure of its multistep prompting strategy. To evaluate this, we also attempted a multi-step version of CoT: in the first step asking the model to output its reasoning, thinking “step by step”, then in the second asking it to answer a question given this reasoning. This strategy effectively replaces our “perspective-taking” with a “reasoning” step, holding the rest of the experiment constant.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17)　分页文本　本轮定位

> *-rules is the 0-shot versions with the same rules as added during S IM T O M prompting to describe ToMI’s quirks. We find that this does not perform differently than without adding these rules, verifying that the rules, while helpful for our perspective-taking approach, do not artificially inflate our method’s performance relative to the baselines.

### A5　调节变量　·　1

GPT-3.5获益，GPT-4在BigTOM相对链式微降。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)　分页文本　原引保留

> S IM T O M provides substantial performance improvements across models. Notably, on the challenging false belief subset, S IM T O M provides 29.5% and 14.2% absolute accuracy improvements over the 0-shot and 0-shot CoT GPT-3.5Turbo baselines, along with similarly strong results across other model types. S IM T O M led to a slight decrease with GPT-4, though this result may be partially confounded by the fact that BigTOM was generated using GPT-4. Across all question

### A6　中介变量　·　1

提示经首步视角文本到选择，实换通用推理、模型或人写的中间文本测下游。限中间环节干预，非间接效应估计。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　分页文本　本轮定位

> In addition to ablating our method, we were curious whether SimTOM’s strong performance was a result of its multi-turn nature instead of the exact structure of its multistep prompting strategy. To evaluate this, we also attempted a multi-step version of CoT: in the first step asking the model to output its reasoning, thinking “step by step”, then in the second asking it to answer a question given this reasoning. This strategy effectively replaces our “perspective-taking” with a “reasoning” step, holding the rest of the experiment constant.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　分页文本　本轮定位

> To evaluate this, we create a small dataset of “oracle perspectives”: we ask four paid human annotators to output the “perspective” given the story and the name of the person, then use models to perform question-answering contingent on this perspective, a human-edited subset of the story.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　分页文本　本轮定位

> We find that with oracle perspective-taking, models can infer substantially better than with modelgenerated perspective-taking: improving on ToMI False Belief from 81.0% to 96% accuracy, and on BigTOM False Belief from 70.5% to 96.0% accuracy, close to solving these challenging false belief tasks.

### A7　操作性定义　·　1

视角采择落实为只保留角色所知，再作信念或动作判断。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)　分页文本　本轮定位

> Our experiments are intended to investigate the effectiveness of our method by evaluate LLMs 0-shot on ToM benchmarks with and without our S IM T O M prompting framework.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)　分页文本　本轮定位

> During Question-Answering, we would prompt the model only with this perspective, then ask the same question of the model.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)　分页文本　本轮定位

> Question-Answering proceeds just as in baseline 0-shot or CoT, except that we replace the full story with our modified version resultig from PerspectiveTaking. The story is modified so that information that the agent does not know about is hidden from 5 the LLM when it answers the question.

### A8　水平数与类型　·　1

四种模型，含直接、链式、分步及消融。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> We evaluate our approach on four state of the art language models: two open source – Llama27b and 13-b chat (Touvron et al., 2023) – and two closed source: GPT-3.5-Turbo and GPT-4 (OpenAI, 2023).

### A9　单一操作化的风险　·　1

两库一二阶及行为信念问题，承认仅隐藏信息的局限。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> 5.2 Evaluation Because false belief questions are the most challenging question category for modern models (Gandhi et al., 2023) and are at the core of the “Sally-Anne False-Belief Tests”, we report our results averaged across all false belief question types and across All question types in our results. For BigTOM, this means averaging across “Forward Action” and “Belief” false belief questions; for ToMI, this includes averaging across first and second order question types. We evaluate our approach on four state of the

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)　分页文本　原引保留

> gains across both the BigTOM and ToMI benchmarks. BigTOM Results On the BigTOM benchmark, S IM T O M provides substantial performance improvements across models. Notably, on the challenging false belief subset, S IM T O M provides 29.5% and 14.2% absolute accuracy improvements over the 0-shot and 0-shot CoT GPT-3.5Turbo baselines, along with similarly strong results across other model types. S IM T O M led to a slight decrease with GPT-4, though this result may be partially confounded by the fact that BigTOM was generated using GPT-4. Across all question types as well, S IM T O M performed strongly compared with 0-shot CoT probing, leading to 8.6% and 5.7% absolute improvements on Llama2-7bchat and GPT-3.5-Turbo for False Belief questions. We again saw comparable performance with the strongest model, GPT-4, which had saturated human performance 0-shot (Gandhi et al., 2023). ToMI Results S IM T O M also yields improvement over 0-shot baselines across LLMs on the ToMI benchmark. Compared to 0-shot CoT on false belief (FB) questions S IM T O M increased

### B1　不同实验单位间的条件比较　·　1

两基准及题型属于不同题目材料。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> In our experiments we consider the “Forward Action” and “Forward Belief” questions and not the “Backward Belief” so as to closely mimic the structure of the ToMI questions. BigTOM is balanced, with 200 questions per question type, so we do not randomly sample as we do for ToMI.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> To evaluate our methods on ToMI (Le et al., 2019), we randomly sample 100 samples from each of the ten question types to create a balanced dataset of 1000 samples.

### B2　同一实验单位的配对与重复测量　·　1

同题重问，只替换提供的故事版本。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)　分页文本　本轮定位

> During Question-Answering, we would prompt the model only with this perspective, then ask the same question of the model.

### B3　混合设计　·　1

以题为单位，题间分基准与类型，题内变方法，人工子集未必一一配对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> In our experiments we consider the “Forward Action” and “Forward Belief” questions and not the “Backward Belief” so as to closely mimic the structure of the ToMI questions. BigTOM is balanced, with 200 questions per question type, so we do not randomly sample as we do for ToMI.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> To evaluate our methods on ToMI (Le et al., 2019), we randomly sample 100 samples from each of the ten question types to create a balanced dataset of 1000 samples.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> Table 1: S IM T O M results on BigTOM and ToMI across False Belief and All question types. We include the absolute accuracy difference between S IM T O M and the baselines (0-shot and 0-shot CoT) in parentheses.

### B4　因子设计　·　1

表1与附录联合列出模型、方法和题型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> Table 1: S IM T O M results on BigTOM and ToMI across False Belief and All question types. We include the absolute accuracy difference between S IM T O M and the baselines (0-shot and 0-shot CoT) in parentheses.

### B5　主效应　·　1

方法内跨细分题型报平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> 5.2 Evaluation Because false belief questions are the most challenging question category for modern models (Gandhi et al., 2023) and are at the core of the “Sally-Anne False-Belief Tests”, we report our results averaged across all false belief question types and across All question types in our results. For BigTOM, this means averaging across “Forward Action” and “Belief” false belief questions; for ToMI, this includes averaging across first and second order question types. We evaluate our approach on four state of the

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)　分页文本　原引保留

> gains across both the BigTOM and ToMI benchmarks. BigTOM Results On the BigTOM benchmark, S IM T O M provides substantial performance improvements across models. Notably, on the challenging false belief subset, S IM T O M provides 29.5% and 14.2% absolute accuracy improvements over the 0-shot and 0-shot CoT GPT-3.5Turbo baselines, along with similarly strong results across other model types. S IM T O M led to a slight decrease with GPT-4, though this result may be partially confounded by the fact that BigTOM was generated using GPT-4. Across all question types as well, S IM T O M performed strongly compared with 0-shot CoT probing, leading to 8.6% and 5.7% absolute improvements on Llama2-7bchat and GPT-3.5-Turbo for False Belief questions. We again saw comparable performance with the strongest model, GPT-4, which had saturated human performance 0-shot (Gandhi et al., 2023). ToMI Results S IM T O M also yields improvement over 0-shot baselines across LLMs on the ToMI benchmark. Compared to 0-shot CoT on false belief (FB) questions S IM T O M increased

### B6　交互作用　·　1

明比不同模型的改进与下降，限描述性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)　分页文本　原引保留

> S IM T O M provides substantial performance improvements across models. Notably, on the challenging false belief subset, S IM T O M provides 29.5% and 14.2% absolute accuracy improvements over the 0-shot and 0-shot CoT GPT-3.5Turbo baselines, along with similarly strong results across other model types. S IM T O M led to a slight decrease with GPT-4, though this result may be partially confounded by the fact that BigTOM was generated using GPT-4. Across all question

### C1　随机化　·　1

ToMI每类随机抽100，BigTOM不另抽。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> ToMI To evaluate our methods on ToMI (Le et al., 2019), we randomly sample 100 samples from each of the ten question types to create a balanced dataset of 1000 samples.

### C2　平衡　·　1

各类等额，人工视角集另按题型各100。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> ToMI To evaluate our methods on ToMI (Le et al., 2019), we randomly sample 100 samples from each of the ten question types to create a balanced dataset of 1000 samples.

### C3　恒定　·　1

温度全0，通用推理替换中维持其他条件。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> We query all models with temperature=0.0 for reproducibility.

### C4　匹配　·　1

只取结构近ToMI的前向题，并补ToMI二选项以对齐BigTOM。限任务结构匹配。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> In our experiments we consider the “Forward Action” and “Forward Belief” questions and not the “Backward Belief” so as to closely mimic the structure of the ToMI questions. BigTOM is balanced, with 200 questions per question type, so we do not randomly sample as we do for ToMI.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> To evaluate our methods on ToMI (Le et al., 2019), we randomly sample 100 samples from each of the ten question types to create a balanced dataset of 1000 samples.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)　分页文本　本轮定位

> To rectify this, we parse the ToMI stories and include both possible answer choices (e.g., A and B) from the template used for story creation when querying the model. This process makes this setting a binary multiple-choice task similar to BigTOM.

### C6　盲法　·　1

人工及模型写视角时隐藏后续问题与选项，限任务信息遮蔽。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　分页文本　原引保留

> question-answering contingent on this perspective, a human-edited subset of the story. We give annotators the same perspective-taking prompts as we give to GPT-3.5-Turbo (see Appendix B), and additionally instruct them to output only a subset of the story, not add any additional information. Just as in Section 4, they are not shown the question or answer choices during the process of perspectivetaking. To construct this dataset, we sample from the benchmarks in a balanced manner: 100 questions from each question type across both benchmarks.

### E4　任务目的线索对回答的影响　·　1

写视角时不展示问题与选项，避免由预期答案反推应取信息，限此遮蔽。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　分页文本　原引保留

> question-answering contingent on this perspective, a human-edited subset of the story. We give annotators the same perspective-taking prompts as we give to GPT-3.5-Turbo (see Appendix B), and additionally instruct them to output only a subset of the story, not add any additional information. Just as in Section 4, they are not shown the question or answer choices during the process of perspectivetaking. To construct this dataset, we sample from the benchmarks in a balanced manner: 100 questions from each question type across both benchmarks.

### E5　提示编制与评分线索的影响　·　1

给人工标注者统一提示并明确只取子集，禁止补写。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　分页文本　本轮定位

> We give annotators the same perspective-taking prompts as we give to GPT-3.5-Turbo (see Appendix B), and additionally instruct them to output only a subset of the story, not add any additional information.

### E6　天花板与地板效应　·　1

BigTOM GPT-4接近上限，人工视角错误信念96%，记忆现实列多格满分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　分页文本　本轮定位

> We find that with oracle perspective-taking, models can infer substantially better than with modelgenerated perspective-taking: improving on ToMI False Belief from 81.0% to 96% accuracy, and on BigTOM False Belief from 70.5% to 96.0% accuracy, close to solving these challenging false belief tasks.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)　分页文本　本轮定位

> We again saw comparable performance with the strongest model, GPT-4, which had saturated human performance 0-shot (Gandhi et al., 2023).

### F2　内部效度　·　1

通用推理两轮匹配与相同规则对照检验替代解释，后者对部分子类未排尽。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=7)　分页文本　本轮定位

> In addition to ablating our method, we were curious whether SimTOM’s strong performance was a result of its multi-turn nature instead of the exact structure of its multistep prompting strategy. To evaluate this, we also attempted a multi-step version of CoT: in the first step asking the model to output its reasoning, thinking “step by step”, then in the second asking it to answer a question given this reasoning. This strategy effectively replaces our “perspective-taking” with a “reasoning” step, holding the rest of the experiment constant.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=17)　分页文本　本轮定位

> *-rules is the 0-shot versions with the same rules as added during S IM T O M prompting to describe ToMI’s quirks. We find that this does not perform differently than without adding these rules, verifying that the rules, while helpful for our perspective-taking approach, do not artificially inflate our method’s performance relative to the baselines.

### F4　外部效度　·　1

四模型两库及30条自然材料定性外推，限英语与7B以上。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> We evaluate our approach on four state of the art language models: two open source – Llama27b and 13-b chat (Touvron et al., 2023) – and two closed source: GPT-3.5-Turbo and GPT-4 (OpenAI,

### G1　分析单位　·　1

按题作选择，报告各类及全部题平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> al., 2023) and are at the core of the “Sally-Anne False-Belief Tests”, we report our results averaged across all false belief question types and across All question types in our results.

### G5　研究者自由度　·　1

排除逆向题、限制指令模型、手选自然题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> In our experiments we consider the “Forward Action” and “Forward Belief” questions and not the “Backward Belief” so as to closely mimic the structure of the ToMI questions. BigTOM is balanced, with 200 questions per question type, so we do not randomly sample as we do for ToMI.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=16)　分页文本　本轮定位

> However, in investigations done with Llama-213b and Llama-2-7b, the former method resulted not in perspective taking, but instead a continuation of the question that the prompt poses, while the latter method would no longer be a zero-shot method of evaluating theory of mind. Thus, we limit our investigation to fine-tuned instruction-following models.

### J5　少样本示例选择与排列　·　1

领域视角有三例，附录ToMI标三次。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=8)　分页文本　原引保留

> To explore this question, we simulate how LLMs with advanced perspective-taking capabilities would perform on ToM by enhancing the S IM T O M with 3 examples of perspective-taking drawn from in-domain ToMI stories. The prompts follow the simplified form below. For the exact prompts, please refer to Appendix D.

### J8　解码采样与随机波动　·　1

全模型温度0。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> We query all models with temperature=0.0 for reproducibility.

### J13　指令遵循　·　1

实测不选答案、续写而未取视角，并修改指令或排除模型，限定性核查。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　本轮定位

> Models can decline to answer (and the Llama models often do this), which can reduce their performance below 50% random accuracy.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=12)　分页文本　本轮定位

> Hence, we add lines such as "Do not say there is not enough information. Answer with a single word, do not output anything else" in order to mitigate this phenomenon.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=16)　分页文本　本轮定位

> However, in investigations done with Llama-213b and Llama-2-7b, the former method resulted not in perspective taking, but instead a continuation of the question that the prompt poses, while the latter method would no longer be a zero-shot method of evaluating theory of mind. Thus, we limit our investigation to fine-tuned instruction-following models.

### J14　结构化输出与格式约束　·　1

明确单词、选项和两步字段。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=13)　分页文本　本轮定位

> Answer as ’Answer:&lt;option&gt;)&lt;answer&gt;’.

### J16　模型作为被试的范式定位　·　1

将Sally-Anne人类错误信念任务与模拟理论用于模型。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=1)　分页文本　本轮定位

> The example in this figure is representative of the core idea underlying current benchmarks used to gauge LLMs’ ToM capabilities, called the SallyAnne false-belief tests (Baron-Cohen et al., 1985).

### J19　评估可复现性与版本依赖　·　1

Llama2-7b-chat和13b-chat可定位，闭源接口未报日期。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=5)　分页文本　原引保留

> Llama2-7b-chat Llama2-13b-chat

### J20　多轮对话中的一致性变化　·　1

分步时下一轮只见上轮筛后故事，单提示可见原文仅要求忽略。限信息可见性操纵，不推断长程一致性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)　分页文本　本轮定位

> During Question-Answering, we would prompt the model only with this perspective, then ask the same question of the model.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=14)　分页文本　本轮定位

> Ignore the previous story – your rewritten story is now the new story.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=4)　分页文本　本轮定位

> Question-Answering proceeds just as in baseline 0-shot or CoT, except that we replace the full story with our modified version resultig from PerspectiveTaking. The story is modified so that information that the agent does not know about is hidden from 5 the LLM when it answers the question.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_084.pdf#page=6)　分页文本　本轮定位

> To evaluate this, we implement a one-prompt ablation of S IM T O M, S IM T O M-Single, that combines perspective-taking and question-answering in a single prompt.

