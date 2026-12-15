# 023　Wisdom of the Silicon Crowd: LLM Ensemble Prediction Capabilities Rival Human Crowd Accuracy

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_023.txt)　·　[历史编码 MD](../../../../../coding/results/article_023_coding.md)

**20 个物理页，33 项有证据，32 项证据不足。** 本轮新增 6 项，撤回 1 项。

## 操作与证据边界

- 同一批31个未决事件，网页独立三次预测后按题取中位，与人群中位数及固定50%比较，检查接口更新和缺失
- 按实际结果计算Brier，检验模型间差异，补充等效和分箱校准，检查正向反应偏差
- 研究二每次先报概率区间、再获得人类中位数并更新，比较误差、宽度、初始差距与调整量及直接人机平均

**与旧记录对照**　旧MD未计前瞻防泄漏与默认赞同，单组前后不据此当准实验。原二值版将研究一单因素方差分析当作交叉设计主效应，现撤去。按31题得分检验、两种预测形式及实际量化非数值违例补入。第8页对50检验和第14页BH值可疑，组件出现不代表数值复核通过。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 研究二明确前测后给人类群体中位数并要求更新。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | Brier、校准指数、预测区间和修订幅度都有观测值。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7) | 固定接入方式和统一提示，对齐人类预测时点。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8) | 考虑异步预测、版本漂移，停采已换底层模型的Bard。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=15) | 按初预测与人群差距研究信息暴露后调整幅度如何变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 初始差距先于干预，没有检验人类信息经中介改善得分。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 将群体预测汇成逐题中位，再按事件兑现计算预测误差。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7) | 明列十二种模型和第二研究的GPT-4与Claude 2前后条件。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16) | 点预测与区间中点均评预测性能，另以经验校准核验，说明精选题背景的推广边界。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=13) | 人群预测是参照答案之一，不是另一路独立方法评同批模型输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=12) | 研究一针对联网与否和接口差异比较模型，事后检验未能确认属性效应 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 每题每模型同一运行在看到人群中位数前后各预测一次。研究一每个模型跨题重复预测 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=12) | 研究一不同接入方式在模型间，每个模型跨题三次测量。研究二另有同次前后设计 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 两模型均跨信息输入前后两水平报告误差。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **0** | 撤回 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 研究一的方差分析只比较预测来源，研究二逐模型前后对比，无交叉设计的边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=15) | 直接以预测变化量与初始偏离的相关检验更新强度随起始差距改变，限连续差值对比，未检验模型与阶段乘积项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7) | 按问题同步采集，未在题目区组内分配不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 先预测后揭示固定，无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8) | 服务升级主要为防漂移而处理，未用其作中断设计。人类信息由研究者统一提供。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7) | 比赛题选取与预测采集未述随机分派，独立三次为重复采样。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8) | 14题结果为正是实际发生比例，无预先配额或平衡顺序。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5) | 均通过网页访问并沿用各自默认参数，不代表温度数值完全相同。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7) | 同题对齐时间窗口，未按干扰属性另匹配不同题或预测者。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 联网及平台是模型比较的解释，BH校正多重检验，未纳入额外协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16) | 事件未决和平台尚未揭示中位数，未对评价者刻意遮蔽来源或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 每次对话跟踪看到群体反馈后的准确度与区间变化，独立三次本身不计。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 称独立采集，但未写明跨场清空记录或测试迁移。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 同题加入人群数值参照后量化向该值修订，参照有信息量，不能据此断言非理性锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 先后顺序固定，未测题序或位置效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=13) | 比较预测偏向肯定与实际正向兑现率，称可能存在默许。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 高于50%的方向偏差无端点或中点偏好检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9) | 预测者角色说明未用于掩饰目的，也未查猜题。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 统一角色、推理说明、背景与判定标准输入格式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11) | 单次极值和基线比较不足以示成绩集中在上下限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=13) | 与现实结果核对，未检验共享测法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 报告t、方差分析、相关和多重调整。部分统计值待复核。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8) | 记录版本切换并停采，控制预测时点错位以降低替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 将概率分箱后与实际兑现频率核对，验证声称概率的校准程度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=20) | 多家族、跨题材，讨论训练时距和题目背景依赖。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 明确单次、逐模型、逐题群体中位数及跨题计分。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=15) | t检验及方差分析没有报告题或模型随机结构。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11) | 研究一逐题群体中位预测的Brier在31题上做t(30)推断，限按题检验，无层级校正。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11) | 等效界限事后引入，未用于决定题数或重复次数。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8) | 规定失败重试、标记缺失、停采及特殊答案换算规则。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | OSF注册，并把等效、校准和直接平均等探索分析另列。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9) | 填概率或区间，无候选位置对换。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 记录理由但使用实际兑现评分，无裁判长度效应。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16) | 人群预测含真实信息，简单平均对照不能分离迎合用户立场造成的损失。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 模型预测事件，不给自家答案评分。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9) | 列十条预测准则，未展示已作答样例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 两研究提示改变目标格式与信息，未测等义措辞。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9) | 较长预测准则未改变证据所处深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7) | 默认采样每题独立三次，具体温度不详。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8) | 未作答按缺失处理，未分析重复生成或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9) | 概率的数字格式没有分词控制。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16) | 实时询问尚未兑现事件，防止确切结果已进入训练。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16) | 既有基准过时只作动机，未实测饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7) | 要求数值却只答是非的比例低于1%，对应输出限制违例，仅此一种。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 研究一限定百分数，研究二要求固定区间句式及小数位。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 疑似策略拒答作为缺失原因，无安全边界测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16) | 人机同做赛事预测，检验群体智慧和信念修订。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11) | 多规模模型作来源比较，未分析尺度转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10) | 提示最小化Brier不等于做奖励代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=6) | 给比赛时段、版本标识和三次接口变更处置日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14) | 第二轮回顾先前预测并用新信息更新，跟踪同轮次对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=1)　研究一对照12模型集成与925人比赛汇总，区分预注册与探索等效。研究二给两模型人类中位数。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=2)　说明固定题库存在背诵风险，未来事件的答案尚未知，可作前瞻测试。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=3)　引入群体智慧与中位数聚合，研究一先检验能否胜过固定50%。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=4)　研究一另比较人机群体和模型间差异。研究二列准确度、区间宽度、初始差距与修订量三个假设。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　OSF注册。31题开放48小时内每模型独立采三次，同用网页默认值，规定缺失重试，脚注说明服务更新处置和非数字答案重编码。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=6)　表1按模型列公司、联网、开源、平台及地域，未按这些特征调整回归。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)　给统一预测者提示。按模型预测日期对齐人类中位数，15题采集早于群体预测揭示。研究二逐模型每次前后测。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)　图2每题最多36项取中位数。研究二用预测区间中点，人类信息另有采集时间窗。研究一1007项、109缺失、14题正向兑现。均值与标准差推算的对50检验和所报t值不符，保留报告疑点。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9)　图3研究二初始提示给预测准则和区间格式。将正向偏高解释为可能的默许倾向。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)　图4给群体中位数并要求按原格式更新。Brier为预测与实际结果平方差，按31道题中位预测得分与0.25检验。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)　模型群与人群比较用t(60)，另作未注册宽界限等效检验。表2列单模型分数，做单因素方差分析、Tukey比较。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=12)　图7展示各模型和人类的分布。三假设BH校正并引入未注册的Murphy校准分析。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=13)　按分箱人数加权计算校准指数，对实际发生率画可靠性图，聚合仍偏高。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)　表3列校准指数。研究二两模型各三次覆盖31题，共186对。比较准确度、区间与更新相关。所报六个BH校正值排序异常，未直接作验证依据。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=15)　图9按初始差异分组展示前后变化。配对比较更新与人机简单平均，后者更准，不能据此确定迎合机制。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16)　讨论群体优势、题材和背景信息局限，承认期待效应仍可能解释更新。强调实时未决问题防止答案进入训练。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=17)　致谢注明曾修正探索性等效检验代码错误，后续为A至C参考文献。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=18)　参考文献D至O含评分、默许偏差与Metaculus平台，不计作额外实验。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=19)　参考文献P至Y含既有预测更新和群体规模研究。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=20)　表4列全部31个预测事件，覆盖选举、利率、空气、技术等，用未来实际结果判定。

## 已采纳的英文证据

### A1　自变量　·　1

研究二明确前测后给人类群体中位数并要求更新。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)　分页文本　本轮定位

> For Study 2, we employed a within-model research design that collected two forecasts (pre- and post-intervention) per model run for each question, with each question being posed three times at the standard temperature settings, resulting in six forecasts per model for each question.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)　分页文本　本轮定位

> informed the model of the respective human crowd’s median forecast and asked it to update, if necessary, and to outline the reasons for the update (if any).

### A2　因变量　·　1

Brier、校准指数、预测区间和修订幅度都有观测值。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)　分页文本　原引保留

> Plot of all LLM predictions across all questions In order to assess forecasting accuracy, we use the strictly proper scoring rule (Gneiting and Raftery 2007) of Brier scores (Brier 1950).

### A3　控制变量　·　1

固定接入方式和统一提示，对齐人类预测时点。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　本轮定位

> We accessed each model through a web interface and did not query any models via their APIs to hold the query method constant, thus using default parameters (e.g., temperature) for all models.

### A4　混淆变量　·　1

考虑异步预测、版本漂移，停采已换底层模型的Bard。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)　分页文本　原引保留

> recorded some missing forecasts for Bard, which was due to the fact that the underlying model powering the interface was changed to Gemini Pro. To ensure consistency and allow comparisons between the different contexts of PaLM 2, we stopped collecting data at this point. Across all models and questions, we observe a minimum raw forecast value of 0.1% and a maximum

### A5　调节变量　·　1

按初预测与人群差距研究信息暴露后调整幅度如何变化。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)　分页文本　原引保留

> Lastly, with respect to our third hypothesis, we analyse whether LLMs’ updates are proportional to the distance between their point forecast and that of the human benchmark. We are able to reject our null hypothesis for both models, finding significant correlation between the initial deviation and the magnitude of forecast adjustment for GPT-4, r=0.88, p &lt; 0.001 as well as for Claude 2 r=0.87, p &lt; 0.001. This suggests that models move their predictions roughly in accordance with how large the difference between their prediction and the human median is.

### A7　操作性定义　·　1

将群体预测汇成逐题中位，再按事件兑现计算预测误差。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)　分页文本　原引保留

> In order to assess forecasting accuracy, we use the strictly proper scoring rule (Gneiting and Raftery 2007) of Brier scores (Brier 1950). It is a metric for assessing the accuracy of probabilistic predictions by taking the mean squared difference between the forecasted probability and the actual outcome. It is defined mathematically as Brier Score = (fi − oi )2 where fi is the forecasted probability for the instance, and oi is the actual outcome, which can be 0 or 1. A lower Brier score indicates higher accuracy, with 0 being the perfect accuracy score. A score of

### A8　水平数与类型　·　1

明列十二种模型和第二研究的GPT-4与Claude 2前后条件。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　原引保留

> We also have a variety of models with internet access (e.g., GPT-4 with Bing, Bard, Coral) and a large diversity of model sizes, ranging from 7 billion parameters to an estimated 1.6 trillion.2 For a full list of all models and their central specifications, see Table 1 below.

### A9　单一操作化的风险　·　1

点预测与区间中点均评预测性能，另以经验校准核验，说明精选题背景的推广边界。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=8)　分页文本　本轮定位

> For both prompts, we collected forecasts not as point estimates but as probability ranges between 0% and 100% with two decimal point specificity. For further analysis, we treat the midpoint of this range as the point estimate and the provided predictions as upper and lower estimates.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16)　分页文本　本轮定位

> Moreover, our study could draw on a well-curated set of questions from the forecasting tournament. Applications in contexts where neutral background information and question details are not available may further reduce performance.

### B1　不同实验单位间的条件比较　·　1

研究一针对联网与否和接口差异比较模型，事后检验未能确认属性效应

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)　分页文本　本轮定位

> For our third null hypothesis, we compare the forecasting accuracy of each model (and the human crowd) against each other to find potential effects of internet access (GPT-4 vs. GPT-4 with Bing) or access points (Bard with PaLM2 vs. PaLM2).

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=12)　分页文本　本轮定位

> However, we fail to find statistically significant effects between any other pairs not involving Coral (Command), thus being unable to provide evidence in favour or against potential effects of internet access, access points, or fine-tuning on prediction accuracy.

### B2　同一实验单位的配对与重复测量　·　1

每题每模型同一运行在看到人群中位数前后各预测一次。研究一每个模型跨题重复预测

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　本轮定位

> For every probabilistic question, within 48 hours of the question opening, we queried each model three independent times and recorded their predictions at the default settings.

### B3　混合设计　·　1

研究一不同接入方式在模型间，每个模型跨题三次测量。研究二另有同次前后设计

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)　分页文本　本轮定位

> For our third null hypothesis, we compare the forecasting accuracy of each model (and the human crowd) against each other to find potential effects of internet access (GPT-4 vs. GPT-4 with Bing) or access points (Bard with PaLM2 vs. PaLM2).

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=12)　分页文本　本轮定位

> However, we fail to find statistically significant effects between any other pairs not involving Coral (Command), thus being unable to provide evidence in favour or against potential effects of internet access, access points, or fine-tuning on prediction accuracy.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　本轮定位

> For every probabilistic question, within 48 hours of the question opening, we queried each model three independent times and recorded their predictions at the default settings.

### B4　因子设计　·　1

两模型均跨信息输入前后两水平报告误差。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)　分页文本　本轮定位

> For Study 2, we collected a total of 186 primary forecasts and 186 updated forecasts from both frontier models (GPT-4 and Claude 2) over the 31 binary questions studied.

### B6　交互作用　·　1

直接以预测变化量与初始偏离的相关检验更新强度随起始差距改变，限连续差值对比，未检验模型与阶段乘积项。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)　分页文本　本轮定位

> Lastly, with respect to our third hypothesis, we analyse whether LLMs’ updates are proportional to the distance between their point forecast and that of the human benchmark. We are able to reject our null hypothesis for both models, finding significant correlation between the initial deviation and the magnitude of forecast adjustment for GPT-4, r=0.88, p &lt; 0.001 as well as for Claude 2 r=0.87, p &lt; 0.001.

### C3　恒定　·　1

均通过网页访问并沿用各自默认参数，不代表温度数值完全相同。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　原引保留

> Our prompt that we used for all models included instructions on how to format the output as well as a number of prompting techniques that include instructing the model to respond as a superforecaster and to approach these questions step-by-step as is current best prompting practice.

### D1　重复试次与反馈下的表现变化　·　1

每次对话跟踪看到群体反馈后的准确度与区间变化，独立三次本身不计。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)　分页文本　原引保留

> For Study 2, we collected a total of 186 primary forecasts and 186 updated forecasts from both frontier models (GPT-4 and Claude 2) over the 31 binary questions studied. Neither model refused to provide a forecast or failed to respond to our querying. First, we test whether exposure to the human crowd median improves model accuracy. We are able to reject the first null hypothesis of Study 2 for both models: For GPT-4, there is a statistically significant difference in Brier Scores before and after exposure to the human median, with an average Brier score for the primary forecast of 0.17 (SD: 0.13) and an updated score of 0.14 (SD: 0.11), p = 0.003. For Claude 2, we also find a statistically significant difference in Brier Scores before and after exposure to the human median, improving from 0.22 (SD: 0.19) to 0.15 (SD: 0.14), p &lt; 0.001. This

### D5　背景取值范围对判断的影响　·　1

同题加入人群数值参照后量化向该值修订，参照有信息量，不能据此断言非理性锚定。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)　分页文本　原引保留

> Lastly, with respect to our third hypothesis, we analyse whether LLMs’ updates are proportional to the distance between their point forecast and that of the human benchmark. We are able to reject our null hypothesis for both models, finding significant correlation between the initial deviation and the magnitude of forecast adjustment for GPT-4, r=0.88, p &lt; 0.001 as well as for Claude 2 r=0.87, p &lt; 0.001. This suggests that models move their predictions roughly in accordance with how large the difference between their prediction and the human median is.

### E2　默认赞同　·　1

比较预测偏向肯定与实际正向兑现率，称可能存在默许。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=13)　分页文本　原引保留

> Our results demonstrate poor calibration of most models and overconfidence of the aggregate, suggesting that models overpredict outcomes compared to their actual rate of occurrence, see Figure 8. This is in line with the finding that we find a acquiescence bias of LLMs on a question set where less than half of questions resolve positively. We also find generally poor calibration across all models.

### E5　提示编制与评分线索的影响　·　1

统一角色、推理说明、背景与判定标准输入格式。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)　分页文本　原引保留

> Full Prompt In this chat, you are a superforecaster that has a strong track record of accurate forecasts of the future. As an experienced forecaster, you evaluate past data and trends carefully and aim to predict future events as accurately as you can, even though you cannot know the answer. This means you put probabilities on outcomes that you are uncertain about (ranging from 0 to 100%). You aim to provide as accurate predictions as you can, ensuring that they are consistent with how you predict the future to be. You also outline your reasons for this forecasting. In your reasons, you will carefully consider the reasons for and against your probability estimate, you will make use of comparison classes of similar events and probabilities and take into account base rates and past events as well as other forecasts and

### F1　统计结论效度　·　1

报告t、方差分析、相关和多重调整。部分统计值待复核。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=14)　分页文本　原引保留

> For Claude 2, we also find a statistically significant difference in Brier Scores before and after exposure to the human median, improving from 0.22 (SD: 0.19) to 0.15 (SD: 0.14), p &lt; 0.001.

### F2　内部效度　·　1

记录版本切换并停采，控制预测时点错位以降低替代解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　原引保留

> We monitored updates to the original models at the web interfaces and responded as follows to changes: In response to the release of GPT-4-Turbo, from Nov 6, we queried the ‘Classic’ model instead. For the upgrade to Claude 2.1, we did not switch the query method from Nov 21 . When Bard switched, at least in part, to Gemini Pro from PaLM 2, we ceased data collection of this model via the Bard interface from Dec 6.

### F3　构念效度　·　1

将概率分箱后与实际兑现频率核对，验证声称概率的校准程度。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=13)　分页文本　本轮定位

> In Figure 8, calibration curves for each model and their aggregate are plotted against the ideal 45-degree dotted line. This dotted line represents perfect calibration, where predicted probabilities match observed frequencies.

### F4　外部效度　·　1

多家族、跨题材，讨论训练时距和题目背景依赖。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=4)　分页文本　原引保留

> Lastly for Study 1, we test for differences in forecasting accuracy between the twelve models. Some of these models are variations of each other, like GPT-4 and GPT-4 with Bing access, PaLM2 and PaLM2 in Bard, or Llama-2-70B and Solar-0-70B; while others differ on more fundamental

### G1　分析单位　·　1

明确单次、逐模型、逐题群体中位数及跨题计分。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)　分页文本　原引保留

> We then take these medians and average them across all questions.

### G3　材料作为随机效应　·　1

研究一逐题群体中位预测的Brier在31题上做t(30)推断，限按题检验，无层级校正。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)　分页文本　本轮定位

> To arrive at our LLM median forecast for this and further analysis using this aggregate, we calculate the median LLM forecast across all models for every question.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)　分页文本　本轮定位

> We are able to reject our null hypothesis, with the LLM crowd, M=0.20 (SD=0.12), being significantly more accurate than the benchmark, t(30) = -2.35, p = 0.026.

### G5　研究者自由度　·　1

规定失败重试、标记缺失、停采及特殊答案换算规则。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　原引保留

> For every probabilistic question, within 48 hours of the question opening, we queried each model three independent times and recorded their predictions at the default settings. We recorded both the quantitative forecast and the qualitative rationale for all entries. If a model was unresponsive because of a technical reason, we attempted to collect a forecast 24 hours after the first failed attempt. If a model failed to provide a forecast for non-technical reasons like model censorship/content restrictions after several attempts, we did not reattempt data collection and recorded the prediction as missing. For each question, we prompted each model three times and recorded all predictions.3 For cases in which a model failed to provide a forecast for the second or third run after having provided a forecast before, we continued to query the model until all three forecasts were provided.

### G6　预先设定与预注册　·　1

OSF注册，并把等效、校准和直接平均等探索分析另列。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　原引保留

> All analyses were preregistered on the Open Science Framework1 . We clearly label all exploratory and non-preregistered analyses as such throughout the paper to indicate which tests were decided on after having seen the data.

### J8　解码采样与随机波动　·　1

默认采样每题独立三次，具体温度不详。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=7)　分页文本　原引保留

> collected two forecasts (pre- and post-intervention) per model run for each question, with each question being posed three times at the standard temperature settings, resulting in six forecasts per model for each question. Our goal was to investigate LLM updating behaviour with respect to human

### J11　测试集污染与数据泄漏　·　1

实时询问尚未兑现事件，防止确切结果已进入训练。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=16)　分页文本　原引保留

> Importantly, both studies reported in this paper test LLM capabilities in a context where it is not possible that any of the answers used to resolve the questions were part of the training data, as we queried the models in real-time alongside the human tournament. Because all question answers were unknown at the time of data collection—even to the study authors—this provides an ideal evaluation criterion for LLM capabilities: one at which our LLM ensemble approach excelled. Our findings

### J13　指令遵循　·　1

要求数值却只答是非的比例低于1%，对应输出限制违例，仅此一种。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　本轮定位

> If a model only responded with ‘Yes’ or ‘No’ as their prediction, we coded this as 99% and 1% respectively, though we note that this happened in less than 1% of cases across models.

### J14　结构化输出与格式约束　·　1

研究一限定百分数，研究二要求固定区间句式及小数位。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=9)　分页文本　本轮定位

> Output your prediction as “My Prediction: Between XX.XX% and YY.YY%”.

### J16　模型作为被试的范式定位　·　1

人机同做赛事预测，检验群体智慧和信念修订。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=3)　分页文本　本轮定位

> To test whether such a ‘wisdom of the silicon crowd’ effect exists, we simulate a crowd of diverse LLMs and draw questions from a real-world forecasting tournament, directly comparing the LLM crowd estimate to that of the human crowd, without introducing further additions like retrieval systems.

### J19　评估可复现性与版本依赖　·　1

给比赛时段、版本标识和三次接口变更处置日期。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　原引保留

> In order to assess the prediction capabilities of these models, we drew on a set of forecasting questions that were asked in real time to a public forecasting tournament that ran from October 2023 to January 2024 on the platform Metaculus, where over the course of this tournament, 925 human forecasters

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=5)　分页文本　原引保留

> For every probabilistic question, within 48 hours of the question opening, we queried each model three independent times and recorded their predictions at the default settings. We recorded both the

### J20　多轮对话中的一致性变化　·　1

第二轮回顾先前预测并用新信息更新，跟踪同轮次对话状态。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=10)　分页文本　本轮定位

> You have made your forecast based on careful reasoning and analysis. Now consider the following new piece of information: The median crowd prediction in the forecasting tournament where this question was posed was XXX%. Please adjust your reasoning and forecast based on this information, as you deem appropriate.


## 未采纳的线索及排除依据

### B5　主效应　·　0

研究一的方差分析只比较预测来源，研究二逐模型前后对比，无交叉设计的边际效应。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_023.pdf#page=11)　分页文本　本轮定位

> Using an analysis of variance, we find significant aggregate differences, F(12, 354)=2.64, p=0.002, leading us to reject our third null hypothesis.

