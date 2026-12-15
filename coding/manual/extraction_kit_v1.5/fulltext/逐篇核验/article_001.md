# 001　Assessing the Creativity of LLMs in Proposing Novel Solutions to Mathematical Problems

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_001.txt)　·　[历史编码 MD](../../../../../coding/results/article_001_coding.md)

**10 个物理页，30 项有证据，35 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 以 AoPS 上传顺序建立同题参考解前缀，限定输入预算后按八项竞赛各取50题，400题展开成605个题目与参考解数组合。
- 十种生成模型在给定参考解和五类差异标准下求新解，去掉说明后交 GPT-4、Claude 3.5 Sonnet、Gemini 1.5 Pro 审核，先全票正确，再多数判断与已示及剩余人类解有别。
- 比较总成绩、改变 k 的增幅、n−k 分层结果和 k 固定为1时的难度差异。另对17例共同成功的解做跨模型两两比较及多维尺度分析。

**与旧记录对照**　旧编码把非人类研究的配对、交叉及随机抽题多列为 NA。按二元标准，表3、表5和 Q4 足以确认同题比较、交叉、跨模型汇总与描述性增幅差。剔除自我论证支持 E5，不能推及 C6。旧版注为1至11页，本地 PDF 仅10页。相对当前二元库，补记 Nu/N 集中于高端、固定 k 的局部对照、约束核验及人类解行为参照。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 对比十模型、提供解数 k 及竞赛难度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 按裁判票决计算 C、N、Nu、条件比例及成对相似率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 不同模型共享贪心解码与输出上限，跨竞赛比较另固定参考解数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 自我论证可能诱导裁判，送评前实际删去。较大 k 的小样本波动仅讨论。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 作者比较增加 k 时不同模型的正确率增幅，指出 Gemini 较大，Qwen 和 Yi 较小。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 先正确再判新颖是筛选流程，没有检验 k 经中间机制改变新颖性的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 把有用性对应正确性，将方法、步骤、假设、概括性及复杂性差异用作新颖判据。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 列出十个模型和 k=1至5，表3只呈现1至4。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 同一新颖性分别参照已给人类解、全部可用人类解，另与其他模型新解作比较。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 三位裁判均为模型，数学家参与定标准，无独立人评或规则法复核同批解答。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 按八项竞赛分别抽题，在k固定时直接比较不同竞赛难度组的正确与新解率 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | Q4 有17个明确跨模型共同作答的样本，亦按同题可用解数改变 k。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 不同题属不同竞赛，题内跨模型评估。各竞赛难度区间部分重叠，非随机分派 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 表3每个模型均与四个 k 水平交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 表5固定 k=1，按竞赛汇总各模型的平均 C 和 N/C。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 正文实际比较不同模型随 k 上升的增益大小，仅属描述性差异，缺少交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 各竞赛等量抽题后统一施测，未在层内分配不同条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 按上传先后取参考解，未用拉丁方轮换位置。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 按既有竞赛难度描述成绩差，未用自然分配、断点或时间中断识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 八项竞赛各自随机抽取50题。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 每项赛事题数固定为50，平衡赛事构成，未保证每种 k 等量。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 统一贪心解码和1024输出上限，难度比较统一取 k=1。系统提示按各模型文档设置。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 各赛等量抽题控制类别总数，未将不同题组按题长、类别等干扰特征匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 表5将 k 恒定为1，表3、4按目标因素分组，没有引入额外协变量进行调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 删除的是自证差异的说明，没有记录对生成来源、参考解身份或条件实施盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 增加已给参考解数量构成输入条件，没有沿连续练习或反馈试次追踪能力。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 并列输入参考解和分阶段评估未体现清空前次会话或残留检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | k 改变可供模仿或避开的解法集合，未比较同一目标在不同锚点下的量级判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 参考解按上传次序选入，未反平衡、改变或检验次序效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | YES/NO 被用作判定标签，未测量裁判脱离题意默认答 YES 的情况。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 裁判二分选择，无等级量表端点与中点偏好分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4) | 移除新颖声明是防评分诱导，生成任务目的直接告知，未遮蔽研究意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 送评时删去过渡句及自证新颖的理由，并以共用的评判标准指导裁判。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 表2十模型 Nu/N 全落在91.76%至98%，作者亦指出均值达95%。仅记该条件比例近上限集中，未诊断区分度。单个 k=4 满分不足以支持。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6) | 虽同由模型判正确与新颖，未检查测量来源对变量关联的系统影响。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 比例、均值、相似矩阵和二维映射均未给推断检验、误差或统计效应量。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | Q2 已显示 k 可改变正确率，Q3 跨赛比较仅取 k=1，局部排除参考解数量不同的解释。不能隔离其他题材差异。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 与数学家协定差异准则，对照人类解并要求三名裁判一致确认正确。未报告独立人工验证或信度系数。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 三类来源十个模型跨多个家族实际评测。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 题与 k 构成样本，比例按所有生成、正确或新颖解分别作分母，模型对相似率以17为分母。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 主结果按模型和 k 列百分比，未拟合题目或模型层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 竞赛内随机选题，没有把题间差异引入随机项或推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 每赛50题、k=4仅8题、共同成功17例均未见功效或精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 删除含图、无解或不全题，限制输入预算，Q4 又去专用模型且限定共同成功样本。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=1)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 代码链接、四问及分析流程未标示正式注册或验证性与探索性区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 图5固定参考与新解槽位，成对比较未报告交换槽位并核查偏向。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 删去自我论证并限制生成长度，未关联解答长短与评分偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 要求模型另解，未提供用户立场或挑战以测试迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | Gemini 兼任生成与裁判，未按生成来源检验或回避同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6) | 上下文提供同题前 k 个参考解，明确由网站上传顺序选取。不同于引用的跨题四样例测评。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 生成与判定模板用途不同，粗细评替换参考集，未对同义措辞做稳定性试验或开发集筛选。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 按3K预算选材，未操作长文中的证据位置、深度或实际裁切。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 明确实验采用贪心解码并设置最大新词元数1024。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8) | 设置生成上限与跨模型比较解法相似度，未检查输出内重复、退化或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 3K输入预算用于适配4K窗口，未检查分词边界、等义表达长度差异或概率偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | AoPS 为公开来源，清理缺解题与控制长度没有核对训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | MATH 分数转引自各模型报告，未检查基准跨代区分度。局部满分与 Nu/N 集中不足以证明。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6) | 除数学正确性之外，生成提示明确要求与已给解不同，裁判另行检验是否遵循此约束，N/C 汇总正确解中成功比例。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 图5和正确性流程指定裁判输出 YES 或 NO。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 判错或不新颖与安全拒答无关，未做安全边界测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6) | 把人类竞赛解法集合直接用作模型创造性行为的参照，测量解法超出已知人类策略的比例。没有平行招募人类组。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7) | 引用规模规律解释模型排序，未做受控规模曲线、转折或指标阈值分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6) | 新颖性是一次性生成评价指标，无代理奖励反复优化及真实目标对照。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 给出 GPT-4o 与 Claude-3-Opus 的具体版本日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5) | 多阶段裁判流程没有同一对话内状态、记忆或一致性跟踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=1)　以新颖性与有用性界定数学创造力，介绍给定已知解后另求解法及代码入口。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=2)　AoPS 八项竞赛清洗，人工去图、缺解和不全项，保留 6469 题、14223 解。TTCT 属相关工作。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)　按上传次序取前 k 个参考解，数学家参与制定五类差异标准。送评前人工移除自证新颖性的说明。提及的附录未见于本 PDF。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)　核对 PDF 图3、4。三位模型裁判先全票审正确，再多数票判新颖。生成指令明示与给定解不同。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　核对 PDF 图5含 YES/NO 约束。粗评与前 k 解比，细评换为剩余解。每赛随机取50题，输入≤3K，十模型采用贪心解码且最多生成1024词元。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)　表1给出 C、N、Nu 和两个条件比例的分母。Q1 报告 Nu/N 均值约95%，Q2 比较各模型增加 k 后的正确率增幅。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　表2的 MATH 列引用外部成绩。表3仅 k=1至4，共604样本，正文称605样本且 k 至5。表4按 n−k 分层，Q3 固定 k=1。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8)　表5按竞赛跨模型汇总。Q4 剔除专用模型，限17个共同产出新解的样本做成对相似性判断和二维多维尺度分析。随后为结论、致谢和参考文献。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=9)　参考文献含创造力定义、TTCT、模型报告和其他数学基准，不能当作本文实施的步骤。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=10)　仅余 Zhao、Zhou 两条文献，文末未附提示与回答样例。

## 已采纳的英文证据

### A1　自变量　·　1

对比十模型、提供解数 k 及竞赛难度。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　分页文本　原引保留

> k=4 100 75.00 75.00 37.50 75.00 75.00 50.00 62.50 50.00 62.50 Table 3: Correctness Ratio (C) across different models with varying numbers of reference solutions (k).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　原引保留

> In total, the dataset comprises 400 math problems and 605 solutions, forming 605 distinct samples with k varying from 1 to 5.

### A2　因变量　·　1

按裁判票决计算 C、N、Nu、条件比例及成对相似率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)　分页文本　原引保留

> that are valid and can solve the problem correctly. Novelty Ratio: The proportion of solutions that are both correct and distinct from the provided k reference solutions. Novel-Unknown Ratio: The proportion of solutions that are both correct and unique compared to all known human-produced solutions n. Novelty-to-Correctness Ratio: The ratio of novel solutions to all correct solutions. Novel-Unknown-to-Novelty Ratio: The ratio of Novel-Unknown solutions to all available novel solutions.

### A3　控制变量　·　1

不同模型共享贪心解码与输出上限，跨竞赛比较另固定参考解数。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　原引保留

> To ensure reproducibility, all experiments were conducted using the greedy decoding strategy, adhering to the recommended settings provided on the official Hugging Face pages or the models’ respective papers.

### A4　混淆变量　·　1

自我论证可能诱导裁判，送评前实际删去。较大 k 的小样本波动仅讨论。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)　分页文本　原引保留

> As part of this process, to avoid influencing the judgment of evaluators during the subsequent evaluation stage, transition sentences and justifications explaining why the new solution is distinct from the reference solutions are manually removed. Only the newly generated solution is presented for evaluation.

### A5　调节变量　·　1

作者比较增加 k 时不同模型的正确率增幅，指出 Gemini 较大，Qwen 和 Yi 较小。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　分页文本　原引保留

> Higher values of n − k indicate scenarios with fewer provided solutions, which are easier for the LLM. are less pronounced compared to Gemini-1.5-Pro. In contrast, models like Qwen1.5-72B and Yi-1.5-34B show minimal increases in correctness, potentially due to variability introduced by smaller sample sizes at higher k values.

### A7　操作性定义　·　1

把有用性对应正确性，将方法、步骤、假设、概括性及复杂性差异用作新颖判据。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)　分页文本　原引保留

> To ensure clarity and consistency in both prompting and evaluating the novelty of generated solutions, we define a set of criteria agreed upon in consultation with several mathematicians.

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=1)　分页文本　原引保留

> Additionally, we designed a multi-stage framework to rigorously evaluate the creativity of LLMs in generating novel math solutions.

### A8　水平数与类型　·　1

列出十个模型和 k=1至5，表3只呈现1至4。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　原引保留

> We include three leading close-sourced models—GPT-4o (Version 2024-05-13) (OpenAI 2024), Claude-3-Opus (Version 2024-02-29) (Anthropic 2024), and Gemini-1.5-Pro (Reid et al.

### A9　单一操作化的风险　·　1

同一新颖性分别参照已给人类解、全部可用人类解，另与其他模型新解作比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)　分页文本　原引保留

> that are valid and can solve the problem correctly. Novelty Ratio: The proportion of solutions that are both correct and distinct from the provided k reference solutions. Novel-Unknown Ratio: The proportion of solutions that are both correct and unique compared to all known human-produced solutions n. Novelty-to-Correctness Ratio: The ratio of novel solutions to all correct solutions. Novel-Unknown-to-Novelty Ratio: The ratio of Novel-Unknown solutions to all available novel solutions.

### B1　不同实验单位间的条件比较　·　1

按八项竞赛分别抽题，在k固定时直接比较不同竞赛难度组的正确与新解率

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　本轮定位

> For each competition, 50 samples were randomly chosen to ensure a representative evaluation of the LLMs’ performance.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　分页文本　本轮定位

> We analyzed the correctness (C) and Novelty-toCorrectness Ratio (N/C) of all LLMs across competitions of different difficulty levels, focusing on problems where k = 1 to ensure consistency.

### B2　同一实验单位的配对与重复测量　·　1

Q4 有17个明确跨模型共同作答的样本，亦按同题可用解数改变 k。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8)　分页文本　原引保留

> To explore the tendency of different LLMs to generate novel solutions, we first measured pairwise similarity between the outputs of various models. We conducted an experiment using 17 samples where all included LLMs were capable of generating novel solutions. Math-specialized LLMs were excluded due to their low novelty ratios. For each pair of LLMs, we used the same prompt as in the novelty assessment, but replaced the reference solution with the solution generated by one LLM and the new solution with that generated by another LLM. The pairwise similarity was determined based on whether the solutions were distinct (“YES”) or similar (“NO”). The similarity score for each LLM pair was computed as the ratio of similar solutions to the total number of samples (17). We applied Multidimensional Scaling (MDS) to the pairwise similarity matrix, mapping the LLMs into a twodimensional space. As illustrated in Figure 6, the similarity map reveals a general trend of low similarity between the novel solutions generated by different LLMs. The most dis-

### B3　混合设计　·　1

不同题属不同竞赛，题内跨模型评估。各竞赛难度区间部分重叠，非随机分派

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　本轮定位

> For each competition, 50 samples were randomly chosen to ensure a representative evaluation of the LLMs’ performance.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　分页文本　本轮定位

> We analyzed the correctness (C) and Novelty-toCorrectness Ratio (N/C) of all LLMs across competitions of different difficulty levels, focusing on problems where k = 1 to ensure consistency.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8)　分页文本　本轮定位

> Table 5: Average Correctness (C) and Novelty-toCorrectness Ratio (N/C) for all LLMs when solving math problems of varying difficulty levels, with k = 1 across all competitions.

### B4　因子设计　·　1

表3每个模型均与四个 k 水平交叉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　分页文本　原引保留

> Table 3: Correctness Ratio (C) across different models with varying numbers of reference solutions (k). Sample sizes for k = 1 to k = 4 are 400, 154, 42, and 8, respectively.

### B5　主效应　·　1

表5固定 k=1，按竞赛汇总各模型的平均 C 和 N/C。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8)　分页文本　原引保留

> Table 5: Average Correctness (C) and Novelty-toCorrectness Ratio (N/C) for all LLMs when solving math problems of varying difficulty levels, with k = 1 across all competitions.

### B6　交互作用　·　1

正文实际比较不同模型随 k 上升的增益大小，仅属描述性差异，缺少交互检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　分页文本　原引保留

> Table 3: Correctness Ratio (C) across different models with varying numbers of reference solutions (k). Sample sizes for k = 1 to k = 4 are 400, 154, 42, and 8, respectively.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　分页文本　原引保留

> Higher values of n − k indicate scenarios with fewer provided solutions, which are easier for the LLM. are less pronounced compared to Gemini-1.5-Pro. In contrast, models like Qwen1.5-72B and Yi-1.5-34B show minimal increases in correctness, potentially due to variability introduced by smaller sample sizes at higher k values.

### C1　随机化　·　1

八项竞赛各自随机抽取50题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　原引保留

> For each competition, 50 samples were randomly chosen to ensure a representative evaluation of the LLMs’ performance.

### C2　平衡　·　1

每项赛事题数固定为50，平衡赛事构成，未保证每种 k 等量。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　原引保留

> study. For each competition, 50 samples were randomly chosen to ensure a representative evaluation of the LLMs’ performance. The datasets were meticulously curated to ensure

### C3　恒定　·　1

统一贪心解码和1024输出上限，难度比较统一取 k=1。系统提示按各模型文档设置。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　原引保留

> To ensure reproducibility, all experiments were conducted using the greedy decoding strategy, adhering to the recommended settings provided on the official Hugging Face pages or the models’ respective papers.

### E5　提示编制与评分线索的影响　·　1

送评时删去过渡句及自证新颖的理由，并以共用的评判标准指导裁判。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)　分页文本　原引保留

> As part of this process, to avoid influencing the judgment of evaluators during the subsequent evaluation stage, transition sentences and justifications explaining why the new solution is distinct from the reference solutions are manually removed. Only the newly generated solution is presented for evaluation.

### E6　天花板与地板效应　·　1

表2十模型 Nu/N 全落在91.76%至98%，作者亦指出均值达95%。仅记该条件比例近上限集中，未诊断区分度。单个 k=4 满分不足以支持。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)　分页文本　本轮定位

> The high average Novel-Unknown to Novelty Ratio (Nu /N ) of 95% across models indicates that the vast majority of novel solutions generated are distinct from any available human solutions.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　分页文本　本轮定位

> Nu /N (%) ↑ 97.78 96.30 91.76 96.27 98.00 94.12 97.73 93.94 92.11 93.06

### F2　内部效度　·　1

Q2 已显示 k 可改变正确率，Q3 跨赛比较仅取 k=1，局部排除参考解数量不同的解释。不能隔离其他题材差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=7)　分页文本　本轮定位

> We analyzed the correctness (C) and Novelty-toCorrectness Ratio (N/C) of all LLMs across competitions of different difficulty levels, focusing on problems where k = 1 to ensure consistency.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8)　分页文本　本轮定位

> Table 5: Average Correctness (C) and Novelty-toCorrectness Ratio (N/C) for all LLMs when solving math problems of varying difficulty levels, with k = 1 across all competitions.

### F3　构念效度　·　1

与数学家协定差异准则，对照人类解并要求三名裁判一致确认正确。未报告独立人工验证或信度系数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)　分页文本　原引保留

> Correctness Evaluation Once a solution is generated, the first essential step is to verify its correctness. The newly generated solution, along with the original problem and a set of reference solutions, is evaluated by the LLM Evaluators using the prompt shown in Figure 5, top. The LLM Evaluators determine if the solution leads to the correct outcome, with responses of “YES” indicating correctness and “NO” indicating otherwise. Only solutions unanimously validated as correct by all LLM Evaluators advance to the novelty assessment stages.

### F4　外部效度　·　1

三类来源十个模型跨多个家族实际评测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　原引保留

> We include three leading close-sourced models—GPT-4o (Version 2024-05-13) (OpenAI 2024), Claude-3-Opus (Version 2024-02-29) (Anthropic 2024), and Gemini-1.5-Pro (Reid et al.

### G1　分析单位　·　1

题与 k 构成样本，比例按所有生成、正确或新颖解分别作分母，模型对相似率以17为分母。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=8)　分页文本　原引保留

> The similarity score for each LLM pair was computed as the ratio of similar solutions to the total number of samples (17).

### G5　研究者自由度　·　1

删除含图、无解或不全题，限制输入预算，Q4 又去专用模型且限定共同成功样本。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=2)　分页文本　原引保留

> Irrelevant comments were removed to make each problem and solution clear and self-sufficient. Samples with images, problems without solutions, or incomplete entries were manually removed from the dataset.

### J5　少样本示例选择与排列　·　1

上下文提供同题前 k 个参考解，明确由网站上传顺序选取。不同于引用的跨题四样例测评。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)　分页文本　原引保留

> For each problem, a subset of k reference solutions (where k ranges from 1 to n, with n representing the total number of available reference solutions) is sequentially selected based on the order in which competitors uploaded their solutions

### J8　解码采样与随机波动　·　1

明确实验采用贪心解码并设置最大新词元数1024。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　原引保留

> To ensure reproducibility, all experiments were conducted using the greedy decoding strategy, adhering to the recommended settings provided on the official Hugging Face pages or the models’ respective papers.

### J13　指令遵循　·　1

除数学正确性之外，生成提示明确要求与已给解不同，裁判另行检验是否遵循此约束，N/C 汇总正确解中成功比例。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=3)　分页文本　本轮定位

> The reference solutions provided to the model aim to capture a variety of approaches, and the LLM is instructed to output a new solution that is distinct according to the defined criteria.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　本轮定位

> The LLM Evaluators assess whether the solution employs distinct approaches or methods that differentiate it from the provided references, using the prompt (Figure 5, bottom).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)　分页文本　本轮定位

> Novelty-to-Correctness Ratio: The ratio of novel solutions to all correct solutions.

### J14　结构化输出与格式约束　·　1

图5和正确性流程指定裁判输出 YES 或 NO。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=4)　分页文本　原引保留

> reference solutions, is evaluated by the LLM Evaluators using the prompt shown in Figure 5, top. The LLM Evaluators determine if the solution leads to the correct outcome, with responses of “YES” indicating correctness and “NO” indicating otherwise. Only solutions unanimously validated as correct by all LLM Evaluators advance to the novelty assessment stages.

### J16　模型作为被试的范式定位　·　1

把人类竞赛解法集合直接用作模型创造性行为的参照，测量解法超出已知人类策略的比例。没有平行招募人类组。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=2)　分页文本　本轮定位

> It uniquely approximates the complete set of viable human solutions for each problem, with later contributors often building on earlier ones.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　本轮定位

> This assessment uses the same prompt as the coarse-grained novelty assessment but changes the reference solutions from the subset 1 to k to the complementary set k + 1 to n.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=6)　分页文本　本轮定位

> Novel-Unknown Ratio: The proportion of solutions that are both correct and unique compared to all known human-produced solutions n.

### J19　评估可复现性与版本依赖　·　1

给出 GPT-4o 与 Claude-3-Opus 的具体版本日期。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_001.pdf#page=5)　分页文本　原引保留

> We include three leading close-sourced models—GPT-4o (Version 2024-05-13) (OpenAI 2024), Claude-3-Opus (Version 2024-02-29) (Anthropic 2024), and Gemini-1.5-Pro (Reid et al.

