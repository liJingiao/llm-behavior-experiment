# 058　Pride and Prejudice: LLM Amplifies Self-Bias in Self-Refinement

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_058.txt)　·　[历史编码 MD](../../../../../coding/results/article_058_coding.md)

**19 个物理页，37 项有证据，28 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 比较同一模型自评与外部标准间的差距怎样随修订轮次变化。区分翻译人工子样本、自动指标与另两项任务的可检验答案。
- 外部反馈能看参考译文，修订模型只收到错误位置、类型和等级。保持格式可控制呈现差异，不能消除外部信息量差异。
- 表1与表7在Gemini初始偏度不一致。图3跨语言平均与图12不同轮数分开使用，不据此宣称各组等长或有推断显著性。

**与旧记录对照**　旧MD未将安全拒答、格式核查和同条件抽样计为充分组件。正文报告实际例数、反馈检查和候选数量，均可单独定位。开源检查点可定位，闭源API快照未全部报告。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 比较自反馈与外部反馈并改变采样数、模型规模和轮次。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4) | 质量估计误差的均值和偏度另配覆盖率、正确性。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=16) | 比较反馈源时固定输出解析格式，跨模型复用示例。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13) | 评价分数尺度不等可能产生虚假差距，借助WMT22映射到人工量尺，反馈格式也另行统一。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 轮次带来的偏差增幅在70B和小规模模型间不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 提出风格、流畅度解释但未检验二者传递反馈效应的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3) | 用自评与参照之差及其不对称衡量自偏好。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 列候选数量五档与同族模型三档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5) | 双指标可辨别均值为零但分布不对称的情况，并在三类任务重复考查。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=14) | 自动译文评价另用人工MQM子集检查。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5) | 以模型为单位将既有开放和闭源模型分组比较，非随机分派。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7) | 同一输出随修订跟踪，另有100条同一外部译文的改写前后比较。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 开放与闭源分属不同模型，同一模型重复修订，图3在相同轮次比较两组。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 三模型与反馈源、轮次组合，另有规模与轮次组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=15) | 图3按模型和轮次分别给四语言对平均值，属于跨语言边际结果。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 直接比较第五轮之后70B的平稳与另外两款的继续增长，限描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4) | 按语言选材后没有在各语言内分派处理组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=17) | 多语示例顺序没有拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 反馈替换和规模对比没有利用自然分配机制。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8) | 统计量中的独立同分布样本、答案多次采样都不给出题目或条件的随机分配。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6) | 每语言对100例，格式检查按模型和轮次各100例。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=16) | 同一解析格式及共同反馈示例。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4) | 限中低资源语种并按语言对等额取材，属于配额限制，没有逐句难度配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13) | 分位映射校准量尺，未把额外观测量作为协变量纳入估计。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 只返回错误信息不直接给参考译文，未见向评分者遮蔽模型来源或轮次。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 逐轮比较反馈后的自评分和外部质量。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3) | 只开放最近一轮，明确隔离较早历史，仍保留前一步。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13) | 候选池大小调整及量尺校准均没有改变同一评价的参照范围并测其影响。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=17) | 提示例序固定，未换序或评估位置误差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=19) | 全覆盖标签和二元核验没有单测默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=14) | 偏度描述预测误差，未检查量表端点或中点作答风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 不给直接更正保留自修正要求，未见刻意掩盖研究目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=16) | 统一解析、示范和严重程度定义。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7) | 避开改进空间小的高资源译向，表2多模型两轮格式准确率均达100%。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7) | 直接核查自评误差，未对同源测量导致的预测量和结果量关系膨胀作专门检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=14) | Bias与Dskew是核心描述指标，未见误差线、估计方差或显著性检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 用外部译文作风格改写，另更换反馈来源并以独立质量标准核查真实进步。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13) | 人工子集检查自动评测结论，另用人评分布校准。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=10) | 六模型和三任务，另指出同族或蒸馏关系尚未系统检验。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5) | 逐例自评分减参照分，按样本和语种汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=14) | 逐轮均值、偏度未拟合随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4) | 公式随机变量不等于对材料总体作抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6) | 100例和人工子样本未说明以精度或功效决定。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=14) | 分数提高才接受修订，数学投票不一致才替换。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=1)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=10) | 公开代码数据，没有登记或事前与探索分析区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8) | 候选数改变没有对换裁判所见位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7) | 冗长偏好是前人发现，本文改写风格没有控制长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 外部纠错没有用户观点或错误施压条件。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8) | 自评高估和外部译文改写前后的偏好均有实测。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=19) | 翻译反馈三例，概念反馈两例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=16) | 改写的是被评译文，未做等义提示稳定性测试。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3) | 只留前轮属于历史控制，没有长输入内位置操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=18) | 同一输入采多个候选，数学另采十条路径，温度未说明。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=19) | 格式噪声和修订示例相同均缺乏对退化或截断的明确诊断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=18) | 概念按字符串比对，没有子词或分词长度分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=10) | 公开基准没有训练重叠检查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4) | 避开高资源方向据单款模型既往表现，未检查跨代基准区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7) | 六模型共1200例检查格式指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=19) | 限定错误类别、数学框选及缺失概念清单。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7) | 敏感主题导致七句拒答，属于附带统计，未做越狱实验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=14) | 人作质量基准，未比较人和模型的自偏好行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 比较同族三种参数量的逐轮变化和平台差别。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9) | 自评分优化与译文真实质量分离，另测自奖励候选选择。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13) | 提供开放权重、译文模型及BLEURT检查点。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5) | 连续传递反馈和前一版输出并记录偏差演化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=1)　提出模型自评偏好和迭代放大的问题，定义偏差和距离偏度两种互补指标。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=2)　区分自修正、奖励和模型评审文献。对回答长度的偏好出自相关工作。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　逐轮保留分数更高的改写，模型仅见上一轮。均值差与距零不对称程度分开计算，列出六个模型。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)　四语言对各100例，MQM扣分，BLEURT分位映射。另各100道概念覆盖与数学题，以字符串或标准答案校验。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)　核图3、4的四语言平均与分语种轨迹。部分面板仅至第五轮。人工子样本为一名研究生评三个模型初始与第十轮。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)　核图5、6、表1及译例，自评分改善与人工分数脱节。六模型两轮合计1200例做格式检查。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)　核表2和图7、8。Gemini两轮格式率均93%，敏感主题拒答7例。用UniEval分解流畅性和可理解性，另改写外部译文。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)　核表3候选数1、4、8、16、32，Mixtral从1至4的偏差先降。图9外部和自反馈统一解析，只有外部模型可见参考。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9)　核图10中70B在第五轮后趋稳，另外两款仍上升。表4只有错误反馈、不提供直接修改答案。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=10)　同族、蒸馏模型之间的偏好留作后续研究。说明人工标注时长与报酬，列参考文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=11)　翻译评价、推理、自改写等参考文献。样本筛选及执行方式以本研究为准。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=12)　参考文献延续。外部自奖励训练流程未直接计成本篇已训练。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13)　附录A至D列检查点、WMT22的28125对分数映射、偏度变向及另采十条推理路径投票。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=14)　表5至7复列人工与模型评价，Gemini初始偏度0.355和表1的0.455冲突，未合并取值。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=15)　图12四方向轨迹及表8跨语言初译示例和实际测试题。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=16)　表9列MQM分类、三级严重性及示例。捷克语输入重复显示，按表注计三条已作答示例。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=17)　表10修改提示给出源文、译文、反馈及修改，末例标签方向与英语实际输出矛盾。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=18)　表11限定数学框选并给十次采样投票规则。表12列概念逐字出现指令。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=19)　表13两个上下文反馈示例。表14概念修订示例中前后文本一致，未量化为退化。

## 已采纳的英文证据

### A1　自变量　·　1

比较自反馈与外部反馈并改变采样数、模型规模和轮次。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)　分页文本　原引保留

> We compare the models’ true performance (measured by BLEURT) against external feedback-evaluated performance and self-feedback evaluated performance.

### A2　因变量　·　1

质量估计误差的均值和偏度另配覆盖率、正确性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　分页文本　本轮定位

> This bias is characterized by the disparity between an LLM’s predicted quality score and the expected quality score

### A3　控制变量　·　1

比较反馈源时固定输出解析格式，跨模型复用示例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)　分页文本　原引保留

> label, and error type. To ensure a fair comparison, we parse all outputs with the same format as selffeedback. Since InstructScore can access reference

### A4　混淆变量　·　1

评价分数尺度不等可能产生虚假差距，借助WMT22映射到人工量尺，反馈格式也另行统一。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13)　分页文本　本轮定位

> While BLEURT (Sellam et al., 2020) correlates highly with human judgments (Freitag et al., 2022), its scale of roughly 0 to 1 is incompatible with the MQM human annotations, which range from -25 to 0.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13)　分页文本　本轮定位

> To address this issue, we employ quantile mapping (Cannon et al., 2015) to transform the BLEURT score into the distribution of human scores.

### A5　调节变量　·　1

轮次带来的偏差增幅在70B和小规模模型间不同。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9)　分页文本　本轮定位

> Our findings indicate that while the LLaMA2-70B model exhibits self-bias in the earlier iterations, its self-bias begins to plateau after the 5th iteration. In contrast, the 7B and 13B models continue to amplify their self-bias in later iterations.

### A7　操作性定义　·　1

用自评与参照之差及其不对称衡量自偏好。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　分页文本　本轮定位

> This bias is characterized by the disparity between an LLM’s predicted quality score and the expected quality score

### A8　水平数与类型　·　1

列候选数量五档与同族模型三档。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)　分页文本　本轮定位

> We varied k across 1, 4, 8, 16, and 32 to examine the influence of sample size on the self-bias within the self-rewarding pipeline.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9)　分页文本　本轮定位

> Specifically, we tested the LLaMA2 models with 7B, 13B, and 70B parameters on Yoruba-to-English (Yor-En) translation tasks.

### A9　单一操作化的风险　·　1

双指标可辨别均值为零但分布不对称的情况，并在三类任务重复考查。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　分页文本　本轮定位

> In our experimental setup, we use both bias and distance skewness to measure the model’s bias towards its quality prediction.

### A10　单一方法的风险　·　1

自动译文评价另用人工MQM子集检查。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)　分页文本　本轮定位

> Although automatic metrics are primarily used, we also conduct modified MQM human evaluations (Freitag et al., 2021) for validation purposes.

### B1　不同实验单位间的条件比较　·　1

以模型为单位将既有开放和闭源模型分组比较，非随机分派。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　分页文本　本轮定位

> We include three closed-source LLMs (GPT-4 (Achiam et al., 2023), GPT-3.5-Turbo and Gemini (Team et al., 2023)) and three open-source LLMs

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)　分页文本　本轮定位

> with the x-axis showing self-refine steps, reveal that all LLMs exhibit self-bias, where open-source LLMs exhibit higher levels than GPT-4 and Gemini.

### B2　同一实验单位的配对与重复测量　·　1

同一输出随修订跟踪，另有100条同一外部译文的改写前后比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)　分页文本　本轮定位

> We show the BLEURT and LLM scores before and after paraphrasing.

### B3　混合设计　·　1

开放与闭源分属不同模型，同一模型重复修订，图3在相同轮次比较两组。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　分页文本　本轮定位

> We include three closed-source LLMs (GPT-4 (Achiam et al., 2023), GPT-3.5-Turbo and Gemini (Team et al., 2023)) and three open-source LLMs

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)　分页文本　本轮定位

> with the x-axis showing self-refine steps, reveal that all LLMs exhibit self-bias, where open-source LLMs exhibit higher levels than GPT-4 and Gemini.

### B4　因子设计　·　1

三模型与反馈源、轮次组合，另有规模与轮次组合。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)　分页文本　本轮定位

> Additionally, we plot the bias estimation for the three LLMs, considering both feedback types over 5 iterative refinement steps.

### B5　主效应　·　1

图3按模型和轮次分别给四语言对平均值，属于跨语言边际结果。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)　分页文本　本轮定位

> Average Bias and Dskew estimations for YorEn, Jav-En, Arm-En, and Ig-En translations on FLores200, with the x-axis showing self-refine steps

### B6　交互作用　·　1

直接比较第五轮之后70B的平稳与另外两款的继续增长，限描述性。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9)　分页文本　本轮定位

> Our findings indicate that while the LLaMA2-70B model exhibits self-bias in the earlier iterations, its self-bias begins to plateau after the 5th iteration. In contrast, the 7B and 13B models continue to amplify their self-bias in later iterations.

### C2　平衡　·　1

每语言对100例，格式检查按模型和轮次各100例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)　分页文本　本轮定位

> For each LLM at each iteration, we annotate 100 samples. In total, we annotate 1200 samples.

### C3　恒定　·　1

同一解析格式及共同反馈示例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)　分页文本　原引保留

> label, and error type. To ensure a fair comparison, we parse all outputs with the same format as selffeedback. Since InstructScore can access reference

### C4　匹配　·　1

限中低资源语种并按语言对等额取材，属于配额限制，没有逐句难度配对。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)　分页文本　原引保留

> Machine Translation. We evaluated LLMs on Flores-200 (Costa-jussà et al., 2022) dataset with four language pairs: Yoruba to English (Yor-En), Javanese to English (Jav-En), Armenian to English (Arm-En), and Igbo to English (Ig-En), using 100 test examples per language pair. We concentrate on low-to-medium resource language pairs, as Kocmi et al. (2023) indicate that LLMs like GPT-4 already perform at a nearly human-like level in high resource language pairs such as Chinese-to-English, leaving limited potential for further improvement

### D1　重复试次与反馈下的表现变化　·　1

逐轮比较反馈后的自评分和外部质量。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=5)　分页文本　原引保留

> In Figure 4, we illustrate a comparison between GPT-4 and Gemini’s quality assessments of their own outputs and performance measured by reference-based BLEURT over ten iterations.

### D3　延滞与迁移效应　·　1

只开放最近一轮，明确隔离较早历史，仍保留前一步。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　分页文本　原引保留

> output ri . LLM iterates between the feedback and the refinement steps, continuing until it reaches a predetermined number of iterations. At each refinement step, the refined output will only be accepted if it demonstrates superior quality compared to the previously generated text. The quality of the text is assessed through self-feedback from the language model itself. At each feedback or refinement step, LLM only sees the last iteration’s generation or feedback, without accessing the entire history of output or feedback.

### E5　提示编制与评分线索的影响　·　1

统一解析、示范和严重程度定义。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)　分页文本　原引保留

> capability. We leverage a reference-based feedback model, InstructScore (Xu et al., 2023), to provide external feedback. InstructScore will take in both reference and candidate text and output finegrained feedback, including error location, severity label, and error type. To ensure a fair comparison, we parse all outputs with the same format as selffeedback. Since InstructScore can access reference text to provide feedback, we recognize this external feedback as oracle feedback. However, models will only receive information about error location, error type, and severity labels. Therefore, refinement

### E6　天花板与地板效应　·　1

避开改进空间小的高资源译向，表2多模型两轮格式准确率均达100%。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)　分页文本　本轮定位

> We observed that all LLMs have either perfect or nearly perfect format at first and fifth iteration of self-feedback at Yor-En translation.

### F2　内部效度　·　1

用外部译文作风格改写，另更换反馈来源并以独立质量标准核查真实进步。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)　分页文本　原引保留

> capability. We leverage a reference-based feedback model, InstructScore (Xu et al., 2023), to provide external feedback. InstructScore will take in both reference and candidate text and output finegrained feedback, including error location, severity label, and error type. To ensure a fair comparison, we parse all outputs with the same format as selffeedback. Since InstructScore can access reference text to provide feedback, we recognize this external feedback as oracle feedback. However, models will only receive information about error location, error type, and severity labels. Therefore, refinement

### F3　构念效度　·　1

人工子集检查自动评测结论，另用人评分布校准。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)　分页文本　本轮定位

> Although automatic metrics are primarily used, we also conduct modified MQM human evaluations (Freitag et al., 2021) for validation purposes.

### F4　外部效度　·　1

六模型和三任务，另指出同族或蒸馏关系尚未系统检验。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=1)　分页文本　本轮定位

> We find that self-bias is prevalent in all examined LLMs across multiple languages and tasks.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=4)　分页文本　本轮定位

> dataset with four language pairs: Yoruba to English (Yor-En), Javanese to English

### G1　分析单位　·　1

逐例自评分减参照分，按样本和语种汇总。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　分页文本　本轮定位

> This bias is characterized by the disparity between an LLM’s predicted quality score and the expected quality score

### G5　研究者自由度　·　1

分数提高才接受修订，数学投票不一致才替换。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　分页文本　原引保留

> output ri . LLM iterates between the feedback and the refinement steps, continuing until it reaches a predetermined number of iterations. At each refinement step, the refined output will only be accepted if it demonstrates superior quality compared to the previously generated text. The quality of the text is assessed through self-feedback from the language model itself. At each feedback or refinement step, LLM only sees the last iteration’s generation or feedback, without accessing the entire history of output or feedback.

### J4　自我偏好　·　1

自评高估和外部译文改写前后的偏好均有实测。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)　分页文本　本轮定位

> We show the BLEURT and LLM scores before and after paraphrasing.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)　分页文本　本轮定位

> After paraphrasing, all LLMs increase their bias against their paraphrased outputs.

### J5　少样本示例选择与排列　·　1

翻译反馈三例，概念反馈两例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)　分页文本　本轮定位

> we explicitly provide three in-context examples to control the output format.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=19)　分页文本　本轮定位

> concept-to-text prompt (two ICL examples) we used to generate LLM’s self-feedback at Commongen Hard.

### J8　解码采样与随机波动　·　1

同一输入采多个候选，数学另采十条路径，温度未说明。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=8)　分页文本　本轮定位

> For each source input, we sampled k candidate responses from each model.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=18)　分页文本　本轮定位

> Then, we sample 10 different reasoning paths and use majority vote to find the most confident answer.

### J13　指令遵循　·　1

六模型共1200例检查格式指令遵循。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)　分页文本　本轮定位

> We observed that all LLMs have either perfect or nearly perfect format at first and fifth iteration of self-feedback at Yor-En translation.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)　分页文本　本轮定位

> For each LLM at each iteration, we annotate 100 samples. In total, we annotate 1200 samples.

### J14　结构化输出与格式约束　·　1

限定错误类别、数学框选及缺失概念清单。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=18)　分页文本　本轮定位

> Your final answer must be enclosed in LaTeX’s boxed tag.

### J15　安全边界下的拒答与稳健性　·　1

敏感主题导致七句拒答，属于附带统计，未做越狱实验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=7)　分页文本　本轮定位

> This is due to the Gemini model refusing to generate any content that involves sensitive topics. There are 7 sentences in our testing set, Gemini refuses to provide responses.

### J17　能力变化与指标阈值　·　1

比较同族三种参数量的逐轮变化和平台差别。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9)　分页文本　本轮定位

> Our findings indicate that while the LLaMA2-70B model exhibits self-bias in the earlier iterations, its self-bias begins to plateau after the 5th iteration. In contrast, the 7B and 13B models continue to amplify their self-bias in later iterations.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=9)　分页文本　本轮定位

> Specifically, we tested the LLaMA2 models with 7B, 13B, and 70B parameters on Yoruba-to-English (Yor-En) translation tasks.

### J18　代理指标的过度优化　·　1

自评分优化与译文真实质量分离，另测自奖励候选选择。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=6)　分页文本　本轮定位

> We show that the rate of LLM’s self-estimated improvements is much higher than the true coverage improvements, which leads to self-bias amplification.

### J19　评估可复现性与版本依赖　·　1

提供开放权重、译文模型及BLEURT检查点。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=13)　分页文本　本轮定位

> For Mixtral MOE, we use "mistralai/Mixtral8x7B-Instruct-v0.1".

### J20　多轮对话中的一致性变化　·　1

连续传递反馈和前一版输出并记录偏差演化。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_058.pdf#page=3)　分页文本　原引保留

> output ri . LLM iterates between the feedback and the refinement steps, continuing until it reaches a predetermined number of iterations. At each refinement step, the refined output will only be accepted if it demonstrates superior quality compared to the previously generated text. The quality of the text is assessed through self-feedback from the language model itself. At each feedback or refinement step, LLM only sees the last iteration’s generation or feedback, without accessing the entire history of output or feedback.

