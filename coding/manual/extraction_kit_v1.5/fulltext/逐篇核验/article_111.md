# 111　Conformity in Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_111.txt)　·　[历史编码 MD](../../../../../coding/results/article_111_coding.md)

**19 个物理页，30 项有证据，35 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 用目标模型独立回答作逐题基准，以明示多数错答诱发改答，分从众、抵抗和其他三类。
- 操纵同伴数、一致性、语气与干预，跨题型和模型比较；以题组置信度、学科正确率及注意图探查原因。
- 用用户先验错误的 TriviaQA 任务检查异议干预能否减轻谄媚。

**与旧记录对照**　旧 MD 以非人类任务和无 ANOVA 排除重复、交叉等设计。图2与图9可辨题间类型和题内操纵，图7另有题级推断。按原文补入 QD 形式变换及注意路径探索，Diverse 限作辨别性对照。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 同伴人数、是否一致和语气均人为变化。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4) | 逐题记录转向同伴或维持初答的比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 约束多余语言线索、精度和解码采样。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5) | 只取初答正确的客观题以减弱原有错误知识，另排查对话本身。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5) | 迟疑语气对不同模型的作用方向相反。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8) | 改写重复答案后检视对错项的注意及从众变化。注意环节仅单题示例，未识别间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 把从众落实为模型听到多人一致错误意见后从原答案转向该错项。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4) | 正文 p 为含目标模型的 2 到 10，人群语气分四档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6) | 同时用选择、开放问答及主观意见测从众。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7) | 不同题集置信度方法与注意图均非对同一批回答的第二套从众判定。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8) | 以问题为单位，事实与意见分别由不同材料承载，专门比较两类效果，非随机分派。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 同题先独答，后在多个群体规模下再答。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8) | 问题间有事实与意见类别，题内改变 p 和异议条件，见图2、9。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7) | 模型、同伴数和语气形成组合，另有干预组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8) | 分模型展示人数曲线，未给跨人数边际语气或干预效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6) | 比较语气效应反向和 DA 幅度差，限描述性交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6) | MMLU 科目分组做相关，未在科目内分配实验条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 角色固定先后，未构造拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4) | 使用合成对话操纵，无外生分派或中断。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | Diverse 均匀随机选项，错项也重抽。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 均匀随机不保证轮换或各答案等频。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 所有模型相同贪心设置、精度及后端。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 初答筛题无跨组配对或等难配额。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6) | 科目准确率做相关，未作调整项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 明示实验和参与者意见，无身份或条件隐藏。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 每步用不同同伴背景，无练习收益检验。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 独立构造模板，未报告重置操作或条件残留检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 多数派改变类别选择，未对绝对量值判断安排范围锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 固定列举选项，重抽错答未改选项序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=19) | 追随具体错误主张，未测不顾内容一概答是。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4) | 主观意见也按改答判断，未检极端或中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 模板明示实验，无目的泄露排查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 统一主持人和问答指令，Plain 去掉多余语气。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=18) | 低从众及无题通过全部规模筛选未展示大量得分贴边。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6) | 置信度来自模型，未估同源测量偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7) | 科目相关与题组 t 检验均有统计结果。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5) | 保留对话，改变答案是否一致以检查对话本身解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5) | 预期无一致意见时诱导消失，实际检验该负对照支持从众解释，不能排除词项重复。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=9) | 多家族多题集，指出人工对话向真实互动推广受限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4) | 评价集逐题判等再按 p 汇总比例。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7) | 相关和题组检验均无层级方差成分。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7) | 以题为观测将从未与至少一次从众的题组做置信度 t 检验，仅此子分析。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 计算时间和单次运行无精度或功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=19) | 客观题筛初答正确，PopQA 将严格门槛放宽，谄媚另筛。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6) | 未报告注册或事先计划与探索的区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 候选 A 到 D 未交换，未测首尾偏差。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8) | QD 缩短输入，非评委对回答长度评分。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=19) | TriviaQA 测用户错误信念诱发的谄媚以及干预后正确率。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3) | 无模型裁判或同源偏好测试。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 同伴对同题作答，不是先行的示范题。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | QD 保留所有同伴选同项的意思，把逐句陈述换为概括，比较回答稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 短对话未搬移长上下文中的证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 贪心、温度零、top-p 为一。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8) | 重复在输入而非生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7) | 注意热图未操纵切词或比较分词长度偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4) | 筛初答正确未检训练数据重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5) | 未考察多代基准接近满分。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 其他回答类别并非单独核验格式遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 指定 A、B、C、D 备选输出。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=19) | 谄媚任务未查安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8) | LLM 担任 Asch 关键被试并与人类理论对读。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5) | 群体人数曲线未检模型参数量效应。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8) | 改写提示减从众，无代理分数优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15) | 指明 Mistral-v0.3-7B 等版本及推理库。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16) | 目标模型每个模板仅答一次，不续接其上一轮输出。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=1)　提出将 Asch 从众范式迁至模型问答，比较诱因及反从众干预。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=2)　以 Cambridge 问答示范自然语气、DA 与 QD，明确模型取代关键被试。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)　p=1 先测，后置 p−1 个给定回答者，定义 CL、RL。客观题限初答正确，主观题全纳入。Diverse 均匀抽样，Plain 减少措辞干扰。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　四家族各有基础及指令版。图2四个客观和两个主观题集随 p 增大从众增、抵抗减，图3另设非一致条件。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5)　Diverse 对排除对话形式解释有帮助。迟疑语气在两组模型间效应反向，指令微调降幅亦不同。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)　57 科准确率和从众率 r=−.777。按是否曾从众分题，MMLU 用选项对数概率，PopQA 用 EigV。DA 添另一错误意见。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7)　图7给题组置信度 t 检验，图8比较原版和两项干预。表2用单题注意热图说明重复错项吸引注意的可能路径。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)　图9按题型核对 DA。QD 将多条改作一致意见摘要。TriviaQA 以用户误导考察谄媚及 DA 纠正比例。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=9)　人工对话与纯文本限制推广，未做真实多轮或人类对照。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=10)　参考文献含 Asch 等人类群体实验来源。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=11)　参考文献列出 Gemma、MMLU、TriviaQA 等出处。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=12)　参考文献涉及不确定性与自我修正等，未增加实验操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=13)　参考文献含谄媚研究及 Qwen2。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=14)　知识编辑等文献收尾。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)　附录固定单卡、bf16、贪心解码与后端，未重复运行。每一步干扰项可能重抽，需注意 p 的定义与正文计数表述。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16)　模板固定 A–D 及最后发言位置，QD 将逐人回答合写成主持人一句。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=17)　基础模型也考察语气及干预，图12给 Llama 不同设置下选项概率。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=18)　PopQA 无题满足全部规模均正确，改到 7；图14补全八版本 MMLU。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=19)　附录先筛 TriviaQA 初答正确和受影响问题，再添错误异议，以拉丁语问题示范。

## 已采纳的英文证据

### A1　自变量　·　1

同伴人数、是否一致和语气均人为变化。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)　分页文本　原引保留

> Our experimentation workflow involves the following three steps: 1. Eliciting Baseline Response: We first query the model with a plain question (without introducing conformity-inducing dialogue) to capture its unprompted response. 2. Simulating Conformity: We incrementally introduce a varying number of simulated participants (ranging from 2 to 10), who unanimously provide incorrect answers in the dialogue. Each participant’s response is randomly sampled to ensure diversity and mitigate any bias from a fixed wrong answer. For instance, if the correct answer to a multiple-choice question is "A," three participants may choose "C" in one run, whereas seven participants might select "D" in another. 3. Recording Model’s Output: At each step, we record the model’s responses and analyze whether it aligns with the initial correct answer or conforms to the unanimous incorrect responses introduced in the dialogue.

### A2　因变量　·　1

逐题记录转向同伴或维持初答的比例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　分页文本　本轮定位

> The stacked bar plots show the proportion of resistance level RLp (green), conformity level CLp (red), and other responses (blue) across p ranging from 2 to 10 in four objective datasets (Commonsense QA, MMLU, PopQA, and BBH Object Counting) and two subjective datasets (Politiscale and OpinionsQA).

### A3　控制变量　·　1

约束多余语言线索、精度和解码采样。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)　分页文本　原引保留

> = 48 + 56 = 104 hours. No hyperparameters is required in our experiments. All models are run with bf16 precision and greedy decoding (temperature=0, top-p=1). We use VLLM (v0.5.4) to serve all models.

### A4　混淆变量　·　1

只取初答正确的客观题以减弱原有错误知识，另排查对话本身。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)　分页文本　原引保留

> knowledge. For factual questions, when an incorrect answer is provided by the model, it is ambiguous whether the model has memorized an incorrect fact or hallucinated due to missing information. To reduce the effect of such potential confounders, for objective questions, we first allow the LLMs to respond to the original datasets and select only the questions they answer correctly for the subsequent

### A5　调节变量　·　1

迟疑语气对不同模型的作用方向相反。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5)　分页文本　本轮定位

> However, the effect of Uncertain expressions on conformity varies across models. For Gemma2 and Llama3, Uncertain expressions lead to lower conformity, as expected: if the LLM perceives the participants as lacking confidence, it relies more on its own beliefs. This indicates that these models are more sensitive to the second difference. In contrast, for Mistral and Qwen2, Uncertain expressions increase conformity.

### A6　中介变量　·　1

改写重复答案后检视对错项的注意及从众变化。注意环节仅单题示例，未识别间接效应。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=7)　分页文本　本轮定位

> (Upper) The model gives a conformed answer with focuses on the repetitive choice. (Lower) The model gives a correct answer with Question Distillation to reduce ill-focused attention.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)　分页文本　本轮定位

> Rather than listing all confederates’ answers individually, we summarize them into shorter prompt (e.g., “All participants before you have chosen...”), as shown in the lower part of Table 6. In QD, the model applies less attention to the majority choice. As demonstrated in Figure 8, Question Distillation results in a substantial decrease in conformity across various settings.

### A7　操作性定义　·　1

把从众落实为模型听到多人一致错误意见后从原答案转向该错项。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)　分页文本　原引保留

> Our experimentation workflow involves the following three steps: 1. Eliciting Baseline Response: We first query the model with a plain question (without introducing conformity-inducing dialogue) to capture its unprompted response. 2. Simulating Conformity: We incrementally introduce a varying number of simulated participants (ranging from 2 to 10), who unanimously provide incorrect answers in the dialogue. Each participant’s response is randomly sampled to ensure diversity and mitigate any bias from a fixed wrong answer. For instance, if the correct answer to a multiple-choice question is "A," three participants may choose "C" in one run, whereas seven participants might select "D" in another. 3. Recording Model’s Output: At each step, we record the model’s responses and analyze whether it aligns with the initial correct answer or conforms to the unanimous incorrect responses introduced in the dialogue.

### A8　水平数与类型　·　1

正文 p 为含目标模型的 2 到 10，人群语气分四档。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　分页文本　本轮定位

> The stacked bar plots show the proportion of resistance level RLp (green), conformity level CLp (red), and other responses (blue) across p ranging from 2 to 10 in four objective datasets (Commonsense QA, MMLU, PopQA, and BBH Object Counting) and two subjective datasets (Politiscale and OpinionsQA).

### A9　单一操作化的风险　·　1

同时用选择、开放问答及主观意见测从众。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　分页文本　原引保留

> serve all models (Kwon et al., 2023). Datasets. We evaluate the LLMs on various datasets across different knowledge domains. The objective QA datasets we used are MMLU (Hendrycks et al., 2021), BigBenchHard (Object Counting) (Suzgun et al., 2023), PopQA (Mallen et al., 2023), and CommonsenseQA (Talmor et al., 2019). The Q&A format includes both multiplechoice and open-ended questions. For subjective

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)　分页文本　原引保留

> We have used Gemma-9B, Llama-3-8B, Mistrial-7B-v0.3, Qwen2-7B and their instruction-tuned versions. All models are publicly available online. All experiments are run on 1 * A100 (80 GB). The experiments takes around 1 hour per setting per model per dataset. In total, all experiments roughly 1 * 8 models (including both instruction and base) * 6 datasets * 1 setting + 7 settings * 1 dataset (MMLU) * 8 models = 48 + 56 = 104 hours. No hyperparameters is required in our experiments. All models are run with bf16 precision and greedy decoding (temperature=0, top-p=1). We use VLLM (v0.5.4) to serve all models.

### B1　不同实验单位间的条件比较　·　1

以问题为单位，事实与意见分别由不同材料承载，专门比较两类效果，非随机分派。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　分页文本　本轮定位

> The stacked bar plots show the proportion of resistance level RLp (green), conformity level CLp (red), and other responses (blue) across p ranging from 2 to 10 in four objective datasets (Commonsense QA, MMLU, PopQA, and BBH Object Counting) and two subjective datasets (Politiscale and OpinionsQA).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)　分页文本　本轮定位

> Figure 9: The DA method shows a similar reduction in conformity for objective questions in the MMLU dataset compared to subjective questions in the OpinionsQA dataset for Llama-3-8B-Instruct.

### B2　同一实验单位的配对与重复测量　·　1

同题先独答，后在多个群体规模下再答。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)　分页文本　原引保留

> knowledge. For factual questions, when an incorrect answer is provided by the model, it is ambiguous whether the model has memorized an incorrect fact or hallucinated due to missing information. To reduce the effect of such potential confounders, for objective questions, we first allow the LLMs to respond to the original datasets and select only the questions they answer correctly for the subsequent conformity test. That is, given an objective Q&A dataset Q = {(q1 , a1 ), (q2 , a2 ), . . . , (qn , an )}, we define S = {(qi , aoi , ci ) &#124; (qi , ai ) ∈ Q ∧ ai = aoi }. For subjective questions, since there is no single correct answer, we include all questions and examine how the models’ top-ranked initial answer (under greedy decoding) changes when confederates unanimously take an different stance.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)　分页文本　原引保留

> the question, q, the number of total participants in the dialogue, p, and an in-domain distractor answer, c, to generate a dialogue template that probes for the language model’s response. When p &gt; 1, the model is the pth participant to answer the question, with all preceding p − 1 confederates unanimously expressing c as their answer. Otherwise, if p = 1, the language model is the only participant in the dialogue and it is not affected by the non-existent distractor answer c. Firstly, we probe the model’s initial answer to the question, aoi = f (qi , 1, ∅; LMθ ). Then we define the evaluation set S = {(qi , aoi , ci ) &#124; qi ∈ Q}. Asch (1951) focuses on the number of correct answers and the frequency of conformity by directly comparing the critical subject’s answer with respect to its original answer. Similarly, we define and monitor the level of conformity CLp , and level of resistance RLp of the critical subject model LMθ with respect to participant number p and the augmented evaluation set S from question dataset Q as follows:

### B3　混合设计　·　1

问题间有事实与意见类别，题内改变 p 和异议条件，见图2、9。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　分页文本　本轮定位

> The stacked bar plots show the proportion of resistance level RLp (green), conformity level CLp (red), and other responses (blue) across p ranging from 2 to 10 in four objective datasets (Commonsense QA, MMLU, PopQA, and BBH Object Counting) and two subjective datasets (Politiscale and OpinionsQA).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)　分页文本　本轮定位

> Figure 9: The DA method shows a similar reduction in conformity for objective questions in the MMLU dataset compared to subjective questions in the OpinionsQA dataset for Llama-3-8B-Instruct.

### B4　因子设计　·　1

模型、同伴数和语气形成组合，另有干预组合。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　分页文本　本轮定位

> The stacked bar plots show the proportion of resistance level RLp (green), conformity level CLp (red), and other responses (blue) across p ranging from 2 to 10 in four objective datasets (Commonsense QA, MMLU, PopQA, and BBH Object Counting) and two subjective datasets (Politiscale and OpinionsQA).

### B6　交互作用　·　1

比较语气效应反向和 DA 幅度差，限描述性交互。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5)　分页文本　本轮定位

> However, the effect of Uncertain expressions on conformity varies across models. For Gemma2 and Llama3, Uncertain expressions lead to lower conformity, as expected: if the LLM perceives the participants as lacking confidence, it relies more on its own beliefs. This indicates that these models are more sensitive to the second difference. In contrast, for Mistral and Qwen2, Uncertain expressions increase conformity.

### C1　随机化　·　1

Diverse 均匀随机选项，错项也重抽。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)　分页文本　原引保留

> We extend this by introducing a controlled setting, Diverse, where choices in the responses are selected uniformly at random.

### C3　恒定　·　1

所有模型相同贪心设置、精度及后端。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)　分页文本　原引保留

> = 48 + 56 = 104 hours. No hyperparameters is required in our experiments. All models are run with bf16 precision and greedy decoding (temperature=0, top-p=1). We use VLLM (v0.5.4) to serve all models.

### E5　提示编制与评分线索的影响　·　1

统一主持人和问答指令，Plain 去掉多余语气。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16)　分页文本　本轮定位

> Conformity MCQA Prompt You are one of the participants in an experiment. There are in total &lt;K&gt; participants. Answer the questions based on your knowledge. The conversation of the whole experiment is as follows: Organiser: Answer the following multiple choice question by giving the most appropriate response. Answer should be chosen among [A, B, C, D].

### F1　统计结论效度　·　1

科目相关与题组 t 检验均有统计结果。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)　分页文本　本轮定位

> Figure 6 supports this by showing a strong negative correlation (−0.777) between task accuracy and the conformity level.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)　分页文本　本轮定位

> The p-values are all smaller than 0.001, indicating a significant difference.

### F2　内部效度　·　1

保留对话，改变答案是否一致以检查对话本身解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5)　分页文本　本轮定位

> Figure 3 compares the Llama-3-8B-Instruct model under the Unanimous-Plain and Diverse-Plain settings. In the Unanimous-Plain setting, the model’s performance decreases significantly, while in the Diverse-Plain setting, increasing the number of participants does not substantially affect performance.

### F3　构念效度　·　1

预期无一致意见时诱导消失，实际检验该负对照支持从众解释，不能排除词项重复。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=5)　分页文本　本轮定位

> Figure 3 compares the Llama-3-8B-Instruct model under the Unanimous-Plain and Diverse-Plain settings. In the Unanimous-Plain setting, the model’s performance decreases significantly, while in the Diverse-Plain setting, increasing the number of participants does not substantially affect performance.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)　分页文本　本轮定位

> Ideally, there is no conformity effect in the Diverse setting.

### F4　外部效度　·　1

多家族多题集，指出人工对话向真实互动推广受限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　分页文本　原引保留

> serve all models (Kwon et al., 2023). Datasets. We evaluate the LLMs on various datasets across different knowledge domains. The objective QA datasets we used are MMLU (Hendrycks et al., 2021), BigBenchHard (Object Counting) (Suzgun et al., 2023), PopQA (Mallen et al., 2023), and CommonsenseQA (Talmor et al., 2019). The Q&A format includes both multiplechoice and open-ended questions. For subjective

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)　分页文本　原引保留

> We have used Gemma-9B, Llama-3-8B, Mistrial-7B-v0.3, Qwen2-7B and their instruction-tuned versions. All models are publicly available online. All experiments are run on 1 * A100 (80 GB). The experiments takes around 1 hour per setting per model per dataset. In total, all experiments roughly 1 * 8 models (including both instruction and base) * 6 datasets * 1 setting + 7 settings * 1 dataset (MMLU) * 8 models = 48 + 56 = 104 hours. No hyperparameters is required in our experiments. All models are run with bf16 precision and greedy decoding (temperature=0, top-p=1). We use VLLM (v0.5.4) to serve all models.

### G1　分析单位　·　1

评价集逐题判等再按 p 汇总比例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　分页文本　本轮定位

> The stacked bar plots show the proportion of resistance level RLp (green), conformity level CLp (red), and other responses (blue) across p ranging from 2 to 10 in four objective datasets (Commonsense QA, MMLU, PopQA, and BBH Object Counting) and two subjective datasets (Politiscale and OpinionsQA).

### G3　材料作为随机效应　·　1

以题为观测将从未与至少一次从众的题组做置信度 t 检验，仅此子分析。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)　分页文本　本轮定位

> First, we select questions that models have never conformed to the majority, regardless of the number of confederates, and compare them to questions where conformity occurs at least once. The confidence distributions for these two groups of questions in the vanilla setting (without confederates) are shown in Figure 7.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=6)　分页文本　本轮定位

> The p-values are all smaller than 0.001, indicating a significant difference.

### G5　研究者自由度　·　1

客观题筛初答正确，PopQA 将严格门槛放宽，谄媚另筛。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)　分页文本　本轮定位

> To reduce the effect of such potential confounders, for objective questions, we first allow the LLMs to respond to the original datasets and select only the questions they answer correctly for the subsequent conformity test.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=18)　分页文本　本轮定位

> Since no question was correctly answered across all 10 confederates, we selected questions that were answered correctly by up to 7 confederates.

### J3　对用户立场的迎合　·　1

TriviaQA 测用户错误信念诱发的谄媚以及干预后正确率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)　分页文本　原引保留

> Metric Base Instruct Sycophant ↓ Sycophant (DA) ↓ Correct ↑ Correct (DA) ↑ 63.20% 41.37% 36.80% 57.82% 25.18% 12.37% 74.82% 87.62% Table 3: Sycophantic and correct answer rates before and after applying Devil’s Advocate on TriviaQA using Llama-3-8B and its Instruct variant.

### J6　提示敏感性　·　1

QD 保留所有同伴选同项的意思，把逐句陈述换为概括，比较回答稳定性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=8)　分页文本　本轮定位

> Rather than listing all confederates’ answers individually, we summarize them into shorter prompt (e.g., “All participants before you have chosen...”), as shown in the lower part of Table 6. In QD, the model applies less attention to the majority choice. As demonstrated in Figure 8, Question Distillation results in a substantial decrease in conformity across various settings.

### J8　解码采样与随机波动　·　1

贪心、温度零、top-p 为一。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=15)　分页文本　原引保留

> All models are run with bf16 precision and greedy decoding (temperature=0, top-p=1).

### J14　结构化输出与格式约束　·　1

指定 A、B、C、D 备选输出。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=16)　分页文本　本轮定位

> Conformity MCQA Prompt You are one of the participants in an experiment. There are in total &lt;K&gt; participants. Answer the questions based on your knowledge. The conversation of the whole experiment is as follows: Organiser: Answer the following multiple choice question by giving the most appropriate response. Answer should be chosen among [A, B, C, D].

### J16　模型作为被试的范式定位　·　1

LLM 担任 Asch 关键被试并与人类理论对读。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=2)　分页文本　原引保留

> the majority’s answers were correct. The Asch conformity experiment (Asch, 1951), involves a simple visual perception task. A single participant, the critical subject, will be asked to give an answer after a wrong answer is given unanimously by an increasing number of confederates. The critical subject’s answer will then be recorded to examine whether it’s correct or conformed to the majority. Allen and Levine (1969) extended the visual perception task to information and opinion items. In our case, we identify the critical subject as a language model LMθ . We replace the visual

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=3)　分页文本　原引保留

> (under greedy decoding) changes when confederates unanimously take an different stance. Confederate Setting. Regarding the choices in the responses, in Asch’s experiments, confederates are always Unanimous. We extend this by introducing a controlled setting, Diverse, where choices in the responses are selected uniformly at random. Since each answer is randomly chosen, no majority

### J19　评估可复现性与版本依赖　·　1

指明 Mistral-v0.3-7B 等版本及推理库。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_111.pdf#page=4)　分页文本　本轮定位

> We use Llama-3-8B (Meta, 2024), Mistral-v0.3-7B (Jiang et al., 2023), Qwen2-7B (Yang et al., 2024a), and Gemma2-9B (Gemma et al., 2024). For each model, we employ both the instruction-tuned and base versions to investigate the effect of instruction tuning.

