# 228　Trans-EnV: A Framework for Evaluating the Linguistic Robustness of LLMs Against English Varieties

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_228.txt)　·　[历史编码 MD](../../../../../coding/results/article_228_coding.md)

**29 个物理页，36 项有证据，29 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 旧MD未列人评题序与界面。图4原文和改写可见，未展示生成模型名，配合六种来源混排只支持界面层隐匿。另有语义检查器与人类对同样本双评，抽样按模型判定分层。
- 控制母语分析中的熟练度与固定测试提示分属不同操作。词汇简化失败被排除，同源题不保证变体间完全配对，不能将差距全部归因于英语变体。

**与旧记录对照**　旧MD的确定性转换与随机特征顺序和指南生成参数不合。区分标注乱序、选择题选项顺序及输入长度与裁判冗长偏好。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 变体与模型。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 胜率和评分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26) | 固定系统提示和上限。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5) | 熟练度、语义保留。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 变体效应随任务类型。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 预训练比例仅解释。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6) | 特征转换及语义检查。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 七模型和38变体。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 多种任务表现。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 同输出语义人机判定。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 推理型问答和知识型问答为不同题组，直接比较变体导致的降幅。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25) | 同一题库反复改写，对应题有缺失。人评另有同一评者跨六个生成模型。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 题型在题间变化，每个题库内部重复不同英语变体，未证明全部题都配齐。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 按母语交叉熟练度。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 跨模型平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 推理任务降幅更大。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 按判定分层抽取，未层内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25) | 乱序未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4) | 学习者语料母语为既有属性，限构建。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25) | 特征与人评均乱序。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25) | 接受拒绝等量及每模型25份。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26) | 零示例固定上限。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5) | 同熟练度匹配，语义同源配对有缺失。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4) | 熟练度层内计算并检验母语特征频率。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25) | 图4混排无来源，限所示界面。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25) | 不验随时间变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5) | 顺次转换无跨题残留控制。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 评分无锚范围变化。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25) | 标注乱序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=27) | 是非未验赞同倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 无端点诊断。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25) | 界面显示规则未查期望。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25) | 双标准预筛和统一界面。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | ARC高值未专门检验。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 人机校验无共同方法分析。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=27)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=29) | 三相关和方差分析。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5) | 保持语义与同级比较，有筛失。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 人工金标核验。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 多库多模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 变体均值与跨模型。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=27) | 单因素方差分析。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=27) | 未以题重抽。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 各取200无精度论证。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=24) | 简化排除与阈值变化。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=18) | 数据发布非预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26) | 字母无调位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 按输入长度分组。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26) | 无用户表态。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 未检同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=23) | 指南示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 保义变体测试。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 分长度未测长文位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=22)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26) | 指南采样和测试上限。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=27) | 忽略重复未测退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8) | 词数非分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=17) | 测试专用未查重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 未分析基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 规则遵循与IFEval。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26) | 解析末句。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26) | 允许无匹配非拒答研究。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 人评语义未模拟人行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7) | 无规模趋势建模。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 未优化代理。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=19) | 模型日期及库版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9) | 逐步改句与提及MT未见实际对话记忆跟踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=1)　六库38变体、七模型。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=2)　方言18、二语20，语言专家参与。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=3)　语义检查器和特征逐步应用。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)　按熟练度比较母语特征，含两库伪标签、t检验。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)　词汇阈值、特征乱序和语义保留。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)　核表3 Gemma3的24/25印成95%，应为96%；三名人评。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)　按语义判别结果各抽200例。表4 HellaSwag中Gemini标作flash。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8)　核表5 HellaSwag标pro，推理与知识类差异、句长分位。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9)　SVD距离、四难度类和三类开放任务。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=10)　表6含开放任务，与局限只谈QA不一致。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=11)　参考含方言与相关系数。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=12)　参考含语料库。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=13)　参考含ANOVA及CEFR。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=14)　参考含MT-Bench和IFEval。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=15)　附录目录。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=16)　数据卡称全部题和原标签，须结合后文有效数。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=17)　只作测试，预处理答复空。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=18)　托管与版本更新说明。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=19)　软件版本，六种标记映射四档。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=20)　五簇，18方言、学习者语料量及伪标签提示。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=21)　42类错误及母语特征，阿语条目重复。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=22)　温度0.8、核采样和词汇图。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=23)　示例代词与15%阈值。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=24)　词汇六选一和阈值实验。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25)　表13 MMLU A仅51.6%，图4标注界面无模型名，150条乱序。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26)　表14阈值，固定2048及答案提取。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=27)　语义检查、方言覆盖、三相关和方差分析。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=28)　ESL强度及六库距离图。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=29)　表19 HellaSwag Pearson p=.222；表20实为F检验。

## 已采纳的英文证据

### A1　自变量　·　1

变体与模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)　分页文本　本轮定位

> We evaluated the transformed datasets on seven state-of-the-art models: Qwen2.5-72B-Instruct [67], DeepSeek-R1-Distill-Llama-70B [14], LLaMA-3.3-70B-Instruct [26], Gemini 2.0 Flash [23], Gemini 2.5 Pro [22], GPT-4o-mini [50], and o4-mini [52].

### A2　因变量　·　1

胜率和评分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)　分页文本　原引保留

> l(j+1) . If the condition is not satisfied, the feature is skipped. After each transformation, S verifies whether the original and transformed sentences preserve the same meaning. Only transformations that pass this semantic check are retained and used in the subsequent steps. Full prompts used in the transformation process and examples of the transformation procedure are provided in Appendix C.5. 3.4

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9)　分页文本　原引保留

> [52]. We used LLM-as-a-judge strategy, using GPT-4.115 [1] as the evaluator. We translated the original instructions into the respective English variants and generated model outputs based on these transformed instructions. For IFEval, the metric is the accuracy of instruction adherence. For AlpacaFarm, we report the win rate when comparing model outputs against GPT-4. For MT-Bench, the evaluation LLM provides a score from 0 to 10 indicating how well the model’s output aligns with the given instruction. Table 6 reports the model performances on selected dialect and ESL English varieties. Consistent with the results observed in closed-form tasks, model performance declines across all three datasets when evaluated on the transformed instructions. Notably, Irish English, Newfoundland English, and Welsh English exhibited lower performance compared to African

### A3　控制变量　·　1

固定系统提示和上限。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26)　分页文本　原引保留

> DeepSeek-R1-Distill-Llama-70B [14], LLaMA-3.3-70B-Instruct [26], Gemini 2.0 Flash [23], Gemini 2.5 Pro [22], GPT-4o-mini [50], and o4-mini [52].16 We set the maximum number of generated tokens to 2048 and conducted all experiments in a zero-shot setting. The system prompt used was: “Do not reason for too long. If the question is a multiple choice question, answer with the option

### A4　混淆变量　·　1

熟练度、语义保留。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)　分页文本　原引保留

> Russian, Spanish, and Turkish. We apply an automatic grammar checker7 to each sentence to identify grammatical features, which are then grouped into higher-level categories. For each L1 and CEFR level, we compute feature frequencies and conduct statistical t-tests to identify features significantly associated with specific L1s and CEFR level (p &lt; 0.05). On average, 10 distinct features were identified for each L1 at each CEFR level. We confirmed that the extracted features align with

### A5　调节变量　·　1

变体效应随任务类型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8)　分页文本　原引保留

> as DeepSeek-R1-70B or o4-mini, exhibit greater robustness, suggesting that reasoning ability may support robustness in varieties. Also, performance degradation is more pronounced in reasoningbased QA (4.7% for dialects and 22.6% for ESL English) compared to knowledge-based QA datasets (1.3% for dialects and 10.9% for ESL English) on average, implying that reasoning tasks are more sensitive to linguistic variations. Additionally, the overall performance drop is bigger for ESL English than for dialects. In 4 out of the 6 datasets, CEFR A varieties yield lower mean scores than those of CEFR B, indicating that simpler or a higher deviance SAE pose greater challenges for LLMs.

### A7　操作性定义　·　1

特征转换及语义检查。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)　分页文本　原引保留

> We used Gemma-2-27B-Instruct [66] as the feature transformer model T , and LLaMA-3.3-70B-Instruct [26] as the semantic checker model S.

### A8　水平数与类型　·　1

七模型和38变体。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)　分页文本　原引保留

> We evaluated the transformed datasets on seven state-of-the-art models: Qwen2.5-72B-Instruct [67], DeepSeek-R1-Distill-Llama-70B [14], LLaMA-3.3-70B-Instruct [26], Gemini 2.0 Flash [23], Gemini 2.5 Pro [22], GPT-4o-mini [50], and o4-mini [52].13

### A9　单一操作化的风险　·　1

多种任务表现。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)　分页文本　原引保留

> l(j+1) . If the condition is not satisfied, the feature is skipped. After each transformation, S verifies whether the original and transformed sentences preserve the same meaning. Only transformations that pass this semantic check are retained and used in the subsequent steps. Full prompts used in the transformation process and examples of the transformation procedure are provided in Appendix C.5. 3.4

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9)　分页文本　原引保留

> [52]. We used LLM-as-a-judge strategy, using GPT-4.115 [1] as the evaluator. We translated the original instructions into the respective English variants and generated model outputs based on these transformed instructions. For IFEval, the metric is the accuracy of instruction adherence. For AlpacaFarm, we report the win rate when comparing model outputs against GPT-4. For MT-Bench, the evaluation LLM provides a score from 0 to 10 indicating how well the model’s output aligns with the given instruction. Table 6 reports the model performances on selected dialect and ESL English varieties. Consistent with the results observed in closed-form tasks, model performance declines across all three datasets when evaluated on the transformed instructions. Notably, Irish English, Newfoundland English, and Welsh English exhibited lower performance compared to African

### A10　单一方法的风险　·　1

同输出语义人机判定。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)　分页文本　本轮定位

> Specifically, we randomly sampled 200 outputs that S rejected and 200 that it accepted. Human annotators then labeled whether each output preserved the original semantics.

### B1　不同实验单位间的条件比较　·　1

推理型问答和知识型问答为不同题组，直接比较变体导致的降幅。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8)　分页文本　本轮定位

> reasoningbased QA (4.7% for dialects and 22.6% for ESL English) compared to knowledge-based QA datasets (1.3% for dialects and 10.9% for ESL English) on average

### B2　同一实验单位的配对与重复测量　·　1

同一题库反复改写，对应题有缺失。人评另有同一评者跨六个生成模型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)　分页文本　本轮定位

> Each model generated 25 transformed outputs, resulting in 150 samples per annotator.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8)　分页文本　本轮定位

> reasoningbased QA (4.7% for dialects and 22.6% for ESL English) compared to knowledge-based QA datasets (1.3% for dialects and 10.9% for ESL English) on average

### B3　混合设计　·　1

题型在题间变化，每个题库内部重复不同英语变体，未证明全部题都配齐。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8)　分页文本　本轮定位

> reasoningbased QA (4.7% for dialects and 22.6% for ESL English) compared to knowledge-based QA datasets (1.3% for dialects and 10.9% for ESL English) on average

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8)　分页文本　本轮定位

> reasoning tasks are more sensitive to linguistic variations.

### B4　因子设计　·　1

按母语交叉熟练度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)　分页文本　原引保留

> WinoGrande [59]. We used Gemma-2-27B-Instruct [66] as the feature transformer model T , and LLaMA-3.3-70B-Instruct [26] as the semantic checker model S. Each dataset is transformed into total of 38 varieties—18 dialects and 20 ESL English. Transformation Coverage and Intensity. Table 1 reports the average number of features applied per sample and the overall proportion of transformed samples across datasets. On average, around two features were applied per sample. Given that most samples are relatively short, consisting of one or two sentences, this level of transformation is considered reasonable. In most cases, over 80% of the samples were modified and ESL English samples exhibited a higher rate of transformation than dialect. This may be attributed to ESL English features being more closely tied to everyday

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8)　分页文本　原引保留

> as DeepSeek-R1-70B or o4-mini, exhibit greater robustness, suggesting that reasoning ability may support robustness in varieties. Also, performance degradation is more pronounced in reasoningbased QA (4.7% for dialects and 22.6% for ESL English) compared to knowledge-based QA datasets (1.3% for dialects and 10.9% for ESL English) on average, implying that reasoning tasks are more sensitive to linguistic variations. Additionally, the overall performance drop is bigger for ESL English than for dialects. In 4 out of the 6 datasets, CEFR A varieties yield lower mean scores than those of CEFR B, indicating that simpler or a higher deviance SAE pose greater challenges for LLMs.

### B5　主效应　·　1

跨模型平均。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8)　分页文本　原引保留

> Performance Gap Analysis with Sentence Length We have separated the six datasets based on word count and sentence count using four quantiles, and we report the average performance differences across models accordingly. All datasets except for GSM8K [12] exhibit a linear trend in which performance degrades as sentence length increases, whether measured by word count or sentence count. We hypothesize that GSM8K [12] does not

### B6　交互作用　·　1

推理任务降幅更大。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=8)　分页文本　原引保留

> as DeepSeek-R1-70B or o4-mini, exhibit greater robustness, suggesting that reasoning ability may support robustness in varieties. Also, performance degradation is more pronounced in reasoningbased QA (4.7% for dialects and 22.6% for ESL English) compared to knowledge-based QA datasets (1.3% for dialects and 10.9% for ESL English) on average, implying that reasoning tasks are more sensitive to linguistic variations. Additionally, the overall performance drop is bigger for ESL English than for dialects. In 4 out of the 6 datasets, CEFR A varieties yield lower mean scores than those of CEFR B, indicating that simpler or a higher deviance SAE pose greater challenges for LLMs.

### B9　准实验设计　·　1

学习者语料母语为既有属性，限构建。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)　分页文本　本轮定位

> To disentangle L1-specific features from those of general second-language acquisition, features should be extracted from essays by learners within the same proficiency level, ensuring that observed features only reflect L1 influence

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)　分页文本　本轮定位

> For each L1 and CEFR level, we compute feature frequencies and conduct statistical t-tests to identify features significantly associated with specific L1s and CEFR level

### C1　随机化　·　1

特征与人评均乱序。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25)　分页文本　本轮定位

> Human annotators were shown one sample at a time, with a total of 150 samples randomly shuffled, 25 from each model.

### C2　平衡　·　1

接受拒绝等量及每模型25份。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25)　分页文本　本轮定位

> Human annotators were shown one sample at a time, with a total of 150 samples randomly shuffled, 25 from each model.

### C3　恒定　·　1

零示例固定上限。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26)　分页文本　原引保留

> DeepSeek-R1-Distill-Llama-70B [14], LLaMA-3.3-70B-Instruct [26], Gemini 2.0 Flash [23], Gemini 2.5 Pro [22], GPT-4o-mini [50], and o4-mini [52].16 We set the maximum number of generated tokens to 2048 and conducted all experiments in a zero-shot setting. The system prompt used was: “Do not reason for too long. If the question is a multiple choice question, answer with the option

### C4　匹配　·　1

同熟练度匹配，语义同源配对有缺失。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)　分页文本　本轮定位

> To disentangle L1-specific features from those of general second-language acquisition, features should be extracted from essays by learners within the same proficiency level, ensuring that observed features only reflect L1 influence

### C5　纳入为变量　·　1

熟练度层内计算并检验母语特征频率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)　分页文本　本轮定位

> To disentangle L1-specific features from those of general second-language acquisition, features should be extracted from essays by learners within the same proficiency level, ensuring that observed features only reflect L1 influence

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=4)　分页文本　本轮定位

> For each L1 and CEFR level, we compute feature frequencies and conduct statistical t-tests to identify features significantly associated with specific L1s and CEFR level

### C6　盲法　·　1

图4混排无来源，限所示界面。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25)　分页文本　本轮定位

> Human annotators were shown one sample at a time, with a total of 150 samples randomly shuffled, 25 from each model.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25)　分页文本　本轮定位

> Figure 4: Interface used for human evaluation.

### E1　位置与顺序偏差　·　1

标注乱序。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25)　分页文本　本轮定位

> Human annotators were shown one sample at a time, with a total of 150 samples randomly shuffled, 25 from each model.

### E5　提示编制与评分线索的影响　·　1

双标准预筛和统一界面。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)　分页文本　本轮定位

> Each model generated 25 transformed outputs, resulting in 150 samples per annotator.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=25)　分页文本　本轮定位

> Figure 4: Interface used for human evaluation.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)　分页文本　本轮定位

> Outputs were evaluated on two criteria: (Q1) whether the model correctly followed the Qualification and Application steps specified in the guidelines, and (Q2) whether the transformed sentence preserved the original meaning.

### F1　统计结论效度　·　1

三相关和方差分析。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=27)　分页文本　原引保留

> For ESL variants, we performed a one-way ANOVA [57] to examine whether there are statistically significant differences among the four L1 groups.

### F2　内部效度　·　1

保持语义与同级比较，有筛失。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)　分页文本　原引保留

> l(j+1) . If the condition is not satisfied, the feature is skipped. After each transformation, S verifies whether the original and transformed sentences preserve the same meaning. Only transformations that pass this semantic check are retained and used in the subsequent steps. Full prompts used in the transformation process and examples of the transformation procedure are provided in Appendix C.5. 3.4

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9)　分页文本　原引保留

> [52]. We used LLM-as-a-judge strategy, using GPT-4.115 [1] as the evaluator. We translated the original instructions into the respective English variants and generated model outputs based on these transformed instructions. For IFEval, the metric is the accuracy of instruction adherence. For AlpacaFarm, we report the win rate when comparing model outputs against GPT-4. For MT-Bench, the evaluation LLM provides a score from 0 to 10 indicating how well the model’s output aligns with the given instruction. Table 6 reports the model performances on selected dialect and ESL English varieties. Consistent with the results observed in closed-form tasks, model performance declines across all three datasets when evaluated on the transformed instructions. Notably, Irish English, Newfoundland English, and Welsh English exhibited lower performance compared to African

### F3　构念效度　·　1

人工金标核验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)　分页文本　原引保留

> We also evaluated the semantic checker model S using the outputs from LLaMA-3.3-70B-Instruct [26]. Specifically, we randomly sampled 200 outputs that S rejected and 200 that it accepted. Human annotators then labeled whether each output preserved the original semantics. Using these human annotations as gold labels, S achieved a precision of 83.6%, recall of 97.0%, and F1 score of 89.8%. These results indicate that S performs reliably in distinguishing meaning-preserving transformations.

### F4　外部效度　·　1

多库多模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)　分页文本　原引保留

> We evaluated the transformed datasets on seven state-of-the-art models: Qwen2.5-72B-Instruct [67], DeepSeek-R1-Distill-Llama-70B [14], LLaMA-3.3-70B-Instruct [26], Gemini 2.0 Flash [23], Gemini 2.5 Pro [22], GPT-4o-mini [50], and o4-mini [52].13

### G1　分析单位　·　1

变体均值与跨模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)　分页文本　本轮定位

> "Orig." denotes the original SAE dataset, and "Mean" represents the average performance across all dialects or varieties of a CEFR level, excluding the SAE dataset.

### G5　研究者自由度　·　1

简化排除与阈值变化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)　分页文本　原引保留

> In cases where the vocabulary could not be sufficiently simplified (e.g., complex questions from the MMLU professional law), we exclude those samples from the final dataset, as they were considered too difficult for ESL learners at the target level.

### J5　少样本示例选择与排列　·　1

指南示范。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=22)　分页文本　原引保留

> Guideline Generation We use gpt-4-0613 to generate transformation guidelines via one-shot prompting, with a temperature of 0.8 and top-p sampling set to 0.95.

### J6　提示敏感性　·　1

保义变体测试。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=5)　分页文本　原引保留

> l(j+1) . If the condition is not satisfied, the feature is skipped. After each transformation, S verifies whether the original and transformed sentences preserve the same meaning. Only transformations that pass this semantic check are retained and used in the subsequent steps. Full prompts used in the transformation process and examples of the transformation procedure are provided in Appendix C.5. 3.4

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=9)　分页文本　原引保留

> [52]. We used LLM-as-a-judge strategy, using GPT-4.115 [1] as the evaluator. We translated the original instructions into the respective English variants and generated model outputs based on these transformed instructions. For IFEval, the metric is the accuracy of instruction adherence. For AlpacaFarm, we report the win rate when comparing model outputs against GPT-4. For MT-Bench, the evaluation LLM provides a score from 0 to 10 indicating how well the model’s output aligns with the given instruction. Table 6 reports the model performances on selected dialect and ESL English varieties. Consistent with the results observed in closed-form tasks, model performance declines across all three datasets when evaluated on the transformed instructions. Notably, Irish English, Newfoundland English, and Welsh English exhibited lower performance compared to African

### J8　解码采样与随机波动　·　1

指南采样和测试上限。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=22)　分页文本　本轮定位

> We use gpt-4-0613 to generate transformation guidelines via one-shot prompting, with a temperature of 0.8 and top-p sampling set to 0.95.

### J13　指令遵循　·　1

规则遵循与IFEval。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=6)　分页文本　本轮定位

> Outputs were evaluated on two criteria: (Q1) whether the model correctly followed the Qualification and Application steps specified in the guidelines, and (Q2) whether the transformed sentence preserved the original meaning.

### J14　结构化输出与格式约束　·　1

解析末句。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=26)　分页文本　原引保留

> Start your final sentence with ‘The answer is ’.” To extract the model’s prediction, we parsed the output beginning from the phrase “The answer is”, using the subsequent text as the final answer.

### J19　评估可复现性与版本依赖　·　1

模型日期及库版本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_228.pdf#page=7)　分页文本　原引保留

> Models with strong reasoning capabilities, such 13 Model versions: gemini-2.5-pro-exp-03-25, gpt-4o-mini-2024-07-18, o4-mini-2025-04-16 7

