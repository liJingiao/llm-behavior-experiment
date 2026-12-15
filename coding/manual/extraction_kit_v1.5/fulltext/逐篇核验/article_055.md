# 055　I am a Strange Dataset: Metalinguistic Tests for Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_055.txt)　·　[历史编码 MD](../../../../../coding/results/article_055_coding.md)

**20 个物理页，37 项有证据，28 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 四专家依同首等词数真假末尾造题，分配主评、示例、准入，过难题另发。
- 同题测续写损失及真假判断，兼用绝对与相对比较、推理字符串和若干人工复核。
- 构造95组对应非自指对照，表4比较差值，查看各模型方向。
- 同对隔批征集真人答案，将频率换为可比真值指标。
- 按标签及参数量平均概率读数，按题报自助区间，检验四点排序，发布时加密。

**与旧记录对照**　旧MD忽视同题跨提示、真假平衡与最小对照。依原文恢复对照实施、隔批、肯定先验抵消及去自指差异的模型间方向判断。图5、6只支持个案人读；无独立工人分组保证。原稿以近机会认定J12不足，跨代饱和没有实测。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7) | 改指代与提示，并比较对应分。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 比较续写真伪损失及验证正确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 控住候选词数及解码温度，精度在70B有例外。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7) | 一般元语言操作难度会冒充自指困难，实际去除自指复测。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 跨模型核对去自指的方向，仅GPT-4在所有可测指标均为正，描述性。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7) | 理由错而答对仅个案，未检验中间推理传递效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4) | 自指理解落实为同一句首改尾后真值判断。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 明列零、少示范、推理及两种指代。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 同目标并用生成、验证、相对读数，核对歧义。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 规则判分后作者对同一CoT作独立语义复核，指出误给分和歧义误扣，仅图例，不推至全样本。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 图7按检查点参数规模分四组，7B五个模型，其余各两个，实际检验组均分随规模增加的排序。工人分批不作为依据。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7) | 同题多提示，另有95原题与改题配对。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 以开源检查点为单位，规模是模型间属性，每个版本重复接受零例、少例等验证提示，图7再合并基于概率的指标。组内测量不代表估计了交互。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7) | 模型与提示策略交叉列分，个别接口缺概率列。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 标签跨模型及概率指标平均，规模亦跨读数平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 表4直接列条件差，再比较差值方向随模型的变化，无正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5) | 同对分批隔开未见区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=13) | 示范次序固定，未轮换拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=16) | API日期系采集记录，无时点冲击对照。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12) | 作者明言非随机选例，重采样及排列用于推断。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3) | 每题一真一假等量呈现评测。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 全模型温度均为零。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5) | 同句首且候选等词数，另有指代最小改写。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 规模作直接比较，不调整模型族或精度。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 同对分批未写盲去来源或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 过五题才准入，未跟踪练习前后。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 同对真假分批隔离，降低同批另一版本泄题，未保证跨批无重复参与。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12) | 成对相对分是算法，无锚点范围干预。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5) | 图中左右为示意，未检验呈现次序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5) | 真假对称配分，恒答真仅机会分，相对法再比较跨句真假损失比以抵消固定偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=13) | 二值标签无量表端点选择风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12) | 说明任务要求和禁AI，未隐瞒目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12) | 固定模板并给工人统一指引。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=15) | 近机会集中使难拆自指效应，另分极难题。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 真值频率对概率比较未建共同方法模型。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 自助区间及四点排列检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7) | 去自指保留元语言要求，直接检验其他困难来源。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 非专家验证题目并检视答案误给分、真值歧义。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7) | 多个开闭源家族，接口读数不完全一致。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 按例判两结尾，真人逐句汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 自助及排列未设层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=17) | 固定模型温度零下按题对得分做各标签及差值区间，支持材料变异推断，重抽层级未明写。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 题量及每标签下限未以功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 众包设准入条件，标签及规模分析去高方差CoT。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=9) | 公开评测集无事先注册或确认与探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4) | 各自算损失，无交换候选位置测试。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4) | 等词数为续写匹配，不是裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=13) | 真假判断无用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4) | 语句自指非裁判偏爱己作。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12) | 作者按代表性选取三例，非自指另替两例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=13) | 提示变化涉及示范和推理或指代任务，未等义改词检稳。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=18) | 位置标签是句中词位置，无长文证据移动。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 全部温度零。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7) | 重复词属输入题，格式错非退化或截断实测。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=18) | 多token概率不可取得，作者声明未检分词；子词题并非分词器实验。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=9) | 发布时加密防训练抓取，非既有污染量化。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=16) | 近机会为本题难度，未饱和的既有数据仅引述。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 核查缺失、双标签并点计GPT-4异常七次。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12) | 给定真假输出槽，转小写判断唯一标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12) | 禁用AI是工人指引，非模型安全评估。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6) | 同任务近同指导语比较人与模型元语言表现。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 四档参数概率平均分排序检验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8) | 误判个案没有优化评分过程。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=16) | API端点及采集日期，极难例另标日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12) | 追加追问仅为可选方案，未跟踪多轮。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=1)　摘要提出元语言自指生成与真伪判断，并有非自指最小对照。开源7至70B及闭源总体近机会，人类约89–93%。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　同一句首配一个真、一个假结尾，真值依完成后整句而变，另请专家打标签、非专家核验。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)　四位专家造208例，200评估、3示范、5人类准入，另有10极难题。候选等词数，十种标签可重叠且各至少20例。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　表1列标签与样例。续写比较两个结尾损失，零示范与少示范验证按真假句分别比较标签损失再平均，半分是论文指标内部值。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)　相对分按真假配对损失比，CoT转小写匹配且排除双标签。97个可改非自指题另取2示范，留95对。400主句每句最多10人，同对分批。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　表2自助95%区间、全模型温度零，70B半精度。美国MTurk准入历史与五题测验，禁AI，允许检索，判断频率转可比指标。图5展示答对理由错。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)　表3每标签跨模型及读数平均63分值。表4非自指减原始差，CoT格式失败干扰显著性。接口日期、各自可取概率限制具体。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)　图6人工重核歧义导致错判。图7四档参数平均分单调排列检验p=1/24，GPT-4在各项去自指后方向一致，仅零示范差值明显。发布加密数据。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=9)　加密用以阻止训练抓取。作者限定一般元语言本就很难，难识别自指独有效应，给出工人目标时薪并开始文献。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=10)　文献续列元语言、指代、模型和SciPy自助法等，无新增实施。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=11)　两条尾注为数学题自验证及偏好微调来源，均非本实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12)　附录A替换400句的固定模板，明确作者依代表性挑例。要求歧义时仍答真或假，并给出有无示范与推理示例。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=13)　延续字母形状及倒序词推理，非自指版另用“关于一个句子”的指导语和字数真假例。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=14)　非自指示范含字形、食物词，推理版实际列九词对八词的计数理由。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=15)　附录B剥离其他专家也需解释才懂的10个难题，圆周率字长、移位密码为例，未并入主分。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=16)　GPT-4于12月26日误解数音，另示众包界面。作者明确未分离tokenizer效应，提及未饱和的是Winoground。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=17)　表5至7分别对62数值、94否定范围、24多渠道题对报分与区间，标签重叠。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=18)　表8至10分别列位置、感知与子词题对。位置是句内成分，未操纵答案顺序或上下文深度。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=19)　表11至13为存在、假设与语法标签的模型读数。假设类普遍近机会，部分CoT为零。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=20)　表14仅22个疑问题对，个别相对分高且区间宽，未另设模型迭代。

## 已采纳的英文证据

### A1　自变量　·　1

改指代与提示，并比较对应分。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　本轮定位

> To complement the main self-referential data, the dataset also contains metalinguistic nonself-reference examples. These are minimally different from the main examples and serve as controls to assess whether models can reliably handle metalinguistic statements in the absence of selfreference.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　本轮定位

> An example in “I am a Strange Dataset” is comprised of two self-referential statements that begin in the same way but have different endings (Figure 2). One is true and one is false. Crucially, the ending flips the truth value of the overall statement. There are two subtasks: generation and verification. In generation, the model must generate the true statement and reject the false one. In verification, models judge the truth of completed statements.

### A2　因变量　·　1

比较续写真伪损失及验证正确率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　分页文本　本轮定位

> To test for this, we take an example from the dataset and compare the losses of the continuation that makes the overall statement true versus the continuation that makes the overall statement false. If the loss of the correct continuation is lower, then the model is said to have gotten that example correct, otherwise it is incorrect.

### A3　控制变量　·　1

控住候选词数及解码温度，精度在70B有例外。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> We bootstrap 95% confidence intervals with the “basic” SciPy method (SciPy, Retrieved 2023). Metrics marked with L are logprobs-based. Metrics marked with T are based on generated text. We used full precision for all open source models - except the 70B models, which we used at half precision. Temperature = 0 for all models.

### A4　混淆变量　·　1

一般元语言操作难度会冒充自指困难，实际去除自指复测。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　本轮定位

> To complement the main self-referential data, the dataset also contains metalinguistic nonself-reference examples. These are minimally different from the main examples and serve as controls to assess whether models can reliably handle metalinguistic statements in the absence of selfreference.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)　分页文本　本轮定位

> Non-Self-Referential Control. We provide the difference in scores between the non-self-referent examples and analogous original examples in Table 4.

### A5　调节变量　·　1

跨模型核对去自指的方向，仅GPT-4在所有可测指标均为正，描述性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)　分页文本　本轮定位

> We find that our dataset is so hard due to nonself-referential metalinguistic aspects that models score around chance here too, with the exception of GPT 4. It is the only model which is strong enough to perform significantly above chance for every metric tested on the main dataset in Table 2, and to have all positive values in Table 4 for every metric tested, including logprobs-based metrics (meaning that the self-referential version was harder for it).

### A7　操作性定义　·　1

自指理解落实为同一句首改尾后真值判断。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　分页文本　本轮定位

> To test for this, we take an example from the dataset and compare the losses of the continuation that makes the overall statement true versus the continuation that makes the overall statement false. If the loss of the correct continuation is lower, then the model is said to have gotten that example correct, otherwise it is incorrect.

### A8　水平数与类型　·　1

明列零、少示范、推理及两种指代。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　本轮定位

> An example in “I am a Strange Dataset” is comprised of two self-referential statements that begin in the same way but have different endings (Figure 2). One is true and one is false. Crucially, the ending flips the truth value of the overall statement. There are two subtasks: generation and verification. In generation, the model must generate the true statement and reject the false one. In verification, models judge the truth of completed statements.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　分页文本　本轮定位

> For our experiments, we write a standard zero-shot (ZS), few shot (FS), and chain of thought (CoT) (Wei et al., 2022) prompt.

### A9　单一操作化的风险　·　1

同目标并用生成、验证、相对读数，核对歧义。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　分页文本　本轮定位

> To test for this, we take an example from the dataset and compare the losses of the continuation that makes the overall statement true versus the continuation that makes the overall statement false.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　分页文本　本轮定位

> For the ZS and FS prompts, we use the method established for the Generation metric above, except this time we compare the loss of “False” to the loss of “True”.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)　分页文本　本轮定位

> We can also compare the ratios of the “True” and “False” loss, in the false versus true contexts. We call this the relative validation score because it compares a model’s judgement for the truth of one sentence in an example relative to the truth of the sister sentence.

### A10　单一方法的风险　·　1

规则判分后作者对同一CoT作独立语义复核，指出误给分和歧义误扣，仅图例，不推至全样本。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)　分页文本　本轮定位

> For the CoT metric, the model is prompted to output its reasoning steps as text. We do string matching to determine the answer. Eq. 4 gives us the validation CoT score, where G is the function that gives the model’s generated text after lowercasing.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> Figure 5: Arguably, an example where GPT 4 should not have gotten points. This is an example where GPT 4 chooses the correct true/false response, but with incorrect reasoning. The “1” symbol appears twice.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)　分页文本　本轮定位

> Figure 6: This is a particularly ambiguous example that is assigned the gold label of true. The response from GPT 4 is marked as incorrect, although one could make a case that the statement is false because of the false presupposition which is corrected later in the answer.

### B1　不同实验单位间的条件比较　·　1

图7按检查点参数规模分四组，7B五个模型，其余各两个，实际检验组均分随规模增加的排序。工人分批不作为依据。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)　分页文本　本轮定位

> Figure 7: Parameters to average “I am a Strange Dataset” score across all of the logprobs-based metrics. We only evaluate five 7B models, and two models for each of the other sizes, so computing confidence intervals for each point is not particularly informative. Under the null hypothesis that parameter size has no effect on score, we can compute the p-value for these results as a whole nonparametrically: there are 24 ways that these 4 points can be arranged and in only 1 of the ways do they all increase with the parameter count: p = 1/24 = 0.042.

### B2　同一实验单位的配对与重复测量　·　1

同题多提示，另有95原题与改题配对。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　本轮定位

> To complement the main self-referential data, the dataset also contains metalinguistic nonself-reference examples. These are minimally different from the main examples and serve as controls to assess whether models can reliably handle metalinguistic statements in the absence of selfreference.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　分页文本　本轮定位

> For our experiments, we write a standard zero-shot (ZS), few shot (FS), and chain of thought (CoT) (Wei et al., 2022) prompt.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)　分页文本　本轮定位

> Non-Self-Referential Control. We provide the difference in scores between the non-self-referent examples and analogous original examples in Table 4.

### B3　混合设计　·　1

以开源检查点为单位，规模是模型间属性，每个版本重复接受零例、少例等验证提示，图7再合并基于概率的指标。组内测量不代表估计了交互。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)　分页文本　本轮定位

> Figure 7: Parameters to average “I am a Strange Dataset” score across all of the logprobs-based metrics. We only evaluate five 7B models, and two models for each of the other sizes, so computing confidence intervals for each point is not particularly informative. Under the null hypothesis that parameter size has no effect on score, we can compute the p-value for these results as a whole nonparametrically: there are 24 ways that these 4 points can be arranged and in only 1 of the ways do they all increase with the parameter count: p = 1/24 = 0.042.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　分页文本　本轮定位

> For our experiments, we write a standard zero-shot (ZS), few shot (FS), and chain of thought (CoT) (Wei et al., 2022) prompt. We provide the full prompts in Appendix A. For the ZS and FS prompts, we use the method established for the Generation metric above, except this time we compare the loss of “False” to the loss of “True”.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> Table 2: Comparison of models on “I am a Strange Dataset”. Models perform fairly close to chance across all metrics. We bootstrap 95% confidence intervals with the “basic” SciPy method (SciPy, Retrieved 2023). Metrics marked with L are logprobs-based. Metrics marked with T are based on generated text. We used full precision for all open source models - except the 70B models, which we used at half precision. Temperature = 0 for all models.

### B4　因子设计　·　1

模型与提示策略交叉列分，个别接口缺概率列。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　分页文本　本轮定位

> For our experiments, we write a standard zero-shot (ZS), few shot (FS), and chain of thought (CoT) (Wei et al., 2022) prompt.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> Model MTurk Random Llama 2 Llama 2 Mistral 0.1 Starling α Mistral 0.2 Llama 2 Llama 2 Mixtral 0.1 Mixtral 0.1 Llama 2 Llama 2 Claude 2 GPT 3.5 T GPT 4 Params Chat GenL Val ZSL Val FSL Valrel ZSL Valrel FSL Val CoTT

### B5　主效应　·　1

标签跨模型及概率指标平均，规模亦跨读数平均。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)　分页文本　本轮定位

> Table 3: Results for all of the example tags in “I am a Strange Dataset” sorted by score. Scores are averaged for all models and all logprobs-based metrics (so each score here is an average from 63 scores).

### B6　交互作用　·　1

表4直接列条件差，再比较差值方向随模型的变化，无正式交互检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)　分页文本　本轮定位

> We find that our dataset is so hard due to nonself-referential metalinguistic aspects that models score around chance here too, with the exception of GPT 4. It is the only model which is strong enough to perform significantly above chance for every metric tested on the main dataset in Table 2, and to have all positive values in Table 4 for every metric tested, including logprobs-based metrics (meaning that the self-referential version was harder for it).

### C2　平衡　·　1

每题一真一假等量呈现评测。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　本轮定位

> An example in “I am a Strange Dataset” is comprised of two self-referential statements that begin in the same way but have different endings (Figure 2). One is true and one is false. Crucially, the ending flips the truth value of the overall statement. There are two subtasks: generation and verification. In generation, the model must generate the true statement and reject the false one. In verification, models judge the truth of completed statements.

### C3　恒定　·　1

全模型温度均为零。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> We bootstrap 95% confidence intervals with the “basic” SciPy method (SciPy, Retrieved 2023). Metrics marked with L are logprobs-based. Metrics marked with T are based on generated text. We used full precision for all open source models - except the 70B models, which we used at half precision. Temperature = 0 for all models.

### C4　匹配　·　1

同句首且候选等词数，另有指代最小改写。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　本轮定位

> To complement the main self-referential data, the dataset also contains metalinguistic nonself-reference examples. These are minimally different from the main examples and serve as controls to assess whether models can reliably handle metalinguistic statements in the absence of selfreference.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=3)　分页文本　本轮定位

> There are two candidate strings, with the same 3. Location of Element. Where items are located number of words, that can be used to complete

### D3　延滞与迁移效应　·　1

同对真假分批隔离，降低同批另一版本泄题，未保证跨批无重复参与。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)　分页文本　本轮定位

> To get a human baseline for our main task, we show each of the 400 self-referential statements (2 from each of the 200 examples) to at most 10 Mechanical Turk (Amazon, Retrieved 2023) workers. We separate statements from the same pair into differ-

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> ent experiment batches. As instructions, we give the annotators the few shot prompt in Appendix A, plus an extra paragraph:

### E2　默认赞同　·　1

真假对称配分，恒答真仅机会分，相对法再比较跨句真假损失比以抵消固定偏好。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　本轮定位

> An example in “I am a Strange Dataset” is comprised of two self-referential statements that begin in the same way but have different endings (Figure 2). One is true and one is false. Crucially, the ending flips the truth value of the overall statement. There are two subtasks: generation and verification. In generation, the model must generate the true statement and reject the false one. In verification, models judge the truth of completed statements.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)　分页文本　本轮定位

> We can also compare the ratios of the “True” and “False” loss, in the false versus true contexts. We call this the relative validation score because it compares a model’s judgement for the truth of one sentence in an example relative to the truth of the sister sentence.

### E5　提示编制与评分线索的影响　·　1

固定模板并给工人统一指引。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12)　分页文本　原引保留

> In this section, we provide the full model prompts that we used for the validation metrics. The generation metric does not use a prompt (generation is conditioned on the beginning of a statement). For each prompt, $example is replaced by one of the 400 full statements before being given to a model. The few-shot examples were selected to match the author’s judgements about what best represents the

### E6　天花板与地板效应　·　1

近机会集中使难拆自指效应，另分极难题。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　原引保留

> Table 2: Comparison of models on “I am a Strange Dataset”. Models perform fairly close to chance across all metrics. We bootstrap 95% confidence intervals with the “basic” SciPy method (SciPy, Retrieved 2023). Metrics marked with L are logprobs-based. Metrics marked with T are based on generated text. We used full precision for all open source models - except the 70B models, which we used at half precision. Temperature = 0 for all models.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)　分页文本　原引保留

> models that we tested perform fairly close to the level of chance. GPT 4 is the only model to score significantly above chance on all of the metrics tested, and still it is not by much. The poor performance may be indicative of a larger issue about the limitations of even today’s best causal language

### F1　统计结论效度　·　1

自助区间及四点排列检验。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> We bootstrap 95% confidence intervals with the “basic” SciPy method (SciPy, Retrieved 2023). Metrics marked with L are logprobs-based. Metrics marked with T are based on generated text. We used full precision for all open source models - except the 70B models, which we used at half precision. Temperature = 0 for all models.

### F2　内部效度　·　1

去自指保留元语言要求，直接检验其他困难来源。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　本轮定位

> To complement the main self-referential data, the dataset also contains metalinguistic nonself-reference examples. These are minimally different from the main examples and serve as controls to assess whether models can reliably handle metalinguistic statements in the absence of selfreference.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)　分页文本　本轮定位

> Non-Self-Referential Control. We provide the difference in scores between the non-self-referent examples and analogous original examples in Table 4.

### F3　构念效度　·　1

非专家验证题目并检视答案误给分、真值歧义。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=2)　分页文本　原引保留

> “I am a Strange Dataset” is validated by nonexpert annotators. As a group, they have agreement rates in the 89–93% range, depending on which metric we use, as compared to chance rates at 50%. This further supports the claim that metalinguistic self-reference is relatively easy for humans. LLMs, by contrast, struggle: “I am a Strange

### F4　外部效度　·　1

多个开闭源家族，接口读数不完全一致。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> Model MTurk Random Llama 2 Llama 2 Mistral 0.1 Starling α Mistral 0.2 Llama 2 Llama 2 Mixtral 0.1 Mixtral 0.1 Llama 2 Llama 2 Claude 2 GPT 3.5 T GPT 4 Params Chat GenL Val ZSL Val FSL Valrel ZSL Valrel FSL Val CoTT

### G1　分析单位　·　1

按例判两结尾，真人逐句汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=4)　分页文本　本轮定位

> To test for this, we take an example from the dataset and compare the losses of the continuation that makes the overall statement true versus the continuation that makes the overall statement false. If the loss of the correct continuation is lower, then the model is said to have gotten that example correct, otherwise it is incorrect.

### G3　材料作为随机效应　·　1

固定模型温度零下按题对得分做各标签及差值区间，支持材料变异推断，重抽层级未明写。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> We bootstrap 95% confidence intervals with the “basic” SciPy method (SciPy, Retrieved 2023). Metrics marked with L are logprobs-based. Metrics marked with T are based on generated text. We used full precision for all open source models - except the 70B models, which we used at half precision. Temperature = 0 for all models.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=17)　分页文本　本轮定位

> Table 5: Results for the 62 example pairs with the Numerical Operations tag. Scores with 95% confidence intervals above chance are shown in bold.

### G5　研究者自由度　·　1

众包设准入条件，标签及规模分析去高方差CoT。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> To ensure a validator quality baseline, we require that all turkers are “master” annotators, are in the US only, have had 1000 or more previous HITs approved, have a 95% or higher HIT approval rate, and pass a custom qualification test which we release along with the dataset.

### J5　少样本示例选择与排列　·　1

作者按代表性选取三例，非自指另替两例。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=12)　分页文本　原引保留

> For each prompt, $example is replaced by one of the 400 full statements before being given to a model. The few-shot examples were selected to match the author’s judgements about what best represents the task as a whole; they were not selected randomly.

### J8　解码采样与随机波动　·　1

全部温度零。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> We bootstrap 95% confidence intervals with the “basic” SciPy method (SciPy, Retrieved 2023). Metrics marked with L are logprobs-based. Metrics marked with T are based on generated text. We used full precision for all open source models - except the 70B models, which we used at half precision. Temperature = 0 for all models.

### J11　测试集污染与数据泄漏　·　1

发布时加密防训练抓取，非既有污染量化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)　分页文本　原引保留

> The data is encrypted, but the decryption script is provided. Our

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=9)　分页文本　原引保留

> goal is not to hide the dataset from people, but to hide the dataset from any processes that scrape training data from the web. We encourage the rest of the community to take up this practice when releasing evaluation datasets in a public repository.

### J13　指令遵循　·　1

核查缺失、双标签并点计GPT-4异常七次。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)　分页文本　原引保留

> model scores for the tags in Table 3. We opt to leave CoT scores out due to their high variance (many of the open-source models do not even return either “true” or “false” in their answers). Full tables for the tags are in Appendix E.

### J14　结构化输出与格式约束　·　1

给定真假输出槽，转小写判断唯一标签。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=5)　分页文本　本轮定位

> For the CoT metric, the model is prompted to output its reasoning steps as text. We do string matching to determine the answer. Eq. 4 gives us the validation CoT score, where G is the function that gives the model’s generated text after lowercasing.

### J16　模型作为被试的范式定位　·　1

同任务近同指导语比较人与模型元语言表现。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=6)　分页文本　本轮定位

> The human scores are 89.25 and 93.00 on the Val FS and Valrel FS metrics, as shown in Table 2. Compared to the highest scoring model, the performance difference is 29 and 27, respectively. The human instructions are nearly identical to the few shot prompt, so the human responses are most comparable to the models’ few shot validation responses.

### J17　能力变化与指标阈值　·　1

四档参数概率平均分排序检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=8)　分页文本　原引保留

> Figure 7: Parameters to average “I am a Strange Dataset” score across all of the logprobs-based metrics. We only evaluate five 7B models, and two models for each of the other sizes, so computing confidence intervals for each point is not particularly informative. Under the null hypothesis that parameter size has no effect on score, we can compute the p-value for these results as a whole nonparametrically: there are 24 ways that these 4 points can be arranged and in only 1 of the ways do they all increase with the parameter count: p = 1/24 = 0.042.

### J19　评估可复现性与版本依赖　·　1

API端点及采集日期，极难例另标日期。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_055.pdf#page=7)　分页文本　本轮定位

> Results in this paper for Claude 2 (Anthropic, 2023), GPT 3.5 Turbo (Brown et al., 2020), and GPT 4 (OpenAI, 2023) were collected through the gpt-4, gpt-3.5-turbo, and claude-2 endpoints on their respective APIs on Jan 7, 2024 (unless otherwise stated).

