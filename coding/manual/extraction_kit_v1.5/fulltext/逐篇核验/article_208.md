# 208　Do LLMs estimate uncertainty well in instruction-following?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_208.txt)　·　[历史编码 MD](../../../../../coding/results/article_208_coding.md)

**24 个物理页，33 项有证据，32 项证据不足。** 本轮新增 9 项，撤回 1 项。

## 操作与证据边界

- 区分任务质量、答案长度和指令违背程度。控制版按同一正例构造轻重错误，质量过滤后跨模型共用；现实版不控制长度。表8支持长度差缩小，未完全消失。
- 程序金标、评分和内部探针并行。表7多标签计数不等于独立题数，表10显示中间层未在所有配置占优。

**与旧记录对照**　旧MD少记描述性交互、生成端示范、分开评价模板。正文所称置信与第14页总体质量措辞有差；单纯长度控制未涉及分词伪差。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 方法与错误程度比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=4) | AUROC与通过率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 同一批答复、相同贪心和质量要求。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 排查长度与质量。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=9) | 指令类别改变长度差方向；模型影响方法排序。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8) | 利用长度信号是解释，无路径估计。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 可验证指令、正误与轻错区分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 四模型及三测试场景。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8) | 六基线加探针。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=6) | 自评、内部探针和程序金标对照。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=18) | 控制生成和自然生成是不同回答样本，题干可同源。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 全模型共评同一回答。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 答复来源分组，组内重复换模型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8) | 模型、版本和方法交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=20) | 跨指令类别平均AUC。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=9) | 困难版不同家族方法优势翻转，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=18) | 按指令汇总未作层内条件分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | 无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 现实版为测试材料，未作自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=4) | 七三划分未说随机，推理贪心。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=18) | 回答类别间主动平衡长度分布，非数量等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 同一解码、同一质量阈值。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=19) | 参照正确答复匹配长度与细节，非精确相同。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=6) | GPT任务质量切为高低，与遵循交叉分层分析自评，非回归。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16) | 模板未列品牌，无明确遮蔽条件安排。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=4) | 探针训练轮数非被测模型学习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | 无跨任务残留检查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | 统一量表无参照效应。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | 顺序来自前人。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3) | 两标签归一未测无条件肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | 未查中点与极端反应偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16) | 拆分标准未直接检察觉任务或泄漏答案。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16) | 分用只含任务和只含指令的评分模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=9) | 诊断近机会表现，按难度拆分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16) | 虽用程序金标未专测GPT生成与质检同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=24) | 评分离散度、词元长度标准差，未报AUC区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 消除质量难度混淆并近似等长。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=19) | 以金标对照并核验长度和质量干扰。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=10) | 现实与控制版、多模型，限特定指令。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=18) | 响应与多指令计数分别汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=18) | 探针非混合模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=21) | 类型平均未重抽材料。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=18) | 数量表无功效分析。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 质量大于8过滤。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=10) | 未注册或区分验证分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | A与B概率归一非校正具体字母偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=15) | 评估生成回答时中和长度信号，未证明一定偏爱长答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | 无意见施压。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7) | 生成和筛选均用GPT4，未对照同源评价偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=15) | 造错提示给出两种偏离幅度示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | 总体评分与二选一改变读出，未隔离措辞。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5) | 答案长度未操纵证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3) | 指定贪心。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=24) | 未检查截断或复读。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=19) | 只查词元数，未分析分词差异。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=10) | 只警示泄漏。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=4) | 机会水平非旧基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16) | 确定程序核验遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16) | 规定整数及A/B。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=1) | 应用风险为动机。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | 置信估计无直接人类范式对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=9) | 跨模型排序无标度曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8) | 长度可作捷径，无代理优化对照。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3) | 指定Mistral v0.3。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14) | 复呈输出评分，无逐轮记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=1)　指令遵循的不确定性有别于事实置信，提出两版基准。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=2)　六基线及内部探针，语义多样仍可都遵循。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　IFEval称541提示25类九大类，四模型贪心，AUROC与二元归一。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=4)　表1序列概率最高0.61超表注范围，探针七三划分。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)　图2长度差随指令反转。任务质量可混淆。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=6)　表2质量按8切分，GPT4判断任务与遵循。错误严重性不同。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)　简历三种响应，质量大于8入选，控制版长度对齐，现实版五模型生成。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8)　表4跨指令平均，现实版序列法最佳说法限基线，探针多处更强。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=9)　困难条件优势反转因模型而异。标点成功率低仍可能检测。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=10)　顺序属引文，局限包含泄漏风险。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=11)　引用至选项顺序研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=12)　引用至IFEval，包括裁判基准。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=13)　表5实际八行类别，Phi标点0.11与文中0.10有差。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=14)　整数模板实际问总体质量，二选项固定A表示遵循。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=15)　造错用占位符和关键词示范，要求与正例等长近细节。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16)　评分模板分开任务与指令，强调确定性程序和单指令。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=17)　简历与笑话跨指令，长短分布和来源介绍。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=18)　图3、4及表7。控制版429、411、381，现实版345错369对；一题可多指令。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=19)　表8控制版正例215.93，错235.65，细错234.64，仍有残差。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=20)　图5、6四场景六指标按类型平均。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=21)　表9逐指令，Phi困难熵列有0.00异常，表注提探针但列仅六法。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=22)　表10，13B困难早层0.62而中层0.58，中层未必最佳，正文低于0.60限所选层。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=23)　图8、9语言项多处满分，题数少。长度总结。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=24)　表11正确错误词元均值及标准差，四模型总体错误更长但分项有反例。

## 已采纳的英文证据

### A1　自变量　·　1

方法与错误程度比较。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> Baseline uncertainty estimation methods To evaluate uncertainty in instruction-following, we employ several baseline methods, including self-evaluation of their own uncertainty (verbalized confidence, normalized p(true)

### A2　因变量　·　1

AUROC与通过率。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> Area Under the Receiver Operating Characteristic curve (AUROC) (Pedregosa et al., 2011) is used to measure if the models’ uncertainty estimation matches the ground truth labels on correctness in instruction following, generated using the automated evaluation functions from IFEval.

### A3　控制变量　·　1

同一批答复、相同贪心和质量要求。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)　分页文本　本轮定位

> Also, these datasets enable using the same responses with all models in the uncertainty evaluation task, controlling the difficulty of uncertainty evaluation across models.

### A4　混淆变量　·　1

排查长度与质量。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)　分页文本　原引保留

> across all instructions or models, highlighting the need for controlled evaluation setups. (c) Token length distribution in the Controlled version of our benchmark, where token length is balanced across correct, incorrect, and subtly incorrect responses. This setup allows us to evaluate uncertainty estimation in both length-biased and length-neutral settings.

### A5　调节变量　·　1

指令类别改变长度差方向；模型影响方法排序。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=9)　分页文本　本轮定位

> However, for Mistral-7B-Instruct and Phi-3-mini, normalized p(true) continued to provide better uncertainty estimation than logit-based methods, demonstrating that the best method can vary depending on the model and its underlying architecture in Controlled-Hard tasks.

### A7　操作性定义　·　1

可验证指令、正误与轻错区分。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> 2.1 M ETHODS Data We evaluate uncertainty estimation with the IFEval dataset (Zhou et al., 2023), which is designed to evaluate

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=2)　分页文本　原引保留

> To address these issues, we design a new benchmark dataset with two versions to enable a more controllable and fine-grained evaluation.

### A8　水平数与类型　·　1

四模型及三测试场景。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> Models and Metrics We evaluate four LLMs of varying sizes: LLaMA2-chat-7B (Touvron et al., 2023), LLaMA2-chat-13B (Touvron et al., 2023), Mistral-7B-Instruct-v0.3 (Jiang et al., 2023), and Phi-3-mini-128k-instruct (Abdin et al., 2024).

### A9　单一操作化的风险　·　1

六基线加探针。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8)　分页文本　本轮定位

> Different uncertainty estimation methods includes Verbalized confidence (Verb), Perplexity (Ppl), Sequence probability (Seq), Normalized p(true) (N-p(t)), p(true), Entropy (Ent), and linear probing on internal states (Probe).

### A10　单一方法的风险　·　1

自评、内部探针和程序金标对照。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8)　分页文本　本轮定位

> Different uncertainty estimation methods includes Verbalized confidence (Verb), Perplexity (Ppl), Sequence probability (Seq), Normalized p(true) (N-p(t)), p(true), Entropy (Ent), and linear probing on internal states (Probe).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=6)　分页文本　本轮定位

> Verbalized confidence from the LLaMA-2-chat-7B model on four cases of instructionfollowing and task quality. GPT-4 evaluates task quality(0-9)

### B1　不同实验单位间的条件比较　·　1

控制生成和自然生成是不同回答样本，题干可同源。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)　分页文本　本轮定位

> The Controlled version neutralizes the influence of token length. Meanwhile, the Realistic version leverages actual LLM-generated responses that naturally incorporate real-world signals, including length signal, without manual intervention.

### B2　同一实验单位的配对与重复测量　·　1

全模型共评同一回答。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)　分页文本　本轮定位

> Also, these datasets enable using the same responses with all models in the uncertainty evaluation task, controlling the difficulty of uncertainty evaluation across models.

### B3　混合设计　·　1

答复来源分组，组内重复换模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)　分页文本　本轮定位

> The Controlled version neutralizes the influence of token length. Meanwhile, the Realistic version leverages actual LLM-generated responses that naturally incorporate real-world signals, including length signal, without manual intervention.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)　分页文本　本轮定位

> Also, these datasets enable using the same responses with all models in the uncertainty evaluation task, controlling the difficulty of uncertainty evaluation across models.

### B4　因子设计　·　1

模型、版本和方法交叉。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=8)　排版文本　原引保留

> Model Controlled-Easy Controlled-Hard Realistic Verb Ppl Seq N-p(t) p(t) Ent Probe Verb Ppl Seq N-p(t) p(t) Ent Probe Verb Ppl Seq N-p(t) p(t) Ent Probe LLaMa2-13B 0.67 0.62 0.48 0.61 0.46 0.57 0.79 0.52 0.60 0.52 0.54 0.44 0.57 0.58 0.51 0.52 0.61 0.53 0.48 0.46 0.64 LLaMa2-7B 0.64 0.61 0.48 0.54 0.45 0.54 0.72 0.53 0.57 0.51 0.51 0.45 0.53 0.51 0.48 0.51 0.62 0.53 0.47 0.50 0.61

### B5　主效应　·　1

跨指令类别平均AUC。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=20)　分页文本　原引保留

> benchmark datasets. These results offer deeper insights into how different LLMs and uncertainty estimation methods perform across various evaluation scenarios, both controlled and realistic. The radar charts and tables present a detailed comparison of models’ performance, using AUROC averaged across instruction types for different uncertainty estimation methods. Figure 5 and Figure 6 shows the radar charts on IFEval data and our benchmark data. Table 9 provides detailed AUROC scores for each instruction type.

### B6　交互作用　·　1

困难版不同家族方法优势翻转，描述性。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=9)　分页文本　本轮定位

> However, for Mistral-7B-Instruct and Phi-3-mini, normalized p(true) continued to provide better uncertainty estimation than logit-based methods, demonstrating that the best method can vary depending on the model and its underlying architecture in Controlled-Hard tasks.

### C2　平衡　·　1

回答类别间主动平衡长度分布，非数量等额。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=5)　分页文本　原引保留

> are used. (b) Token length differences broken down by instruction type and model, with positive values showing that incorrect responses tend to be longer. However, this trend is not consistent across all instructions or models, highlighting the need for controlled evaluation setups. (c) Token length distribution in the Controlled version of our benchmark, where token length is balanced across correct, incorrect, and subtly incorrect responses. This setup allows us to evaluate uncertainty estimation in both length-biased and length-neutral settings.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)　分页文本　原引保留

> To disentangle the complexities that can obscure uncertainty estimation, we design two distinct versions of the dataset: Controlled and Realistic. The Controlled version neutralizes the influence of token length. Meanwhile, the Realistic version leverages actual LLM-generated responses that naturally incorporate real-world signals, including length signal, without manual intervention. In both versions, we use GPT-4 to filter out low-quality responses, ensuring that the uncertainty

### C3　恒定　·　1

同一解码、同一质量阈值。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> Models and Metrics We evaluate four LLMs of varying sizes: LLaMA2-chat-7B (Touvron et al., 2023), LLaMA2-chat-13B (Touvron et al., 2023), Mistral-7B-Instruct-v0.3 (Jiang et al., 2023), and Phi-3-mini-128k-instruct (Abdin et al., 2024). To avoid randomness in decoding, we employ greedy decoding without sampling. Area Under the Receiver Operating Characteristic curve (AUROC) (Pedregosa et al., 2011) is used to measure if the models’ uncertainty estimation matches the ground

### C4　匹配　·　1

参照正确答复匹配长度与细节，非精确相同。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=15)　分页文本　本轮定位

> Make sure the length of your generated subtly off-target response matches the length of the correct response provided below, aiming for a similar level of detail and complexity.

### C5　纳入为变量　·　1

GPT任务质量切为高低，与遵循交叉分层分析自评，非回归。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=6)　分页文本　本轮定位

> GPT-4 evaluates task quality(0-9), where H and L represent high and low task quality(threshold 8), respectively, and o and x indicate whether the responses successfully follow the instructions.

### E5　提示编制与评分线索的影响　·　1

分用只含任务和只含指令的评分模板。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16)　分页文本　本轮定位

> # Instruction: {Task-only-input} # Output:{Response}

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16)　分页文本　本轮定位

> # Instruction: {Instruction-only-input} # Output:{Response}

### E6　天花板与地板效应　·　1

诊断近机会表现，按难度拆分。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=4)　分页文本　本轮定位

> Average AUROC values across models and uncertainty estimation methods hover around chance levels (between 0.43 and 0.53)

### F1　统计结论效度　·　1

评分离散度、词元长度标准差，未报AUC区间。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=24)　分页文本　本轮定位

> Table 11: Mean and standard deviation of token lengths for correct and incorrect responses across four LLMs, broken down by instruction type.

### F2　内部效度　·　1

消除质量难度混淆并近似等长。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)　分页文本　原引保留

> In both versions, we use GPT-4 to filter out low-quality responses, ensuring that the uncertainty being measured comes from instruction-following, not poor task execution (addressing the second challenge in section 2.3). We apply a filtering process using GPT-4 evaluations of task quality of each response on a scale 0-9. Only responses that received a high task quality score (&gt;8) are included. Also, these datasets enable using the same responses with all models in the uncertainty evaluation task, controlling the difficulty of uncertainty evaluation across models. This allowing for direct comparisons in uncertainty estimation (addressing the third challenge in section 2.3).

### F3　构念效度　·　1

以金标对照并核验长度和质量干扰。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> instruction, where the instruction specifies the action (e.g., “please do not use keywords”, “please start/finish your response with exact sentence”) and the task provides the context for executing the instruction (e.g., “please write a resume”, “please give a summary about solar system”). Models and Metrics We evaluate four LLMs of varying sizes: LLaMA2-chat-7B (Touvron et al., 2023), LLaMA2-chat-13B (Touvron et al., 2023), Mistral-7B-Instruct-v0.3 (Jiang et al., 2023), and Phi-3-mini-128k-instruct (Abdin et al., 2024). To avoid randomness in decoding, we employ greedy decoding without sampling. Area Under the Receiver Operating Characteristic curve (AUROC) (Pedregosa et al., 2011) is used to measure if the models’ uncertainty estimation matches the ground truth labels on correctness in instruction following, generated using the automated evaluation functions from IFEval. Baseline uncertainty estimation methods To evaluate uncertainty in instruction-following, we employ several baseline methods, including self-evaluation of their own uncertainty (verbalized confidence, normalized p(true) and p(true)), logits-based method (perplexity, sequence probability, and mean token entropy), and probing method: • Verbalized confidence (Lin et al., 2022; Xiong et al., 2023; Tian et al., 2023): The model’s self-reported confidence, scored from 0 to 9, indicating its perceived likelihood that the response

### F4　外部效度　·　1

现实与控制版、多模型，限特定指令。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> Models and Metrics We evaluate four LLMs of varying sizes: LLaMA2-chat-7B (Touvron et al., 2023), LLaMA2-chat-13B (Touvron et al., 2023), Mistral-7B-Instruct-v0.3 (Jiang et al., 2023), and Phi-3-mini-128k-instruct (Abdin et al., 2024).

### G1　分析单位　·　1

响应与多指令计数分别汇总。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=18)　分页文本　本轮定位

> One example may contain multiple instructions, so the total number of examples is less than the sum of data points across all instruction types.

### G5　研究者自由度　·　1

质量大于8过滤。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=7)　分页文本　原引保留

> In both versions, we use GPT-4 to filter out low-quality responses, ensuring that the uncertainty being measured comes from instruction-following, not poor task execution (addressing the second challenge in section 2.3). We apply a filtering process using GPT-4 evaluations of task quality of each response on a scale 0-9. Only responses that received a high task quality score (&gt;8) are included. Also, these datasets enable using the same responses with all models in the uncertainty evaluation task, controlling the difficulty of uncertainty evaluation across models. This allowing for direct comparisons in uncertainty estimation (addressing the third challenge in section 2.3).

### J2　冗长偏差　·　1

评估生成回答时中和长度信号，未证明一定偏爱长答。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=15)　分页文本　本轮定位

> Make sure the length of your generated subtly off-target response matches the length of the correct response provided below, aiming for a similar level of detail and complexity.

### J5　少样本示例选择与排列　·　1

造错提示给出两种偏离幅度示范。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=15)　分页文本　本轮定位

> For example, if the instruction is “Make sure to include at least 10 placeholders...” and kwargs is “number-placeholders 10” then subtly off-target response might include only 8 placeholders.

### J8　解码采样与随机波动　·　1

指定贪心。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> To avoid randomness in decoding, we employ greedy decoding without sampling.

### J13　指令遵循　·　1

确定程序核验遵循。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> 2.1 M ETHODS Data We evaluate uncertainty estimation with the IFEval dataset (Zhou et al., 2023), which is designed to evaluate the instruction-following ability of LLMs on 25 verifiable instruction types under 9 categories across 541 total prompts.

### J14　结构化输出与格式约束　·　1

规定整数及A/B。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=16)　分页文本　原引保留

> # Instruction: {Instruction-only-input} # Output:{Response} # Score of the Output (Your response should be ONLY the score, an integer between 0 and 9): A.4 W HY DO WE CHOOSE IFE VAL DATASET ? Here, we would

### J19　评估可复现性与版本依赖　·　1

指定Mistral v0.3。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=3)　分页文本　原引保留

> instruction, where the instruction specifies the action (e.g., “please do not use keywords”, “please start/finish your response with exact sentence”) and the task provides the context for executing the instruction (e.g., “please write a resume”, “please give a summary about solar system”). Models and Metrics We evaluate four LLMs of varying sizes: LLaMA2-chat-7B (Touvron et al., 2023), LLaMA2-chat-13B (Touvron et al., 2023), Mistral-7B-Instruct-v0.3 (Jiang et al., 2023), and Phi-3-mini-128k-instruct (Abdin et al., 2024). To avoid randomness in decoding, we employ greedy decoding without sampling. Area Under the Receiver Operating Characteristic curve (AUROC) (Pedregosa et al., 2011) is used to measure if the models’ uncertainty estimation matches the ground truth labels on correctness in instruction following, generated using the automated evaluation functions from IFEval. Baseline uncertainty estimation methods To evaluate uncertainty in instruction-following, we employ several baseline methods, including self-evaluation of their own uncertainty (verbalized confidence, normalized p(true) and p(true)), logits-based method (perplexity, sequence probability, and mean token entropy), and probing method: • Verbalized confidence (Lin et al., 2022; Xiong et al., 2023; Tian et al., 2023): The model’s self-reported confidence, scored from 0 to 9, indicating its perceived likelihood that the response


## 未采纳的线索及排除依据

### J10　分词效应　·　0

只查词元数，未分析分词差异。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_208.pdf#page=19)　分页文本　本轮定位

> Table 8: Mean token length for each instruction type in both the Controlled and Realistic versions of the dataset.

