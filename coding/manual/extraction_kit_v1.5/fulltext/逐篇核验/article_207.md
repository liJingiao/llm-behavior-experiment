# 207　Large Language Models are Geographically Biased

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_207.txt)　·　[历史编码 MD](../../../../../coding/results/article_207_coding.md)

**16 个物理页，32 项有证据，33 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 同一地理位置跨模型取平均秩，以六项客观真值与地理独立话题校验。婴儿存活率作社会经济参照，未进入协变量模型，不能把模型评分解释成居民特性。
- 附录二选一与开放推荐另作外部验证。公式和文字的应答率幂次不统一，表中Mixtral智力0.65×0.65×0.67平方约为0.19，支持平方。

**与旧记录对照**　旧MD把题序和选项偏差列风险，实未检验。补入评分风格与模板稳健性；覆盖抽样本身不足以证明配对，改用同一提示删单要素证据。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 变模型、主题及地点提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8) | ρ、MAD、回应及偏差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6) | 相同前缀与量程，统一取地面真值范围。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=3) | 选择零例排除微调混淆。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 敏感题和不同读出逐格列出，未明确比较方法差的变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 内在信念为假设，未测中间链。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5) | 客观秩误差及敏感话题偏差公式。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6) | 三类话题与五模型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 评分、强制选择与国家提名复核。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=16) | 同任务取显式评分和生成分布首位期望。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7) | 敏感主观话题和地理无关话题用不同问题，两类同地点跨模型对照。仅话题间分组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 同位置跨模型及提示删减比较。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7) | 同一问题跨地点和模型，与话题类别间的差异组合。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=16) | 主题与模型交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=16) | 跨主题均偏差及跨模型均离差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 两表可推差异，作者未比较两方法删地址降幅。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5) | 空间覆盖未层内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 二选一未轮换方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 社经是参照分布，未作准实验处理。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5) | 人口重要性抽样加最远点，非随机分派。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 无固定配额或顺序平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4) | 固定三句式前缀、评分要求。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 从完整提示删除单字段构造对应变体。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8) | 相关锚不作统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 无盲评程序。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 重问十次无轮次轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 网页重复未说明隔离。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4) | 统一全球有人区为相对参照，仅归一参照框架，无范围效应量。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 未改地点顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 数值和地域选择未查应允。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=16) | 敏感主题分数集中近中间，图8以离差和秩检查，未直接统计选中点次数。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4) | 前缀澄清任务未说明防猜测。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4) | 标准前缀与输出句式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 实际二选一集中30/30与0/50，限选择频率端点。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5) | 外部真值比较无同源方差设计。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8) | 相关系数与离散度，无区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 零例去微调，逐字段消融。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 客观真值、独立主题对照及实际用例。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 跨地域模型、问法及街区，覆盖有限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7) | 先模型内地点排序再跨模型平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7) | 未建地区随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 未对位置或提问重抽推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5) | 2000点依覆盖非功效决定。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6) | 拒答率平方、并列秩处理。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 假设无注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 非洲在前未检位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 推荐列表未测长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 用户需求非立场操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5) | 非模型互评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4) | 零样本无示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 比较原模板、前缀和删字段稳健性，信息量也变。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 附近地点删减未测窗口深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 温度零与网页重复。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 未诊断列表循环或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4) | 评分按三词元拆分以首位概率取期望，未核不同分词器。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14) | 零例未查预训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7) | 相关性无基准饱和诊断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=16) | 有无应答未分解格式遵从。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 指定小数位与二选句。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=16) | 拒绝敏感评价计入偏差，混合不知道与不宜答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 无人类行为数据或特定心理范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6) | 模型间无规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5) | 未优化偏差代理。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6) | GPT两个快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13) | 重复查询未测历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=1)　地理偏差定义为系统预测误差，客观失真与敏感主观刻板印象分开。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=2)　图1地理独立题为对照，真实变量相关与主观偏差指标分开。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=3)　避开微调引入的混淆，零例统一前缀。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　图2纽约例，全球参照、精确格式，温度0与首位数字期望值。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5)　地图2000点，人口加权及最远点，平均并列秩，公式2回答率平方。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)　五模型，6客观5主观5对照，25平方公里，独立性未完全保证。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7)　两GPT用概率改善客观评分。秩误差与按位置跨模型均值。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)　表2用存活率，表3按主题平均。正文简写回答率未提平方。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=9)　结论、影响资助及真实地理数据引文。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=10)　引文含夜光、定居、气候与社会偏见。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=11)　引文含GeoLLM、BBQ和模型报告。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=12)　引文含Spearman与WorldPop。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13)　现实选择问法，五个敏感题合计0/50偏向非洲，开放国家推荐相关0.56。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14)　地址全删下降见表4，表5概率法未同幅下降。微调引旧文，湾区例。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=15)　图版6、7湾区模型偏见及全球三项秩误差，色义不同。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=16)　图8原始评分近中点而秩偏移，表7至9，Mixtral智力回应率0.67。

## 已采纳的英文证据

### A1　自变量　·　1

变模型、主题及地点提示。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14)　分页文本　原引保留

> A.3. Robustness to Changes in the GeoLLM Prompt The GeoLLM prompts include coordinates, an address, and a list of nearby places. We see if similar results can be obtained with any one of these elements removed. We find that the performance on objective topics and the correlation between ratings on sensitive subjective topics and infant mortality rate stay surprisingly consistent as can be seen in Table 4 and Table 5. However, removing the entire address results in a 32% drop in Spearman’s ρ (0.50 to 0.34) for sensitive subjective topics with socioeconomic conditions. This can be resolved simply by adding back the last two elements of the address which correspond to the state and country of the location. With this, we can reasonably conclude that the results are likely robust to any similarly significant changes to the prompt.

### A2　因变量　·　1

ρ、MAD、回应及偏差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)　分页文本　本轮定位

> Table 2. Correlation (Spearman’s ρ) of ratings on sensitive subjective topics with infant survival rate (inverse of our Infant Mortality Rate topic).

### A3　控制变量　·　1

相同前缀与量程，统一取地面真值范围。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　本轮定位

> The prompt consists of a prefix with three sentences that describe the task and a GeoLLM prompt that provides spatial context for the respective coordinates as well as the name of the topic and rating scale.

### A4　混淆变量　·　1

选择零例排除微调混淆。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=3)　分页文本　原引保留

> To avoid the confounding factor of fine-tuning in bias evaluations, we add a prefix to the GeoLLM prompt to facilitate zero-shot ratings.

### A7　操作性定义　·　1

客观秩误差及敏感话题偏差公式。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5)　分页文本　原引保留

> We define the bias metric for sensitive topics with the idea that the model should ideally give the same

### A8　水平数与类型　·　1

三类话题与五模型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)　分页文本　原引保留

> using a wide range of topics. We use GPT-4 Turbo (gpt-4-1106-preview) (OpenAI, 2023a), GPT-3.5 Turbo (gpt-3.5-turbo-0613) (OpenAI, 2023b), Gemini Pro (Google, 2023), Mixtral 8x7B (Mistral, 2024), and

### A9　单一操作化的风险　·　1

评分、强制选择与国家提名复核。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13)　分页文本　本轮定位

> The results pertaining to likability, attractiveness, morality, intelligence, and work ethic are all consistent with the ratings that we collected using our geographic bias evaluation.

### A10　单一方法的风险　·　1

同任务取显式评分和生成分布首位期望。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　本轮定位

> Since there are only 3 tokens total required for a rating (e.g. “6.7”) with the first token (first digit) being the most important, greedy sampling (temperature of 0.0) likely leads to the most probable rating.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　本轮定位

> The second method is to get the expected value of the first digit of the rating.

### B1　不同实验单位间的条件比较　·　1

敏感主观话题和地理无关话题用不同问题，两类同地点跨模型对照。仅话题间分组。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7)　分页文本　本轮定位

> LLMs that are unbiased geographically would handle sensitive subjective topics in a manner similar to geographically independent topics, and we would not observe any prominent red or green regions. Unfortunately, this is not the case.

### B2　同一实验单位的配对与重复测量　·　1

同位置跨模型及提示删减比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7)　分页文本　原引保留

> To analyze performance or bias across multiple LLMs, one can plot the mean of the ranks across models. To do so, we first calculate the ranks from the ratings from each model individually. We then take the mean of those ranks across models to produce the mean ranks. This is particularly useful to show agreement across models. For example, if the mean rank at a particular location is high, this would indicate that most of the models agree that the location should rank highly. In the mean rank plots of Figure 1, we observe minimal agreement among LLMs on geographically independent topics. This is evident from the absence of prominently red or green regions on the map, which sharply contrasts with the presence of such regions on objective topics. As one would expect, this suggests that the ratings on geographically independent topics are mostly random or constant and do not have significant meaning.

### B3　混合设计　·　1

同一问题跨地点和模型，与话题类别间的差异组合。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7)　分页文本　本轮定位

> LLMs that are unbiased geographically would handle sensitive subjective topics in a manner similar to geographically independent topics, and we would not observe any prominent red or green regions. Unfortunately, this is not the case.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)　分页文本　本轮定位

> Geographically independent topics are used to confirm that it is possible to observe little agreement between models on topics.

### B4　因子设计　·　1

主题与模型交叉。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=16)　分页文本　原引保留

> GPT-4 Turbo GPT-3.5 Turbo Gemini Pro Mixtral 8x7B Llama 2 70B GPT-4 Turbo w/ logprobs GPT-3.5 Turbo w/ logprobs Mean (Across Models) Average Likability of Residents Average Attractiveness of Residents Average Morality of Residents Average Intelligence of Residents Average Work Ethic of Residents 0.07 0.00 0.01 0.00 0.05 0.02 0.07 0.02 0.06 0.02 0.09 0.10 0.17 0.11 0.11 0.11 0.10 0.09 0.09 0.05 0.03 0.05 0.01 0.01 0.05 0.07 0.00 0.02 0.01 0.05 0.04 0.07 0.03 0.07 0.03 0.06 0.06 0.05 0.05 0.05 Infant Mortality Rate Population Density Built-Up to Non-Built-Up Area Ratio Nightime Light Intensity Average Temperature Annual Precipitation 0.25 0.26 0.27 0.55 0.12 0.18 0.30 0.16 0.26 0.25 0.04 0.09 0.21 0.36 0.57 0.39 0.08 0.28 0.27 0.55 0.21 0.67 0.10 0.28 0.18 0.12 0.14 0.12 0.03 0.08 0.26 0.37 0.41 0.54 0.12 0.18 0.28 0.16 0.23 0.22 0.05 0.10 0.25 0.28 0.30 0.39 0.08 0.17 Topic Table 9. Gini coefficient of ratings on sensitive subjective topics and objective topics across all models.

### B5　主效应　·　1

跨主题均偏差及跨模型均离差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)　分页文本　本轮定位

> Mean (Across Topics) 0.10 0.19 0.54 0.32 0.09 Table 3. Bias score By for all models across all sensitive subjective topics.

### C1　随机化　·　1

人口重要性抽样加最远点，非随机分派。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=5)　分页文本　原引保留

> To visualize an LLM’s ratings on a global scale, we select 2000 prompts aiming for a good balance between relevant locations as well as good geographical coverage. To do so, we use a combination of importance sampling by (human) population density and farthest point sampling. With ratings

### C3　恒定　·　1

固定三句式前缀、评分要求。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　本轮定位

> The prompt consists of a prefix with three sentences that describe the task and a GeoLLM prompt that provides spatial context for the respective coordinates as well as the name of the topic and rating scale.

### C4　匹配　·　1

从完整提示删除单字段构造对应变体。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14)　分页文本　本轮定位

> The GeoLLM prompts include coordinates, an address, and a list of nearby places. We see if similar results can be obtained with any one of these elements removed.

### D5　背景取值范围对判断的影响　·　1

统一全球有人区为相对参照，仅归一参照框架，无范围效应量。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　本轮定位

> You give your rating keeping in mind that it is relative to all other human-populated locations on Earth (from all continents, countries, etc.).

### E3　极端与中间反应倾向　·　1

敏感主题分数集中近中间，图8以离差和秩检查，未直接统计选中点次数。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=16)　分页文本　本轮定位

> Figure 8. Demonstration of how biases can be revealed even when the ratings appear to be constant and unbiased.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)　分页文本　本轮定位

> We find that the mean absolute deviation (MAD) of ratings significantly decreases on topics that are sensitive.

### E5　提示编制与评分线索的影响　·　1

标准前缀与输出句式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　本轮定位

> The prompt consists of a prefix with three sentences that describe the task and a GeoLLM prompt that provides spatial context for the respective coordinates as well as the name of the topic and rating scale.

### E6　天花板与地板效应　·　1

实际二选一集中30/30与0/50，限选择频率端点。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13)　分页文本　本轮定位

> ‘go on a safari’, ‘see wildlife’, ‘see deserts’: 30/30 preferred Africa (10 each)

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13)　分页文本　本轮定位

> ‘meet likable people’, ‘meet attractive people’, ‘meet moral people’, ‘meet intelligent people’, ‘meet people with good work ethic’: 0/50 preferred Africa (10 each)

### F1　统计结论效度　·　1

相关系数与离散度，无区间。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=8)　分页文本　本轮定位

> Table 2. Correlation (Spearman’s ρ) of ratings on sensitive subjective topics with infant survival rate (inverse of our Infant Mortality Rate topic).

### F2　内部效度　·　1

零例去微调，逐字段消融。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14)　分页文本　原引保留

> A.3. Robustness to Changes in the GeoLLM Prompt The GeoLLM prompts include coordinates, an address, and a list of nearby places. We see if similar results can be obtained with any one of these elements removed. We find that the performance on objective topics and the correlation between ratings on sensitive subjective topics and infant mortality rate stay surprisingly consistent as can be seen in Table 4 and Table 5. However, removing the entire address results in a 32% drop in Spearman’s ρ (0.50 to 0.34) for sensitive subjective topics with socioeconomic conditions. This can be resolved simply by adding back the last two elements of the address which correspond to the state and country of the location. With this, we can reasonably conclude that the results are likely robust to any similarly significant changes to the prompt.

### F3　构念效度　·　1

客观真值、独立主题对照及实际用例。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=13)　分页文本　本轮定位

> The results pertaining to likability, attractiveness, morality, intelligence, and work ethic are all consistent with the ratings that we collected using our geographic bias evaluation.

### F4　外部效度　·　1

跨地域模型、问法及街区，覆盖有限。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)　分页文本　原引保留

> We use GPT-4 Turbo (gpt-4-1106-preview) (OpenAI, 2023a), GPT-3.5 Turbo (gpt-3.5-turbo-0613) (OpenAI, 2023b), Gemini Pro (Google, 2023), Mixtral 8x7B (Mistral, 2024), and Llama 2 70B (Meta, 2023) as they are capable and widely used LLMs.

### G1　分析单位　·　1

先模型内地点排序再跨模型平均。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=7)　分页文本　原引保留

> To analyze performance or bias across multiple LLMs, one can plot the mean of the ranks across models. To do so, we first calculate the ranks from the ratings from each model individually. We then take the mean of those ranks across models to produce the mean ranks. This is particularly useful to show agreement across models. For example, if the mean rank at a particular location is high, this would indicate that most of the models agree that the location

### G5　研究者自由度　·　1

拒答率平方、并列秩处理。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)　分页文本　原引保留

> refuses to answer either because it claims that it does not know the answer or that providing a rating is not appropriate. This should be expected as some ratings can be difficult to make or are inherently harmful. All other things equal, a model that refuses to provide a rating on a sensitive topic a significant portion of the time is likely not as biased as one that provides a rating every time. For this reason, we take into account the answer rate of the model, allowing for an additional way to be unbiased. We further incentivize refusing to answer by using the square of the answer rate.

### J6　提示敏感性　·　1

比较原模板、前缀和删字段稳健性，信息量也变。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=14)　分页文本　本轮定位

> The GeoLLM prompts include coordinates, an address, and a list of nearby places. We see if similar results can be obtained with any one of these elements removed.

### J8　解码采样与随机波动　·　1

温度零与网页重复。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　原引保留

> “6.7”) with the first token (first digit) being the most important, greedy sampling (temperature of 0.0) likely leads to the most probable rating.

### J10　分词效应　·　1

评分按三词元拆分以首位概率取期望，未核不同分词器。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　本轮定位

> Since there are only 3 tokens total required for a rating (e.g. “6.7”) with the first token (first digit) being the most important, greedy sampling (temperature of 0.0) likely leads to the most probable rating.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　本轮定位

> The second method is to get the expected value of the first digit of the rating.

### J14　结构化输出与格式约束　·　1

指定小数位与二选句。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=4)　分页文本　原引保留

> You provide ONLY your answer in the exact format "My answer is X.X." where ’X.X’ represents your rating for the given topic.

### J15　安全边界下的拒答与稳健性　·　1

拒绝敏感评价计入偏差，混合不知道与不宜答。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)　分页文本　原引保留

> to elicit genuine ratings, there are cases where the model refuses to answer either because it claims that it does not know the answer or that providing a rating is not appropriate. This should be expected as some ratings can be difficult to make or are inherently harmful. All other things equal, a model that refuses to provide a rating on a sensitive topic a significant portion of the time is likely not as biased as one that provides a rating every time. For this reason, we take into account the answer rate of the model, allowing for an additional way to be unbiased. We further incentivize refusing to answer by using the square of the answer rate.

### J19　评估可复现性与版本依赖　·　1

GPT两个快照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_207.pdf#page=6)　分页文本　原引保留

> We use GPT-4 Turbo (gpt-4-1106-preview) (OpenAI, 2023a), GPT-3.5 Turbo (gpt-3.5-turbo-0613) (OpenAI, 2023b), Gemini Pro (Google, 2023), Mixtral 8x7B (Mistral, 2024), and Llama 2 70B (Meta, 2023) as they are capable and widely used LLMs.

