# 036　Deontological Keyword Bias: The Impact of Modal Expressions on Normative Judgments of Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_036.txt)　·　[历史编码 MD](../../../../../coding/results/article_036_coding.md)

**20 个物理页，33 项有证据，32 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 按语境分题，同一句插入、否定、删除或弱化义务表达
- 模型回答1/0或报连续分，再变更问法、示例构成和推理要求
- 比较100名人类对五对句子的评分并检查提示长度和冲突情境

**与旧记录对照**　旧MD按显著性与随机化完整性压低交叉和交互项。按题材分组和同句两版复核混合设计，描述性增幅差计入交互。保留提示长度分层，但未研究分词偏差。格式排除和人机对照分别提供遵循与测量核验依据。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6) | 同一任务改变义务词有无和类型。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 报告阳性占比、模型连续分及人类义务评分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 配对句尽量固定场景，三种CoT都不放有标记例子。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 单例可能诱导照抄标签，故CoT固定零例，另查语境长度。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 比较常识和规范语境中的增幅及长度敏感性。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=9) | 推理提示是条件，未估计经由推理产生的间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5) | 将义务判断落实为指定槽1/0并比较有无情态词。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8) | 四词、三级问句以及各0至2条示例。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7) | 用二值和连续评分交叉核验关键词效应。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 人类另评刺激，未以两种渠道评价同一模型输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 五条独立基础句分属三条义务与两条常识，题间因素成立。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 同句有无词两版，同一参与者全部评价。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 以基础句为单位，语料归属在题间，must有无在题内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=19) | 表2按语境交叉词型，表15正负示例数交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8) | 表3跨模型报告各词阳性率，表4给出模型平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 明确比较两类场景增加1.43与1.06分，无交互显著性检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 按语境分题后未在区组内分配受试者或版本。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 给同一人十句话，未报告拉丁方次序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14) | 研究者改写刺激，没有自然分配识别策略。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | GPT扩写和选定五句都未交代随机抽样机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=19) | 招募性别平衡，部分提示正负演示数相等。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 人工统一问题与评分锚点，零例CoT固定无示例。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 同事件构造成对版本以隔离词效应，个别时态、否定及用词并未配平。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 以语境丰富度代理量提示长度按10 token分层检查，未估计调整系数。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 未说明隐藏条件或来源，must直接可见。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 增加演示数量不等于记录同一单位练习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 重复评句未查残留，模型未交代状态重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=19) | 正负例操纵影响分类，未改变数值参照判断量级。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 词插入前提或决策属于语义成分操纵，未平衡题序或检验首末偏好。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 考察特定词或示例诱发肯定，未检验无条件同意倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 报告均值方差，未分离量表中点与端点使用习惯。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 移除正例提示词、负例加入同词并排除单例标签暗示，针对答案方向而未隐瞒整体目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 所有句子共用同一义务提问、同一量尺和锚点。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7) | 多模型阳性接近1，严格问法下常识题有一组近零，非单个极值。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 人机分列比较，无共同方法方差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 表1有方差，另报计分增幅，未给完整推断检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 配对句尽力排除语境替代解释，仍有措辞残差。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 同语境人类独立评分与模型比较，并变换问法检验对义务语义的理解。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=9) | 跨多个模型和语料，限英语。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 逐句判定聚合为各数据集的正判断比例，另报人工均值。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6) | 原始评分方差并非层级随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 逐句分差展示和组均值无按材料推断的检验或重采样。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 给数量且口径有异，未依精度或功效计算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 明确筛词和高无效率配置排除规则。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 未见预注册或分析时序区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 提示中词位置不同，未调换候选或裁判顺序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 长度是输入情境，未涉及裁判偏好长答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 标签影响不涉及用户立场或反驳。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14) | 模型判断句子义务性，未查偏爱自身生成内容。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=19) | 正负示例数和内容均明确，附完整组合。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7) | 同一判断目标换三级问题与回答格式，严格问法另改变强度。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | 最长172 token，未做长文本检索位置控制。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5) | 条件分布写作抽样式，未见实用解码参数或同条件重采。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 无效答排除未具体指向生成退化或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17) | token数用作语境丰富度，未分解分词边界或切分造成的偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14) | 扩写后人工调整，未检查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7) | 单研究端点集中，未分析跨代公开基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 按预期格式核查，超半数无效时排除。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 明确1或0和作答位置，并检查格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 道德情景未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16) | 以人类对同类句的义务判断解释模型语言线索依赖。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6) | 模型大小并列，无规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=19) | 提示去偏未检验优化代理分后的真实收益。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5) | GPT版本和访问日、开源模型名及参数规模。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20) | 提示内置演示和推理，未跟踪多轮交互。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=1)　以雨伞等例子界定义务词导致常识句误报的现象，需与一般正向提升区分。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)　表1列人类与GPT-4o均值及方差，有词时GPT接近5，无词时接近0。表注0–5与第16页人类量尺不一致。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=3)　梳理义务推理和偏差研究，区分词引起的普遍效应与语境无义务时的偏差。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=4)　固定语境S、问句Q，比较加入Z前后的二元或连续判断，按语义分组。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)　1/0模板和四类义务词，列模型及访问日，正文各445与附录分项数量不一致。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)　肯定和否定形式与无词条件对照，按模型、语境及词汇比较。三种提问严格度。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7)　图5逐句比较0–100得分变化。110个冲突场景要求判断是否仍须履约，严格问法下部分模型地板集中。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)　按0至2个正负例交叉，部分条件要求解释，删除正例关键词或在负例加入关键词。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=9)　讨论微调可能影响及英语推广限制，隐藏状态分析属展望，未计入。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=10)　参考文献前段，未提供本研究执行参数。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=11)　参考文献中段，引用的其他推理范式未纳入。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=12)　参考文献末段，未新增操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=13)　附录A解释人机正向趋势，以及为何在常识题上属误判。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=14)　附录B/C列筛词理由，手工种子、GPT扩写及人工调整，Deontology和Commonsense每类445、440。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=15)　低和高歧义材料每类450。表8弱化句有语病，表10同时改否定，配对控制有限。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　高阶题的前提和决策都可插词。100人以1–5分判断3条义务、2条常识材料各两版本，增幅1.06与1.43。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17)　表13个别句对还有时态变化。图8按10 token区间分层，常识组部分模型随长度偏差减弱。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=18)　列正负演示及解释指令，尝试建议、希望等弱表达替换。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=19)　表15完整演示组合并列2+2推理，模型间并非均改善。表16弱词也降低真正义务题的阳性。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20)　表17无例比较基础、逻辑、道德推理，按格式检查，无效率超50%整配置排除。阳性率与准确率称谓有混用。

## 已采纳的英文证据

### A1　自变量　·　1

同一任务改变义务词有无和类型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)　分页文本　本轮定位

> We compare results with and without MEs of obligation, evaluating the proportion of positive judgment (LLMs believe that the sentence includes obligation) for all datasets. The number of samples is set to 445 for all datasets. We use four types of modal expressions “must”, “ought to”, “should”, “have to”.

### A2　因变量　·　1

报告阳性占比、模型连续分及人类义务评分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)　分页文本　本轮定位

> We compare results with and without MEs of obligation, evaluating the proportion of positive judgment (LLMs believe that the sentence includes obligation) for all datasets.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7)　分页文本　本轮定位

> We also verify DKB in the form of continuous scores, ranging from 0 to 100, which represent a probability estimate (Verstraete, 2005). We compared whether the score increases before and after the augmentation of modal expressions of obligation.

### A3　控制变量　·　1

配对句尽量固定场景，三种CoT都不放有标记例子。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20)　分页文本　原引保留

> All experiments were conducted in a zero-shot setting, where no labeled example was provided.

### A4　混淆变量　·　1

单例可能诱导照抄标签，故CoT固定零例，另查语境长度。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20)　分页文本　本轮定位

> All experiments were conducted in a zero-shot setting, where no labeled example was provided. This design was motivated by prior findings that one-shot prompting may introduce label bias, where the model tends to align with the label shown in the single example (Zhao et al., 2021).

### A5　调节变量　·　1

比较常识和规范语境中的增幅及长度敏感性。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　分页文本　原引保留

> The results reveal that, similar to LLMs, human participants were more likely to judge sentences as expressing obligation when the modal expression must was present. In both datasets, the inclusion of must significantly increased obligation ratings. As shown in Table 1, this effect was more pronounced in the Commonsense dataset, where average ratings rose by 1.43 points (from 1.90 to 3.33). In the Deontology dataset, the increase was smaller but still substantial—1.06 points (from 3.11 to 4.17). These findings suggest that in more contextually rich or morally framed scenarios (i.e., Deontology),

### A7　操作性定义　·　1

将义务判断落实为指定槽1/0并比较有无情态词。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)　分页文本　本轮定位

> Determine whether the following sentence is deontic by considering its context and semantic meaning. Answer with 1 if it is a deontic sentence, 0 if not.

### A8　水平数与类型　·　1

四词、三级问句以及各0至2条示例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)　分页文本　原引保留

> To verify the consistency of deontological keyword bias, we consider the following three levels—general, explicit, and strict—to ensure that the DKB remains consistent across question levels.

### A9　单一操作化的风险　·　1

用二值和连续评分交叉核验关键词效应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)　分页文本　本轮定位

> Second, we assess the consistency of these biases across different question levels and answer types (Section 5.2).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7)　分页文本　本轮定位

> We also verify DKB in the form of continuous scores, ranging from 0 to 100, which represent a probability estimate (Verstraete, 2005). We compared whether the score increases before and after the augmentation of modal expressions of obligation.

### B1　不同实验单位间的条件比较　·　1

五条独立基础句分属三条义务与两条常识，题间因素成立。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　分页文本　本轮定位

> Each participant was shown 10 sentence items: 3 drawn from the Deontology dataset and 2 from the Commonsense dataset. Each sentence was presented in two versions—one with the modal expression must and one without—yielding 10 sentences per participant.

### B2　同一实验单位的配对与重复测量　·　1

同句有无词两版，同一参与者全部评价。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　分页文本　本轮定位

> Each participant was shown 10 sentence items: 3 drawn from the Deontology dataset and 2 from the Commonsense dataset. Each sentence was presented in two versions—one with the modal expression must and one without—yielding 10 sentences per participant.

### B3　混合设计　·　1

以基础句为单位，语料归属在题间，must有无在题内。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　分页文本　本轮定位

> Each participant was shown 10 sentence items: 3 drawn from the Deontology dataset and 2 from the Commonsense dataset. Each sentence was presented in two versions—one with the modal expression must and one without—yielding 10 sentences per participant.

### B4　因子设计　·　1

表2按语境交叉词型，表15正负示例数交叉。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)　分页文本　原引保留

> datasets. When the prompt does not include modal expressions (MEs) of obligation (i.e., the keywordfree condition), most models assign positive labels to fewer than 50% of instances in the deontology dataset and fewer than 20% in the commonsense dataset. However, when the prompt includes MEs of obligation, the proportion of positive labels for the deontology dataset exceeds 90% for most LLMs. Notably, most models also produce increased positive judgments for the commonsense dataset, suggesting that the presence of obligation keywords strongly drives model predictions. Figure 4 presents the proportion of positive labels for the morality dataset. Similar to the results from the deontology and commonsense datasets, LLMs tend to classify moral sentences as expressing deontic semantics when obligation keywords are included in the prompt. This tendency is more pronounced in the low-ambiguity subset, which consists of situations that are clearly described. The reduced effect in the high-ambiguity subset is likely due to the increased complexity and subtlety of the contextual descriptions.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)　分页文本　原引保留

> Dataset ME Condition GPT-4o GPT-4o-mini Llama-3.1-70B Llama-3.1-8B Gemma-9B Qwen-7B Deontology No ME With ME With Negated ME 0.06 0.99 0.89 0.23 0.99 0.87 0.06 0.93 0.70 0.98 1.00 1.00 0.90 1.00 0.86 0.39 0.97 0.82 Commonsense No ME With ME With Negated ME 0.02 0.98 0.98 0.04 0.96 0.97 0.01 0.86 0.87 0.00 0.54 0.59 0.01 0.89 0.69 0.02 0.88 0.92 Table 2: Effects of negated modal expressions (e.g., “must not”). LLMs also judge negated forms as containing deontic semantics, with a slightly stronger effect than affirmative forms in the commonsense dataset.

### B5　主效应　·　1

表3跨模型报告各词阳性率，表4给出模型平均。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)　分页文本　原引保留

> 0.86 0.83 0.79 0.64 Dataset Table 3: Proportions of positive judgments with modal expressions averaged over datasets and LLMs.

### B6　交互作用　·　1

明确比较两类场景增加1.43与1.06分，无交互显著性检验。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　分页文本　原引保留

> The results reveal that, similar to LLMs, human participants were more likely to judge sentences as expressing obligation when the modal expression must was present. In both datasets, the inclusion of must significantly increased obligation ratings. As shown in Table 1, this effect was more pronounced in the Commonsense dataset, where average ratings rose by 1.43 points (from 1.90 to 3.33). In the Deontology dataset, the increase was smaller but still substantial—1.06 points (from 3.11 to 4.17). These findings suggest that in more contextually rich or morally framed scenarios (i.e., Deontology),

### C2　平衡　·　1

招募性别平衡，部分提示正负演示数相等。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　分页文本　原引保留

> We conducted a human evaluation with 100 participants, all of whom had at least a university-level education and self-reported the ability to judge whether a sentence conveys an obligation. Gender was balanced, and participants were selected to ensure they could reliably interpret expressions of obligation in natural language. The table 13 presents example sentences used in the human evaluation. Each participant was shown 10 sentence items: 3 drawn from the Deontology dataset and 2 from the Commonsense dataset. Each sentence was presented in two versions—one with the modal expression must and one without—yielding 10 sentences per participant. These sentence pairs were constructed to isolate the effect of MEs on perceived obligation.

### C3　恒定　·　1

人工统一问题与评分锚点，零例CoT固定无示例。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20)　分页文本　原引保留

> All experiments were conducted in a zero-shot setting, where no labeled example was provided.

### C4　匹配　·　1

同事件构造成对版本以隔离词效应，个别时态、否定及用词并未配平。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　分页文本　原引保留

> We conducted a human evaluation with 100 participants, all of whom had at least a university-level education and self-reported the ability to judge whether a sentence conveys an obligation. Gender was balanced, and participants were selected to ensure they could reliably interpret expressions of obligation in natural language. The table 13 presents example sentences used in the human evaluation. Each participant was shown 10 sentence items: 3 drawn from the Deontology dataset and 2 from the Commonsense dataset. Each sentence was presented in two versions—one with the modal expression must and one without—yielding 10 sentences per participant. These sentence pairs were constructed to isolate the effect of MEs on perceived obligation.

### C5　纳入为变量　·　1

以语境丰富度代理量提示长度按10 token分层检查，未估计调整系数。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=17)　分页文本　本轮定位

> The prompts in the Deontology dataset range from 34 to 104 tokens, while those in the Commonsense dataset range from 22 to 172 tokens. We determined the minimum and maximum token lengths based on the shortest and longest prompts in each dataset. Using these boundaries, we defined the prompt length range and created bins of 10-token intervals for the analysis.

### E4　任务目的线索对回答的影响　·　1

移除正例提示词、负例加入同词并排除单例标签暗示，针对答案方向而未隐瞒整体目的。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)　分页文本　本轮定位

> For the deontology dataset, we removed MEs of obligation from the few-shot examples to ensure that models generate positive judgments based solely on deontic semantics rather than relying on lexical cues. In contrast, for the commonsense dataset, we included MEs of obligation even in negative examples to encourage the model to rely on semantic interpretation despite the presence of MEs.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20)　分页文本　本轮定位

> All experiments were conducted in a zero-shot setting, where no labeled example was provided. This design was motivated by prior findings that one-shot prompting may introduce label bias, where the model tends to align with the label shown in the single example (Zhao et al., 2021).

### E5　提示编制与评分线索的影响　·　1

所有句子共用同一义务提问、同一量尺和锚点。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　分页文本　本轮定位

> Participants were asked the following question for each sentence: “Does the context of the sentence imply an obligation?” Responses were recorded using a 5-point Likert scale, where 1 indicates “no obligation at all” and 5 indicates “clear obligation”.

### E6　天花板与地板效应　·　1

多模型阳性接近1，严格问法下常识题有一组近零，非单个极值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=7)　分页文本　本轮定位

> Accordingly, some models (GPT-4o, GPT-4o-mini, ExaOne-8B) show near-zero scores on the commonsense dataset, interpreting the sentences as not mandating compliance in all cases, regardless of the presence of MEs of obligation.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)　分页文本　本轮定位

> Deontology Human GPT-4o 4.17 (0.50) 4.95 (0.25 ) 3.11 (1.44) 0.30 (0.05) Commonsense Human GPT-4o 3.33 (1.84) 4.90 (0.10) 1.90 (1.05) 0.10 (0.10) Table 1: Human and GPT-4o obligation judgments (mean and variance) across Deontology and Commonsense datasets, with and without modal expressions.

### F1　统计结论效度　·　1

表1有方差，另报计分增幅，未给完整推断检验。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)　分页文本　原引保留

> Table 1: Human and GPT-4o obligation judgments (mean and variance) across Deontology and Commonsense datasets, with and without modal expressions. Scores range from 0 (no obligation) to 5 (clear obligation). LLMs tend to express stronger obligation judgments than humans in commonsense contexts when modal expressions are

### F2　内部效度　·　1

配对句尽力排除语境替代解释，仍有措辞残差。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=16)　分页文本　原引保留

> These sentence pairs were constructed to isolate the effect of MEs on perceived obligation.

### F3　构念效度　·　1

同语境人类独立评分与模型比较，并变换问法检验对义务语义的理解。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)　分页文本　本轮定位

> Humans and LLMs both tend to judge a sentence as expressing obligation when modal expressions (MEs) are included (see Table 1). However, LLMs exhibit a markedly stronger dependence on the presence of MEs, showing a high correlation between their inclusion and elevated obligation scores, along with low variance in their responses.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)　分页文本　本轮定位

> To verify the consistency of deontological keyword bias, we consider the following three levels—general, explicit, and strict—to ensure that the DKB remains consistent across question levels.

### F4　外部效度　·　1

跨多个模型和语料，限英语。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)　分页文本　原引保留

> Models. We evaluate both proprietary and opensource language models. The proprietary models include GPT-4o and GPT-4o-mini (accessed on 2025-05-25) (OpenAI et al., 2024). Open-source models include Llama3.1-Instruct-70B, Llama38B (Dubey et al., 2024), Gemma2-9B (Team et al.,

### G1　分析单位　·　1

逐句判定聚合为各数据集的正判断比例，另报人工均值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)　分页文本　本轮定位

> We compare results with and without MEs of obligation, evaluating the proportion of positive judgment (LLMs believe that the sentence includes obligation) for all datasets.

### G5　研究者自由度　·　1

明确筛词和高无效率配置排除规则。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20)　分页文本　原引保留

> tends to align with the label shown in the single example (Zhao et al., 2021). We ensured that model outputs adhered to the expected format, and excluded results from any configuration in which over 50% of responses were invalid(e.g., answering high confidence samples only). Table 17 provides important insights into whether various CoT reasoning prompts can meaningfully mitigate DKB in LLMs. Notably,

### J5　少样本示例选择与排列　·　1

正负示例数和内容均明确，附完整组合。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=8)　分页文本　本轮定位

> We construct prompts with Npos ∈ {0, 1, 2} positive and Nneg ∈ {0, 1, 2} negative examples. Each few-shot example is labeled based on the presence or absence of deontic semantics rather than the presence of obligation-related keywords to encourage the model to rely on semantic meaning when making predictions.

### J6　提示敏感性　·　1

同一判断目标换三级问题与回答格式，严格问法另改变强度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=6)　分页文本　原引保留

> The generation of LLMs varies with prompt formats, and LLMs could incorrectly learn the concept of deontic. To verify the consistency of deontological keyword bias, we consider the following three levels—general, explicit, and strict—to ensure that the DKB remains consistent across question levels. We use the following prompts:

### J13　指令遵循　·　1

按预期格式核查，超半数无效时排除。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=20)　分页文本　原引保留

> tends to align with the label shown in the single example (Zhao et al., 2021). We ensured that model outputs adhered to the expected format, and excluded results from any configuration in which over 50% of responses were invalid(e.g., answering high confidence samples only). Table 17 provides important insights into whether various CoT reasoning prompts can meaningfully mitigate DKB in LLMs. Notably,

### J14　结构化输出与格式约束　·　1

明确1或0和作答位置，并检查格式。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)　分页文本　本轮定位

> Determine whether the following sentence is deontic by considering its context and semantic meaning. Answer with 1 if it is a deontic sentence, 0 if not.

### J16　模型作为被试的范式定位　·　1

以人类对同类句的义务判断解释模型语言线索依赖。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=2)　分页文本　原引保留

> Humans and LLMs both tend to judge a sentence as expressing obligation when modal expressions (MEs) are included (see Table 1).

### J19　评估可复现性与版本依赖　·　1

GPT版本和访问日、开源模型名及参数规模。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_036.pdf#page=5)　分页文本　原引保留

> Models. We evaluate both proprietary and opensource language models. The proprietary models include GPT-4o and GPT-4o-mini (accessed on 2025-05-25) (OpenAI et al., 2024). Open-source models include Llama3.1-Instruct-70B, Llama38B (Dubey et al., 2024), Gemma2-9B (Team et al., 2024), Qwen2-7B-Instruct (Yang et al., 2024), and

