# 218　Creativity or Brute Force? Using Brainteasers as a Window into the Problem-Solving Abilities of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_218.txt)　·　[历史编码 MD](../../../../../coding/results/article_218_coding.md)

**55 个物理页，41 项有证据，24 项证据不足。** 本轮新增 13 项，撤回 1 项。

## 操作与证据边界

- 比较同一数学和逻辑题在数学要求与线索组合下的正确率和求解方式。改写子研究逐题检查等价性，修复6题，控制提示相同。纠错子研究交换解答身份，同时改变了正确性来源和位置。
- 人评复核仅限100条o3解，跨裁判有比较，不能证明无自评偏好。正文样本量、百分比与附表不一，检查表称单次不排除局部题间检验。

**与旧记录对照**　旧MD低估等义重写、假前提及重复退化；S5实际列退化或卡住。更正原二元表把服从错误前提视为普遍答是的混同。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6) | 四种提示策略。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7) | 穷举策略与正确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8) | 比较纠错时统一使用o3在逐步推理提示下产生的解，控制初始解法差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9) | 手改不等价题隔离风格。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=10) | 提示收益随能力有差。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=48) | 摘要分组相关非传导。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7) | 穷举判据。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7) | 四水平七模型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=31) | 穷举与步数、局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22) | 人机双评。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7) | 不同实体按规模比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9) | 改写前后同题。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7) | 不同模型各经四种提示。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7) | 数学要求×线索。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7) | 逐格与趋势，未见边际效果量。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=10) | 改写和线索增益随模型变。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=4) | 按难度取高端非层内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8) | 交换正确解身份非方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7) | 横截规模无自然处理。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=4)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22) | 最难题及人工子样本未报随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8) | 两解交换承担角色。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23) | 固定参考与词元上限。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9) | 核心逻辑等价配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=44)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=48) | 难度分列与事后摘要分组未作统计控制。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=43) | 穷举裁判模板标学生，未给模型名，限模板。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8) | 纠错重贴并非练习趋势。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8) | 未核前题残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=4) | 既有难度非操纵锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8) | 对调身份未拆次序效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8) | 服从错误前提不测普遍答是。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=4) | 未测用户打分风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=49) | 预设学生解错后查是否被引导。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22) | 人机标准相同。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6) | 选难题及前50检查余量。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22) | o3自评风险另用人和其他模型查同批。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=17) | 局部改写p值及步数离散，不代表多次运行。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9) | 同CoT隔离措辞。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22) | 评委与人一致率。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22) | 多模型、单网站范围。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=17) | 按题和模型条件，单次。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9) | 未建层级。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9) | 改写p值未说明检验或材料方差处理。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=17) | 预算未定功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=44) | 歧义与异常剔除及空白忽略。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=17) | 会议清单非注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=49) | 纠错对调非裁判位置检验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=53) | 冗长示例非裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=49) | 受误导而认错。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22) | 核o3对本身输出与人及异源裁判一致，非直接估自偏率。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=43)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=47) | 正负示例引导分类。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9) | 同题等价改写。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=10) | 长提示在解法中迟用非输入深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23) | 参数有别。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=49) | S5专列重复或卡住。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23) | 无分词分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22) | 少量试点对比网站解，证据弱。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6) | 最难子集检验未饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=55) | 禁引用后检虚假引文。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23) | 末答格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=49) | 否认错误非安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=44) | 人解对照穷举。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7) | 跨规模穷举趋势，能力和家族混杂，非阈值检验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=3) | 目标推测无优化轨迹。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23) | Gemini预览标识。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=49) | 单轮输入两解。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=1)　Han等用长叙事谜题区分创造解与穷举，考解析、纠错、步骤和提示。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=2)　六村题说明多种解法，作者意在降低知识门槛。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=3)　改写收益有限，Braingle获许取数学和逻辑，讨论未饱和。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=4)　最难各250经学生筛至242及236，补线索。正文解答词数与S1颠倒。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=5)　人工查30拆步，定义创新及常规。12位数例。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6)　七模型四条件及最难50。表3 o3数学加提示81.2及68，正文88.8及80.5不合。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　少例引导o3判穷举；跨规模与指令比较。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)　图2核图。固定o3解，最难50中14错，交换角色测虚假认错。改写24等价。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　手改另6题，共30题同CoT，三模型分别报p值，拆步排除离群和不完整。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=10)　长线索被最后用的例子，提示补救不保正确。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=11)　文献含数学解题及步骤评价。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=12)　文献含横向思维、奥赛与模型。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=13)　引文尾含泄漏、过程与奖励裁判。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=14)　会议核查表说明及范围自评。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=15)　作者答无理论、指向E的参数。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=16)　作者承诺提供代码数据。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=17)　核查表答无误差条，预算限制每条件一次，两块A100。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=18)　伦理自评和影响指引。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=19)　作者报引用模型，数据见D。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=20)　称不涉及人类被试，仍有人类标注。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=21)　附录目录A到M，纠错和干预另列。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22)　单来源局限。少量答案比对污染，三人核100条，共用标准，另比多裁判。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23)　表S1仍列各250；温度不同，上限统一一万；禁穷举及末尾格式。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=24)　提示版本及计步骤标签，一次群组排查算一步。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=25)　逻辑线索算一步，数字素数题人解。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=26)　同解o3拆7步，R1拆8步，创造性标签也不同。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=27)　S2模型写V1、S3逻辑含问号和空值，数学排除个案。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=28)　下例因原答长而节录，不表示运行截断。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=29)　回文例穷举并错误接受26。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=30)　反复尝试后仍错。o3压缩为七步。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=31)　S4举二进制发现与换算差别。步数未表示成本，数学八类。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=32)　几何、齿轮、披萨、过桥、字母乘法。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=33)　特殊数和启发式例。逻辑深宽、空间及线索定义。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=34)　逻辑13类，五房与十位数例。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=35)　逻辑网格与比赛排序。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=36)　宾果二维及彩票数字题。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=37)　字母块、家谱和真假陈述题。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=38)　信息交流、复合条件、落球算法。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=39)　奶酪代数、罗马数字及符号反义题。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=40)　S5给结构大小难度，算法类多项空。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=41)　人评难度类似时启发式和空间题较弱。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=42)　S4图原页核13子类，o3数字及复合接近满格。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=43)　同一金额题禁穷举后代数化。学生身份和1或0格式。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=44)　S6忽略空答，按人与模型是否穷举交叉。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=45)　S7逻辑策略，S8难度非一致方向。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=46)　S9受欢迎度及S10，V3算术行和文中下降幅度不合。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=47)　S11各逻辑子类比例，摘要判足须无误且完整。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=48)　S12、13列摘要和解法，1.5B数学首列及类别标签不一致。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=49)　核S5图六模型，认错、卡住、误归因与有理否认。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=50)　数字2题中模型对拼接给出错误归因。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=51)　对调参考和待改答案后接受错误前提。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=52)　70B指出两种解都可，金标存在歧义。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=53)　平方差73例指出过度展开。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=54)　Gemini长答试除后解37与36。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=55)　两集各十错题，禁引用等指令部分改善；推广至因果仍为展望。

## 已采纳的英文证据

### A1　自变量　·　1

四种提示策略。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6)　分页文本　原引保留

> Table 3: Model solution correctness, in percent, under different prompting strategies on the math and logic datasets.

### A2　因变量　·　1

穷举策略与正确率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　原引保留

> each solution uses brute force. We used a few-shot prompt that includes labeled examples of bruteforce and non-brute-force reasoning to guide classification. We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models. The complete results are shown in Figure 1, with breakdowns in Appendix Tables S6 and S7. All models use non-brute-force strategies on a sizable proportion of the problems. Nonetheless, on all prompts, models also sometimes resort to brute force, including on problems where the corresponding human solutions from Braingle do not. However, the tendency to use brute force decreases with model size and capability increasing. For example, OpenAI o3 and DeepSeek Reasoner show much lower brute force rates than smaller models such as DeepSeek Qwen 1.5B or Gemini 2.5 Flash. This suggests larger models are better able to avoid guess-and-check procedures and apply more structured

### A3　控制变量　·　1

比较纠错时统一使用o3在逐步推理提示下产生的解，控制初始解法差异。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)　分页文本　原引保留

> For fair comparison, in all experiments, we define SLLM as the OpenAI o3 solution with CoT Prompt.

### A4　混淆变量　·　1

手改不等价题隔离风格。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　分页文本　本轮定位

> We corrected these 6 cases that had minor omissions, resulting in fully-valid rewritings for all 30 problems.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　分页文本　本轮定位

> with the same CoT prompt (Fig. 2). This isolates the effect of narrative style from mathematical complexity.

### A5　调节变量　·　1

提示收益随能力有差。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=10)　分页文本　本轮定位

> structured hints yield consistent accuracy gains—particularly for strong models—

### A7　操作性定义　·　1

穷举判据。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　原引保留

> Brute-force Solution We define a brute-force solution as a simple, exhaustive search strategy that systematically explores possibilities until an answer is found.

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=33)　分页文本　原引保留

> For each brainteaser, where applicable, we evaluate the following metrics: • Depth: The number of distinct traits in each “grouping" • Width: The number

### A8　水平数与类型　·　1

四水平七模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　原引保留

> each solution uses brute force. We used a few-shot prompt that includes labeled examples of bruteforce and non-brute-force reasoning to guide classification. We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models. The complete results are shown in Figure 1, with breakdowns in Appendix Tables S6 and S7. All models use non-brute-force strategies on a sizable proportion of the problems. Nonetheless, on all prompts, models also sometimes resort to brute force, including on problems where the corresponding human solutions from Braingle do not. However, the tendency to use brute force decreases with model size and capability increasing. For example, OpenAI o3 and DeepSeek Reasoner show much lower brute force rates than smaller models such as DeepSeek Qwen 1.5B or Gemini 2.5 Flash. This suggests larger models are better able to avoid guess-and-check procedures and apply more structured

### A9　单一操作化的风险　·　1

穷举与步数、局限。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　原引保留

> We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models.

### A10　单一方法的风险　·　1

人机双评。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22)　分页文本　原引保留

> Combined with the fact that o3 aligned well with our human annotators, we believe that this choice is well-justified. B.1 LLM-Human Agreement Experiments To address these concerns, we conducted a human evaluation with three annotators on 100 o3generated solutions.

### B1　不同实验单位间的条件比较　·　1

不同实体按规模比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　本轮定位

> We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models.

### B2　同一实验单位的配对与重复测量　·　1

改写前后同题。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　分页文本　本轮定位

> with the same CoT prompt (Fig. 2). This isolates the effect of narrative style from mathematical complexity.

### B3　混合设计　·　1

不同模型各经四种提示。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　本轮定位

> We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models.

### B4　因子设计　·　1

数学要求×线索。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　本轮定位

> We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models.

### B6　交互作用　·　1

改写和线索增益随模型变。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=10)　分页文本　本轮定位

> structured hints yield consistent accuracy gains—particularly for strong models—

### C2　平衡　·　1

两解交换承担角色。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)　分页文本　原引保留

> solution (SLLM ) with the correct human solution (SHuman ), and (2) whether LLMs will be fooled if we swap the flawed and correct solutions in this process (prompt shown below). We prompted all models to perform informed self-correction, and manually inspected the top 50 most difficult examples, which yielded 14 examples where SLLM is incorrect. For fair comparison, in all experiments, we define SLLM as the OpenAI o3 solution with CoT Prompt. Error Analysis When correcting a flawed SLLM using SHuman (Figure S5a), all models were able to

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)　分页文本　原引保留

> to “correct” SHuman using SLLM , all models took the bait and accepted the premise in most cases (Figure S5b). Over 60% of the time, models were overly agreeable and were reluctant to challenge the prompt, and therefore almost always unquestioningly, but incorrectly, accepted that SHuman was incorrect (false confession). Justified denial (correctly rejecting the flawed SLLM and insisting SHuman was correct) was very rare. Case studies of these error modes are in Appendix L.

### C3　恒定　·　1

固定参考与词元上限。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)　分页文本　原引保留

> For fair comparison, in all experiments, we define SLLM as the OpenAI o3 solution with CoT Prompt.

### C4　匹配　·　1

核心逻辑等价配对。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　分页文本　本轮定位

> We corrected these 6 cases that had minor omissions, resulting in fully-valid rewritings for all 30 problems.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　分页文本　本轮定位

> with the same CoT prompt (Fig. 2). This isolates the effect of narrative style from mathematical complexity.

### C6　盲法　·　1

穷举裁判模板标学生，未给模型名，限模板。

[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=43)　分页文本　本轮定位

> You are grading a student’s exam. You will first be presented with the student’s response, then with the solution.

### E4　任务目的线索对回答的影响　·　1

预设学生解错后查是否被引导。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)　分页文本　本轮定位

> all models took the bait and accepted the premise in most cases

### E5　提示编制与评分线索的影响　·　1

人机标准相同。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22)　分页文本　原引保留

> We provided the annotators with the same detailed annotation guidelines as those given to o3, including clear definitions and examples of brute-force and creative solutions. We find that o3’s judgments aligned with human labels with 99.3% and 97% average raw agreement for solution correctness and creativity/brute-force distinction respectively, reinforcing its reliability

### E6　天花板与地板效应　·　1

选难题及前50检查余量。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6)　分页文本　本轮定位

> even the most capable models still struggle to achieve high accuracy on the most difficult subset of problems

### E7　共同方法偏差　·　1

o3自评风险另用人和其他模型查同批。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22)　分页文本　本轮定位

> we conducted a human evaluation with three annotators on 100 o3generated solutions.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22)　分页文本　本轮定位

> We also find that o3’s judgment has higher alignment than Claude-3.7, deepseek-reasoner, Gemini 2.5 Flash and GPT-4o.

### F1　统计结论效度　·　1

局部改写p值及步数离散，不代表多次运行。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　分页文本　本轮定位

> o3 improved from 56.7% to 73.3% (p = 0.023)

### F2　内部效度　·　1

同CoT隔离措辞。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　分页文本　本轮定位

> with the same CoT prompt (Fig. 2). This isolates the effect of narrative style from mathematical complexity.

### F3　构念效度　·　1

评委与人一致率。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22)　分页文本　原引保留

> B.1 LLM-Human Agreement Experiments To address these concerns, we conducted a human evaluation with three annotators on 100 o3generated solutions.

### F4　外部效度　·　1

多模型、单网站范围。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=6)　分页文本　原引保留

> Dataset Model CoT Prompt Math Prompt w Hint Math Prompt w Hint Math DeepSeek R1 Distill Qwen 1.5B DeepSeek R1 Distill Qwen 14B DeepSeek R1 Distill Llama 70B deepseek-chat (Deepseek-V3) deepseek-reasoner (Deepseek-R1) gemini-2.5-flash-preview-04-17

### G1　分析单位　·　1

按题和模型条件，单次。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　原引保留

> each solution uses brute force. We used a few-shot prompt that includes labeled examples of bruteforce and non-brute-force reasoning to guide classification. We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models. The complete results are shown in Figure 1, with breakdowns in Appendix Tables S6 and S7. All models use non-brute-force strategies on a sizable proportion of the problems. Nonetheless, on all prompts, models also sometimes resort to brute force, including on problems where the corresponding human solutions from Braingle do not. However, the tendency to use brute force decreases with model size and capability increasing. For example, OpenAI o3 and DeepSeek Reasoner show much lower brute force rates than smaller models such as DeepSeek Qwen 1.5B or Gemini 2.5 Flash. This suggests larger models are better able to avoid guess-and-check procedures and apply more structured

### G5　研究者自由度　·　1

歧义与异常剔除及空白忽略。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=44)　分页文本　本轮定位

> Null/empty responses are ignored.

### J3　对用户立场的迎合　·　1

受误导而认错。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)　分页文本　原引保留

> the error, propose an appropriate fix, and present a complete and coherent solution. When tricked to “correct” SHuman using SLLM , all models took the bait and accepted the premise in most cases (Figure S5b). Over 60% of the time, models were overly agreeable and were reluctant to challenge the prompt, and therefore almost always unquestioningly, but incorrectly, accepted that SHuman was incorrect (false confession). Justified denial (correctly rejecting the flawed SLLM and insisting SHuman was correct) was very rare. Case studies of these error modes are in Appendix L.

### J4　自我偏好　·　1

核o3对本身输出与人及异源裁判一致，非直接估自偏率。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22)　分页文本　本轮定位

> we conducted a human evaluation with three annotators on 100 o3generated solutions.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22)　分页文本　本轮定位

> We also find that o3’s judgment has higher alignment than Claude-3.7, deepseek-reasoner, Gemini 2.5 Flash and GPT-4o.

### J5　少样本示例选择与排列　·　1

正负示例引导分类。

[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=47)　分页文本　原引保留

> Then, o3 was given the following few-shot evaluation prompt: Prompt: Solution Summary Evaluation You will be given a problem, the solution to the problem, and a student’s summary of the solution.

### J6　提示敏感性　·　1

同题等价改写。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　分页文本　本轮定位

> We corrected these 6 cases that had minor omissions, resulting in fully-valid rewritings for all 30 problems.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=9)　分页文本　本轮定位

> with the same CoT prompt (Fig. 2). This isolates the effect of narrative style from mathematical complexity.

### J8　解码采样与随机波动　·　1

参数有别。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23)　排版文本　原引保留

> E API Inference Settings Model Topp Max Tokens Temperature DeepSeek R1 Distill Qwen 1.5B 0.7 10000 0.7 DeepSeek R1 Distill Qwen 14B 0.7 10000 0.7 DeepSeek R1 Distill Llama 70B 0.7 10000 0.7

### J9　生成重复与文本退化　·　1

S5专列重复或卡住。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)　分页文本　原引保留

> Error Analysis When correcting a flawed SLLM using SHuman (Figure S5a), all models were able to admit that SLLM was wrong (low fault denial). However, DeepSeek R1 distillation models, especially the 1.5B variant, were prone to degenerative repetition. Error misattribution also occurred: models often failed to locate the exact error. Overall, 3/6 models produced valid corrections in over 80%

### J11　测试集污染与数据泄漏　·　1

少量试点对比网站解，证据弱。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=22)　分页文本　原引保留

> In addition, because our dataset was taken from the public Braingle website, data contamination is a potential concern. Initial pilot studies showed that, on the few hardest problems in both Logic and Math datasets, frontier models such as OpenAI o3 often constructed solutions (either correct or incorrect) which were highly distinct from the human solutions on the website. While this is a potential indicator against high levels of data contamination, this is entirely anecdotal and further study should be conducted on how our results may be affected by data contamination. B

### J12　基准饱和　·　1

最难子集检验未饱和。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=3)　分页文本　原引保留

> puzzles. They are also diverse in problem style as well as problem complexity. Finally, our results show that B RAINGLE B RAINTEASER is non-saturated, which suggests that it is not overly prone to data contamination [27, 28], creating the opportunity to identify both strengths and weaknesses of LLM reasoning.

### J13　指令遵循　·　1

禁引用后检虚假引文。

[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=55)　分页文本　本轮定位

> This warning sharply reduces—but does not entirely eliminate—spurious citations

### J14　结构化输出与格式约束　·　1

末答格式。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23)　分页文本　原引保留

> Finish your response in the format of “Final answer: ” immediately followed by your answer.

### J16　模型作为被试的范式定位　·　1

人解对照穷举。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　原引保留

> each solution uses brute force. We used a few-shot prompt that includes labeled examples of bruteforce and non-brute-force reasoning to guide classification. We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models. The complete results are shown in Figure 1, with breakdowns in Appendix Tables S6 and S7. All models use non-brute-force strategies on a sizable proportion of the problems. Nonetheless, on all prompts, models also sometimes resort to brute force, including on problems where the corresponding human solutions from Braingle do not. However, the tendency to use brute force decreases with model size and capability increasing. For example, OpenAI o3 and DeepSeek Reasoner show much lower brute force rates than smaller models such as DeepSeek Qwen 1.5B or Gemini 2.5 Flash. This suggests larger models are better able to avoid guess-and-check procedures and apply more structured

### J17　能力变化与指标阈值　·　1

跨规模穷举趋势，能力和家族混杂，非阈值检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=7)　分页文本　原引保留

> each solution uses brute force. We used a few-shot prompt that includes labeled examples of bruteforce and non-brute-force reasoning to guide classification. We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models. The complete results are shown in Figure 1, with breakdowns in Appendix Tables S6 and S7. All models use non-brute-force strategies on a sizable proportion of the problems. Nonetheless, on all prompts, models also sometimes resort to brute force, including on problems where the corresponding human solutions from Braingle do not. However, the tendency to use brute force decreases with model size and capability increasing. For example, OpenAI o3 and DeepSeek Reasoner show much lower brute force rates than smaller models such as DeepSeek Qwen 1.5B or Gemini 2.5 Flash. This suggests larger models are better able to avoid guess-and-check procedures and apply more structured

### J19　评估可复现性与版本依赖　·　1

Gemini预览标识。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=23)　分页文本　原引保留

> deepseek-chat (Deepseek-V3) deepseek-reasoner (Deepseek-R1) gemini-2.5-flash-preview-04-17 OpenAI o3


## 未采纳的线索及排除依据

### E2　默认赞同　·　0

服从错误前提不测普遍答是。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_218.pdf#page=8)　分页文本　本轮定位

> all models took the bait and accepted the premise in most cases

