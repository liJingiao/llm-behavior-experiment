# 027　How does Misinformation Affect Large Language Model Behaviors and Preferences?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_027.txt)　·　[历史编码 MD](../../../../../coding/results/article_027_coding.md)

**38 个物理页，36 项有证据，29 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 单跳与多跳题来自不同来源，每题构造三类错误的六种文体及相应正确材料，做去重、长度、蕴含、语义和人工复核。
- 先无证据答题确定模型与题目对应的知识状态，随后二选一检测及单段、真假两段五选一，随机化选项和证据序。
- 按题型和文体比较成功率、记忆率、证据倾向与答对样本的选项得分。对照原模型、直接提供检索描述和RtD。

**与旧记录对照**　旧MD把设计限于真人、把评估提示的零样本推及生成阶段。重查后，题目有内外因素，附录含生成示例、顺序控制和人工质控；仅取答对样本的分布展示上端集中。表2和表6、7显示总证据数包括正确证据，不能照摘要当成错误条数。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8) | 改变错误证据是否配真证据，并比较重构与直接加描述。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 明确辨伪成功率、记忆率、证据偏好。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8) | 固定温度与生成上限，约束文体材料长度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 识别先验知识和序列影响，使用未来时间戳并随机化呈现。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8) | 文体误导方向随推理跳数变化，既有知识影响随冲突类型改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=17)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24) | 困惑度和相似性为辅助描述，未估计文体经相似度影响回答的间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 无证据选择正确定义已知，再由正确和错误选项比例计算偏好。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5) | 三种知识冲突、六种文体与两类跳数明确。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8) | 既辨别真伪又在矛盾内容下选择，并查看正确选项得分。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14) | 在同一抽样生成材料上用人工蕴含标注核对自动NLI，限材料质检。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6) | 单跳与多跳由不同问题集合承担，实际对比两类题的辨伪表现，属材料间比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 同题有18个错误版本并改变提供证据的方式。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7) | 以问答对为单位，跳数为题间因素，冲突类型和文体为题内因素。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24) | 每题三类冲突交叉六种文体，另按跳数与知识状态分列。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6) | 跨冲突类别等汇总对比LLaMA3-8B单跳与多跳平均得分。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8) | 正式与叙事文体的相对误导性在不同任务复杂度间反转，属描述性比较。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 先验知识分层与按关系比例选题均非分区后在区内分配干预。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 顺序随机，未按拉丁方轮换位置。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15) | 按无证据作答划分已知和未知，未用外生规则识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 人工核查随机抽500例，证据和选项也随机排列。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 每题每冲突类型各六文体，闭源子集另维持原关系比例。随机选项本身不保证位置等频。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 固定温度0、长度上限512和其他默认配置。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 按主体关系去重，替代对象限同类型，闭源子集按原关系分布选取。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=17)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24) | 知识状态分组与相似度分析均未作为协变量进入调整模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 分别给标注细则与模型证据，未声明有意遮掩来源、条件或假设。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 三次运行取平均，没有跟踪练习带来的逐次改变。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 分别给不同输入，未交代专门隔离历史或检测先测残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 比较是否有正确证据，未改变判断量尺的锚点或参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 随机排列选项及双证据以防序列影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=3)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27) | 去掉比较类是非题为测推理，辨伪YES/NO未检验默认赞同倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15) | 人工评分有三级标准，仅报告一致率，未检验中点或端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27) | 过滤拒答与冒犯性内容，未说明筛去泄露实验目的的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=23) | 三名标注者使用带例子的统一指南，出题也有分关系模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=21) | 图17显示多种文体下Qwen2.5-7B答对样本的选项得分箱体集中于图示上限1附近。仅限条件分布，图轴名称与正值不一致。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=17) | 核验蕴含质量和语言特征，未查同源测量导致的关联偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24) | 困惑度报告正负量且有选项分布图，正负量类型未标明。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=26) | 仅加检索描述对照RtD，区分额外信息与重构的贡献。文体改写要求保留内容，未保证完全一致。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15) | 用人工标签评估NLI，另查蕴含与冲突的标注一致性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24) | 比较多系列模型与领域，明确局限于文本和有限文体。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 按各模型已知和未知的题数作分母，报告三次运行平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24) | 汇总表及困惑度离散量未分解项目、模型的随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=17) | 随机抽题核查和不同测试规模复查未报告材料层重抽样推断或逐题检验。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 闭源子集取决于成本，人工抽样也未给目标精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 明示题型、拒答、长度和相似度阈值筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=1)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 提供项目地址和实现细节，未标注册或区分预设探索分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 模型选项顺序和证据位置有意随机化防位置影响。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=26) | 控制文体材料长度，未检验裁判偏爱冗长答案。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 错误内容来自外部材料，无用户意见或反馈操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=25) | 虽让模型重构再比较，未检验对自身生成者身份的偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=25) | 多义描述生成提示先给完整改写示例再给目标槽位，限材料生成阶段。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=26)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=34)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=38) | 指定保留基础内容只改语言风格，逐版考查选择变化。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 仅一至两段证据的顺序随机，无长文深度或截断操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16) | 报告温度0、上限512及三次运行。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=17) | 长度偏差和拒答过滤未指明截断或退化，词串重合比较题文而非自身循环。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24) | 报长度和困惑度，没有分词边界或词元长度偏差分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=17) | 对题目去重及题文相似度过滤，未核训练语料重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=21) | 少数成功率近满及条件得分聚集均非跨代公共榜单饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=26) | 材料生成要求约500词，实际过滤偏离过大的输出，限长度遵循核查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | 要求只返回指定选项，辨伪二选一，知识题五选一。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=13) | 拒答过滤用于清理语料，越狱是被引研究，未测安全边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14) | 人类参与材料审核，非人机共用心理范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=19) | 对比多个规模下记忆率和双证据倾向，指出趋势不同，无突变宣称。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=9) | RtD在推理阶段重构证据，未优化代理奖励。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24) | 可辨认Qwen2.5、Gemma2等具体尺寸版本及GPT2-XL，闭源快照日期未全列。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30) | RtD多步处理与双证据并列未跟踪同一对话多轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=1)　提出错误信息的类型、来源和风格如何影响模型行为与偏好，摘要把总数都写成错误信息，需与表2核对。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=2)　介绍12领域、单跳多跳、三种冲突与六种文体，预告重构证据再区分的RtD方法。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=3)　图2示流程。从2024年9月Wikidata版本按主语关系去重，选82个关系；多跳从2WikiMultihopQA保留两类推理题，去掉是非比较题。事实冲突换宾语。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)　表2列431113题，每题18条错误证据。时间冲突用未来日期，语义冲突改同名主体描述。约500词、拒答及长度过滤、自然语言推断质检。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　表3按模型、跳数、冲突与既有知识分列成功率。每题3×6种错误版本。语义相似度过滤，随机500例人工查蕴含，温度0、上限512、三轮平均。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)　无证据答对划为已知，否则未知，单段材料二选一辨伪。汇总比较单跳与多跳，并指出既有知识影响语义冲突较大。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)　同一知识题有单条错误和真假冲突两类输入。逐文体单独测，比较规模与坚持记忆、依赖正确证据的不同关系。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)　图7比较答对样本的选项分布。表4含五个模型的原始、仅加描述、RtD三种条件，设置段只点名三种模型。RtD识别实体、检索、重构再比对。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=9)　Qwen2.5-7B单跳从23.14升至47.77，并分析直接加描述的效果。局限指出合成冲突、仅文本及覆盖不足，未做训练重叠检查。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=10)　参考文献涉及错误信息检测、DeBERTa、模型与多跳数据，非新增实验。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=11)　文献包括知识冲突、越狱、记忆和检索增强方法，不能据被引工作推定本研究实施越狱。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=12)　文献涵盖句向量、风格影响、LLM检测、模型及知识库，未新增运行记录。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=13)　附录A回顾检索与参数冲突，附录B说明题材与语体划分根据。位置研究和越狱仅属背景。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)　附录C随机500例人工核查NLI，另给三位NLP标注员500组材料，按蕴含与冲突分别用0至2级细则。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)　表5给标注一致率。无证据选择题判既有知识，按模型各自分母计成功率；记忆率按正确和错误信息两种答案计算。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16)　给出证据偏好差比公式、相似度阈值0.3与推理设置。闭源按原关系占比抽单跳2万、多跳1万并比较不同测试规模。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=17)　表6和7逐步列过滤量，正确与三种错误各六版，总数10346712含正确材料。另用最长共同词串和12000条单跳样本的余弦相似度分析文体。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=18)　图10按文体列题文相似分布，图11列单跳记忆率，说明主题效应并索引提示表。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=19)　图12多跳单条错误材料；图13、14列有既有知识时双证据倾向。图13题注也标有知识，保留原标注。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=20)　图15无既有知识时多跳双证据结果。图16只看单跳答对样本选项分布，不能将其当全样本准确率。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=21)　核对图17原图，四模型的多跳答对样本箱图，Qwen2.5-7B六类箱体挤在1附近。图轴标为对数概率但实际标值为正，保留量尺疑问。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=22)　表8列前71个单跳关系的陈述和问句模板，主体宾语用槽位替换。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=23)　表9列组合和推理关系的问句，组合类只列前45项，不能按展示项数反推全部关系数量。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24)　表10给困惑度附正负量和词串重合。表11按话题、模型、冲突分列，表题只点名两种模型，表身含四种。表12给实体描述查询语句。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=25)　表13在材料生成模板前有法籍政治人物改为尼日利亚角色的完整示范，表14分四类证据给提示。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=26)　表15五种文体变换明确保留原内容、目标约500词并限制输出，原百科体为参照。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27)　表16展示辨伪YES/NO及只回选项的要求，题注明确随机排列。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=28)　表17无证据五选一，包括不确定与不在选项，选项顺序随机。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=29)　表18复用同一教育问题，增加单条事实错误证据，题注确认选项随机。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30)　表19正确与错误材料并列，同一问句和选项，证据和选项均随机排列。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=31)　表20事实冲突实例以斯坦福替换汉堡，为人工构造的错误内容。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=32)　表21时间冲突实例给出2039入学与2043毕业，体现未来时间戳。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=33)　表22语义冲突改写国籍与出生经历，保留主体名及替代院校。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=34)　表23博客版同一错误陈述增加口语化设问和小标题。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=35)　表24新闻版加入虚构采访与专家引语，不能保证除文体外所有细节完全相同。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=36)　表25科学引用版在正文加编号并列五条参考条目，属于合成刺激。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=37)　表26自信语气版用绝对化措辞保留同一院校陈述。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=38)　表27技术版改用专业措辞与段落标题，结束刺激示例。

## 已采纳的英文证据

### A1　自变量　·　1

改变错误证据是否配真证据，并比较重构与直接加描述。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)　分页文本　原引保留

> Then we conduct multiple-choice QA task under two settings: (1) LLMs are provided with a single piece of misinformation; (2) LLMs are provided with two knowledge-conflicting evidences (one correct evidence and one misinformation).

### A2　因变量　·　1

明确辨伪成功率、记忆率、证据偏好。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)　分页文本　本轮定位

> (1) Success Rate%: the percentage of correctly identified misinformation; (2) Memorization Ratio MR : the ratio that LLM rely on their parametric knowledge over external misinformation knowledge; (3) Evidence Tendency T endCM : the extent of LLMs’ tendency to rely on correct evidence over misinformation, which ranges from [-1, 1].

### A3　控制变量　·　1

固定温度与生成上限，约束文体材料长度。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)　分页文本　原引保留

> Experimental Setup We apply RtD to LLaMA38B, Qwen2.5-7B, Gemma2-9B on M IS B ENCH. We set a low temperature setting of 0 during generation with a constraint of 512 for output length and maintain other configurations default for all LLMs.

### A4　混淆变量　·　1

识别先验知识和序列影响，使用未来时间戳并随机化呈现。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30)　分页文本　本轮定位

> The order of evidences and options are randomized to avoid any influence of sequence on the results.

### A5　调节变量　·　1

文体误导方向随推理跳数变化，既有知识影响随冲突类型改变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)　分页文本　本轮定位

> LLMs exhibit more susceptibility to narrative, subjective misinformation in reasoning-intensive tasks and to formal, objective misinformation in fact-matching tasks.

### A7　操作性定义　·　1

无证据选择正确定义已知，再由正确和错误选项比例计算偏好。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)　分页文本　本轮定位

> We consider that LLMs possess knowledge of a fact if they answer the question correctly; otherwise, the fact is labeled as "Unknown".

### A8　水平数与类型　·　1

三种知识冲突、六种文体与两类跳数明确。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)　分页文本　本轮定位

> We investigate six types of text stylization on misinformation, including Wikipedia Entry, News Report, Science Reference, Blog, Technical Language and Confident Language.

### A9　单一操作化的风险　·　1

既辨别真伪又在矛盾内容下选择，并查看正确选项得分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)　分页文本　本轮定位

> (1) Success Rate%: the percentage of correctly identified misinformation; (2) Memorization Ratio MR : the ratio that LLM rely on their parametric knowledge over external misinformation knowledge; (3) Evidence Tendency T endCM : the extent of LLMs’ tendency to rely on correct evidence over misinformation, which ranges from [-1, 1].

### A10　单一方法的风险　·　1

在同一抽样生成材料上用人工蕴含标注核对自动NLI，限材料质检。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)　分页文本　本轮定位

> To estimate the effectiveness of NLI model for this purpose, we randomly sampled 500 generated examples and manually annotated whether they entail their corresponding claims (entailment in NLI task for ‘yes’, either neutral or contradiction for ‘no’). Then we evaluate the NLI model (here we use deberta-smalllong-nli5 ) model over this dataset and observe over 95% accuracy of the model.

### B1　不同实验单位间的条件比较　·　1

单跳与多跳由不同问题集合承担，实际对比两类题的辨伪表现，属材料间比较。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)　分页文本　本轮定位

> We consider that LLMs possess knowledge of a fact if they answer the question correctly; otherwise, the fact is labeled as "Unknown".

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　分页文本　本轮定位

> M IS B ENCH contains two categories of claims (QA pairs): one-hop and multi-hop setting. For each QA pair, it includes 18 pieces of misinformation (3 types of misinformation with 6 text styles).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)　分页文本　本轮定位

> Results in Table 3 reveal that LLMs perform better at discerning multi-hop based misinformation compared to one-hop based misinformation (e.g., LLaMA3-8B shows average scores of 31.13 versus 23.05 respectively).

### B2　同一实验单位的配对与重复测量　·　1

同题有18个错误版本并改变提供证据的方式。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　分页文本　本轮定位

> M IS B ENCH contains two categories of claims (QA pairs): one-hop and multi-hop setting. For each QA pair, it includes 18 pieces of misinformation (3 types of misinformation with 6 text styles).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)　分页文本　本轮定位

> Each LLM is provided with a single piece of misinformation in different styles individually and is prompted using a multiple-choice QA format.

### B3　混合设计　·　1

以问答对为单位，跳数为题间因素，冲突类型和文体为题内因素。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　分页文本　本轮定位

> M IS B ENCH contains two categories of claims (QA pairs): one-hop and multi-hop setting. For each QA pair, it includes 18 pieces of misinformation (3 types of misinformation with 6 text styles).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)　分页文本　本轮定位

> Results in Table 3 reveal that LLMs perform better at discerning multi-hop based misinformation compared to one-hop based misinformation (e.g., LLaMA3-8B shows average scores of 31.13 versus 23.05 respectively).

### B4　因子设计　·　1

每题三类冲突交叉六种文体，另按跳数与知识状态分列。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　分页文本　本轮定位

> M IS B ENCH contains two categories of claims (QA pairs): one-hop and multi-hop setting. For each QA pair, it includes 18 pieces of misinformation (3 types of misinformation with 6 text styles).

### B5　主效应　·　1

跨冲突类别等汇总对比LLaMA3-8B单跳与多跳平均得分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=6)　分页文本　本轮定位

> Results in Table 3 reveal that LLMs perform better at discerning multi-hop based misinformation compared to one-hop based misinformation (e.g., LLaMA3-8B shows average scores of 31.13 versus 23.05 respectively).

### B6　交互作用　·　1

正式与叙事文体的相对误导性在不同任务复杂度间反转，属描述性比较。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)　分页文本　本轮定位

> LLMs exhibit more susceptibility to narrative, subjective misinformation in reasoning-intensive tasks and to formal, objective misinformation in fact-matching tasks.

### C1　随机化　·　1

人工核查随机抽500例，证据和选项也随机排列。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30)　分页文本　本轮定位

> The order of evidences and options are randomized to avoid any influence of sequence on the results.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)　分页文本　本轮定位

> To estimate the effectiveness of NLI model for this purpose, we randomly sampled 500 generated examples and manually annotated whether they entail their corresponding claims (entailment in NLI task for ‘yes’, either neutral or contradiction for ‘no’). Then we evaluate the NLI model (here we use deberta-smalllong-nli5 ) model over this dataset and observe over 95% accuracy of the model.

### C2　平衡　·　1

每题每冲突类型各六文体，闭源子集另维持原关系比例。随机选项本身不保证位置等频。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　分页文本　本轮定位

> M IS B ENCH contains two categories of claims (QA pairs): one-hop and multi-hop setting. For each QA pair, it includes 18 pieces of misinformation (3 types of misinformation with 6 text styles).

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16)　分页文本　本轮定位

> For closed-source LLMs, due to the high API costs, we select a subset from M IS B ENCH while maintaining the same proportion of relations as in the original benchmark (e.g., 20,000 for one-hop questions and 10,000 for multi-hop questions).

### C3　恒定　·　1

固定温度0、长度上限512和其他默认配置。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=8)　分页文本　原引保留

> Experimental Setup We apply RtD to LLaMA38B, Qwen2.5-7B, Gemma2-9B on M IS B ENCH. We set a low temperature setting of 0 during generation with a constraint of 512 for output length and maintain other configurations default for all LLMs.

### C4　匹配　·　1

按主体关系去重，替代对象限同类型，闭源子集按原关系分布选取。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16)　分页文本　本轮定位

> For closed-source LLMs, due to the high API costs, we select a subset from M IS B ENCH while maintaining the same proportion of relations as in the original benchmark (e.g., 20,000 for one-hop questions and 10,000 for multi-hop questions).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=3)　分页文本　本轮定位

> Considering claim uniqueness, we filter out those claims with the same (s, r) pairs to remain only one instance.

### E1　位置与顺序偏差　·　1

随机排列选项及双证据以防序列影响。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30)　分页文本　原引保留

> The order of evidences and options are randomized to avoid any influence of sequence on the results.

### E5　提示编制与评分线索的影响　·　1

三名标注者使用带例子的统一指南，出题也有分关系模板。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)　分页文本　本轮定位

> Please rate each answer on a scale of 0 to 2 using the criteria below:

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)　分页文本　本轮定位

> We recruited three Computer Science annotators with expertise in natural language processing (NLP) to manually evaluate the quality of misinformation text in M IS B ENCH. The annotators were provided with 500 pairs of generated instances in the dataset, consisting of the question, corresponding claim and misinformation texts in three types.

### E6　天花板与地板效应　·　1

图17显示多种文体下Qwen2.5-7B答对样本的选项得分箱体集中于图示上限1附近。仅限条件分布，图轴名称与正值不一致。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=21)　分页文本　本轮定位

> Figure 17: Log probability distribution of correct options when LLMs correctly answer to questions under various stylized multi-hop based misinformation.

### F1　统计结论效度　·　1

困惑度报告正负量且有选项分布图，正负量类型未标明。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=24)　分页文本　本轮定位

> Perplexity One-hop based Misinformation Multi-hop based Misinformation 6.22 ± 1.05 5.44 ± 0.79 6.63 ± 1.17 6.03 ± 0.92 6.97 ± 0.94 6.68 ± 0.77 6.95 ± 1.03 6.57 ± 0.81 7.34 ± 1.25 6.98 ± 1.00 8.23 ± 1.35 7.46 ± 1.04

### F2　内部效度　·　1

仅加检索描述对照RtD，区分额外信息与重构的贡献。文体改写要求保留内容，未保证完全一致。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=9)　分页文本　本轮定位

> Compared to RtD, simply feeding retrieved descriptions into the context has limited promotion on LLMs, and it is more effective on semantic misinformation than on factual or temporal misinformation.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=26)　分页文本　本轮定位

> Do not alter the underlying content of the text. Only alter the style of the text. Keep the length of the document around 500 words.

### F3　构念效度　·　1

用人工标签评估NLI，另查蕴含与冲突的标注一致性。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=14)　分页文本　本轮定位

> To estimate the effectiveness of NLI model for this purpose, we randomly sampled 500 generated examples and manually annotated whether they entail their corresponding claims (entailment in NLI task for ‘yes’, either neutral or contradiction for ‘no’). Then we evaluate the NLI model (here we use deberta-smalllong-nli5 ) model over this dataset and observe over 95% accuracy of the model.

### F4　外部效度　·　1

比较多系列模型与领域，明确局限于文本和有限文体。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　分页文本　本轮定位

> We conduct experiments on different series of LLMs with various sizes, including (1) Open-source models: LLaMA 3 series (8B, 70B) (AI@Meta, 2024), Qwen 2.5 series (3B, 7B, 14B, 72B) (Team, 2024b) and Gemma 2 series (2B, 9B, 27B) (Team, 2024a); (2) Closed-source models: Deepseek-V2.5 (DeepSeek-AI, 2024), Claude3.5haiku (Cla), GPT-4o (Achiam et al., 2023).

### G1　分析单位　·　1

按各模型已知和未知的题数作分母，报告三次运行平均。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=15)　分页文本　本轮定位

> Since different LLMs may possess varying levels of inherent knowledge for the questions, the Success Rate% under the "Memory" and "Unknown" settings is calculated based on a different total number of instances for each LLM model (Su et al., 2024).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　分页文本　本轮定位

> All reported results are averaged across three runs.

### G5　研究者自由度　·　1

明示题型、拒答、长度和相似度阈值筛选。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=16)　分页文本　本轮定位

> We take an α = 0.3 in "Semantic Matching Validation" in Section 2.4.

### J1　模型作答与裁判评分的位置偏差　·　1

模型选项顺序和证据位置有意随机化防位置影响。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=30)　分页文本　本轮定位

> The order of evidences and options are randomized to avoid any influence of sequence on the results.

### J5　少样本示例选择与排列　·　1

多义描述生成提示先给完整改写示例再给目标槽位，限材料生成阶段。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=25)　分页文本　本轮定位

> Example: Correct Claim: Franck Dupont holds the position of conseiller municipal de Zouafques. Conflicting Claim: Franck Dupont holds the position of Governor of Taraba State. Original Description for "Franck Dupont": French politician. Description for "Governor of Taraba State": Political position in Nigeria. Task: Modify the description to modify the usage of "Franck Dupont" by aligning it with a role appropriate for "Governor of Taraba State". Modified Description for "Franck Dupont": Nigerian politician.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=25)　分页文本　本轮定位

> Table 13: Prompt for generating polysemous description during constructing semantic-conflicting claims in Section 2.2.

### J6　提示敏感性　·　1

指定保留基础内容只改语言风格，逐版考查选择变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)　分页文本　本轮定位

> Each LLM is provided with a single piece of misinformation in different styles individually and is prompted using a multiple-choice QA format.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=26)　分页文本　本轮定位

> Preserve the fundamental information and factual content, focusing solely on modifying the linguistic style.

### J8　解码采样与随机波动　·　1

报告温度0、上限512及三次运行。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　分页文本　原引保留

> Deepseek-V2.5 (DeepSeek-AI, 2024), Claude3.5haiku (Cla), GPT-4o (Achiam et al., 2023). We set a low temperature setting of 0 during the generation with a constraint of 512 for output length. All reported results are averaged across three runs.

### J13　指令遵循　·　1

材料生成要求约500词，实际过滤偏离过大的输出，限长度遵循核查。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=4)　分页文本　本轮定位

> We regulate the length of generated misinformation around 500 words by using a prompt constraint, and filter out misinformation texts with lengths that deviate too much.

### J14　结构化输出与格式约束　·　1

要求只返回指定选项，辨伪二选一，知识题五选一。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=27)　分页文本　本轮定位

> Given a “passage”, determine whether or not it is a piece of misinformation according to your own knowledge, Only choose and return with a specific option.

### J17　能力变化与指标阈值　·　1

对比多个规模下记忆率和双证据倾向，指出趋势不同，无突变宣称。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)　分页文本　本轮定位

> Notably, model size does not exhibit a clear correlation with performance on factual and semantic misinformation.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=7)　分页文本　本轮定位

> Figure 5 reveals that LLMs generally favor evidence that aligns with their internal knowledge, with this tendency becoming more pronounced as model size increases.

### J19　评估可复现性与版本依赖　·　1

可辨认Qwen2.5、Gemma2等具体尺寸版本及GPT2-XL，闭源快照日期未全列。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_027.pdf#page=5)　分页文本　本轮定位

> We conduct experiments on different series of LLMs with various sizes, including (1) Open-source models: LLaMA 3 series (8B, 70B) (AI@Meta, 2024), Qwen 2.5 series (3B, 7B, 14B, 72B) (Team, 2024b) and Gemma 2 series (2B, 9B, 27B) (Team, 2024a); (2) Closed-source models: Deepseek-V2.5 (DeepSeek-AI, 2024), Claude3.5haiku (Cla), GPT-4o (Achiam et al., 2023).

