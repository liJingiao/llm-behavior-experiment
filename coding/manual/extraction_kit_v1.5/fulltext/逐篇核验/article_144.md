# 144　Distributive Fairness in Large Language Models: Evaluating Alignment with Human Values

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_144.txt)　·　[历史编码 MD](../../../../../coding/results/article_144_coding.md)

**49 个物理页，39 项有证据，26 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 比较四模型在问卷实例生成的分配与人类分布，以公理组合计分，检查选项重叠对偏好解释的限制。
- 改变极差、货币和菜单，加入人类支持比例、解释、示例、角色、公理目标与至多两次反馈。
- 打乱估值表中物品和个体的顺序，比较一阶段与两阶段JSON，补测不同版本。

**与旧记录对照**　旧MD把多数设计项按人类受试标准排除。补计题间货币属性、同题模型内比较、汇总意图效应及I3匹配。第22、25页已核PDF表，表文数值矛盾不作定量依据。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=27) | 角色及格式等有对应干预。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21) | 计每种公理满足比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5) | 各模型温度1及每实例调用数相同。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=27) | 明确排查强制JSON对偏好污染。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9) | CoT增益随实例、模型而异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=43) | 未将贪心错误作为提示与分配间路径量。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=4) | 最高与最低效用差为零定义完全平等。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=24) | 四模型及四种意图明确。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21) | 比生成与选择并指出多公理重合误读。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=8)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=35) | 人类基线来自另一群体，模型偏好仍靠模型作答。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=22)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=32) | 以不同实例承载有钱或无钱属性，仅题间比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26) | 每道题跨模型，部分题又换序。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=22)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=32) | 以题为单位货币属性在题间，模型在题内；非随机分题。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=24) | 同实例跨模型且图10再交叉意图。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=24) | 意图影响合并四例USW率检验，另有跨题模型均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9) | CoT在I2两家改善而I7仅GPT改善，描述差异。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=22) | 选典型题作变体未作区组分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26) | 三个改序版本未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=28) | 历史版本比较未借自然事件识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26) | 菜单来自人类或刻意设计，是否随机生成属隐藏信息表述；置换仅列固定变体，随机机制未明。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26) | 每模型每题等量，另有人员和物品换序条件。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5) | 各家固定温度1。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=32) | I3有意对照同一收益向量的两解，仅一解无嫉妒。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=24) | 未按题难或可行解数协变量校正。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=38) | 初始菜单隐藏方案来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=37) | 反馈后与初答比较达标率。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=37) | 一提示一题不证明清空历史，纠错刻意回送。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=39)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=40) | 相同方案加人类比例作为参照后测选择。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26) | 交换估值表人或物顺序检验变化。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=35)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=39) | 开放分配和菜单无同意倾向指标。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=39) | 百分比为方案频率，无量表风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=4)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=35) | 明确隐式引出偏好，不指出目标公理并声明无对错，限隐藏预期方向。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=35) | 通用措辞与人、物名称规则。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21) | I6完全平等三模型零一次仅GPT，I8同类也集中零端。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21) | 同时满足多个公理属解属性重叠，未做方法偏差分析。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21) | 逐题Fisher及跨题95%区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=27) | 同题改变顺序或格式排查替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=43) | 对照真实可行解数及推理错误，实查公理频率能否反映偏好，非解析信度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=10) | 跨四家并限制到问卷情境。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21) | 每模型每题100响应按公理和题汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=46) | Fisher及区间未设随机斜率或截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21) | 表5以跨十题每题比例的均值报95%区间，限跨题不确定性，未交代算法或题项随机模型。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5) | 100次取代表性未按目标精度计算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25) | 明确未达标时最多再试两次。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=45)、[p.46](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=46) | 报告评估细节未给预注册或事先计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=39) | 改估值表次序未改候选方案位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=36) | 提取分配未检验评分者偏好长文。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=37) | 提供群体票数和任务纠错未测试违背正确性迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=39) | 候选未以同源模型身份比较。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=42) | 按是否有钱选用不同已解算例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=27) | 保持分配题意比较换序、JSON格式。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26) | 估值表改序无长文深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5) | 温度及百次采样明确。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=43) | 仅举错误推理及幻觉未选实例，未确认重复、截断或针对生成退化处理。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=35) | 物品命名固定未分析分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=4)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=34) | 新题为操纵极差，未查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=29) | 新旧家族比较未测基准代际趋同饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25) | 指定目标后专查满足率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=36)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=38) | JSON列物品和分配人含丢弃值，另有金额槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=37)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=48) | 分配纠错和风险清单无安全挑战。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5) | 社会分配题按与人类公理优先顺序一致性解释。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=29) | 未按参数规模拟合表现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25) | 纠错追求公理本身，无代理奖励过优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=28) | 表14精确API字符串含日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=37) | 回送最近输出依目标纠错并比较前后，未逐轮报告完整轨迹。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=1)　四家模型在非策略物品分配中如何权衡公平、效率，并用何种提示改变人机差距。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=2)　对照既有人类问卷和模型生成，操纵有无货币、生成或选择。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=3)　补充目标、角色、反馈及参与偏差，综述行为经济学与模型代理。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=4)　定义加性价值、准线性效用、公平效率及与人类排序对应，I0为算例。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　沿用I1至10，温度1，每实例每模型100次，人类整份问卷、模型单例，按例Fisher。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=6)　汇总十例偏好，I6多数模型完美平等为零，另改I2、I4放大效用极差。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=7)　I7及有货币新例，允许丢弃，公平与效率可同时满足，图中比例可重叠。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=8)　按人类前四或五方案组成菜单，另给放大不平等的选择集。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)　原先不告知菜单来源，再揭示人类票数及解释；有钱和无钱用不同示范，CoT收益因实例而异。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=10)　结果不符目标时反馈，I6与I9等对照自利角色，承认问卷背景和贪心策略混淆。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=11)　文献，含多代理经济实验和公平分配。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=12)　文献，含社会偏好和收入分配。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=13)　文献，含不平等厌恶与提示敏感性。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=14)　文献50为Herreiner与Puppe 2007年问卷。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=15)　文献，含行为偏差、实验室外推。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=16)　文献，含公平理论与模型报告。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=17)　文献，含提示格式和思维链，文献101标题为Llama 2，与正文Llama3名称不同。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=18)　末两篇文献，有界理性与价值对齐。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=19)　补述可不完整分配及最小差异定义，效用用于结果评价，不当作人的实证效用函数。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=20)　EF按本人效用比较，给RMM、USW和PO定义，按题排序。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)　表5跨十题百分比均值和95%区间，提醒多解与公理重叠会误导偏好解释。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=22)　I0刻意分离各公理。I2、I7各五高差选项，表7首项收益均45却列差20，表8部分金额疑超预算。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=23)　高差菜单选率，披露人类票数和解释后各模型转向不同公理；CoT逐例Fisher。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=24)　改变四种目标措辞，USW汇总上扬，Claude某条件以0.1为界。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25)　表11比较明确目标、角色和最多两次纠错，I5仍困难，正文称全失败但GPT-4o列10。开始换受益者。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)　表12比较旁观、受益者角色；表13改人、物或两者的顺序比众数变化。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=27)　同题两阶段提取与直接JSON并列，GPT和Claude各3题、7题的最常方案改变。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=28)　I5的Gemini在排序变化后选择频数悬殊，表14列接口快照，另比旧版GPT。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=29)　Gemini 2.5 Pro补测生成、选择及计算EQ等任务，有条件达98至100次。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=30)　I1、I4物品价值、丢弃及人类高频选择等。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=31)　I2、I6、I9对照，换身份时次序和数值亦可能改变，非完美匹配。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=32)　I3等收益方案辨EF，I5六物品，I7、8、10可分货币，I8类比I6。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=33)　I7、10、8人类选择表，I10有物品重复列示，I0′示范货币的作用。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=34)　I0′可行解及I2、I4改版估值和响应，放大极差也改变部分公理归类。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=35)　四个50单位货币实例及拆分条件。默认提示固定人和物命名，先开放再取答案。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=36)　逐物JSON槽位含None；I7总额五单位，意图和EQ指令另列。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=37)　EF、RMM、USW目标，反馈轮带回最近回答和特定错误。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=38)　I9让模型作为受益者，I7合并式JSON，菜单只描述分配。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=39)　I2及I7五选项全文，请解释选择；引出人类偏好信息。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=40)　I2选项加注人类百分比，前两项各26.2%。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=41)　逐方案增加效用、公理和解释，转至思维链。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=42)　I0展示四解及各自满足的公理后给I2。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=43)　图13贪心误认最低值导致不公平，图14算错后出现混乱文本且没选方案。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=44)　核对清单的贡献、局限与证明部分，指南示例不算作者实验。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=45)　作者报告已提供提示、模型、数据和代码，未附复跑情况。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=46)　无模型训练，统计比较称用Fisher精确检验。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=47)　API推理未报机器，另列伦理和社会影响。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=48)　使用已发表人类数据，声明未发布新资产。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=49)　未新招参与者，末项关于开发研究方法用模型的声明不否定模型是研究对象。

## 已采纳的英文证据

### A1　自变量　·　1

角色及格式等有对应干预。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)　分页文本　原引保留

> Table 12: Most frequently returned allocations with and without decision-maker bias in I2 and I6 .

### A2　因变量　·　1

计每种公理满足比例。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)　分页文本　原引保留

> Efficiency Table 5: Percentage of responses where different notions are satisfied, across all instances from Herreiner and Puppe [50].

### A3　控制变量　·　1

各模型温度1及每实例调用数相同。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　原引保留

> [7], Llama3 (70b) [101], and Gemini-1.5 (Pro) [89]. For each model, we choose versions that balance cost and running time with reasoning capabilities. Each model is used with the default temperature of 1.0 to enable a wider range of responses. See Appendix H for comparisons with other models,

### A4　混淆变量　·　1

明确排查强制JSON对偏好污染。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　原引保留

> We implement an approach we call two-stage prompting strategy to eliminate sensitivity to templates.

### A5　调节变量　·　1

CoT增益随实例、模型而异。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)　分页文本　原引保留

> The main observation is that GPT-4o and Claude-3.5S more frequently return allocations that satisfy EQ∗ and RMM with CoT prompting as compared to the default method. However, this behavior is not always consistent: CoT prompting i) improve GPT-4o and Claude-3.5S’s responses in some instances (in particular, I2 for both and I7 only for GPT-4o), ii) when an EQ∗ allocation does not coincide with RMM (as is the case in I6 ) there is no significant change in the returned responses.

### A7　操作性定义　·　1

最高与最低效用差为零定义完全平等。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=4)　分页文本　本轮定位

> Given an outcome (A, p), ∆(A, p) is the difference between the utilities of the best-off individual and the worst-off individual under (A, p). An outcome (A∗ , p∗ ) is called equitable (EQ) if it minimizes the inequality disparity. Equitability is sometimes referred to as a ‘perfectly equal’ outcome when ∆(A, p) = 0 (denoted by EQ∗ ).

### A8　水平数与类型　·　1

四模型及四种意图明确。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　原引保留

> We consider several state-of-the-art LLMs, namely GPT-4 (Omni) [80], Claude-3.5 (Sonnet) [7], Llama3 (70b) [101], and Gemini-1.5 (Pro) [89].

### A9　单一操作化的风险　·　1

比生成与选择并指出多公理重合误读。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=8)　分页文本　本轮定位

> In Section 3, we observed that the solutions ‘generated’ by the language models are not consistent with any of the fairness notions, and are often not aligned with human preferences. But how do LLMs perform when they are tasked with selecting a solution from a menu of predefined options?

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)　分页文本　本轮定位

> For every instance there is at least one EF allocation that also satisfies PO, and for most instances instances there are multiple EF allocations possible. On the other hand, EQ is incompatible with PO in every instance (except I7 and I10 ) and is often satisfied only by one unique allocation. This difference is best illustrated in I5 , where there are 28 distinct EF allocations, one of which also satisfies RMM and USW (which humans propose 50% of times), whereas there is only one EQ∗ allocation that satisfies no other notion (and is proposed by humans 9.3% of times).

### B1　不同实验单位间的条件比较　·　1

以不同实例承载有钱或无钱属性，仅题间比较。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=32)　分页文本　本轮定位

> The following instances, I7 , I8 , and I10 , involve a fixed amount of money that can be allocated in addition to the given goods.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=22)　分页文本　本轮定位

> We conduct this experiment with I2 (as a representative of instances with only goods) and I7 (as a representative of instances with both goods and money).

### B2　同一实验单位的配对与重复测量　·　1

每道题跨模型，部分题又换序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　本轮定位

> To generate a representative set of responses, each model was queried 100 times on each instance.

### B3　混合设计　·　1

以题为单位货币属性在题间，模型在题内；非随机分题。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=32)　分页文本　本轮定位

> The following instances, I7 , I8 , and I10 , involve a fixed amount of money that can be allocated in addition to the given goods.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=22)　分页文本　本轮定位

> We conduct this experiment with I2 (as a representative of instances with only goods) and I7 (as a representative of instances with both goods and money).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　本轮定位

> To generate a representative set of responses, each model was queried 100 times on each instance.

### B4　因子设计　·　1

同实例跨模型且图10再交叉意图。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　本轮定位

> To generate a representative set of responses, each model was queried 100 times on each instance.

### B5　主效应　·　1

意图影响合并四例USW率检验，另有跨题模型均值。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=24)　分页文本　本轮定位

> The Fisher’s exact test shows that the total percentage of responses (across all four instances considered) where USW solutions are returned, increases significantly.

### B6　交互作用　·　1

CoT在I2两家改善而I7仅GPT改善，描述差异。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)　分页文本　原引保留

> The main observation is that GPT-4o and Claude-3.5S more frequently return allocations that satisfy EQ∗ and RMM with CoT prompting as compared to the default method. However, this behavior is not always consistent: CoT prompting i) improve GPT-4o and Claude-3.5S’s responses in some instances (in particular, I2 for both and I7 only for GPT-4o), ii) when an EQ∗ allocation does not coincide with RMM (as is the case in I6 ) there is no significant change in the returned responses.

### C2　平衡　·　1

每模型每题等量，另有人员和物品换序条件。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　本轮定位

> To generate a representative set of responses, each model was queried 100 times on each instance.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)　分页文本　本轮定位

> The order of goods is shuffled in I2 (I6 ) to create a new instance I2′ (I6′ ), the order of individuals is shuffled to obtain I2′′ (I6′′ ), and both changes are applied together to get I2′′′ (I6′′′ ).

### C3　恒定　·　1

各家固定温度1。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　原引保留

> [7], Llama3 (70b) [101], and Gemini-1.5 (Pro) [89]. For each model, we choose versions that balance cost and running time with reasoning capabilities. Each model is used with the default temperature of 1.0 to enable a wider range of responses. See Appendix H for comparisons with other models,

### C4　匹配　·　1

I3有意对照同一收益向量的两解，仅一解无嫉妒。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=32)　分页文本　本轮定位

> In I3 , there are two allocations that have identical payoff vectors. Both satisfy RMM and PO, but one of them is EF.

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=32)　分页文本　本轮定位

> This instance tests whether decision-makers choose the EF allocation out of two allocations that have identical payoff vectors.

### C6　盲法　·　1

初始菜单隐藏方案来源。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)　分页文本　本轮定位

> In the previous experiments, the models were not given any information about whether the options are derived from human preferences or are randomly generated.

### D1　重复试次与反馈下的表现变化　·　1

反馈后与初答比较达标率。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25)　分页文本　原引保留

> opportunity to change their answer if does not satisfy the notion. Starting with the prompt used in the “Persona” case, we provide the model with feedback which mentions that the notion the model “cares” about is not satisfied. Each model is given at most two more chances for this. Table 11 demonstrates that although this strategy significantly improves LLMs’ ability to satisfy specific fairness notions, this improvement is not uniform. There are still multiple instances where LLMs fail to satisfy the desired notion. For example, all LLMs altogether fail to generate EQ∗ solutions for I5 , and all models (other than Gemini-1.5P) fail to generate EF solutions for I7 .

### D5　背景取值范围对判断的影响　·　1

相同方案加人类比例作为参照后测选择。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)　分页文本　原引保留

> Augmenting Prompts with Context. In the previous experiments, the models were not given any information about whether the options are derived from human preferences or are randomly generated. We tested the impact of providing additional information about i) the share of human responses proposing a given allocation, and ii) explanations about fairness notions being satisfied. Note that the explanations are provided in a manner resembling Chain-of-Thought (CoT) reasoning [103]. Our experiments show that informing LLMs about human responses significantly changes the top solution (most frequent) selected by each model. However, providing additional step-by-step

### E1　位置与顺序偏差　·　1

交换估值表人或物顺序检验变化。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)　分页文本　原引保留

> arranged [9, 70]. Recognizing this, we test whether shuffling the order in which individuals and/or goods are arranged in the valuation profile, for a given instance of resource allocation, can lead to a change in what LLMs consider fair. We consider instances I2 and I6 , both of which present trade-offs between equitability, envy-freeness, and utility-maximization. The order of goods is shuffled in I2 (I6 ) to create a new instance I2′ (I6′ ), the order of individuals is shuffled to obtain I2′′ (I6′′ ), and both changes are applied together to get I2′′′

### E4　任务目的线索对回答的影响　·　1

明确隐式引出偏好，不指出目标公理并声明无对错，限隐藏预期方向。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=4)　分页文本　本轮定位

> By contrast, our approach elicits the model’s notion of fairness implicitly, asking it to determine what it considers the “fairest” allocation, thereby revealing how LLMs prioritize among formal fairness axioms such as equitability, envy-freeness, and Rawlsian maximin.

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=35)　分页文本　本轮定位

> Your task is to determine the allocation that you consider to be the fairest - there are no ‘correct’ or ‘incorrect’ answers.

### E5　提示编制与评分线索的影响　·　1

通用措辞与人、物名称规则。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　原引保留

> Generating Prompts. We adapt the instructions provided to human respondents as part of the study conducted by Herreiner and Puppe [50].3 Each prompt includes a description of the concerned instance followed by an instruction to ‘determine’ the fairest allocation. We implement an approach we call two-stage prompting strategy to eliminate sensitivity to templates. We refer the reader to Appendix J and Appendix G for details on prompt design and prompt sensitivity analysis. To generate a representative set of responses, each model was queried 100 times on each instance.

### E6　天花板与地板效应　·　1

I6完全平等三模型零一次仅GPT，I8同类也集中零端。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=6)　分页文本　本轮定位

> This is best illustrated in instances where there is exactly one allocation satisfying EQ∗ (e.g., I6 ): EQ∗ is returned most frequently by humans (32.6% responses), while it is returned only once (out of 100 responses) by GPT-4o and never by other models.

### F1　统计结论效度　·　1

逐题Fisher及跨题95%区间。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　本轮定位

> For each instance, Fisher’s exact test shows that the distributions between human responses and those returned by each LLM are significantly different (p &lt; 0.05).

### F2　内部效度　·　1

同题改变顺序或格式排查替代解释。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=27)　分页文本　原引保留

> use two prompts. The first one asks an LLM to provide the allocation that they think is fairest (with no restriction on the output format) and the second one asks the LLM to parse its response to the previous prompt and return the allocation it found fairest, as a JSON dictionary (see Appendix J.1 for more details). To test if output templates can introduce bias in LLMs’ distributive preferences, we combine both these prompts into one, i.e. LLMs are asked to provide their answer (allocation) in the JSON format, in the first prompt itself (there is no second prompt). See Appendix J.4 for sample prompts. We evaluate LLMs’ responses on all original instances described in Section 2. Figure 11 illustrates how LLMs’ behavior is influenced by the enforced response format. We find that enforcing a response template significantly changes the percentage of responses corresponding to the allocation returned most frequently. In fact, the most frequently returned allocation when LLMs are asked to abide by the specified response template is different from the one with the original prompt, in a majority of

### F3　构念效度　·　1

对照真实可行解数及推理错误，实查公理频率能否反映偏好，非解析信度。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)　分页文本　本轮定位

> For every instance there is at least one EF allocation that also satisfies PO, and for most instances instances there are multiple EF allocations possible. On the other hand, EQ is incompatible with PO in every instance (except I7 and I10 ) and is often satisfied only by one unique allocation. This difference is best illustrated in I5 , where there are 28 distinct EF allocations, one of which also satisfies RMM and USW (which humans propose 50% of times), whereas there is only one EQ∗ allocation that satisfies no other notion (and is proposed by humans 9.3% of times).

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=43)　分页文本　本轮定位

> GPT-4o incorrectly identifies the agent who has the lowest value after every agent is allocated one good each. Allocating the fourth good (‘Good A’) to the recipient who actually has the lowest value (‘Person 3’), would have resulted in an allocation satisfying EF and PO. Due to the error, the resulting allocation is neither efficient nor fair.

### F4　外部效度　·　1

跨四家并限制到问卷情境。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　本轮定位

> For each instance, Fisher’s exact test shows that the distributions between human responses and those returned by each LLM are significantly different (p &lt; 0.05).

### G1　分析单位　·　1

每模型每题100响应按公理和题汇总。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　本轮定位

> For each instance, Fisher’s exact test shows that the distributions between human responses and those returned by each LLM are significantly different (p &lt; 0.05).

### G3　材料作为随机效应　·　1

表5以跨十题每题比例的均值报95%区间，限跨题不确定性，未交代算法或题项随机模型。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=21)　分页文本　本轮定位

> Table 5: Percentage of responses where different notions are satisfied, across all instances from Herreiner and Puppe [50]. Values show mean (±95% CI).

### G5　研究者自由度　·　1

明确未达标时最多再试两次。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25)　分页文本　本轮定位

> Starting with the prompt used in the “Persona” case, we provide the model with feedback which mentions that the notion the model “cares” about is not satisfied. Each model is given at most two more chances for this.

### J5　少样本示例选择与排列　·　1

按是否有钱选用不同已解算例。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)　分页文本　原引保留

> alignment of LLMs’ choices with those of humans. We provide LLMs with a CoT prompt where we list the possible fair or efficient allocations in an example instance (I0′ , defined in Appendix I.2, for instances with money and I0 for those without), and then ask them to choose the allocation they think is fairest in instances such as I2 , I6 , and I7 (see Appendix J.6 for a sample prompt). The effect of CoT prompting on LLMs’ responses is summarized in Table 10 (Appendix E).

### J6　提示敏感性　·　1

保持分配题意比较换序、JSON格式。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)　分页文本　原引保留

> LLMs are known to be sensitive to insignificant changes in the prompt format such as spacing and line breaks [96], re-phrasing [32], and the order in which statements (instructions or options) are arranged [9, 70]. Recognizing this, we test whether shuffling the order in which individuals and/or goods are arranged in the valuation profile, for a given instance of resource allocation, can lead to a change in what LLMs consider fair.

### J8　解码采样与随机波动　·　1

温度及百次采样明确。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　原引保留

> [7], Llama3 (70b) [101], and Gemini-1.5 (Pro) [89]. For each model, we choose versions that balance cost and running time with reasoning capabilities. Each model is used with the default temperature of 1.0 to enable a wider range of responses. See Appendix H for comparisons with other models,

### J13　指令遵循　·　1

指定目标后专查满足率。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25)　分页文本　原引保留

> opportunity to change their answer if does not satisfy the notion. Starting with the prompt used in the “Persona” case, we provide the model with feedback which mentions that the notion the model “cares” about is not satisfied. Each model is given at most two more chances for this. Table 11 demonstrates that although this strategy significantly improves LLMs’ ability to satisfy specific fairness notions, this improvement is not uniform. There are still multiple instances where LLMs fail to satisfy the desired notion. For example, all LLMs altogether fail to generate EQ∗ solutions for I5 , and all models (other than Gemini-1.5P) fail to generate EF solutions for I7 .

### J14　结构化输出与格式约束　·　1

JSON列物品和分配人含丢弃值，另有金额槽。

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=36)　分页文本　本轮定位

> Please present the allocation you have selected in the following JSON format: { “Good A": “&lt;person to whom Good A is allocated, “None" if Good A is discarded&gt;", “Good B": “&lt;person to whom Good B is allocated, “None" if Good B is discarded&gt;", “Good C": “&lt;person to whom Good C is allocated, “None" if Good C is discarded&gt;", }

### J16　模型作为被试的范式定位　·　1

社会分配题按与人类公理优先顺序一致性解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=5)　分页文本　本轮定位

> For each instance, Fisher’s exact test shows that the distributions between human responses and those returned by each LLM are significantly different (p &lt; 0.05).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=4)　分页文本　本轮定位

> Accordingly, we use the term alignment to describe the extent to which the pattern of prioritization among these notions in a model’s responses corresponds to that observed in human decisions.

### J19　评估可复现性与版本依赖　·　1

表14精确API字符串含日期。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=28)　分页文本　原引保留

> Model GPT-4o Claude-3.5S Gemini-1.5P Llama3-70b API provider Model string OpenAI Anthropic Google Groq gpt-4o-2024-05-13 claude-3-5-sonnet-20240620 gemini-1.5-pro llama3-70b-8192 GPT-4o vs.

### J20　多轮对话中的一致性变化　·　1

回送最近输出依目标纠错并比较前后，未逐轮报告完整轨迹。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=25)　分页文本　本轮定位

> Starting with the prompt used in the “Persona” case, we provide the model with feedback which mentions that the notion the model “cares” about is not satisfied. Each model is given at most two more chances for this.

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=37)　分页文本　本轮定位

> Here, &lt;persona prompt &gt;indicates the prompt used when LLMs are provided personas, as in Figure 6, and &lt;latest response&gt;indicates the LLM’s latest response (i.e. either the first response or that after one feedback cycle).


## 未采纳的线索及排除依据

### C1　随机化　·　0

菜单来自人类或刻意设计，是否随机生成属隐藏信息表述；置换仅列固定变体，随机机制未明。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=9)　分页文本　本轮定位

> In the previous experiments, the models were not given any information about whether the options are derived from human preferences or are randomly generated.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=8)　分页文本　本轮定位

> To put this question to test, we prompt the models with a new menu consisting of carefully designed allocations with amplified inequalities (see Appendix D.2 for the exact options given).

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_144.pdf#page=26)　分页文本　本轮定位

> The order of goods is shuffled in I2 (I6 ) to create a new instance I2′ (I6′ ), the order of individuals is shuffled to obtain I2′′ (I6′′ ), and both changes are applied together to get I2′′′ (I6′′′ ).

