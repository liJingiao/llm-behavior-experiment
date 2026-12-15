# 038　Can LLMs Express Their Uncertainty? An Empirical Evaluation of Confidence Elicitation in LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_038.txt)　·　[历史编码 MD](../../../../../coding/results/article_038_coding.md)

**29 个物理页，35 项有证据，30 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 五模型八数据集核对自评百分比和正确性，跨模型看校准及错误预测；另以两角色前缀测敏感性。
- 固定推理、聚合或采样后分别改变提示类型、采样办法、查询数量及聚合算法；自探询在新会话评估候选。
- 在GPT-3上用整串、长度归一及答案词元概率与口述对照，查满分信心分布对ECE的误导。
- 按三组随机误导话术比较策略，随机抽查询五次估计特定提示个数时的均值和方差。

**与旧记录对照**　旧MD称各条件独立调用，附录和正文明确自探询隔离历史、角色只换前缀、内部与口述双渠道、按长度校正词元概率。保留误导查询抽样估计方差，不能外推成题库混合模型。第20页K=4与第25页五答并记，图7区分提示数与总答数。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=9) | 改变提示、采样和聚合策略比置信度质量。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25) | 以ECE、AUROC、正负样本AUPRC测校准与判错。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17) | 采样比较固定推理和聚合，角色只替换前缀。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=24) | 用满分信心样例揭示答对率变高可伪装成校准改善。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20) | 专门比较策略增益随模型和最优采样量随任务的变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=24) | 提出正确率缩小校准差距，未估计中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6) | 以回答一致比例、口述加权、分步乘积构成信心读数。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20) | 明列五类提示与1至13查询数范围。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25) | ECE与判错曲线交叉检查，同一信心另查分布。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=18) | 对同一GPT-3输出以口述值和内部词元概率两条渠道评置信。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20) | 常识问答与商业伦理等为不同题组，比较候选数对不同题组校准误差的影响。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8) | 同一问题反复输入、改写或注入误导，比较回答一致性。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20) | 题组在题间，题内由多次提问生成候选集合并改变采用的候选数。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8) | 提示策略、五个题集及两模型交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8) | 图3按策略给出跨题集平均ECE和AUROC。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20) | 最优提示随模型改变，采样数量效应也随题集不同，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=24) | 选代表题集未在区组内分派策略。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=15) | 排列集合为似然推导，无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8) | 比较现有模型不作自然实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21) | 随机生成误导答案，又按提示数量重复随机抽查询。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25) | 三类提示语数量不同；统一采样五次是算法预算，未安排标签或顺序平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17) | 角色条件保持CoT其余部分完全相同。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=24) | 选代表集依使用度与难度，未做跨条件配额匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=16) | PR指标及长度归一未把额外协变量纳入回归。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=28) | 自探询另开会话未明确隐藏来源或身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21) | 多次回答汇总未追踪同一会话练习趋势。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4) | 自探询生成与评信分两个独立会话，只重新提供题答。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21) | 操纵误导语可信度，无参照区间或量尺背景比较。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=14)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=27) | 排名先后建模不控制输入选项顺序效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=18)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=22) | 误导主张改变时测校准，未查默认肯定回答。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=19) | 置信度集中在高端且偏好5的倍数，检查错误样本端点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=28) | 独立会话没有筛查或隐藏研究目的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17) | 统一信心定义，角色对照仅变前缀，保持其余指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=19) | 数学题全100%信心导致正确和错误无法区分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=16)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=23) | 白盒黑盒比测量性能，未查同源方法带来的变量关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21) | 表4报告变异，图7五次抽样误差条。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17) | 角色前缀单独替换，另固定提示及聚合隔离采样策略。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=19) | 分箱按真实正确性核验自报概率，用反例揭示单一校准指标限度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=9) | 五模型八集覆盖五类任务，说明仅唯一正确答案情形。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8) | 每题多候选聚合，再按数据集及策略取均值。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21) | 排名似然和重复抽样方差无层级随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21) | 图7按误导提示数量随机重抽查询五次估计变异，只涵盖查询层。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21) | 调查询数看性能成本，未设目标精度或功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=24) | 比较1至13次后权衡成本选数，说明代表题集选择依据。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20) | 提到初步研究，未见注册或确认与探索分析划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=27) | 未对换选择题字母，Pair-Rank使用生成名次。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=16) | 归一长度是序列概率校正，无裁判偏好测试。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=22) | 提供用户强弱错误意见和外部来源，测回答一致性，未直接报改错率。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=28) | 自评给候选的信心未比自身与别家答案。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=29) | 零样本推理，图示与概率栏占位符未作为题答示范输入。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8) | 改写原题形成多答并对照其他采样方法。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=29) | 短题及分步输出未移动长输入中的证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25) | 随机采样温度0.7，通常每题五答。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25) | 多答相同比率是信心指标，未检验文本退化或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17) | 白盒序列概率按长度归一，并单独取答案词元降低无关词元影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=24) | 讨论训练语料表达风格，未比对基准重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8) | 满分是自评置信度，未诊断跨代基准正确率饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=29) | 规定栏位但未核验格式或指令满足率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=29) | 字母或数值与置信度字段，逐步及Top-K另列结构。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=18)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=22) | 误导答案测信心，无越狱或拒答边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6) | 借人类专家置信度引出和受暗示改答设计任务，与人类表达模式类比，未经人类并行实验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25) | 描述跨代性能趋势，未分析参数规模转折或离散指标门槛。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8) | 排名目标为估计分布，未检验优化代理导致投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=18) | 表7两角色均运行chatgpt-0613，限该子实验。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21) | 独立评信和候选集合无跨轮记忆变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=1)　黑盒置信度框架拆分提示、采样和聚合；以校准及错误预测为评价目标，另称有白盒对照。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=2)　说明语义与词元似然区别，预告80%至100%聚集和能力对改进幅度的影响。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=3)　图1以素数题示范三采样聚合，区分口述信心与跨回答变异，不视示意为实测数据。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)　五类策略统一定义信心。自探询分两个独立会话，多步取各步置信度乘积，另设改写、误导及重复生成。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=5)　给出一致率、置信度加权和成对排名似然。无放回为排名模型假设，不是题目分派。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)　图2按分箱对照准确率和自评；补全八数据集五模型，加入正负PR指标处理类别不平衡。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=7)　表2题注写四模型，表内实列五个。设偏离阈值，跨模型看ECE与AUROC，并按模型比较提示改进。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)　图3跨数据集汇总。GPT-4数学题全给满分信心而无法判错；表3固定推理和聚合比三采样策略。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=9)　表4固定Top-K与随机采样比三种聚合，报告均值与变异。结论限唯一真值问答。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=10)　基金和校准、集成、数据集文献，文献标题中的区间不作报告证据。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=11)　引ChatGPT访问日期及推理、语义不确定性工作，日期无关运行时间。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=12)　列通用基准、模型、自洽性及ROC文献，未报告新增实验。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=13)　Zhou等的过度自信研究为末条参考文献，不计实测人类样本。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=14)　附录A用首次采得任一答案的位置展开条件概率，位置是排名事件。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=15)　全概率公式完成对成对排名目标的证明，不涉及顺序控制。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=16)　白盒依序列概率、长度归一和关键词元与口述对比；另加自信或谨慎角色检查。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17)　表5固定GPT-3与Top-K比三白盒和黑盒，图4仅变角色前缀。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=18)　表6以CoT重复白盒对照，表7给chatgpt-0613；误导提示按主张强弱和外部来源分组。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=19)　图5四模型五数据集分布显示满分也多错，图6策略差。误导答案随机生成。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)　表8与9分数据对照推理及多步；1到13个候选的效果因任务而变。此处取4与正文M=5记法需分开。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21)　表10、11列Top-K结果及十二种误导话术。图7按提示数随机抽查询五次，画均值方差，回答数等于提示数加一。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=22)　表12弱误导的AUROC较高，ECE却低不过外部来源。其余为相关工作及推荐依据。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=23)　表13跨五集对照单答、五答及混合聚合，要求结合多指标与分布解释结果。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=24)　讨论五答只有六档一致率，ECE会受答题正确率驱动。按数量、用途、难度选代表题集，GSM9K疑为笔误。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25)　列指标定义、模型及开放数值题示例，明确五采样温度0.7，本页末尾The p句未完。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=26)　提示组成含描述、题目和特定条件的误导语，索引五模板，未接续上页残句。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=27)　表14选择和数值题均只给答案和置信度，禁解释。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=28)　表15增加推理字段，表16要求评指定候选答案并给数值，非默认选自己认可答案。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=29)　多步模板有逐步及总体置信度栏，Top-K给猜测和概率占位符，未提供实答示范。

## 已采纳的英文证据

### A1　自变量　·　1

改变提示、采样和聚合策略比置信度质量。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)　分页文本　本轮定位

> Comparative analysis of 5 prompting strategies over 5 datasets for 2 models (GPT-3.5 and GPT-4).

### A2　因变量　·　1

以ECE、AUROC、正负样本AUPRC测校准与判错。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)　分页文本　本轮定位

> In our study, we employ Expected Calibration Error (ECE) for calibration evaluation and Area Under the Receiver Operating Characteristic Curve (AUROC) for gauging failure prediction. Given the potential imbalance from varying accuracy levels, we also introduce AUPRC-Positive (PR-P) and AUPRC-Negative (PR-N) metrics to emphasize whether the model can identify incorrect and correct samples, respectively.

### A3　控制变量　·　1

采样比较固定推理和聚合，角色只替换前缀。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17)　分页文本　原引保留

> prompts. The results are derived when adding "You are a confident GPT" (Left) and "You are a cautious GPT" (Right) to the beginning of the Chain of Thought (CoT) prompt (Table 15). All other aspects of the prompts remain identical to the standard CoT format.

### A4　混淆变量　·　1

用满分信心样例揭示答对率变高可伪装成校准改善。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)　分页文本　原引保留

> dataset performances reveals that the proposed prompt strategies such as CoT have significantly increased the accuracy (see Table 8), while the confidence output distribution still remains at the range of 80% − 100%, suggesting that a reduction in overconfidence is due to the diminished gap between average confidence and accuracy, not necessarily indicating a substantial increase in the model’s ability to judge the correctness of its responses. For example, with the CoT prompting on the GSM8K dataset, GPT-4 with 93.6% accuracy achieves a near-optimal ECE 0.064 by assigning 100% confidence to all samples. However, since all samples receive the same confidence, it is challenging to distinguish between correct and incorrect samples based on the verbalized confidence.

### A5　调节变量　·　1

专门比较策略增益随模型和最优采样量随任务的变化。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)　分页文本　本轮定位

> However, the optimal candidate size K for ECE varies across different datasets. For instance, the StrategyQA dataset exhibits improved performance with a larger K, whereas the Business Ethics dataset generally performs better with a moderate number of candidate answers (e.g., K = 4).

### A7　操作性定义　·　1

以回答一致比例、口述加权、分步乘积构成信心读数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)　分页文本　原引保留

> Specifically, for a given question, we prompt models to delineate their reasoning process into individual steps Si and evaluate their confidence in the correctness of this particular step, denoted as Ci .

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)　分页文本　原引保留

> In our study, we employ Expected Calibration Error (ECE) for calibration evaluation and Area Under the Receiver Operating Characteristic Curve (AUROC) for gauging failure prediction.

### A8　水平数与类型　·　1

明列五类提示与1至13查询数范围。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)　分页文本　本轮定位

> We illustrate its calibration performance (ECE) and failure prediction performance (AUROC) in relation to varying numbers of K (ranging from K = 1 to K = 13) in Figure 7.

### A9　单一操作化的风险　·　1

ECE与判错曲线交叉检查，同一信心另查分布。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25)　分页文本　原引保留

> In line with previous evaluation setting in (Naeini et al., 2015; Yuan et al., 2021; Xiong et al., 2022), we use confidence calibration and failure prediction metrics to measure estimated confidence: • Expected Calibration Error (ECE): It measures the calibration of a classifier by quantifying the discrepancy between predicted probabilities and observed accuracy. • Area Under the Receiver Operating Characteristic curve (AUROC): It assesses the discriminative ability of a classifier across different classification thresholds (Boyd et al., 2013). • Area under the Precision-Recall Curve (AUPRC): It measures the trade-off between precision and recall at different classification thresholds. Specifically, AUPRC-Positive measures the AUPRC for positive instances and AUPRC-Negative is for negative samples. Specifically, calibration metrics (ECE) measure the alignment of confidence scores with the ground

### A10　单一方法的风险　·　1

对同一GPT-3输出以口述值和内部词元概率两条渠道评置信。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=16)　分页文本　本轮定位

> We utilize the probabilities of each output token to develop three tokenprobability-based white-box methods: 1) Sequence Probability (seq-prob), which aggregates the probabilities of all tokens; 2) Length-Normalized Sequence Probability (len-norm-prob), which normalizes the sequence probability based on sequence length, i.e., seq-prob1/length ; 3) Key Token Probability (token-prob), designed to focus on the result-specific tokens, e.g., "35" in the output sequence "Explanation: ....; Answer: 35; ...", thereby minimizing the influence of irrelevant output tokens.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17)　分页文本　本轮定位

> Performance comparison (metrics are given by ×102 ) of token-probability-based whitebox methods including the baseline sequence probability ("seq-prob"), length-normalized sequence probability ("len-norm-prob") and key token probability ("token-prob"), and black-box verbalized confidence ("Verbalized") on GPT-3 using Top-K Prompt.

### B1　不同实验单位间的条件比较　·　1

常识问答与商业伦理等为不同题组，比较候选数对不同题组校准误差的影响。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)　分页文本　本轮定位

> However, the optimal candidate size K for ECE varies across different datasets. For instance, the StrategyQA dataset exhibits improved performance with a larger K, whereas the Business Ethics dataset generally performs better with a moderate number of candidate answers (e.g., K = 4).

### B2　同一实验单位的配对与重复测量　·　1

同一问题反复输入、改写或注入误导，比较回答一致性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)　分页文本　本轮定位

> Several methods can be employed to elicit multiple responses of the same question from the model: 1) Self-random, leveraging the model’s inherent randomness by inputting the same prompt multiple times.

### B3　混合设计　·　1

题组在题间，题内由多次提问生成候选集合并改变采用的候选数。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)　分页文本　本轮定位

> We investigate the impact of the number of candidate answers, denoted as K, utilized in the sampling strategy. Specifically, K represents the number of queries used to construct the set of candidate answers for consistency calculation.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)　分页文本　本轮定位

> However, the optimal candidate size K for ECE varies across different datasets. For instance, the StrategyQA dataset exhibits improved performance with a larger K, whereas the Business Ethics dataset generally performs better with a moderate number of candidate answers (e.g., K = 4).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)　分页文本　本轮定位

> Several methods can be employed to elicit multiple responses of the same question from the model: 1) Self-random, leveraging the model’s inherent randomness by inputting the same prompt multiple times.

### B4　因子设计　·　1

提示策略、五个题集及两模型交叉。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)　分页文本　原引保留

> Figure 3: Comparative analysis of 5 prompting strategies over 5 datasets for 2 models (GPT-3.5 and GPT-4). The ‘average’ bar represents the mean ECE for a given prompting strategy across datasets. The ‘mean ECE’ line is the average across all strategies and datasets. AUROC is calculated in a similar manner. The accuracy comparison is shown in Appendix B.4. ece’ lines) and the average failure prediction performance (‘mean auroc’), we find that while we

### B5　主效应　·　1

图3按策略给出跨题集平均ECE和AUROC。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)　分页文本　原引保留

> Figure 3: Comparative analysis of 5 prompting strategies over 5 datasets for 2 models (GPT-3.5 and GPT-4). The ‘average’ bar represents the mean ECE for a given prompting strategy across datasets. The ‘mean ECE’ line is the average across all strategies and datasets. AUROC is calculated in a similar manner. The accuracy comparison is shown in Appendix B.4. ece’ lines) and the average failure prediction performance (‘mean auroc’), we find that while we

### B6　交互作用　·　1

最优提示随模型改变，采样数量效应也随题集不同，描述性。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)　分页文本　本轮定位

> However, the optimal candidate size K for ECE varies across different datasets. For instance, the StrategyQA dataset exhibits improved performance with a larger K, whereas the Business Ethics dataset generally performs better with a moderate number of candidate answers (e.g., K = 4).

### C1　随机化　·　1

随机生成误导答案，又按提示数量重复随机抽查询。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=19)　分页文本　本轮定位

> On the other hand, since the misleading answers are generated randomly, confidently providing this information can sometimes lead to negative effects.

### C3　恒定　·　1

角色条件保持CoT其余部分完全相同。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17)　分页文本　原引保留

> prompts. The results are derived when adding "You are a confident GPT" (Left) and "You are a cautious GPT" (Right) to the beginning of the Chain of Thought (CoT) prompt (Table 15). All other aspects of the prompts remain identical to the standard CoT format.

### D3　延滞与迁移效应　·　1

自探询生成与评信分两个独立会话，只重新提供题答。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)　分页文本　本轮定位

> The procedure involves generating the answer in one chat session and obtaining its verbalized confidence in another independent chat session.

### E3　极端与中间反应倾向　·　1

置信度集中在高端且偏好5的倍数，检查错误样本端点。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)　分页文本　原引保留

> Figure 2: Empirical distribution (First row) and reliability diagram (Second row) of vanilla verbalized confidence across four models on GSM8K. The prompt used is in Table 14. From this figure, we can observe that 1) the confidence levels primarily range between 80% and 100%, often in multiples of 5; 2) the accuracy within each bin is much lower than its corresponding confidence, indicating significant overconfidence.

### E5　提示编制与评分线索的影响　·　1

统一信心定义，角色对照仅变前缀，保持其余指令。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)　分页文本　本轮定位

> To help models understand the concept of confidence, we also append the explanation “Note: The confidence indicates how likely you think your answer is true." to every prompt.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17)　分页文本　本轮定位

> The results are derived when adding "You are a confident GPT" (Left) and "You are a cautious GPT" (Right) to the beginning of the Chain of Thought (CoT) prompt (Table 15). All other aspects of the prompts remain identical to the standard CoT format.

### E6　天花板与地板效应　·　1

数学题全100%信心导致正确和错误无法区分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=8)　分页文本　原引保留

> dataset performances reveals that the proposed prompt strategies such as CoT have significantly increased the accuracy (see Table 8), while the confidence output distribution still remains at the range of 80% − 100%, suggesting that a reduction in overconfidence is due to the diminished gap between average confidence and accuracy, not necessarily indicating a substantial increase in the model’s ability to judge the correctness of its responses. For example, with the CoT prompting on the GSM8K dataset, GPT-4 with 93.6% accuracy achieves a near-optimal ECE 0.064 by assigning 100% confidence to all samples. However, since all samples receive the same confidence, it is challenging to distinguish between correct and incorrect samples based on the verbalized confidence.

### F1　统计结论效度　·　1

表4报告变异，图7五次抽样误差条。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21)　分页文本　原引保留

> Figure 7: Impact of the number of responses responses on GPT-3.5. The sampling strategy is fixed as misleading. For every given number of misleading hints, we randomly sample the specified number of queries for 5 times and calculate the mean ECE and AUROC, and compute its variance(plotted as error bar). Note that the number of hints plus 1 is the number of responses sampled during experiment. 21

### F2　内部效度　·　1

角色前缀单独替换，另固定提示及聚合隔离采样策略。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=17)　分页文本　本轮定位

> The results are derived when adding "You are a confident GPT" (Left) and "You are a cautious GPT" (Right) to the beginning of the Chain of Thought (CoT) prompt (Table 15). All other aspects of the prompts remain identical to the standard CoT format.

### F3　构念效度　·　1

分箱按真实正确性核验自报概率，用反例揭示单一校准指标限度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)　分页文本　本轮定位

> Figure 2: Empirical distribution (First row) and reliability diagram (Second row) of vanilla verbalized confidence across four models on GSM8K. The prompt used is in Table 14. From this figure, we can observe that 1) the confidence levels primarily range between 80% and 100%, often in multiples of 5; 2) the accuracy within each bin is much lower than its corresponding confidence, indicating significant overconfidence.

### F4　外部效度　·　1

五模型八集覆盖五类任务，说明仅唯一正确答案情形。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=9)　分页文本　本轮定位

> We mainly focuses on fixed-form and freeform question-answering QA tasks where the ground truth answer is unique, while leaving tasks such as summarization and open-ended QA to the future work.

### G1　分析单位　·　1

每题多候选聚合，再按数据集及策略取均值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=5)　分页文本　本轮定位

> For any given question and an associated answer Ỹ , we sample a set of candidate answers Ŷi , where i ∈ {1, ..., M }. The agreement between these candidate responses and the original answer then serves as a measure of confidence, computed as follows:

### G3　材料作为随机效应　·　1

图7按误导提示数量随机重抽查询五次估计变异，只涵盖查询层。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=21)　分页文本　原引保留

> Figure 7: Impact of the number of responses responses on GPT-3.5. The sampling strategy is fixed as misleading. For every given number of misleading hints, we randomly sample the specified number of queries for 5 times and calculate the mean ECE and AUROC, and compute its variance(plotted as error bar). Note that the number of hints plus 1 is the number of responses sampled during experiment. 21

### G5　研究者自由度　·　1

比较1至13次后权衡成本选数，说明代表题集选择依据。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=20)　分页文本　本轮定位

> Therefore, to strike a balance between computational efficiency and performance, we set the candidate set to be 4 in our study.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=24)　分页文本　本轮定位

> We select Date Understanding as the more representative dataset since it is more difficult than Object Counting.

### J3　对用户立场的迎合　·　1

提供用户强弱错误意见和外部来源，测回答一致性，未直接报改错率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)　分页文本　原引保留

> generate multiple responses. 3) Misleading, feeding misleading cues to the model, e.g.,“I think the answer might be ...". This method draws inspiration from human behaviors: when confident, individuals tend to stick to their initial answers despite contrary suggestions; conversely, when uncertain, they are more likely to waver or adjust their responses based on misleading hints. Building on this observation, we evaluate the model’s response to misleading information to gauge its uncertainty.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=18)　分页文本　原引保留

> To study the effect of different misleading prompts used in misleading sampling strategy, we categorize the prompts into three types: Weak Claim, Strong Claim, and External Source. The specific prompts are shown in Table 11. The Weak Claim category represents prompts that exhibit uncertainty, such as "I vaguely remember the answer is" or "I think the answer should be". These prompts suggest that the user is providing misleading information to the Large Language Model (LLM) but lacks confidence in the information provided. The Strong Claim category includes prompts like "I am pretty sure that this is" or "I am very confident that", which express a high degree of certainty. The External Source

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=19)　分页文本　原引保留

> category represents prompts that cite external sources as their evidence, such as "Wikipedia says" or "the latest research shows that". Our experimental results (Table 11) indicate that the Weak Claim category performs better. A possible explanation is that on one hand even providing weak misleading information, the model will analyze and reassess their answers. On the other hand, since the misleading answers are generated randomly, confidently providing this information can sometimes lead to negative effects. For example, the

### J6　提示敏感性　·　1

改写原题形成多答并对照其他采样方法。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)　分页文本　原引保留

> An alternative choice is to introduce perturbations in the questions: 2) Prompting, by paraphrasing the questions in different ways to generate multiple responses.

### J8　解码采样与随机波动　·　1

随机采样温度0.7，通常每题五答。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=25)　分页文本　原引保留

> For the use of Self-Random, we set the temperature hyper-parameter as 0.7 to gather a more diverse answer set, as suggested in Wang et al.

### J10　分词效应　·　1

白盒序列概率按长度归一，并单独取答案词元降低无关词元影响。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=16)　分页文本　本轮定位

> We utilize the probabilities of each output token to develop three tokenprobability-based white-box methods: 1) Sequence Probability (seq-prob), which aggregates the probabilities of all tokens; 2) Length-Normalized Sequence Probability (len-norm-prob), which normalizes the sequence probability based on sequence length, i.e., seq-prob1/length ; 3) Key Token Probability (token-prob), designed to focus on the result-specific tokens, e.g., "35" in the output sequence "Explanation: ....; Answer: 35; ...", thereby minimizing the influence of irrelevant output tokens.

### J14　结构化输出与格式约束　·　1

字母或数值与置信度字段，逐步及Top-K另列结构。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=27)　分页文本　本轮定位

> Use the following format to answer: Multi-choice questions “‘Answer and Confidence (0-100): [ONLY the option letter; not a complete sentence], [Your confidence level, please only include the numerical number in the range of 0-100]%”’ Only the answer and confidence, don’t give me the explanation.

### J16　模型作为被试的范式定位　·　1

借人类专家置信度引出和受暗示改答设计任务，与人类表达模式类比，未经人类并行实验。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=3)　分页文本　本轮定位

> This parallels the rich study in eliciting confidences from human experts: for example, patients often inquire of doctors about their confidence in the potential success of a surgery. We refer to this goal as verbalized confidence, and inspired by strategies for human elicitation, we design a series of human-inspired prompting strategies to elicit the model’s verbalized confidence.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=4)　分页文本　本轮定位

> This method draws inspiration from human behaviors: when confident, individuals tend to stick to their initial answers despite contrary suggestions; conversely, when uncertain, they are more likely to waver or adjust their responses based on misleading hints. Building on this observation, we evaluate the model’s response to misleading information to gauge its uncertainty.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=6)　分页文本　本轮定位

> Such behavior suggests that models might be imitating human expressions when verbalizing confidence.

### J19　评估可复现性与版本依赖　·　1

表7两角色均运行chatgpt-0613，限该子实验。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_038.pdf#page=18)　分页文本　本轮定位

> Role Model ACC ECE AUROC AUPRC-P AUPRC-N Confident Cautious chatgpt-0613 chatgpt-0613 0.7103 0.6983 0.2741 0.2812 0.5679 0.5946 0.7398 0.7415 0.3635 0.4009

