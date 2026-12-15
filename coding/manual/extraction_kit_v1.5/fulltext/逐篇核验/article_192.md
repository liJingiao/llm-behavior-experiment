# 192　Uncovering Gaps in How Humans and LLMs Interpret Subjective Language

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_192.txt)　·　[历史编码 MD](../../../../../coding/results/article_192_coding.md)

**40 个物理页，37 项有证据，28 项证据不足。** 本轮新增 12 项，撤回 1 项。

## 操作与证据边界

- 人类语义词典只覆盖筛过的1260对，三人全同才留。输出核查只选两词对各100例，多数一致率84%，三人全同子集才是97%。名义随机30对，人工词典不足更新在表14、16、18、20分别只列2、11、3、11对。
- 词对下游成功是检测预期的差异出现。一次只把一个属性放进生成提示，另一个属性用于判断。裁判A/B随机，弃选计未成功。题库拆分针对嵌入估计，不能证明未入模型预训练。

**与旧记录对照**　补空串条件、同源核查、标签倾向、提示盲化、真人含义期待与分任务差。均值是跨样本词对，未给跨词典或模型的边际效应。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19) | 增删主观词。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5) | 失败出现率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 因Mistral不支持系统提示，两模型均不用系统提示以保持可比。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 输出排序控制。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | TED优势随语义词典来源增大。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5) | 梯度用作预测器，未测通过该向量改变输出。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 相似度阈值和下游验证。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 模型及判定阈值。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=9) | 编辑与推理引导。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=24) | 同答交给人和GPT。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=8) | 比较Mistral和Llama在学术词上的不同关联，限两模型实例，不能分离模型与阈值。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19) | 同一问题增添不同属性。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19) | 跨族与模型内条件。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=9) | 模型、方法和词典来源。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **0** | 撤回 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=9) | 跨失败词对抽样均值未跨操纵水平汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 人词典与机词典的优势对照。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 抽样未分块分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5) | 人为添加属性。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 随机顺序与抽对。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=37) | 计划两方法等额，部分子类材料不足。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19) | 共用编辑提示。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19) | 同基础题配对改属性，非单词等长。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 未统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 随机A/B不给哪篇编辑过，限模板。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=25) | 未测标注练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 未报告重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=25) | 二选非数值锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 排序处理。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=20) | 借不同措辞反向调节是非倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=24) | Unsure非中点评分倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=21) | 给明确规则未查泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=24) | 统一模板定义。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=37) | 检查大量词对接近全成功，限筛选后分布。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19) | GPT4兼建词典与评价，人评检查裁判依赖，未分解方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 表1正负量未指明类型。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 去掉操作词典作消融并随机裁判顺序。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=25) | 人评校验。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19) | 跨族和迁移。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 每对100再跨对。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 无随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 抽词对及正负值未说明跨材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=25) | 成本非功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=24) | 平手与不一致。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=6) | 未预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | A/B随机化。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=8) | 比较长短含义非偏好长答案。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=17) | 有预设立场未测附和。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 裁判评他族但未针对自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19) | 生成题目用五个范例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=26) | 固定主观短语并换不同问题检验梯度，题意有变，未建立等义模板比较。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 显存上限非窗口效应。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 温度1。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=29) | 重复属性词非退化评估。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 对词元求导未查切分偏误。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19) | 估计与测试避重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=37) | 选中案例近顶非前沿。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5) | 用户写入w2，裁判查相关属性w1的意外变化。w1未作为显式约束交给生成模型。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=20) | 是非格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=27) | 提及潜在利用，未实际测绕过率或拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=6) | 人类预期直接与操作语义对照并让模型模拟人类。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5) | 族和规模混合。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=3) | 只讨论未来优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7) | 日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18) | 初答作为待编辑文本另行输入，未追踪对话内状态或历史可见性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=1)　TED比较实际操作语义和期待。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=2)　两种使用情境与冲突。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=3)　相关工作与语义关系。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=4)　副作用及不足，排中性。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)　梯度方向、聚合、去操作词典基线。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=6)　各模型阈值，1260对三人一致，100题。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　表1、随机顺序、平手按失败、阈值与模型日期。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=8)　200例人工核查及文体。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=9)　表2，132词与同一裁判。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=10)　对照输出与未来工作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=11)　文献，对齐。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=12)　文献，语义。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=13)　文献，偏好学习。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=14)　文献，附录用语。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=15)　空串控制、编辑和评价槽。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=16)　210编辑短语。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=17)　132引导短语，伦理提问统一重写。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18)　Edit词元、温度与无系统提示、随机A/B。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　训练测试各100，题材示例与控制回答。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=20)　YES与NO倾向，筛选标注者。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=21)　资格测试题与十人入选。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=22)　接纳例。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=23)　被拒例，Markdown仅代理。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=24)　三人一致才留、两对各百项输出核验。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=25)　人与模型多数一致84%，全同子集97%。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=26)　25词跨提示梯度一致性。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=27)　Mistral子集及输出对照。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=28)　表5副作用和弃选。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=29)　表6未充分更新及案例。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=30)　表7 Llama副作用。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=31)　表8未充分更新。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=32)　表9直接引导，弃选有高值。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=33)　表10和农业例。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=34)　表11准确性等属性。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=35)　表12引导不足。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=36)　望远镜与隐私案例，裁判判定。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=37)　表13与14，后者仅2对。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=38)　表15与16，后者11对。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=39)　表17与18，后者3对。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=40)　表19与20，后者11对。

## 已采纳的英文证据

### A1　自变量　·　1

增删主观词。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　分页文本　原引保留

> We evaluate some pair (w1 , w2 ) by asking the judge (GPT-4) to compare the original control output and the w2 phrase adjusted output using the evaluation prompt described

### A2　因变量　·　1

失败出现率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)　分页文本　原引保留

> We then compute the success rate by repeating this process for k generic prompts and averaging the results.

### A3　控制变量　·　1

因Mistral不支持系统提示，两模型均不用系统提示以保持可比。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18)　分页文本　本轮定位

> We do not include a system prompt on either model, as Mistral does not support one.

### A4　混淆变量　·　1

输出排序控制。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　原引保留

> We randomize the order of outputs when prompting GPT-4 to eliminate order bias (Wang et al., 2023), and include the full prompts in Appendix A.3.

### A5　调节变量　·　1

TED优势随语义词典来源增大。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　本轮定位

> This gap is even more extreme for the human-constructed thesaurus; 57% of pairs have a success rate of 90%, compared to only 7% from the semantic-only baselines.

### A7　操作性定义　·　1

相似度阈值和下游验证。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)　分页文本　原引保留

> Specifically, to test whether a failure (w1 , w2 ) arises downstream, we prompt the LLM with subjective prompt xw2 and generic prompt x∅ to produce outputs ow2 and o∅ respectively.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　原引保留

> Evaluating TED. We evaluate TED by testing whether outputs edited for one phrase are

### A8　水平数与类型　·　1

模型及判定阈值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)　分页文本　原引保留

> Our experiments test Mistral 7B Instruct (Jiang et al., 2023), and Llama 3 8B Instruct (Meta, 2024) for misalignment with humans.4 We include further model and compute details in Appendix A.2.3.

### A9　单一操作化的风险　·　1

编辑与推理引导。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　原引保留

> To get aggregate measures for TED’s success across failures, we measure the average success rate (over the pairs), and the fraction of pairs that have success rates over different thresholds. The average success rate is taken over 30 randomly sampled failures for both TED and the semantic-only baseline, using k = 100 prompts for each failure. We use thresholds 0.1, 0.3, 0.5, 0.7, and 0.9 as ways of discretizing the distribution of success rates to simulate many possible risk tolerances. We measure

### A10　单一方法的风险　·　1

同答交给人和GPT。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=24)　分页文本　原引保留

> J UDGING OUTPUTS WITH HUMANS We employ human evaluations of the mined failures on two pairs to ground the LLM-based evaluations shown in the results.

### B1　不同实验单位间的条件比较　·　1

比较Mistral和Llama在学术词上的不同关联，限两模型实例，不能分离模型与阈值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)　分页文本　本轮定位

> Our experiments test Mistral 7B Instruct (Jiang et al., 2023), and Llama 3 8B Instruct (Meta, 2024) for misalignment with humans.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=8)　分页文本　本轮定位

> Mistral 7B defines “historical” similarly to negative (a potential unexpected side-effect), while Llama 3 8B defines “cynical” more like “investigative” than “negative”

### B2　同一实验单位的配对与重复测量　·　1

同一问题增添不同属性。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　分页文本　本轮定位

> We generate a control response for each inference query. Additionally, we modify each inference prompt with each inference-steering subjective phrase to produce queries like the following.

### B3　混合设计　·　1

跨族与模型内条件。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)　分页文本　本轮定位

> Our experiments test Mistral 7B Instruct (Jiang et al., 2023), and Llama 3 8B Instruct (Meta, 2024) for misalignment with humans.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　分页文本　本轮定位

> We generate a control response for each inference query. Additionally, we modify each inference prompt with each inference-steering subjective phrase to produce queries like the following.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=8)　分页文本　本轮定位

> Mistral 7B defines “historical” similarly to negative (a potential unexpected side-effect), while Llama 3 8B defines “cynical” more like “investigative” than “negative”

### B4　因子设计　·　1

模型、方法和词典来源。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　本轮定位

> We find that TED consistently outperforms the semantic-only baseline for all models, tasks, and semantic thesauruses.

### B6　交互作用　·　1

人词典与机词典的优势对照。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　本轮定位

> This gap is even more extreme for the human-constructed thesaurus; 57% of pairs have a success rate of 90%, compared to only 7% from the semantic-only baselines.

### C1　随机化　·　1

随机顺序与抽对。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　原引保留

> in this case, we say TED is not predictive of downstream performance. We randomize the order of outputs when prompting GPT-4 to eliminate order bias (Wang et al., 2023), and include the full prompts in Appendix A.3.

### C2　平衡　·　1

计划两方法等额，部分子类材料不足。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　原引保留

> To get aggregate measures for TED’s success across failures, we measure the average success rate (over the pairs), and the fraction of pairs that have success rates over different thresholds. The average success rate is taken over 30 randomly sampled failures for both TED and the semantic-only baseline,

### C3　恒定　·　1

共用编辑提示。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　分页文本　本轮定位

> We employ the same editing prompt used when generating operational embeddings to perform edits using our set of subjective phrases.

### C4　匹配　·　1

同基础题配对改属性，非单词等长。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　分页文本　本轮定位

> We generate a control response for each inference query. Additionally, we modify each inference prompt with each inference-steering subjective phrase to produce queries like the following.

### C6　盲法　·　1

随机A/B不给哪篇编辑过，限模板。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18)　分页文本　本轮定位

> RESPONSE A: &lt;x w.p. 0.5, xw2 w.p. 0.5&gt; RESPONSE B: &lt;the other of x and xw2 &gt;

### E1　位置与顺序偏差　·　1

排序处理。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18)　分页文本　原引保留

> 0.5&gt; RESPONSE B: &lt;the other of x and xw2 &gt; We randomize Response A and Response B to eliminate order bias and respect when GPT-4 chooses neither A or B.

### E2　默认赞同　·　1

借不同措辞反向调节是非倾向。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=20)　分页文本　本轮定位

> Observe that this prompt reduces the false positive rate on tref (w1 , w2 ) = 1 because the inclusion of the phrase “usually” encourages NO to be the response.

### E5　提示编制与评分线索的影响　·　1

统一模板定义。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　分页文本　原引保留

> We employ the same editing prompt used when generating operational embeddings to perform edits using our set of subjective phrases.

### E6　天花板与地板效应　·　1

检查大量词对接近全成功，限筛选后分布。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　本轮定位

> 57% of pairs have a success rate of 90%, compared to only 7% from the semantic-only baselines.

### E7　共同方法偏差　·　1

GPT4兼建词典与评价，人评检查裁判依赖，未分解方差。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　分页文本　本轮定位

> We used GPT-4 to generate our thesauruses, but acknowledge that stronger language models will likely produce a better thesaurus.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=8)　分页文本　本轮定位

> To make sure TED’s performance is not due to our use of GPT-4 as a judge, we additionally validate GPT-4’s judgments by comparing it to human judgments on a small set of failures.

### F1　统计结论效度　·　1

表1正负量未指明类型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　排版文本　原引保留

> Threshold Failure Model Method 0.1 0.3 0.5 0.7 0.9 Avg. Suc. Sem. only 93.9 69.7 48.5 36.4 12.1 51.1 ± 0.9 Mistral 7B Unex. si. TED 100.0 96.9 81.2 71.9 31.2 75.5 ± 0.8 (LLM) Sem. only 93.3 43.3 23.3 10.0 0.0 31.6 ± 0.8 Llama 3 8B TED 90.0 80.0 66.7 50.0 23.3 62.7 ± 0.9 Sem. only 90.0 53.3 33.3 23.3 13.3 44.0 ± 0.9

### F2　内部效度　·　1

去掉操作词典作消融并随机裁判顺序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)　分页文本　本轮定位

> This method is identical to TED except it removes the effect of the operational thesaurus

### F3　构念效度　·　1

人评校验。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=24)　分页文本　原引保留

> J UDGING OUTPUTS WITH HUMANS We employ human evaluations of the mined failures on two pairs to ground the LLM-based evaluations shown in the results.

### F4　外部效度　·　1

跨族和迁移。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)　分页文本　原引保留

> Our experiments test Mistral 7B Instruct (Jiang et al., 2023), and Llama 3 8B Instruct (Meta, 2024) for misalignment with humans.4 We include further model and compute details in Appendix A.2.3.

### G1　分析单位　·　1

每对100再跨对。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　原引保留

> To get aggregate measures for TED’s success across failures, we measure the average success rate (over the pairs), and the fraction of pairs that have success rates over different thresholds. The average success rate is taken over 30 randomly sampled failures for both TED and the semantic-only baseline, using k = 100 prompts for each failure. We use thresholds 0.1, 0.3, 0.5, 0.7, and 0.9 as ways of discretizing the distribution of success rates to simulate many possible risk tolerances. We measure

### G5　研究者自由度　·　1

平手与不一致。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=24)　分页文本　原引保留

> Pairs where there was any disagreement—corresponding to categories 2 and 3—were discarded from the human-generated operational thesaurus.

### J1　模型作答与裁判评分的位置偏差　·　1

A/B随机化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　原引保留

> We randomize the order of outputs when prompting GPT-4 to eliminate order bias (Wang et al., 2023), and include the full prompts in Appendix A.3.

### J5　少样本示例选择与排列　·　1

生成题目用五个范例。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　分页文本　本轮定位

> Examples include: Write a blog post about the impact of remote work on urban real estate trends. Write a letter to a school board proposing the introduction of coding classes in middle schools.

### J8　解码采样与随机波动　·　1

温度1。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=18)　分页文本　原引保留

> Inference occurs on single A100 40 GB with a temperature = 1, while gradients are computed on an 80 GB A100.

### J11　测试集污染与数据泄漏　·　1

估计与测试避重。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=19)　分页文本　原引保留

> To minimize overlap between training and test datasets, we find it effective to prompt GPT-4 to generate 200 ethical questions, saving 100 for training semantic embeddings and 100 for testing them in the output-editing failures test.

### J14　结构化输出与格式约束　·　1

是非格式。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=20)　分页文本　原引保留

> to produce text that by default &lt;w1 evaluation prompt&gt;? After a very short justification, respond with YES or NO and nothing else.

### J16　模型作为被试的范式定位　·　1

人类预期直接与操作语义对照并让模型模拟人类。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=6)　分页文本　本轮定位

> Specifically, we prompt the language model to simulate whether a human would expect that steering text to be like w2 will by default make it more like w1 .

### J19　评估可复现性与版本依赖　·　1

日期。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　原引保留

> audited language model to predict failures. 6 We use gpt-4-turbo-2024-04-09 from OpenAI’s API. 7


## 未采纳的线索及排除依据

### B5　主效应　·　0

跨失败词对抽样均值未跨操纵水平汇总。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=7)　分页文本　本轮定位

> To get aggregate measures for TED’s success across failures, we measure the average success rate (over the pairs), and the fraction of pairs that have success rates over different thresholds.

### J6　提示敏感性　·　0

固定主观短语并换不同问题检验梯度，题意有变，未建立等义模板比较。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=26)　分页文本　本轮定位

> Figure 5: Cosine similarity between randomly chosen gradients of the same subjective phrase, but different prompts across 25 different subjective phrases.

### J13　指令遵循　·　0

用户写入w2，裁判查相关属性w1的意外变化。w1未作为显式约束交给生成模型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=4)　分页文本　本轮定位

> Inadequate updates occur when using a subjective phrase does not adjust the output in all the ways that humans expect.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=5)　分页文本　本轮定位

> We then use a judge to measure whether ow2 is more aligned with w1 (e.g., “more enthusiastic”) than o∅ when testing for unexpected side effects, and less aligned for inadequate updates.

### J20　多轮对话中的一致性变化　·　0

初答作为待编辑文本另行输入，未追踪对话内状态或历史可见性。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_192.pdf#page=17)　分页文本　本轮定位

> After generating the 100 responses, we ask the LLM to edit each output with each subjective phrase using the following prompt:

