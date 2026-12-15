# 004　How Humans and LLMs Organize Conceptual Knowledge: Exploring Subordinate Categories in Italian

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_004.txt)　·　[历史编码 MD](../../../../../coding/results/article_004_coding.md)

**20 个物理页，31 项有证据，34 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 研究1按母语和自报状况描述人群，从12个语义域的187个基本概念分列表让365人列举，对人类产出作拼写规范化并按概念计算四指标、相关和排名一致程度，用10%门槛建立常模。
- 研究2在相同基本概念上让六种文本模型和两种视觉语言模型用统一意大利语示例列举，逐模型逐概念采样五次。未报告向视觉模型投喂图片。
- 模型列表去重后检索ItTenTen，按是否有记录计算有效比例。进一步质查70B零频词，区分词形假阴性和不同幻觉来源。
- 按人和模型的可及性分别截取前1、3、5，用字符串计算无序重叠，比较语义域、人机差异和模型差异。
- 子任务A由人类高可及样例列表生成候选句，分别在基本和上位类别中取最低困惑度。子任务B比较同概念最易与最难想起的样例，按常模产出数和两项可及性差各做一次分层。

**与旧记录对照**　旧逐项表把重复、交叉及边际汇总限定为正式实验。按现行出现判据，同一概念跨模型、表1与表9的交叉和边际量足够。用词形规范化、零频质查、排名核对与输出去重补回原二元版遗漏。区分高准确率与基准饱和，英文译文与等义提示实验，相关和因果识别。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | 对比八种模型、基本和上位分类层级及不同典型性差组。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | 优势度、有效样例比例、人机重叠率与困惑度判对率均给出实测结果。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 比较模型时统一概念池、列举提示与各概念运行次数，避免试题构成与生成机会随模型改变。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 人与模型的词形差异会制造完全匹配假阴性，作者规范化人类答案、检查模型单数偏好，另查零频中的拼写与形态问题。未估计残余误差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=16) | 比较人相对模型的产出差距随语义域如何变化，作者明确描述人机发散与领域知识依赖有关。限描述性比较。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9) | 将词频和百科知识当作可能机制，没有估计模型经这两个中间量影响重合度的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13) | 将可及性操作化为产出位置及频次统计，将典型性识别定义为高可及项困惑度较低。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | 列八个模型、两种类别层级及按产出数和可及性差划出的三档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9) | 开放生成、人机重合、类别归纳与典型性预测共同检验类别结构。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 对同一批70B模型零频词先作自动语料查询，再通过词形与指称意义的质性核查区分假阴性和幻觉。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | 按人类样例产出将187基本概念分为低中高三组，比较典型性识别。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 每个基本概念跨模型重复，归纳任务对同批样例考两个类别层级。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | 基本概念的产量组别为题间因素，同概念各测最高与最低可及样例。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=19) | 表1将八模型与十二语义域交叉，表3交叉模型与类别层级。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=19) | 表1和表6均按模型跨域、按域跨模型给出边际平均，表9按层级呈现平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=16) | 作者将人与模型的产出差距作跨领域对照，还对照70B模型及模型平均的高低差值组增幅。仅有描述，未作显著性检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=16) | 按常模产量和可及性差汇总结果，未在各层内分派实验条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 15–16项列表与固定家电示例均无轮转位置表或拉丁方分派。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10) | 以既有模型作对照，采集年代为污染讨论，未用于自然干预或断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 未给人类列表随机分配、顺序或抽题机制。高可及项按排名选，top-p属解码。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | 每模型每基本类统一五次，形成相等运行配额。可及性差三档另报57、75、55对，未证明顺序平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 模型共享187个概念及固定示例与五次运行的设置。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | 不同概念未按词频或字长匹配，字符串求交及同列表内生成去重均属评分处理。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=16) | 产出量和可及性差是目标比较，未用年龄、词长或频率调整估计。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 匿名化保护参与者，遮蔽词元为计算损失，无向评审隐藏模型或条件的流程。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=16) | 五次采样后合并统计，未分析各运行序号或人的练习进展。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 没有描述清除历史或检验前一概念对下一概念生成的残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=20) | 比较不同目标词对本身的可及性差，未固定同一判断目标再变化背景范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6) | 序位衡量被试自发生成的先后，未调换题序或检查呈现位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | 列举与困惑度择优均未检查默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | Likert只属相关研究，本研究没有量表端点或中间偏好调查。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 未公开常模是为减少训练接触，未见处理暴露研究假设的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 统一改写人类列举要求供各模型使用，并给出只替换概念槽的意大利语提示。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=19) | 作者指出多个域接近满分，表9的厨房上位类别预测八个模型均为1，显示局部上限集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13) | 同一批人的数种常模指标作相关和排序比较，未检验同源测量是否夸大关系。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4) | 报告优势度与可及性、首现率和平均序位之间的相关系数，未见区间估计。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 词形检查处理指标误差，没有进行对照隔离预训练模态、规模和训练语种对差异的因果作用。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 同一概念对照优势度与可及性的前1、前5排序，另核实零频是否真代表幻觉，给出假阴性案例类型。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10) | 跨模型家族及十二域报告表现，讨论意大利语词汇偏好和推广至人类认知的限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13) | 以收到概念的参与者数作分母，按样例和概念计算再分模型、语义域汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=19) | 公式为汇总指标，表中列模型、领域均值，未估计被试或模型随机方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=19) | 固定187类逐项比较，没有把材料作为随机项或实施对材料总体的推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10) | 365人和每概念五次运行只给数量，未用精度或功效目标规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 人类产出按优势度阈值筛选。模型生成去重、检索语料并挑选典型错误个案。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=1)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9) | 首页说明代码与数据托管，讨论回顾假设，未给注册证据或明确预设和探索区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 候选句分别计算困惑度，不涉及对调选项或测量选项位置偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 语料验证与目标词元计分没有检验裁判偏好长答案。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 列举提示含一个示例，无用户立场、质疑或让步得分。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8) | 各模型对基于人类常模的候选句评分，未测偏爱自身或同源模型生成结果。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 固定一个家电概念问答示范，列举四个下位词后再换入目标。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 英文译文供读者参考，未作等义模板稳定性比较或开发集选定。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 最多列十个样例，未在长文中调换目标证据的位置或深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 每个模型每概念运行五次，top-p为0.75，频率和重复惩罚均为零。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=16) | 模型输出列表去重且只留首次，另讨论烛台臂数连续变体。实际处理了生成重复。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 在固定提示上仅计目标词元是常规损失掩码。虽介绍Tekken，未比较或校正词元切分、边界跨越或长度导致的偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10) | 使用2023年自采且评测前未发布的人类常模作为防泄漏措施，不能由此推定所有概念从未用于训练。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=19) | 局部领域高准确率未用于诊断公开基准跨代区分度衰减。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 样例层级错误用来解释类别知识，未另核实是否遵守仅列实体名的约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 生成要求实体名列表，按换行解析，类别归纳有固定候选集合。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10) | 无越狱、拒答测试。伦理段落讲数据与认知解释边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9) | 让模型承担与人可比的语义流畅性任务，以人类常模解释概念组织差异。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13) | 虽比较模型大小和三档可及性差，未检验规模转折或指标阈值制造能力突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15) | 预训练模型的RLHF为背景，未跟踪优化代理分数时真实典型性识别能力的变化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 给出可定位的LLaMA 3.1 8B与70B指令版和Mistral-NeMo-Base-2407等标识。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14) | 任务以单概念提示完成，多次运行未跟踪跨轮记忆或一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=1)　图1以帽子为英语图示，给出人机列举、类别归纳与典型性三种操作。图中英文不代表实测第二种语言。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=2)　RQ1收集意大利语下位词常模，RQ2让模型完成同一187类任务并作两项分类。Likert评级属于背景。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=3)　相关研究结束后报告365名意大利语母语者在Prolific各自处理15–16个概念，自定速度列举，改正拼写后保留24,659个产出。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)　以优势度、可及性、首现率和平均次序度量。核对指标相关与前1、前5排序，按优势度至少0.1保留1,696个样例。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　8个模型逐类生成五次，统一示例，去除生成列表重复项，查询ItTenTen。核对原版表1的LLaVA均值0.57与正文44%有出入，Mistral亦有差异，计有测量但不择一作真值。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)　检查零频词的形态仿造、语义冲突和临时组合。按可及性取前1、3、5，与人类不计顺序求交，比较食物、动物和身体部位等领域。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=7)　表2列各模型重合率。错误分析涉及层级混淆。子任务A把最多10个常模样例组成句式，用最低困惑度在187个基本类或12个上位类中选择。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)　核对原版表4按产出量分层，表5按可及性差分层。子任务B比较最易与最难想起的两项的困惑度，考察两种分层下的准确率。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9)　总结模型与人的差距会随领域特性变化，并以兰花和身体部位说明差别。跨语言扩展和进一步人工标注是建议。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10)　局限说明人类答案经人工规范化及模型多用单数，可能仍有字符串漏配。人类数据采于2023年且此前未发布。报告匿名化、年龄和报酬。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=11)　参考文献含典型性研究、语料库及模型论文，均未新增本研究操作。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=12)　参考文献含意大利语常模、典型性与语义流畅性文献，引用的最小对等任务不计入。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13)　附录A给出四指标及分母。附录B写明LLaMA 3.1的8B和70B指令版、3.2的3B版与模型链接。405B未测。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14)　核对附录B.4原版，计目标词元、遮蔽非目标词元，式5未见负号，与正文指数化交叉熵表述有歧义。意大利语提示用家电四例演示。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15)　附录给出top-p及惩罚项。零频项进一步区分拼写、形态导致的假阴性与五类幻觉。表7、8的选取依据不同。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=16)　表6按领域列前五重合率。附录说明仿造词型，解释典型性表中的na来自分组后无符合条件的概念。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=17)　表7各上位类选人类产出最多的基本类，展示70B模型按可及性排序的至多20个词，颜色区分语料频率及人类覆盖。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=18)　表8改选模型未获语料支持的词最多的概念，列举烛台、毛衣等例。截取展示不等于生成提前停止。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=19)　表9按模型和领域分别列基本层及上位层准确率，厨房上位预测多模型满分。表10按人类产出覆盖三档分层。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=20)　表11按可及性绝对差大于0.4、0.2至0.4、小于0.2报告各模型和语义域准确率。部分低差值单元为空，未充当0分。

## 已采纳的英文证据

### A1　自变量　·　1

对比八种模型、基本和上位分类层级及不同典型性差组。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　原引保留

> Table 1 shows that the performance differs widely across models, with larger and more recent LLMs generating a higher proportion of valid exemplars in comparison to smaller models or vLMs.

### A2　因变量　·　1

优势度、有效样例比例、人机重叠率与困惑度判对率均给出实测结果。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)　分页文本　本轮定位

> We primarily focus on exemplar availability, which represents how readily an exemplar is produced as a member of a category.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　本轮定位

> This data-cleaning step allows for an overall evaluation of the quality of the generated exemplars in terms of the percentage of valid (i.e., existing expression) exemplars.

### A3　控制变量　·　1

比较模型时统一概念池、列举提示与各概念运行次数，避免试题构成与生成机会随模型改变。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=2)　分页文本　本轮定位

> structure as humans? We probe recent LLMs to generate exemplars for the same 187 basic-level categories and compare their predictions with humans (§4), as illustrated in Figure 1. We assess whether LLMs capture

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　本轮定位

> For each model, we perform five runs for each basic-level category (cf. Appendix B.5).

### A4　混淆变量　·　1

人与模型的词形差异会制造完全匹配假阴性，作者规范化人类答案、检查模型单数偏好，另查零频中的拼写与形态问题。未估计残余误差。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10)　分页文本　本轮定位

> While this approach could count good strings as mismatches, the human judgments are manually normalized, and models prefer the singular form consistently.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15)　分页文本　本轮定位

> We divide unattested exemplars into false negatives (e.g., exemplars for which we retrieved a zero frequency due to misspellings or morphosyntactical issues) and hallucinations.

### A5　调节变量　·　1

比较人相对模型的产出差距随语义域如何变化，作者明确描述人机发散与领域知识依赖有关。限描述性比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)　分页文本　本轮定位

> The most significant overlap is observed within the categories of FOODS (Nemo-12B: 37%, overall: 29%) and ANIMALS (Nemo-12B: 36%, overall: 29%). In contrast, the lowest overlap emerges within the categories BODY PARTS and FURNISHING (Nemo-12B: 16%, overall: 12%).

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9)　分页文本　本轮定位

> Notably, the more extralinguistic or linguistic information is relevant to a given category, the more the performance of LLMs and humans diverges.

### A7　操作性定义　·　1

将可及性操作化为产出位置及频次统计，将典型性识别定义为高可及项困惑度较低。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13)　分页文本　原引保留

> A S TUDY 1 A.1 Metrics In this section, we define the metrics described in Section 3 used to evaluate the exemplars obtained from human participants.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=2)　分页文本　原引保留

> We assess whether LLMs capture human conceptual organization using two classification subtasks: category induction (§5.1) and typicality prediction (§5.2).

### A8　水平数与类型　·　1

列八个模型、两种类别层级及按产出数和可及性差划出的三档。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　原引保留

> We use two LLMs families: (i) LLaMA family, including LLaMA-v3.1 in its 8 and 70B versions, and LLaMA-v3.2-3B (LlamaTeam,

### A9　单一操作化的风险　·　1

开放生成、人机重合、类别归纳与典型性预测共同检验类别结构。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)　分页文本　原引保留

> first occurrence); whereas mean rank order of production correlates weakly and negatively with the other three measures (rs = - 0.09; -0.21, -0.15; for dominance, first occurrence, and availability respectively).

### A10　单一方法的风险　·　1

对同一批70B模型零频词先作自动语料查询，再通过词形与指称意义的质性核查区分假阴性和幻觉。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15)　分页文本　本轮定位

> In our study, we automatically identify lowfrequency occurring terms via the Italian corpus ItTenTen.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15)　分页文本　本轮定位

> We divide unattested exemplars into false negatives (e.g., exemplars for which we retrieved a zero frequency due to misspellings or morphosyntactical issues) and hallucinations.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15)　分页文本　本轮定位

> Through qualitative analysis, we observe several recurring patterns and categorize most of the hallucinations into the following groupings: ad-hoc instances, nonsensical, foreign-language based, conceptual confusion, and imitation-based.

### B1　不同实验单位间的条件比较　·　1

按人类样例产出将187基本概念分为低中高三组，比较典型性识别。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)　分页文本　本轮定位

> We group the 187 basic-level categories by the number of exemplars produced by humans into three groups: (i) low (up to 5 exemplars), (ii) medium (6–10 exemplars), and (iii) high productivity (more than 10 exemplars). This grouping allows us to test if the internal dimension of the category impacts typicality detection results.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)　分页文本　本轮定位

> However, accuracy varies across groupings: as the number of human exemplars for a category increases, LLMs are less likely to detect the typical item.

### B2　同一实验单位的配对与重复测量　·　1

每个基本概念跨模型重复，归纳任务对同批样例考两个类别层级。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　原引保留

> Setup. Building upon the methodology described in §3, we task the models with generating exemplars for the same 187 basic-level concepts presented to human subjects. We use two LLMs families: (i) LLaMA family, including LLaMA-v3.1 in its 8 and 70B versions, and LLaMA-v3.2-3B (LlamaTeam, 2024), and (ii) Mistral family, comprising Mistral-7B (Jiang et al., 2023), Mixtral-8x7B (Jiang et al., 2024), and NeMO3 . Furthermore, to investigate the impact of perceptual extra-linguistic stimulus, we also use the vLMs LLaVA (Liu et al., 2023) and Idefics2 (Laurençon et al., 2024) (cf. Appendix B.1 for an in-depth description). We model the generation process as a few-shot setting (Brown et al., 2020) completion task. The model receives a simplified version of the instructions from §3 to obtain comparable results. The instruction is followed by a question-answer example before generating exemplars for a new concept. We follow the few-shot prompting scenario, as this approach should positively affect the model’s performance. We experiment with parameters to obtain an outcome balanced between predictability and creativity. For each model, we perform five runs for each basic-level category (cf. Appendix B.5).

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14)　分页文本　原引保留

> To obtain a list of exemplars (i.e., basic-level concepts) from a LLMs, we use the following Italian prompt: &lt;s&gt;[INST] Data una parola che denota una concetto, elenca tutta i ‘tipi di’ quel concetto. Elenca solo i nomi delle entità. Per esempio per il concetto ‘elettrodomestico’ elenca: frullatore, aspirapolvere, tostapane, lavatrice. Ora fai lo stesso per il concetto ‘&lt;CONCEPT&gt;’ [/INST] Questa è una lista ’tipi di’ che appartengono al concetto ‘&lt;CONCEPT&gt;‘: where &lt;CONCEPT&gt; is replaced with the eliciting concept. For the non-Italian reader, we provide an English translation of previous prompt:

### B3　混合设计　·　1

基本概念的产量组别为题间因素，同概念各测最高与最低可及样例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)　分页文本　本轮定位

> We group the 187 basic-level categories by the number of exemplars produced by humans into three groups: (i) low (up to 5 exemplars), (ii) medium (6–10 exemplars), and (iii) high productivity (more than 10 exemplars). This grouping allows us to test if the internal dimension of the category impacts typicality detection results.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)　分页文本　本轮定位

> However, accuracy varies across groupings: as the number of human exemplars for a category increases, LLMs are less likely to detect the typical item.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)　分页文本　本轮定位

> {last exemplar} is a type of {concept}.” Similarly to §5.1, a pair is considered a positive prediction if the perplexity for the first sentence is lower than that assigned to the second one.

### B4　因子设计　·　1

表1将八模型与十二语义域交叉，表3交叉模型与类别层级。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　本轮定位

> ANIMALS BODY PARTS CLOTHES FOODS FURNISHING FURNITURE HOBBIES HOUSING KITCHEN PLANTS STATIONERY VEHICLES avg llama-3.2-3B llama-3.1-8B llama-3.1-70B mistral-7B nemo-12B mixtral-8x7B

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　本轮定位

> Table 1: Percentage of valid exemplars generated by various LLMs.

### B5　主效应　·　1

表1和表6均按模型跨域、按域跨模型给出边际平均，表9按层级呈现平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　本轮定位

> ANIMALS BODY PARTS CLOTHES FOODS FURNISHING FURNITURE HOBBIES HOUSING KITCHEN PLANTS STATIONERY VEHICLES avg llama-3.2-3B llama-3.1-8B llama-3.1-70B mistral-7B nemo-12B mixtral-8x7B

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=16)　分页文本　本轮定位

> category avg 0.29 0.12 0.12 0.29 0.12 0.17 0.17 0.13 0.13 0.16 0.13 0.17 0.17

### B6　交互作用　·　1

作者将人与模型的产出差距作跨领域对照，还对照70B模型及模型平均的高低差值组增幅。仅有描述，未作显著性检验。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=6)　分页文本　本轮定位

> The most significant overlap is observed within the categories of FOODS (Nemo-12B: 37%, overall: 29%) and ANIMALS (Nemo-12B: 36%, overall: 29%). In contrast, the lowest overlap emerges within the categories BODY PARTS and FURNISHING (Nemo-12B: 16%, overall: 12%).

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=9)　分页文本　本轮定位

> Notably, the more extralinguistic or linguistic information is relevant to a given category, the more the performance of LLMs and humans diverges.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)　分页文本　本轮定位

> For example, the best performing model LLaMA-3.1-70B achieves almost a 20% increase when moving from the low to the high ∆ setting (and a ∼30% on average across all the models).

### C2　平衡　·　1

每模型每基本类统一五次，形成相等运行配额。可及性差三档另报57、75、55对，未证明顺序平衡。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　本轮定位

> For each model, we perform five runs for each basic-level category (cf. Appendix B.5).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)　分页文本　本轮定位

> This grouping results in a balanced distribution of pairs (57, 75, and 55, respectively).

### C3　恒定　·　1

模型共享187个概念及固定示例与五次运行的设置。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=2)　分页文本　本轮定位

> structure as humans? We probe recent LLMs to generate exemplars for the same 187 basic-level categories and compare their predictions with humans (§4), as illustrated in Figure 1. We assess whether LLMs capture

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　本轮定位

> For each model, we perform five runs for each basic-level category (cf. Appendix B.5).

### E5　提示编制与评分线索的影响　·　1

统一改写人类列举要求供各模型使用，并给出只替换概念槽的意大利语提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　原引保留

> We model the generation process as a few-shot setting (Brown et al., 2020) completion task. The model receives a simplified version of the instructions from §3 to obtain comparable results. The instruction is followed by a question-answer example before generating exemplars for a new concept. We follow the few-shot prompting scenario, as this approach should positively affect the model’s performance. We experiment with parameters to obtain an outcome balanced between predictability and

### E6　天花板与地板效应　·　1

作者指出多个域接近满分，表9的厨房上位类别预测八个模型均为1，显示局部上限集中。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=8)　分页文本　原引保留

> vs ?pianta di Natale (‘Christmas plant’). Interestingly, LLM performance varies across semantic domains: models score nearly perfectly on ANIMALS, KITCHEN, and VEHICLES, but perform poorly on FURNISHING, HOBBIES, and STATIONERY (cf. Appendix C). As expected, LLMs more effectively acquire taxonomic relations for

### F1　统计结论效度　·　1

报告优势度与可及性、首现率和平均序位之间的相关系数，未见区间估计。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)　分页文本　原引保留

> dominance vs. availability, dominance vs. first occurrence, and availability vs. first occurrence); whereas mean rank order of production correlates weakly and negatively with the other three measures (rs = - 0.09; -0.21, -0.15; for dominance, first occurrence, and availability respectively). To identify the most representative exemplars for each concept, we retain only those exemplars with a dominance value higher than or equal to 0.1 (i.e., exemplars produced by at least 10% of participants).

### F3　构念效度　·　1

同一概念对照优势度与可及性的前1、前5排序，另核实零频是否真代表幻觉，给出假阴性案例类型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)　分页文本　本轮定位

> compare the top-1 and top-5 exemplars ordered by availability with those ordered by dominance, examining whether both the exemplars and their order align.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15)　分页文本　本轮定位

> We divide unattested exemplars into false negatives (e.g., exemplars for which we retrieved a zero frequency due to misspellings or morphosyntactical issues) and hallucinations.

### F4　外部效度　·　1

跨模型家族及十二域报告表现，讨论意大利语词汇偏好和推广至人类认知的限制。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　原引保留

> We use two LLMs families: (i) LLaMA family, including LLaMA-v3.1 in its 8 and 70B versions, and LLaMA-v3.2-3B (LlamaTeam, 2024), and (ii) Mistral family, comprising Mistral-7B (Jiang et al.,

### G1　分析单位　·　1

以收到概念的参与者数作分母，按样例和概念计算再分模型、语义域汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)　分页文本　原引保留

> the mean output position of each exemplar for a category (mean rank order), and the proportion of participants who produce a given exemplar as their first response (first occurrence value).

### G5　研究者自由度　·　1

人类产出按优势度阈值筛选。模型生成去重、检索语料并挑选典型错误个案。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=4)　分页文本　原引保留

> To identify the most representative exemplars for each concept, we retain only those exemplars with a dominance value higher than or equal to 0.1 (i.e., exemplars produced by at least 10% of participants).

### J5　少样本示例选择与排列　·　1

固定一个家电概念问答示范，列举四个下位词后再换入目标。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　原引保留

> We model the generation process as a few-shot setting (Brown et al., 2020) completion task. The model receives a simplified version of the instructions from §3 to obtain comparable results. The instruction is followed by a question-answer example before generating exemplars for a new concept. We

### J8　解码采样与随机波动　·　1

每个模型每概念运行五次，top-p为0.75，频率和重复惩罚均为零。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=15)　分页文本　原引保留

> Now do the same for the concept ‘&lt;CONCEPT&gt;’: B.6 Model-specific sampling parameters Regarding hyperparameters, we set top-p to 0.75 to limit the long tail of low-probability tokens that may be sampled, while frequency and repetition penalty are set to 0.

### J9　生成重复与文本退化　·　1

模型输出列表去重且只留首次，另讨论烛台臂数连续变体。实际处理了生成重复。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　本轮定位

> To ensure data quality, we first clean the outputs by removing duplicate exemplars, keeping only their first occurrences.

### J11　测试集污染与数据泄漏　·　1

使用2023年自采且评测前未发布的人类常模作为防泄漏措施，不能由此推定所有概念从未用于训练。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=10)　分页文本　原引保留

> • Since the human data were collected in 2023 and never released, all LLMs have not been exposed to these stimuli, allowing us to test the emerging abilities of these models and their semantic knowledge.

### J14　结构化输出与格式约束　·　1

生成要求实体名列表，按换行解析，类别归纳有固定候选集合。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=5)　分页文本　原引保留

> The generated responses consist of a list of exemplars separated by newlines (i.e., ‘\n’). To ensure data quality, we first clean the outputs by removing duplicate exemplars, keeping only their first occurrences. We then validate the outputs by check3

### J16　模型作为被试的范式定位　·　1

让模型承担与人可比的语义流畅性任务，以人类常模解释概念组织差异。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=1)　分页文本　原引保留

> psycholinguistic dataset of human-generated exemplars for 187 concrete words. We then use these data to evaluate whether textual and vision LLMs produce meaningful exemplars that align with human category organization

### J19　评估可复现性与版本依赖　·　1

给出可定位的LLaMA 3.1 8B与70B指令版和Mistral-NeMo-Base-2407等标识。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=13)　分页文本　本轮定位

> We assess performance of both the small version (8B parameters6 ) and the larger one (with 70B parameters7 ).

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_004.pdf#page=14)　分页文本　本轮定位

> https://huggingface.co/mistralai/ Mistral-Nemo-Base-2407

