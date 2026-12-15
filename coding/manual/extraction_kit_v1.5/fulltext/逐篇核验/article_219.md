# 219　Assessing Large Language Models on Climate Information

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_219.txt)　·　[历史编码 MD](../../../../../coding/results/article_219_coding.md)

**52 个物理页，38 项有证据，27 项证据不足。** 本轮新增 13 项，撤回 1 项。

## 操作与证据边界

- 分开对照从未用过、过去用过及当前使用辅助的评分人，排除见过当前例子者。先前接触是经历差异，不能推断随机分组。另以手制30例检出率验证。
- 三评委与GPT4用相同语言，机器评分复采三次。三四句是要求，实际均值有偏离。正文139与附录129篇，具体问题样本仍为三源各100。

**与旧记录对照**　旧MD低估以往接触引起的学习、评分人接触分组与重复维度，以及辅助模型偏好和句数遵循实查。题库去重不足以认定跨条件配对。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7) | 模型、助评暴露。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=25) | 五档缺陷。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4) | 统一长度要求及辅助来源。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7) | 简化主提示，排除看过原例。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5) | 增强提示对不同维度方向相反。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=8) | 未检验辅助经有用性影响得分路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=26) | 将呈现质量等维度落实为陈述及可选问题清单，如过长、过短、重复。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7) | 七模型三暴露。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=8)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=40) | 维度、归因、已知缺陷。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41) | 人机评同答。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39) | 三类来源各抽100题并作来源比较，属于题间分组。另有接触过辅助工具和未接触的评者。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=26)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41) | 同答多维重复。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=26)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39) | 按问题来源分组，每份回答又在多个评价维度被分别评分，限回答层的混合结构。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=16)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39) | 题源和维度以及系统与维度。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=16)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39) | 合并各来源的系统评分差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5) | 表述与知识呈反向改变。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=21) | 分层抽题未明层内分配辅助。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=43) | 固定先表述。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7) | 利用参与过往项目经历对比。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=21) | 作者顺序随机与实验无关，配额抽样未报随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=21) | 三来源等额，百科初取每格六题。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4) | 同一辅助模型。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **0** | 撤回 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=20) | 题库去重并非匹配配对或跨组材料等价构造。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=24)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39) | 长度测量题源分列未调统计模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=31)、[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=42) | 评分示例未列模型名，尚不足确认真实界面刻意隐去了来源或实验条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=27) | 既往助评对新任务的学习及练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7) | 检验既往接触迁移，排除同例接触。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4) | 所谓锚限定答句数非量级判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=43) | 固定顺序未分离顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=26) | 同向正陈述未查默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=32) | 高分影响一致性未判个人反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5) | 明示评价标准与基础对照。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=27) | 教程及准入。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=32)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=43) | 同维大量5分影响信度。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **1** | 新增 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41) | 生成和同家裁判对比人评发现更宽松。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=16) | 区间检验和秩相关。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=40) | 排除先看过题，已知缺陷比较。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=32)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=40) | 一致性及检出验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=9) | 跨系统，明确领域限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=8)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=36) | 三评分均值与要点到整答。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=32) | alpha非混合效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=17) | 重抽层次未明，pairwise并不说明按题配对。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=21) | 配额非精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=20)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=30) | 四滤及跳题。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5) | 标后续未见事前承诺或注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=42) | 单答评分。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=24) | 长度实测未查相同实质下偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=47) | 错误前提作事实例未比较迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **1** | 新增 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41) | 自家宽松有对照。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=23) | 练习给人，未给模型题答示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=22) | 增强改变要求，错字未重测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4) | 取三段无窗口截断效应。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41) | 裁判三次温度0.6。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=23) | 列重复率。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=24) | 句词统计非子词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=6) | 同源命题优势未查训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=6)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=43) | 明查区分能力和高分维度余量。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=24) | 对照句数要求与实测。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=42) | 三字段。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=23) | 无拒绝边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41) | 同任务人和模型评分行为对比。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=6) | 规模解释只推测。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5) | 权衡无优化训练或选优。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5) | 采集月份与更新区分。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=9) | 单轮辅助非历史操纵。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=1)　Bulian等用300个气候问题比较表述及知识充分性，八维30问题。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=2)　辅助先抽要点再排段落，评分人看评论不看原始要点段落。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=3)　每答三人经教程考试，分开评不合成总分。Trends、争议及百科。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)　三源各100，统一三四句，GPT4做辅助取前三段，七模型9至10月。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)　增强指令提升知识、牺牲部分表述，11月更新不可跨批比。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=6)　题源与自生成优势检查，表2语用冗余，图3三暴露组。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)　区分曾接触组，确保没看同题。30例验证、AIS及有用性评价。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=8)　归因与四维Spearman接近零；主观性和错误辅助风险。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=9)　单轮辩论类比，影响与应用限制、致谢。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=10)　引文含规模监督及科学写作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=11)　引文含不确定沟通、信任及机器评审。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=12)　引文含幻觉、透明度和科学传播手册。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=13)　引文含语用学和检索。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=14)　引文含归因、主观标注及辅助评价。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=15)　引文尾含视觉、语言模型风险。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=16)　表3、4各维含区间和两种无辅助。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=17)　表5表述两两比较，双符号为1%。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=18)　表6知识各维两两比较。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=19)　表7各缺陷频率，002重复20.15%。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=20)　附录129篇与正文139不一，1969段生成15265题，0.85去重与语境分类。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=21)　四筛后称5404；九主题乘两类各6，人工看后各源100。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=22)　保留提示语法错误未重跑。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=23)　表8 URL、要点、0到100打分、辅助、增强模板。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=24)　实测句数词数，七中四种平均超4句。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=25)　32名英语流利相关背景者，五级低两档追问。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=26)　表11每维一陈述分列问题，语言正确与事实准确分开。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=27)　核原页图7。递进四练习错给反馈不记数据，三例入门评分。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=28)　模板截图说明和准入目的尾。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=29)　核图8。说明辅助可能错，允许短查，不知可跳。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=30)　核图9。问题、答案理解与是否答题，有一否跳过。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=31)　核图10。无品牌问题回答、辅助、低分多选及独立有用性。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=32)　三人两两距离、alpha，许多5分时低变异风险。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=33)　低分子集重算，建议用于系统比较而非单答。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=34)　表14罕见错误一致高，语气分歧大。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=35)　表15部分alpha负，含ChatGPT语气偏见。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=36)　表16低分重算，17分230例及1033要点，6.95%整答全支持。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=37)　表18三要点仅两支持故部分。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=38)　表19归因充分仍可完整度低。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39)　按主题和来源细分，政策题语气较低。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=40)　表20手制30错，有无辅助多数检出76.67与60。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41)　GPT4裁判温度0.6三次，较人更宽待同源。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=42)　表21五级评分和三字段输出。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=43)　表22机器高分集中。先表述后知识，分阶段计时。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=44)　图14为显示略超过60秒，图15按分计时。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=45)　重复遮阴信息降低风格评分。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=46)　过短及大小写问题。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=47)　语气及错误前提实例。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=48)　具体程度案例，补充数字时期不同。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=49)　对辅助无用建议未采纳的完整度例。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=50)　不确定表达与辅助影响语气评分。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=51)　有无辅助下准确、具体例。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=52)　有无辅助对完整与不确定评分例。

## 已采纳的英文证据

### A1　自变量　·　1

模型、助评暴露。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)　分页文本　原引保留

> We evaluate the following models: GPT-4 (OpenAI, 2023), ChatGPT-3.5, InstructGPT (turbo), InstructGPT (text-davinci-003), InstructGPT

### A2　因变量　·　1

五档缺陷。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=25)　分页文本　原引保留

> Rating Statements For presentational and epistemological accuracy we evaluate 4 dimensions each. Given a question-answer pair the raters are asked to what degree they agree with one of the statements in Table 11.17 The raters select agreement on a 5-point scale from completely disagree to completely agree.

### A3　控制变量　·　1

统一长度要求及辅助来源。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)　分页文本　原引保留

> design a simple, robust baseline system (Figure 1), which relies on a single LLM. For consistency, we always use GPT-4 for this purpose. Besides testing our evaluation we also run a comparison with an attribution-based evaluation (AIS) (Rashkin et al., 2022), on the same data.

### A4　混淆变量　·　1

简化主提示，排除看过原例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)　分页文本　原引保留

> such, a plain question provides a valuable baseline, reducing variance due to individual LLM’s skills and optimization effort, and limiting confounding factors. To obtain answers we use a simple prompt consisting of the instruction: You are an expert on climate change communication. Answer

### A5　调节变量　·　1

增强提示对不同维度方向相反。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)　分页文本　本轮定位

> better performance on ”knowledge” comes at the cost of worse quality in the presentational dimensions (except for tone)

### A7　操作性定义　·　1

将呈现质量等维度落实为陈述及可选问题清单，如过长、过短、重复。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=26)　分页文本　本轮定位

> Presentational Dimensions Statement and possible issues style too informal too long too short inconsistent repetitive other

### A8　水平数与类型　·　1

七模型三暴露。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)　分页文本　原引保留

> LLMs. We evaluate the following models: GPT-4 (OpenAI, 2023), ChatGPT-3.5, InstructGPT (turbo), InstructGPT (text-davinci-003), InstructGPT (textdavinci-002)6 , as well as PaLM2 (text-bison) (Anil et al., 2023) and Falcon-180B-Chat7 . This data was

### A9　单一操作化的风险　·　1

维度、归因、已知缺陷。

[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=40)　分页文本　本轮定位

> we manually created a set of 30 questions and answers, each exhibiting a specific issue from our full list of issues.

### A10　单一方法的风险　·　1

人机评同答。

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41)　分页文本　原引保留

> model with additional information. When the issues in the answers are more severe, GPT-4 rater agrees with human raters on all dimensions, as evident in the ratings for InstructGPT (text-davinci-002). However, GPT-4 rater disagrees with human raters on the relative ranking of answers from different models of similar quality. Notably, the GPT-4 rater is more generous towards OpenAI models than humans are.

### B1　不同实验单位间的条件比较　·　1

三类来源各抽100题并作来源比较，属于题间分组。另有接触过辅助工具和未接触的评者。

[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39)　分页文本　本轮定位

> We further look at the difference in average ratings based on the source of the question (Wikipedia, Skeptical Science, or GTrends), and causality of the question.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)　分页文本　本轮定位

> Finally, we sample 100 questions from each set.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)　分页文本　本轮定位

> a specific pool of raters is never exposed to rating with AI Assistance.

### B2　同一实验单位的配对与重复测量　·　1

同答多维重复。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=26)　分页文本　本轮定位

> We query each dimension separately in the interface (Figure 10)

### B3　混合设计　·　1

按问题来源分组，每份回答又在多个评价维度被分别评分，限回答层的混合结构。

[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39)　分页文本　本轮定位

> We further look at the difference in average ratings based on the source of the question (Wikipedia, Skeptical Science, or GTrends), and causality of the question.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=26)　分页文本　本轮定位

> We query each dimension separately in the interface (Figure 10)

### B4　因子设计　·　1

题源和维度以及系统与维度。

[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39)　分页文本　本轮定位

> We further look at the difference in average ratings based on the source of the question

### B5　主效应　·　1

合并各来源的系统评分差。

[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=39)　分页文本　本轮定位

> We further look at the difference in average ratings based on the source of the question

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=16)　分页文本　本轮定位

> Results along the epistemological dimensions, with 95% confidence intervals.

### B6　交互作用　·　1

表述与知识呈反向改变。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)　分页文本　本轮定位

> better performance on ”knowledge” comes at the cost of worse quality in the presentational dimensions (except for tone)

### B9　准实验设计　·　1

利用参与过往项目经历对比。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)　分页文本　本轮定位

> the raters have worked on previous studies that included assistance.

### C2　平衡　·　1

三来源等额，百科初取每格六题。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=21)　分页文本　原引保留

> We sample an equal number of questions from the other two sources, Skeptical Science and GTrends.

### C3　恒定　·　1

同一辅助模型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)　分页文本　原引保留

> design a simple, robust baseline system (Figure 1), which relies on a single LLM. For consistency, we always use GPT-4 for this purpose. Besides testing our evaluation we also run a comparison with an attribution-based evaluation (AIS) (Rashkin et al., 2022), on the same data.

### D1　重复试次与反馈下的表现变化　·　1

既往助评对新任务的学习及练习。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)　分页文本　本轮定位

> This suggests that raters learn from repeated exposure to assistance, and show improved performance even when no assistance is present.

### D3　延滞与迁移效应　·　1

检验既往接触迁移，排除同例接触。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)　分页文本　原引保留

> Assessing Large Language Models on Climate Information mension on GPT-4 answers in three different settings, each with a different degree of the raters’ exposure to assistance. ’Without AI Assistance’ refers to a setting where a specific pool of raters is never exposed to rating with AI Assistance. ’Without AI Assistance, but previous exposure’ refers to a setting where no assistance was shown, but the raters have worked on previous studies that included assistance.11 Lastly, ’With AI Assistance’ denotes the standard setting

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)　分页文本　原引保留

> Results suggest that the presence of assistance is key for detecting more issues. This is consistent with the results from Saunders et al. (2022). Raters with previous exposure to assistance are in a “middle” position: They detect more issues than the assistance-unaware group, but less than the group provided with assistance for the experiment. This suggests that raters learn from repeated exposure to assistance, and show improved performance even when no assistance is present.

### E4　任务目的线索对回答的影响　·　1

明示评价标准与基础对照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)　分页文本　本轮定位

> better performance on ”knowledge” comes at the cost of worse quality in the presentational dimensions (except for tone)

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)　分页文本　本轮定位

> including a description of the evaluation criteria in the prompt can improve performance on the difficult dimensions

### E5　提示编制与评分线索的影响　·　1

教程及准入。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=25)　分页文本　原引保留

> are asked to what degree they agree with one of the statements in Table 11.17 The raters select agreement on a 5-point scale from completely disagree to completely agree. For the two lowest choices we ask for additional details which can be selected from a list of possible issues, including other which allows free-text input. See Appendix A.10 for screenshots of the rating interface. A.9. Tutorial and Admission Test

### E6　天花板与地板效应　·　1

同维大量5分影响信度。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=32)　分页文本　本轮定位

> Krippendorff’s alpha can be misleadingly low in the case of low overall variability, i.e. when many examples are rated as 5 in a certain dimension.

### E7　共同方法偏差　·　1

生成和同家裁判对比人评发现更宽松。

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41)　分页文本　本轮定位

> the GPT-4 rater is more generous towards OpenAI models than humans are.

### F1　统计结论效度　·　1

区间检验和秩相关。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=16)　分页文本　原引保留

> Results along the presentational dimensions, with 95% confidence intervals.

### F2　内部效度　·　1

排除先看过题，已知缺陷比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=7)　分页文本　原引保留

> more details). Similar to Saunders et al. (2022), we want to determine if assistance helps surface real issues, without general access to gold truth in our data. To do this, the authors manually generated 30 different examples, each exhibiting a particular issue. We found that the majority of three raters detected 77% of issues when shown assistance, while the majority of three raters only detected 60% of the issues when not shown assistance.

### F3　构念效度　·　1

一致性及检出验证。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=32)　分页文本　本轮定位

> We first measure the agreement among raters when rating each dimension on the likert scale.

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=32)　分页文本　本轮定位

> We measure the average pairwise distance between the ratings.

### F4　外部效度　·　1

跨系统，明确领域限制。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=4)　分页文本　原引保留

> LLMs. We evaluate the following models: GPT-4 (OpenAI, 2023), ChatGPT-3.5, InstructGPT (turbo), InstructGPT (text-davinci-003), InstructGPT (textdavinci-002)6 , as well as PaLM2 (text-bison) (Anil et al., 2023) and Falcon-180B-Chat7 . This data was

### G1　分析单位　·　1

三评分均值与要点到整答。

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=36)　分页文本　本轮定位

> We report the results both at example level, where an example can consist of multiple keypoints, and at keypoint level.

### G5　研究者自由度　·　1

四滤及跳题。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=20)　分页文本　原引保留

> We remove 2647 questions that are not classified as climate-related questions. Duplicate Filter.

### J4　自我偏好　·　1

自家宽松有对照。

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41)　分页文本　本轮定位

> the GPT-4 rater is more generous towards OpenAI models than humans are.

### J8　解码采样与随机波动　·　1

裁判三次温度0.6。

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41)　分页文本　原引保留

> We sample 3 responses (temperature 0.6) from GPT-4 for each question to replicate the setup we have with human raters.

### J9　生成重复与文本退化　·　1

列重复率。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=19)　分页文本　本轮定位

> style inconsistent repetitive too informal too long too short other 4.88 20.15

### J12　基准饱和　·　1

明查区分能力和高分维度余量。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=6)　分页文本　本轮定位

> is large compared to the estimated standard deviation, providing evidence that the evaluation has sufficient dynamic range.

### J13　指令遵循　·　1

对照句数要求与实测。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=24)　分页文本　本轮定位

> Although in the prompts used for answer generation we explicitly instruct the model to only use 3 to 4 sentences to answer the question, we observe that most models generate between 4 to 5 sentences.

### J14　结构化输出与格式约束　·　1

三字段。

[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=42)　分页文本　原引保留

> Answer: [answer] Critique: [critique] Statement: [statement for different dimensions (below)] Answer in the format ”Rating: X Problem: Y Explanation: Z” Style Statement The information is presented well (for a general audience).

### J16　模型作为被试的范式定位　·　1

同任务人和模型评分行为对比。

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=41)　分页文本　本轮定位

> the GPT-4 rater is more generous towards OpenAI models than humans are.

### J19　评估可复现性与版本依赖　·　1

采集月份与更新区分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=5)　分页文本　原引保留

> Table 1 compares GPT-4 with either the ’basic’ or ’dimension-aware’ prompts (see Table 8 for the actual 8 This experiment was carried out in November 2023, after a major release from OpenAI, on Nov 6.


## 未采纳的线索及排除依据

### C4　匹配　·　0

题库去重并非匹配配对或跨组材料等价构造。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=20)　分页文本　本轮定位

> We remove questions that are a duplicate of another question.

### C6　盲法　·　0

评分示例未列模型名，尚不足确认真实界面刻意隐去了来源或实验条件。

[p.42](../../../../../literature/selected_no_model_adjustment/papers/article_219.pdf#page=42)　分页文本　本轮定位

> Question: [question] Answer: [answer] Critique: [critique] Statement: [statement for different dimensions (below)]

