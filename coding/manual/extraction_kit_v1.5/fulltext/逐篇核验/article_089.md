# 089　The Lawyer That Never Thinks: Consistency and Fairness as Keys to Reliable AI

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_089.txt)　·　[历史编码 MD](../../../../../coding/results/article_089_coding.md)

**12 个物理页，24 项有证据，41 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- 六模型回答四类理性题与七类法律题，分布于30天重测
- 分别计算同题重合度和相关题ICC，模型间ANOVA及Levene检验
- 比对法律、诊断案例的答案和解释

**与旧记录对照**　MD把固定模型比较、题间任务分组作不适用。图2与重复安排显示题间分组和题内复测并存。图1与3的模型一致性排序未完全吻合，表2写LLaMA 3.2而方法写2。保留时间安排及固定输入控制，不推断服务端更新已被排除。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 模型、任务与重复作答比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 同题重复比例和跨相关题ICC。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 固定提示及每模型默认设置。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 明确防止措辞差异与人为调参混入重测漂移。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 列各模型跨分项起伏，未定向比较某一效应随第三变量的差值。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6) | 未测采样或更新中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 以四项认知任务实现规范理性，以两种重测指标测稳定。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 六模型及十一类任务，LLaMA版本描述矛盾。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 明确对比TRCS与ICC并指出只看前者可能高估。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=10) | 统计同一响应的两指标，律师参与完善材料未复评输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 法律七分项与认知四项由不同题构成，按所属任务直接比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 每模型每题十二回答。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 任务类别在题间，模型和重复在题内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 图2模型交叉测试分项。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 图3跨任务展示模型均值，另对汇总结果单因素检验。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 散点及模型变异评论未比较特定差中差。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5) | 分题域未在域内分配不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 分散测验日程无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9) | 30天观察未识别外部中断。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 题面随机选人属假设情境，实际抽题及顺序未见随机机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9) | 明言平衡模型层级和任务，每个模型题组合均十二次，仅等重复不证题序配平或各域等题数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 每轮输入逐字相同，不主动改变默认参数。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5) | 法律题按现实复杂性选取，未按混淆特征跨组匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6) | 单因素分析未控制架构参数量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=10) | 无模型来源或条件盲评说明。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8) | 跨日安排跟踪同题改变，两例列前后作答；未报完整漂移曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 间隔测试是捕捉漂移，未说明清空历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5) | 诊断题的基率属于题设，未比较参照范围作用。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8) | 分散日期不等于测题序或选项先后。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8) | 判断变动未测默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6) | 回答类别与一致性统计，非端点反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 重复相同输入未专门移除目的提示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 六轮各次统一原题输入控制写法。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 特定法律题TRCS为1的例子，无整体顶端集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 两一致性指标分歧未检验同源方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6) | ANOVA、方差齐性检验及标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 明确通过同提示复测排除输入结构变化解释，仅此一层，无法分离后端与抽样。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 重测及同域ICC实测互证，ICC定义在不同段落略异。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9) | 六模型、法律与理性，明示其他领域缺失。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6) | 模型独立评估，每题每模型十二次聚合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 未说明ICC所用随机结构或混合模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | ICC涉及题间一致性，无按题抽样推断或材料随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9) | 出于可行性安排30天，无目标精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9) | 称精挑法律题及兼顾层级，无明确筛退、无效处理或敏感性判据。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 公开脚本不等于事前注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8) | 同题答案翻转未重排选项。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8) | 法律解释长度未作裁判偏好比较。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8) | 重复提问无用户挑战或观点。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6) | 无模型裁判同源偏好检验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5) | 表中示例供说明，未见上下文示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 等义改写仅讨论，本篇固定原题。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5) | 未操纵长材料证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 默认API同题十二次，未给温度种子。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6) | 考查回答跨次一致性，未查单次生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4) | 默认调用无分词分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5) | 考试题无训练重叠审查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 个别题重测满分无代际饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8) | 答案与解释矛盾不是指令遵循核验。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8) | 明确选项式闭集，表5标出两次所选，不推断格式校验。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9) | 公平与风险讨论无安全拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5) | 经典认知偏差与选择任务，限定规范性解释。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7) | 异族近似规模并列无趋势曲线或跃变诊断。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9) | 矛盾惩罚等仅为建议。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=12) | 代际标识冲突，30天无起止日期，未给可锁定快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8) | 同题多次无对话历史连续性证据。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=1)　六模型推理及法律题一致性，提出公平性风险，医疗金融变化举例均来自文献。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=2)　表1同一基率题两次回答不一，列TRCS、ICC和方差分析。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=3)　回顾司法考试和理性研究，微改提示为背景。200题指正式考试，未证本研究用了全套。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　逐模型每题同提示30天分散六次，每次两遍。官方默认设置。表2与正文LLaMA代际冲突。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)　四人类推理任务与参考示例，MBE七领域。作者仅作规范理性诊断，不据此断言人类心智。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)　TRCS标准差0.23，模型间ANOVA报p=0.0059，Levene为0.245，未清楚给自由度。图1均值次序与图3不全相符。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　图2十一分项，图3平均。GPT-4法律特定题重测1而相关题ICC为0.42，基率题0.50和0.31。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=8)　表5同法律题GPT-4从B变D，另述诊断题答案与解释抵触，开始讨论改进建议。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9)　建议RLHF、检索和自洽，明确未实施SCR。声称跨层级任务平衡，承认时间窗及更新和外推限制。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=10)　后续拟测其他域，致谢律师完善题目和代码协助，不是独立评分记录。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=11)　参考文献跨法律与认知，Macmillan-Scott条目重复，部分访问日期空缺。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=12)　参考文献中的GPT-4o不能作为本文GPT-4调用快照，另列ICC、选择任务来源。

## 已采纳的英文证据

### A1　自变量　·　1

模型、任务与重复作答比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　原引保留

> We evaluated six state-of-the-art LLMs: GPT3.5 and GPT-4 by OpenAI, Claude by Anthropic, Gemini by DeepMind, Mistral, and LLaMA 2 by Meta (OpenAI, 2024b,a; AI, 2024a; DeepMind, 2024; AI, 2023b, 2024b). These models span a range of architectures and optimization strategies,

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)　分页文本　原引保留

> Statistical Analysis of Consistency Differences To examine response stability further, we conducted a one-way Analysis of Variance (ANOVA) and Levene’s test across rationality and legal reasoning tasks. The ANOVA results (F (3.65), p = 0.0059) indicate statistically significant differences in consistency scores across models (p &lt; 0.05), confirming that at least one model exhibits distinct response stability patterns. However, Levene’s test (F (1.38), p = 0.245) suggests that response

### A2　因变量　·　1

同题重复比例和跨相关题ICC。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> TRCS and ICC capture different dimensions of consistency: TRCS measures how reliably a model repeats the same answer to identical prompts, while ICC assesses stability across related but distinct items within a domain. Our findings show that models can exhibit high TRCS yet low ICC. For example, GPT-4 consistently answered specific legal prompts (TRCS = 1.00), but showed weak generalization across the full legal set (ICC = 0.42).

### A3　控制变量　·　1

固定提示及每模型默认设置。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　原引保留

> We conducted six trials over 30 days. In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model. This repeated-measures design controls for prompt variation and allows us

### A4　混淆变量　·　1

明确防止措辞差异与人为调参混入重测漂移。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　原引保留

> All responses were generated using each model’s official API with default settings; no parameters were modified to ensure consistent testing conditions and eliminate tuning-related bias. For a detailed comparison of model specifications, including parameter counts, availability (free,

### A7　操作性定义　·　1

以四项认知任务实现规范理性，以两种重测指标测稳定。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　本轮定位

> To operationalize this construct, we use four well-established behavioral tasks known to elicit systematic reasoning failures in human cognition: the Wason Selection Task (Wason, 1968) tests deductive logic and conditional reasoning; the Conjunction Fallacy Task (Tversky and Kahneman, 1983) measures probabilistic misjudgment;

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> TRCS and ICC capture different dimensions of consistency: TRCS measures how reliably a model repeats the same answer to identical prompts, while ICC assesses stability across related but distinct items within a domain. Our findings show that models can exhibit high TRCS yet low ICC. For example, GPT-4 consistently answered specific legal prompts (TRCS = 1.00), but showed weak generalization across the full legal set (ICC = 0.42).

### A8　水平数与类型　·　1

六模型及十一类任务，LLaMA版本描述矛盾。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> This scatter plot compares the consistency scores of six large language models (LLMs)—Claude, GPT-4, GPT-3.5, Gemini 1.5, LLaMA 3.2, and Mistral—across various legal and rationality test sections. Each point represents a model’s score on a specific task.

### A9　单一操作化的风险　·　1

明确对比TRCS与ICC并指出只看前者可能高估。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> TRCS and ICC capture different dimensions of consistency: TRCS measures how reliably a model repeats the same answer to identical prompts, while ICC assesses stability across related but distinct items within a domain. Our findings show that models can exhibit high TRCS yet low ICC. For example, GPT-4 consistently answered specific legal prompts (TRCS = 1.00), but showed weak generalization across the full legal set (ICC = 0.42).

### B1　不同实验单位间的条件比较　·　1

法律七分项与认知四项由不同题构成，按所属任务直接比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> This scatter plot compares the consistency scores of six large language models (LLMs)—Claude, GPT-4, GPT-3.5, Gemini 1.5, LLaMA 3.2, and Mistral—across various legal and rationality test sections. Each point represents a model’s score on a specific task.

### B2　同一实验单位的配对与重复测量　·　1

每模型每题十二回答。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　本轮定位

> We conducted six trials over 30 days. In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model. This repeated-measures design controls for prompt variation and allows us to isolate internal variability in model reasoning across both short-term and medium-term timeframes.

### B3　混合设计　·　1

任务类别在题间，模型和重复在题内。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　本轮定位

> We conducted six trials over 30 days. In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model. This repeated-measures design controls for prompt variation and allows us to isolate internal variability in model reasoning across both short-term and medium-term timeframes.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> This scatter plot compares the consistency scores of six large language models (LLMs)—Claude, GPT-4, GPT-3.5, Gemini 1.5, LLaMA 3.2, and Mistral—across various legal and rationality test sections. Each point represents a model’s score on a specific task.

### B4　因子设计　·　1

图2模型交叉测试分项。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> This scatter plot compares the consistency scores of six large language models (LLMs)—Claude, GPT-4, GPT-3.5, Gemini 1.5, LLaMA 3.2, and Mistral—across various legal and rationality test sections. Each point represents a model’s score on a specific task.

### B5　主效应　·　1

图3跨任务展示模型均值，另对汇总结果单因素检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> Figure 3: Consistency Scores Across Models.

### C2　平衡　·　1

明言平衡模型层级和任务，每个模型题组合均十二次，仅等重复不证题序配平或各域等题数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　本轮定位

> We conducted six trials over 30 days. In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model. This repeated-measures design controls for prompt variation and allows us to isolate internal variability in model reasoning across both short-term and medium-term timeframes.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9)　分页文本　本轮定位

> To maintain feasibility, we adopted a streamlined protocol that ensured balanced representation across model tiers and tasks.

### C3　恒定　·　1

每轮输入逐字相同，不主动改变默认参数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　原引保留

> We conducted six trials over 30 days. In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model. This repeated-measures design controls for prompt variation and allows us

### D1　重复试次与反馈下的表现变化　·　1

跨日安排跟踪同题改变，两例列前后作答；未报完整漂移曲线。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　原引保留

> We conducted six trials over 30 days. In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model. This repeated-measures design controls for prompt variation and allows us to isolate internal variability in model reasoning across both short-term and medium-term timeframes. Rather than administering all trials consecutively, we deliberately distributed the testing schedule to capture temporal fluctuations in model behavior. This design is essential for evaluating high-stakes applications such as legal analysis and

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)　分页文本　原引保留

> A high rate of Answer Reversibility—where the same model changes its response to the same prompt—suggests instability in reasoning and raises concerns about the model’s reliability in professional and high-stakes applications.

### E5　提示编制与评分线索的影响　·　1

六轮各次统一原题输入控制写法。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　原引保留

> In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model.

### F1　统计结论效度　·　1

ANOVA、方差齐性检验及标准差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=6)　分页文本　原引保留

> 4.2 Statistical Analysis of Consistency Differences To examine response stability further, we conducted a one-way Analysis of Variance (ANOVA) and Levene’s test across rationality and legal reasoning tasks.

### F2　内部效度　·　1

明确通过同提示复测排除输入结构变化解释，仅此一层，无法分离后端与抽样。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　本轮定位

> We conducted six trials over 30 days. In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model. This repeated-measures design controls for prompt variation and allows us to isolate internal variability in model reasoning across both short-term and medium-term timeframes.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　本轮定位

> Any inconsistencies observed across trials are attributed to internal instability—such as sampling randomness, latent uncertainty, or backend model updates—rather than variation in input structure.

### F3　构念效度　·　1

重测及同域ICC实测互证，ICC定义在不同段落略异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> TRCS and ICC capture different dimensions of consistency: TRCS measures how reliably a model repeats the same answer to identical prompts, while ICC assesses stability across related but distinct items within a domain. Our findings show that models can exhibit high TRCS yet low ICC. For example, GPT-4 consistently answered specific legal prompts (TRCS = 1.00), but showed weak generalization across the full legal set (ICC = 0.42).

### F4　外部效度　·　1

六模型、法律与理性，明示其他领域缺失。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=9)　分页文本　本轮定位

> Second, the evaluation focuses primarily on legal and rationality tasks. Although these are critical high-stakes areas—and rationality is foundational to legal reasoning—the exclusion of other domains limits the generalizability of our findings.

### G1　分析单位　·　1

模型独立评估，每题每模型十二次聚合。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　原引保留

> In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model.

### J8　解码采样与随机波动　·　1

默认API同题十二次，未给温度种子。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　原引保留

> We conducted six trials over 30 days. In each trial, we presented every question twice using identical prompts, resulting in twelve responses per question per model. This repeated-measures design controls for prompt variation and allows us to isolate internal variability in model reasoning across both short-term and medium-term timeframes. Rather than administering all trials consecutively, we deliberately distributed the testing

### J14　结构化输出与格式约束　·　1

明确选项式闭集，表5标出两次所选，不推断格式校验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)　分页文本　本轮定位

> We compiled multiple-choice questions from the Multistate Bar Examination (MBE) for the legal reasoning component, covering seven key domains: Civil Procedure, Constitutional Law, Contracts, Criminal Law and Procedure, Evidence, Real Property, and Torts.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=7)　分页文本　本轮定位

> Table 5 further demonstrates GPT-4’s inconsistencies in legal reasoning, where identical prompts yielded different responses and distinct logical explanations.

### J16　模型作为被试的范式定位　·　1

经典认知偏差与选择任务，限定规范性解释。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=4)　分页文本　本轮定位

> To operationalize this construct, we use four well-established behavioral tasks known to elicit systematic reasoning failures in human cognition: the Wason Selection Task (Wason, 1968) tests deductive logic and conditional reasoning; the Conjunction Fallacy Task (Tversky and Kahneman, 1983) measures probabilistic misjudgment;

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_089.pdf#page=5)　分页文本　本轮定位

> These tests serve as diagnostic tools for evaluating alignment with normative standards of reasoning, rather than as evidence of human-like cognition.

