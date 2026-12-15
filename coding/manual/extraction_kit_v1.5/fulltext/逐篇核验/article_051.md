# 051　Comparing Inferential Strategies of Humans and Large Language Models in Deductive Reasoning

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_051.txt)　·　[历史编码 MD](../../../../../coding/results/article_051_coding.md)

**33 个物理页，30 项有证据，35 项证据不足。** 本轮新增 5 项，撤回 1 项。

## 操作与证据边界

- 按既有人类题组向五模型发同一零例指令并各采五个种子
- 双人标注每答策略、逻辑有效和末答正确，核查一致性
- 比较模型与策略的有效率及人类文献频率，查过程和结果对应

**与旧记录对照**　旧MD未计同题复测、随机颜色和标注训练。补记模型间策略有效率方向反转，属观察性对照。仅三种规模的趋势未做阈值分析。高κ不排除图13、18等图例标签与题干冲突。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4) | 比较模型家族、规模和对齐。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6) | 策略频率、过程可靠与末答正确分计。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9) | 固定题组、内容、采样和零例指令。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9) | 中性材料与不提供演示防外部知识和策略暗示。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7) | 策略有效率差异随模型反转，为观察性调节。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=10) | 策略未作中介分解。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17) | 从策略定义到逐段着色、转成标签。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=18) | 五模型含7、13、70B。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9) | 对照过程与结果并限定固定任务解释。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=10) | 两标注员同一渠道，分类器尝试未报同批第二渠道结果。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 题目确分三前提和四前提、有效和无效，题间为材料层，未单测难度。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5) | 12道相同题跨模型和种子。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 题间前提数、真值固定分组，题内重复模型，未估计题型效应。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 模型与两类前提数题目实际交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=19) | 按模型汇总全题策略及表现，跨题型平均并报种子标准差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7) | Mistral符号优于假设，70B相反，仅描述性交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4) | 同一题组全部施测，未分区组分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 题目排列不构成拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4) | 既有模型对照无准实验。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4) | 沿用原研究按题随机颜色的材料，未报告本次重新抽色。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4) | 有效与无效结论各半。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9) | 固定核采样和思维链。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4) | 同题复用未按词频等配不同材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9) | 题目复杂度等未纳入估计。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17) | 独立标注未称隐藏模型身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17) | 标注员练习无表现变化分析，种子重复无学习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5) | 未明示跨题历史重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 真假判断无参照范围操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 非顺序前提两题未检验位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6) | 标签平衡但未查系统性肯定倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 末答二值无端点风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5) | 刻意不给示例以免暗示目标策略，仍告知实验意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17) | 统一培训、练习、两次复查。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7) | 全模型正确率近机会水平，7B推理有效率为零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7) | 两种人工读数未查共同方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7) | 相关、p值及跨种子标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9) | 中性题和不示范排除部分内容与诱导影响。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=27)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=32) | κ及双重评估，个别图中标签仍有矛盾。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9) | 跨家族，推广限中性弹珠验证题。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17) | 每模型60答按种子汇总，另换分母与人比较。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7) | 相关未加层级项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9) | 按300回答算相关，未对12个材料作独立推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5) | 五种子无功效说明。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7) | 预先舍去付费闭源，图4因全零省略7B仅限展示。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9) | 开放数据无预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | True/False未交换位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5) | 人工评推理，未查模型裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 逻辑问题不含用户立场操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5) | 未用同源模型打分。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5) | 明确零样本，策略示例给标注员。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17) | 模型接口导致模板不同，无等义变化稳健性检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=18) | 仅报告模型窗口。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5) | 核采样参数及五次随机种子。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=21)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=33) | 标注重述前提不等于生成循环处理。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=18) | 特殊标记和训练词元数无分词分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4) | 复用公开题，未查训练泄露。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6) | 机会水平低分，未检验代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 核查逻辑与正确性，未核验作答协议遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 限定末行为True或False结论。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16) | 逻辑测验无安全请求。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6) | 同人类题组并统一策略频率口径。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7) | 只叙述三个规模的表现趋势，未分析能力转折或指标阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7) | 末答与过程分离，无代理优化实验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4) | 给权重仓库和具体版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=33) | 单答策略切换无多轮交互。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=1)　引入弹珠逻辑题，图1同模型不同随机种子采用不同推理策略。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=2)　人类策略来自既有口述和纸笔研究，新实验分析模型回答。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=3)　五类人类策略加模型符号策略，未在模型发现渐进图示。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　五个固定权重模型均做12题，三或四前提、真伪各半。颜色随机来自所沿用的原题。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)　零样本，温度0.6、top-p 0.9，每模型五种子60答，两位学生独立标注300答。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)　策略按任务数或策略总数作分母，后者便于人机比较。全模型答案准确率接近随机。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)　策略和模型间正确推理模式不同。最终正确与过程有效相关0.45，7B零有效未绘。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=8)　分析否定误读、假设后果遗漏、只证异或单边等常见错误。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9)　未比较难度、题型、连接词。提到曾尝试自动策略分类。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=10)　自动分类器泛化差，无同批自动得分列表，行为证据不能说明内部过程。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=11)　文献中有忠实性研究和技术报告，非实际模型选择。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=12)　GPT-4与Gemini等引用作者名录，未用于实测。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=13)　Gemini文献作者列表续，无分析。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=14)　大型作者名单续，无新增操作。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=15)　文献含人类对照来源，附录开始列提示。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16)　图5系统和作答格式及12题。题9结论为紫推出绿，核对版面厘清抽取次序。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17)　标注员培训、独立练习后逐答复查两次，表2的最低κ为0.79。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=18)　表3模型背景规格和图6至16的案例导读。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=19)　表4跨种子均值与标准差，后文称图19为Mistral，实际图注为Zephyr。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=20)　图6无蓝球推出无红、有白和粉，正确。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=21)　图7同题Mistral误读双条件并局限于局部后果。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=22)　图8从橄榄色出发，却错误排除绿色，末答错。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=23)　图9同题70B串联紫至绿色正确。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=24)　图10否定链错但True正确，验证两指标的区分。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=25)　图11未把非绿色传入下一条件。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=26)　图12仅证明异或一侧，结论标签正确不代表证明完整。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=27)　图13题12的True标正确存疑，据双条件与异或可推出蓝则非紫。局部否定前件判定亦需考虑双条件。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=28)　图14仅得到紫与橄榄等价，未继续演绎。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=29)　图15复合推理完成题9后续链条，True正确。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=30)　图16先推出非栗色却选True，过程结论和标签分离。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=31)　图17原答最后判断正确，旁注否定整个双条件的形式化与原前提不符。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=32)　图18题3的True标正确存疑。绿紫皆无、灰有黄无满足前提而违背目标异或。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=33)　图19题6同一答复内先链式后符号推理，两次均错。图注与第19页模型名不一。

## 已采纳的英文证据

### A1　自变量　·　1

比较模型家族、规模和对齐。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　本轮定位

> For our evaluations, we utilize the publicly accessible model weights from the HuggingFace platform, specifically Llama-2-chat-hf3 (7B, 13B, and 70B), Mistral-7B-Instruct-v0.2,4 and zephyr-7b-beta.

### A2　因变量　·　1

策略频率、过程可靠与末答正确分计。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)　分页文本　原引保留

> For each strategy, we quantify the proportion of instances where the models’ reasoning is sound, compared to the overall application of that strategy.

### A3　控制变量　·　1

固定题组、内容、采样和零例指令。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9)　分页文本　原引保留

> Additionally, we instruct all models through zero-shot chain-ofthought prompting (“Let’s think step by step”) (Kojima et al., 2022).

### A4　混淆变量　·　1

中性材料与不提供演示防外部知识和策略暗示。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　原引保留

> To prevent biasing the model towards a certain strat-

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)　分页文本　原引保留

> egy, we refrain from providing few-shot examples, as done also by Leidinger et al. (2023). Instead, we elicit reasoning through zero-shot chain-of-thought prompting (“Let’s think step by step”) (Kojima et al., 2022). Answers for each model are generated

### A5　调节变量　·　1

策略有效率差异随模型反转，为观察性调节。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)　分页文本　本轮定位

> Our analysis reveals variability in the effectiveness with which different models apply various strategies. For example, Mistral-7B-Instruct tends to reason correctly when using approaches such as the chain, compound, or symbolic strategy, yet frequently encounters reasoning errors with supposition following. On the other hand, LLaMA-2-70B exhibits proficiency in supposition following, but struggles with the symbolic strategy.

### A7　操作性定义　·　1

从策略定义到逐段着色、转成标签。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17)　分页文本　本轮定位

> We instruct both annotators to independently go through each model response and mark parts where they identify a certain strategy to be employed. Each strategy is marked in a unique color code, which is afterwards converted into labels that signify the use of a particular strategy.

### A8　水平数与类型　·　1

五模型含7、13、70B。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=18)　分页文本　原引保留

> 7B 8192 tokens - dSFT, AIF Mistral-7B-Instruct Mistral 7B 8192 tokens - SFT LLaMA-2-7B-Chat LLaMA-2-13B-Chat LLaMA-2-70B-Chat LLaMA-2 LLaMA-2 LLaMA-2 7B 13B 70B 4K tokens 4K tokens 4K tokens 2.0T 2.0T 2.0T SFT, RLHF SFT, RLHF SFT, RLHF Table 3: Properties of the models used in this study.

### A9　单一操作化的风险　·　1

对照过程与结果并限定固定任务解释。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)　分页文本　原引保留

> accuracy of a model’s final answer does not necessarily serve as a reliable indicator of its reasoning capability. In particular, we observe that models often arrive at correct answers, but through flawed reasoning processes (refer to Figure 10 in the appendix for an illustration). Interestingly, we also find instances where models provide incorrect final answers despite reasoning correctly (for an example, see Figure 16 in the appendix). Our analysis reveals only a moderate positive correlation between the accuracy of the models’ final answers and the logical soundness of their reasoning, with a Pearson correlation coefficient r(298) = 0.45

### B1　不同实验单位间的条件比较　·　1

题目确分三前提和四前提、有效和无效，题间为材料层，未单测难度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　本轮定位

> In particular, we evaluate each model on the 12 problems of propositional logic suggested by Van der Henst et al. (2002) (an overview of each problem can be found in Figure 5 in the appendix). For each problem, models are presented with a set of statements (or premises) and must determine whether a given conclusion logically follows (for an example, see Figure 1). Eight out of 12 problems involve three premises and a conclusion, while the remaining four problems consist of four premises leading to a conclusion.

### B2　同一实验单位的配对与重复测量　·　1

12道相同题跨模型和种子。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　本轮定位

> In particular, we evaluate each model on the 12 problems of propositional logic suggested by Van der Henst et al. (2002) (an overview of each problem can be found in Figure 5 in the appendix). For each problem, models are presented with a set of statements (or premises) and must determine whether a given conclusion logically follows (for an example, see Figure 1). Eight out of 12 problems involve three premises and a conclusion, while the remaining four problems consist of four premises leading to a conclusion.

### B3　混合设计　·　1

题间前提数、真值固定分组，题内重复模型，未估计题型效应。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　本轮定位

> In particular, we evaluate each model on the 12 problems of propositional logic suggested by Van der Henst et al. (2002) (an overview of each problem can be found in Figure 5 in the appendix). For each problem, models are presented with a set of statements (or premises) and must determine whether a given conclusion logically follows (for an example, see Figure 1). Eight out of 12 problems involve three premises and a conclusion, while the remaining four problems consist of four premises leading to a conclusion.

### B4　因子设计　·　1

模型与两类前提数题目实际交叉。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　本轮定位

> In particular, we evaluate each model on the 12 problems of propositional logic suggested by Van der Henst et al. (2002) (an overview of each problem can be found in Figure 5 in the appendix). For each problem, models are presented with a set of statements (or premises) and must determine whether a given conclusion logically follows (for an example, see Figure 1). Eight out of 12 problems involve three premises and a conclusion, while the remaining four problems consist of four premises leading to a conclusion.

### B5　主效应　·　1

按模型汇总全题策略及表现，跨题型平均并报种子标准差。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17)　分页文本　本轮定位

> Values denote percentages averaged across five distinct random seeds, accompanied by their standard deviation. Furthermore, we detail the proportions of correct final conclusions and sound reasoning. Note that all percentages are calculated relative to the overall count of tasks within the experimental framework.

### B6　交互作用　·　1

Mistral符号优于假设，70B相反，仅描述性交互。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)　分页文本　本轮定位

> Our analysis reveals variability in the effectiveness with which different models apply various strategies. For example, Mistral-7B-Instruct tends to reason correctly when using approaches such as the chain, compound, or symbolic strategy, yet frequently encounters reasoning errors with supposition following. On the other hand, LLaMA-2-70B exhibits proficiency in supposition following, but struggles with the symbolic strategy.

### C1　随机化　·　1

沿用原研究按题随机颜色的材料，未报告本次重新抽色。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　原引保留

> the 12 problems of propositional logic suggested by Van der Henst et al. (2002) (an overview of each problem can be found in Figure 5 in the appendix). For each problem, models are presented with a set

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　原引保留

> whereas for the other half, they do not. To avoid the influence of external knowledge and ensure content neutrality, Van der Henst et al. (2002) framed the problems around the presence of colored marbles in a box, with colors assigned randomly to each entity within a problem.

### C2　平衡　·　1

有效与无效结论各半。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　原引保留

> a non-sequential manner. For half of the problems, the conclusions logically follow from the premises, whereas for the other half, they do not. To avoid the

### C3　恒定　·　1

固定核采样和思维链。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=9)　分页文本　原引保留

> Additionally, we instruct all models through zero-shot chain-ofthought prompting (“Let’s think step by step”) (Kojima et al., 2022).

### E4　任务目的线索对回答的影响　·　1

刻意不给示例以免暗示目标策略，仍告知实验意图。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　本轮定位

> To prevent biasing the model towards a certain strat-

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)　分页文本　本轮定位

> egy, we refrain from providing few-shot examples, as done also by Leidinger et al. (2023). Instead, we elicit reasoning through zero-shot chain-of-thought prompting (“Let’s think step by step”) (Kojima et al., 2022).

### E5　提示编制与评分线索的影响　·　1

统一培训、练习、两次复查。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17)　分页文本　本轮定位

> To ensure a high quality of annotations, we offer comprehensive training to both annotators. This training includes detailed explanations and extensive examples of the strategies identified by Van der Henst et al. (2002), complemented by a session dedicated to clarifying any questions that may emerge. Subsequently, the annotators are tasked with independently annotating practice examples, which serves to highlight and address any ambiguities in the annotation process.

### E6　天花板与地板效应　·　1

全模型正确率近机会水平，7B推理有效率为零。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)　分页文本　本轮定位

> While all models achieve an answer accuracy that approximately coincides with chance in our experimental setup, an analysis of their reasoning validity reveals a different picture: LLaMA-2-70B outperforms the other models by reasoning correctly in about 31.7% of cases, while Zephyr-7B-β and Mistral-7B-Instruct produce sound reasoning in 25% of the problems.

### F1　统计结论效度　·　1

相关、p值及跨种子标准差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)　分页文本　原引保留

> soundness of their reasoning, with a Pearson correlation coefficient r(298) = 0.45 and a statistically significant p-value of less than 0.0001(p = 1.6 × 10−16 ).

### F2　内部效度　·　1

中性题和不示范排除部分内容与诱导影响。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　原引保留

> the 12 problems of propositional logic suggested by Van der Henst et al. (2002) (an overview of each problem can be found in Figure 5 in the appendix). For each problem, models are presented with a set

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　原引保留

> whereas for the other half, they do not. To avoid the influence of external knowledge and ensure content neutrality, Van der Henst et al. (2002) framed the problems around the presence of colored marbles in a box, with colors assigned randomly to each entity within a problem.

### F3　构念效度　·　1

κ及双重评估，个别图中标签仍有矛盾。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=17)　分页文本　原引保留

> 1.0 1.0 LLaMA-2-70B 0.97 1.0 1.0 1.0 1.0 1.0 1.0 Table 2: Cohen’s Kappa values to assess the inter-annotator agreement across different models and label categories.

### F4　外部效度　·　1

跨家族，推广限中性弹珠验证题。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=18)　分页文本　原引保留

> 7B 8192 tokens - dSFT, AIF Mistral-7B-Instruct Mistral 7B 8192 tokens - SFT LLaMA-2-7B-Chat LLaMA-2-13B-Chat LLaMA-2-70B-Chat LLaMA-2 LLaMA-2 LLaMA-2 7B 13B 70B 4K tokens 4K tokens 4K tokens 2.0T 2.0T 2.0T SFT, RLHF SFT, RLHF SFT, RLHF Table 3: Properties of the models used in this study.

### G1　分析单位　·　1

每模型60答按种子汇总，另换分母与人比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)　分页文本　原引保留

> All values reflect average percentages, calculated over five random seeds, with standard deviations reported in Table 4 in the appendix.

### G5　研究者自由度　·　1

预先舍去付费闭源，图4因全零省略7B仅限展示。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　本轮定位

> We consciously opt not to include proprietary models accessible via paid APIs, despite their reported superior performance in reasoning tasks (Team et al., 2023).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)　分页文本　本轮定位

> Note that LLaMA-2-7B is not displayed as it does not exhibit sound reasoning.

### J8　解码采样与随机波动　·　1

核采样参数及五次随机种子。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=5)　分页文本　原引保留

> Answers for each model are generated with nucleus sampling using Llama-2-chat-hf’s default values (top-p = 0.9, temperature T = 0.6), as we found this configuration to work well for all models.

### J14　结构化输出与格式约束　·　1

限定末行为True或False结论。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=16)　分页文本　本轮定位

> Explain whether the conclusion logically follows from the set of statements below. Please report all your reasoning steps. End your reasoning with: Conclusion: True/False.

### J16　模型作为被试的范式定位　·　1

同人类题组并统一策略频率口径。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=6)　分页文本　本轮定位

> To make our findings comparable to the results of Van der Henst et al. (2002), we convert our results respectively (see values in parentheses in Table 1).

### J19　评估可复现性与版本依赖　·　1

给权重仓库和具体版本。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=4)　分页文本　原引保留

> intent alignment through fine-tuning with AI Feedback (AIF). For our evaluations, we utilize the publicly accessible model weights from the HuggingFace platform, specifically Llama-2-chat-hf3 (7B, 13B, and 70B), Mistral-7B-Instruct-v0.2,4 and zephyr-7b-beta.5 We consciously opt not


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

只叙述三个规模的表现趋势，未分析能力转折或指标阈值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_051.pdf#page=7)　分页文本　本轮定位

> In particular, we observe that with increasing model size, Llama 2 employs strategies more readily. Furthermore, larger models within the Llama 2 framework are observed to generate a greater number of sound reasoning traces.

