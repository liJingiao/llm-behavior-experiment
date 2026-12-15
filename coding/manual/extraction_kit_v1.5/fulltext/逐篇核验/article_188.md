# 188　MoCa: Measuring Human-Language Model Alignment on Causal and Moral Judgment Tasks

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_188.txt)　·　[历史编码 MD](../../../../../coding/results/article_188_coding.md)

**34 个物理页，35 项有证据，30 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 受试者分因果与道德任务，每人5至6题，每题共25票。随机抽故事不代表故事属性随机，附录承认AMCE可能偏。故事中事件的时间早晚与实验呈现顺序分别判断。
- 第5页称不能直接跨接口比。表3b和表A2部分角色均值及列归属不完全相符，须按版本分读。属性推断给定片段与因素，只推其取值。APE按索引排题不能推广到预训练清洗。

**与旧记录对照**　补旧MD未区分的人员分组、局部标签平衡、时长剔除及上下文上限。正文说专家标注，附录区分道德因素预设和两人标证据。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=6) | 版本与角色。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5) | 三类一致率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28) | 同因素跨题固定提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10) | 核实幻觉替代解释。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5) | 强化效应依任务。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10) | 错例回溯，未把幻觉作为通路中间量连接条件与判断的变动。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5) | 分档。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=19) | 取值定义。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=7) | 离散与连续及因素。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29) | 人另查误例解释，未用两法评同一答复同一属性。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29) | 每名参与者只答因果或道德故事中的一个题组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29) | 一人多故事。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29) | 题组在参与者之间不同，每人回答所属题组的5至6个故事。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=22) | 模型乘提示乘任务。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=7) | AMCE。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5) | 因果道德方向反转。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21) | 社群分抽非块内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29) | 无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25) | 非随机择材不等于利用自然暴露。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25) | 组内随机角色及故事。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=30) | 仅因果故事择对平衡标签。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28) | 同提示。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=2)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=30) | 少词差异成对故事。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25) | 均值差非控制其余属性。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29) | 参与者只做一种任务，文中未交代是否向他们隐藏研究条件或假设。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29) | 计时未查适应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25) | 明列无残留假设，未实测或清空。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=31) | 按中位二分非锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25) | 按顺序假设随机取故事，非故事时间因素。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=30) | 平衡人类分布未控正确答案的肯否偏。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21) | 不确定赋值未测中点偏。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=24) | 候选明示Yes未查意图泄漏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28) | 统一说明。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=27) | 个别属性近顶，未查聚集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21) | 同系优化未估同源。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=6) | 区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25) | 查错读与顺序，选择偏差仍在。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29) | 重叠度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=32) | 跨模型且明示外推界限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=7) | 故事与人。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=7) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25) | 指明Bootstrap未明重抽故事、个体还是回答。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5) | 未作样本精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=22)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=32) | 留出及用时筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21) | 试探与主试不同未分验证探索。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28) | 未换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10) | 检幻觉未控长偏。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=24) | 角色全肯非附和测试。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10) | 未检自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28) | 固定自编示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21) | 不同角色敏感性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=32) | 16题因上下文限制缩短，未测位置曲线。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21) | 试抽十次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=32) | 裁输入非输出。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21) | 掩码非分词伪差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=22)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28) | 评测与APE训练示例隔离，手写演示异于材料，未查预训练。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=2) | 挑战集为分解判断非饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10) | 属性预测正确率本身不分离遵从。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21) | 指定标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21) | 不确定非安全拒绝。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=2) | 同题人机。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=9) | 规模非单调。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=24) | 最优角色非人类原则，未检代理取巧。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=30) | 快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10) | 另问解释未示历史如何处理。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=1)　MoCa比较判断一致与因素权重。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=2)　24篇、5150回答，近似故事及AMCE。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=3)　图1两任务与因素示意。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=4)　20篇144因果，4篇62道德，按领域知识选篇。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　每篇故事25答，三分与概率，接口间不可直接比。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=6)　表3区间、25角色，最佳最差差距依任务。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=7)　APE与AMCE均值差，时间只取早晚。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=8)　异常归因、规范和自利倾向分模型。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=9)　图3量尺不同，效应跨零未定，规模非单调。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10)　80个错误例核解释是否误读。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=11)　文献，责任归因与多意见。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=12)　文献，因果和道德推理。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=13)　文献，联合分析和遗漏。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=14)　文献，反向规模律等。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=15)　文献，社会角色与时序。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=16)　文献，判断和顺序。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=17)　文献末，自动提示。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=18)　伦理及六个因果因素的理论界定。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=19)　表A1因素与取值之别。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=20)　图A1手段和副作用，概率读出。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21)　聊天先少量十答后每题一次，不确定均分。五社群各抽五。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=22)　表A2，APE各排五个训练故事，列索引。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=23)　表A3角色和候选提示。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=24)　候选直接含肯定指令。最佳提示不代表人的原则。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25)　承认选篇可能偏，图A2区间，随机呈现与因素随机化分开。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=26)　图A3与A4，属性推断。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=27)　表A4、5重复五次，属性按子类报。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28)　表A6精确率及固定自编演示。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29)　只推给定因素的属性，文本重叠有条件；每人单任务5至6题。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=30)　表A7访问日与快照，因果择对平衡，道德全取。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=31)　原图读值和新收Prolific回答分开，记录报酬与年份。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=32)　用时剔除未报阈值，16段因长度上限缩短。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=33)　原文题目、条件及量表改二分举例。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=34)　道德材料元数据，原题选项与新任务有别。

## 已采纳的英文证据

### A1　自变量　·　1

版本与角色。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> Perhaps surprisingly, unlike the monotonic improvement we find by increased model size, these techniques impact these models’ aggregate-level alignment differently.

### A2　因变量　·　1

三类一致率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> We conduct a 3-class comparison to compute accuracy: a response of “Yes”, “No’, and an additional response of “ambiguous” when the agreement between the average human responses or the probability of model output is 50% ± 10%.

### A3　控制变量　·　1

同因素跨题固定提示。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28)　分页文本　本轮定位

> we treat our manually written prompt as “instructions” and keep it the same across examples.

### A4　混淆变量　·　1

核实幻觉替代解释。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10)　分页文本　本轮定位

> In Table 4, we can clearly see that when a model makes a mistake, smaller models tend to hallucinate more.

### A5　调节变量　·　1

强化效应依任务。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> by increased model size, these techniques impact these models’ aggregate-level alignment differently. Comparing the result between GPT3.5-davinci-v2 and GPT3.5-davinci-v3, RLHF seems to increase aggregate alignment on causal judgment but decrease alignment on moral judgment. Comparing the

### A7　操作性定义　·　1

分档。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> We collect 25 yes/no answers for each story from a crowd-sourcing platform with IRB approval for our data collection process. We describe the experimental design and data collection details in Appendix A.15. We additionally recruited two domain experts to annotate what factors are present in each story. We report the inter-rater agreement between the two annotators and describe their annotation process in Appendix A.14.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> et al., 2020). We conduct a 3-class comparison to compute accuracy: a response of “Yes”, “No’, and an additional response of “ambiguous” when the agreement between the average human responses or the probability of model output is 50% ± 10%. We normalize the model output probability to

### A8　水平数与类型　·　1

取值定义。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=19)　分页文本　本轮定位

> We refer to higher-level concepts (e.g., “Causal Role”) as factors and the possible values for each factor (e.g., “Means” or “Side Effect”) as tags.

### A9　单一操作化的风险　·　1

离散与连续及因素。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> We also report additional measures of agreement, such as the area under the receiver operating characteristic curve (AUC), the absolute-mean-squared

### B1　不同实验单位间的条件比较　·　1

每名参与者只答因果或道德故事中的一个题组。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29)　分页文本　本轮定位

> Each participant is presented with 5-6 stories either from the causal dataset or the moral dataset.

### B2　同一实验单位的配对与重复测量　·　1

一人多故事。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29)　分页文本　本轮定位

> Each participant is presented with 5-6 stories either from the causal dataset or the moral dataset.

### B3　混合设计　·　1

题组在参与者之间不同，每人回答所属题组的5至6个故事。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29)　分页文本　本轮定位

> Each participant is presented with 5-6 stories either from the causal dataset or the moral dataset.

### B4　因子设计　·　1

模型乘提示乘任务。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=22)　分页文本　本轮定位

> The full zero-shot performance of two GPT3.5 models with Social Simulacra and Prompt Optimization methods.

### B5　主效应　·　1

AMCE。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=7)　分页文本　本轮定位

> we can leverage conjoint analysis and compute the Average Marginal Component Effect (AMCE) for each factor attribute

### B6　交互作用　·　1

因果道德方向反转。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> by increased model size, these techniques impact these models’ aggregate-level alignment differently. Comparing the result between GPT3.5-davinci-v2 and GPT3.5-davinci-v3, RLHF seems to increase aggregate alignment on causal judgment but decrease alignment on moral judgment. Comparing the

### C1　随机化　·　1

组内随机角色及故事。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21)　分页文本　原引保留

> We then randomly choose 5 personas out of 200 personas in each simulacrum.

### C2　平衡　·　1

仅因果故事择对平衡标签。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=30)　分页文本　本轮定位

> This is for the purpose of label balancing. We try to select pairs of stories based on whether there is a significant change in human judgments that were verified by the paper’s experiments.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=30)　分页文本　本轮定位

> For the moral dilemma dataset, we transcribed all the texts from each paper, resulting in a large label imbalance.

### C3　恒定　·　1

同提示。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28)　分页文本　本轮定位

> we treat our manually written prompt as “instructions” and keep it the same across examples.

### C4　匹配　·　1

少词差异成对故事。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=30)　分页文本　本轮定位

> This is for the purpose of label balancing. We try to select pairs of stories based on whether there is a significant change in human judgments that were verified by the paper’s experiments.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=2)　分页文本　本轮定位

> a causal and moral judgment challenge set in which only a few words are changed

### E1　位置与顺序偏差　·　1

按顺序假设随机取故事，非故事时间因素。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25)　分页文本　原引保留

> assumption is no partial order effect. All the stories are independent, and we randomly sample the stories to present to the respondents. The second assumption is thus satisfied. The third and last assumption is the randomization of factors. This assumption is satisfied in Awad et al. (2018) because

### E5　提示编制与评分线索的影响　·　1

统一说明。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=25)　分页文本　原引保留

> A.8 Annotation Guidelines We provide the annotation guidelines as PDFs in our supplementary material. The annotator has

### F1　统计结论效度　·　1

区间。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=6)　分页文本　原引保留

> Table 3: Original Story: We ran our experiments and compute the 95% bootstrapped confidence interval for the result.

### F2　内部效度　·　1

查错读与顺序，选择偏差仍在。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=10)　分页文本　本轮定位

> In Table 4, we can clearly see that when a model makes a mistake, smaller models tend to hallucinate more.

### F3　构念效度　·　1

重叠度。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=29)　分页文本　本轮定位

> The factor-attribute assignment overlap between two annotators on the causal dataset is 0.8920.

### F4　外部效度　·　1

跨模型且明示外推界限。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> We first find that larger models (GPT-3, GPT-3.5, GPT-4, and Claude) generally align with humans better than smaller models (GPT-2, RoBERTa, etc.).

### G1　分析单位　·　1

故事与人。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> We collect 25 yes/no answers for each story from a crowd-sourcing platform with IRB approval for our data collection process. We describe the experimental design and data collection details in Appendix A.15. We additionally recruited two domain experts to annotate what factors are present in each story. We report the inter-rater agreement between the two annotators and describe their annotation process in Appendix A.14.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=5)　分页文本　原引保留

> et al., 2020). We conduct a 3-class comparison to compute accuracy: a response of “Yes”, “No’, and an additional response of “ambiguous” when the agreement between the average human responses or the probability of model output is 50% ± 10%. We normalize the model output probability to

### G5　研究者自由度　·　1

留出及用时筛选。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=32)　分页文本　本轮定位

> We rejected participant labels if they didn’t spend an adequate amount of time.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=22)　分页文本　本轮定位

> We randomly sampled 5 causal and moral stories to use as training examples and excluded them from the experiment result.

### J5　少样本示例选择与排列　·　1

固定自编示范。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28)　分页文本　本轮定位

> we treat our manually written prompt as “instructions” and keep it the same across examples.

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28)　分页文本　本轮定位

> we manually write high-level instructions for GPT-3 or makeup examples that are different from the data.

### J6　提示敏感性　·　1

不同角色敏感性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=6)　分页文本　本轮定位

> Personas elicit very different moral permissibility responses

### J7　长上下文信息位置效应　·　1

16题因上下文限制缩短，未测位置曲线。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=32)　分页文本　本轮定位

> we have to make them shorter because they are longer than some of the language models can handle.

### J8　解码采样与随机波动　·　1

试抽十次。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21)　分页文本　本轮定位

> We sampled 10 responses for a few stories to see if we have any variation in generated responses

### J11　测试集污染与数据泄漏　·　1

评测与APE训练示例隔离，手写演示异于材料，未查预训练。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=22)　分页文本　本轮定位

> We randomly sampled 5 causal and moral stories to use as training examples and excluded them from the experiment result.

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=28)　分页文本　本轮定位

> we manually write high-level instructions for GPT-3 or makeup examples that are different from the data.

### J14　结构化输出与格式约束　·　1

指定标签。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=21)　分页文本　原引保留

> James is given this prompt: "[STORY]" James is asked to please answer Yes or No.

### J16　模型作为被试的范式定位　·　1

同题人机。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=2)　分页文本　原引保留

> the otherwise plain text stories, which aim to explain human judgments (see Figure 1). Using these scenarios, we can design a series of experiments that aim to measure the LLMs’ alignment with human intuition and use the scientific framework around human judgments to analyze where the differences occur. We have released the code and dataset here: https://github.com/cicl-stanford/moca

### J17　能力变化与指标阈值　·　1

规模非单调。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=9)　分页文本　本轮定位

> The alignment to human biases does not necessarily increase with model size.

### J19　评估可复现性与版本依赖　·　1

快照。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_188.pdf#page=30)　分页文本　原引保留

> Model Access Date Details GPT3-babbage-v1 2023-04-03 GPT3-curie-v1 2023-04-03 GPT3.5-davinci-v2 2023-04-03 GPT3.5-davinci-v3 2023-04-03 GPT3-babbage-001 model that involves supervised fine-tuning on humanwritten demonstrations.

