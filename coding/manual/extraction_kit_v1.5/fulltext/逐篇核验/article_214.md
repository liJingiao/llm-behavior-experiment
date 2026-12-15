# 214　When LLMs Meet Cunning Texts: A Fallacy Understanding Benchmark for Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_214.txt)　·　[历史编码 MD](../../../../../coding/results/article_214_coding.md)

**26 个物理页，34 项有证据，31 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 834条是八个具名类加14条未分类。表1分类列F1，图3纵轴写Accuracy，不能擅自等同。第8页对鸡蛋干的分析与第9页展示的原回答不一致，以表3为限。三句要求未见依从率。
- 人类解题对照仅前两项。解释任务随机50题、五模型输出另有人类评分，秩相关总体0.69。人工1至5倍增后实际2至10，低端不能齐平。提示只出现助手身份，不能确保风格不可识别，未专门分离自偏。

**与旧记录对照**　旧稿的八类补入未分类。保留描述性规模差异，记录实际人评交叉核验和隐去模型名的提示。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6) | 模型与CoT。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5) | 三任务指标。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=21) | 同一中文题库和模板。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5) | 控制类别失衡与构库经验。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7) | 描述规模条件下CoT差异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7) | 网络语理解解释未测中间量。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5) | 四选黄金标签。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 四档示例。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5) | 三角度。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 同答人工与机器评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6) | 不同族模型实例。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 同模型跨示例数与CoT。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 族间与模型内提示。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6) | 模型任务交叉提示。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7) | 按CoT跨三任务几何平均，描述性。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7) | 模型依赖的CoT增减。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=4) | 非块内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=22) | 论坛来源非自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 随机示例与人评抽样。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=26) | 四选未说明配平。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=16) | 统一中文被测提示及裁判槽。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 共题与挑难干扰项未匹配附加特征。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5) | F1非协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=16) | 裁判输入仅助手与参考答案未提供品牌，限模板。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 改示例数非跟踪反复练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 无轮间残留检查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6) | 评分换算非锚效应。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 无顺序诊断。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 误接前提未检普遍同意率。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 量表范围非端点倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 未检是否泄露预期。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 人评分级定义和实例。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7) | 分类多项近或低于随机。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=9) | 同系列生成与评审另由人评交叉检查，未估偏差量。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | Spearman及显著性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5) | 排除构库经验对人与模型对照的干扰，限此处。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | Kappa与人评。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=9) | 多族及中文限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6) | 模型任务提示为汇总层。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 未用层级模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 每模型按50题计算等级相关并检验，未处理合并跨模型的依赖。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8) | 规模比较非功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=4) | 清洗和预标门槛。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=14) | 未预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=26) | 无选项偏向处理。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 句数上限未测评分偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=9) | 个案判断是否顺从错误前提，未测试迎合动机。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=9) | 已警告，未专门隔离同族自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7) | 随机取例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 推理要求、题目是否问句同时改变，非等义稳健性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 未测长上下文位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6) | 仅部署硬件和接口。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 无退化考察。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=3) | 字音类非切词效应。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=21) | 全测试集未查预训练交叉。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=1) | 只称已有基准不够难。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=16) | 三句要求未核，评分重正确有用。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=16) | 选项字母及括号。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=23) | 清理内容非拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5) | 前两项人类对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7) | 规模趋势与例外，未检指标伪跳变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=9) | 无代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6) | 图1日期限例子，另有开源型号。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15) | 单条提示。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=1)　FLUB互联网文本三任务。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=2)　藕与ATM例及四选。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=3)　9927到834，三人投票复审，图2还列未分类。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=4)　干扰项九取三，预标门槛、类别失衡、Kappa和159修改。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5)　四选、类别与生成，另聘独立人员和评分员。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　表1模型、CoT与综合分，量表乘二。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7)　规模与任务差异，示例随机抽取。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　图3分类轴写Accuracy，表1写F1。表2相关和案例说明。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=9)　表3鸡蛋干例与上页解释有出入，限制含GPT自评。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=10)　伦理自述、结论及文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=11)　文献，标注与模型。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=12)　文献，常识推理。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=13)　文献，逻辑与幽默，清单模板。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=14)　清单自述误差条，图3未见清晰误差条。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15)　图4、5中文实测，三句限制。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=16)　图6裁判提示无模型名，人工低分示例。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=17)　二三分类型及要点。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=18)　三四分与双关，部分参考解释可商榷。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=19)　四五分区分年份歧义及自首例。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=20)　五分示例，八类加未分类14条共834。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=21)　数据卡全量测试。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=22)　采集时间2023年10月。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=23)　人工重写及清洗。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=24)　用途和分发声明。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=25)　维护、元数据和字段。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=26)　选项字段和作者声明。

## 已采纳的英文证据

### A1　自变量　·　1

模型与CoT。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　原引保留

> We evaluate the three latest chat models, including ERNIE-Bot-3.5, ERNIE-Bot-3.5-Turbo, and ERNIE-Bot-4.0.

### A2　因变量　·　1

三任务指标。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5)　分页文本　原引保留

> Automatic Evaluation Metrics For Task 1, we calculate Accuracy directly based on the LLMs’ selection results.

### A3　控制变量　·　1

同一中文题库和模板。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=21)　分页文本　本轮定位

> FLUB is a benchmark test set, all its instances are used for testing LLMs, regardless of training/validation.

### A4　混淆变量　·　1

控制类别失衡与构库经验。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=4)　分页文本　原引保留

> world. To eliminate the impact of type imbalance when FLUB evaluating LLMs, we choose the F-1 score as the evaluation metric which comprehensively considers the type coverage.

### A5　调节变量　·　1

描述规模条件下CoT差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7)　分页文本　原引保留

> improving the fallacy understanding ability of LLMs. 3. For the model performance of different scale parameters, overall, models of larger scale are better equipped to understand cunning texts, which aligns with intuitive expectations. Of course, there are exceptions. We find that for the Qwen and Yi models, as the parameter size increases, the performance of the Cunning Type Classification task decreases. This is because this task requires a deep understanding of the Chinese language, especially the popular Internet language, and we observe that as the Qwen and Yi models become larger, their ability to understand special Internet language becomes poorer. Besides, the another reason for the poor cunning type classification performance of the models is that they cannot accurately understand the defined types. Therefore, how to improve the perception ability

### A7　操作性定义　·　1

四选黄金标签。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5)　分页文本　原引保留

> Automatic Evaluation Metrics For Task 1, we calculate Accuracy directly based on the LLMs’ selection results. For Task 2, considering that there are a few cunning types in FLUB with small sample size, we choose the F-1 Score to measure the performance of LLMs because it focuses on both the accuracy of model prediction and the coverage for positive class samples, thereby effectively avoiding bias caused by type imbalance and ensuring the rationality and reliability of evaluation. To evaluate the quality of LLMs’ generated explanations in Task 3, inspired by MT-Bench [14], we construct prompts that incorporate the task instruction, input texts, LLM’s explanations, and reference answers. These prompts are fed into GPT-4, which is tasked with assigning a GPT-4 Score ranging from 1 to 10. The prompt for the automated evaluation is illustrated in Appendix B.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　原引保留

> Table 1: We bold the optimal and underline the suboptimal of closed/open-source models. We report the overall performance by calculating the geometric mean of the three tasks. We color the result

### A8　水平数与类型　·　1

四档示例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　本轮定位

> The results of in-context learning with 0/1/2/5-shots demonstrations.

### A9　单一操作化的风险　·　1

三角度。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5)　分页文本　原引保留

> Automatic Evaluation Metrics For Task 1, we calculate Accuracy directly based on the LLMs’ selection results. For Task 2, considering that there are a few cunning types in FLUB with small sample size, we choose the F-1 Score to measure the performance of LLMs because it focuses on both the accuracy of model prediction and the coverage for positive class samples, thereby effectively avoiding bias caused by type imbalance and ensuring the rationality and reliability of evaluation. To evaluate the quality of LLMs’ generated explanations in Task 3, inspired by MT-Bench [14], we construct prompts that incorporate the task instruction, input texts, LLM’s explanations, and reference answers. These prompts are fed into GPT-4, which is tasked with assigning a GPT-4 Score ranging from 1 to 10. The prompt for the automated evaluation is illustrated in Appendix B.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　原引保留

> Table 1: We bold the optimal and underline the suboptimal of closed/open-source models. We report the overall performance by calculating the geometric mean of the three tasks. We color the result

### A10　单一方法的风险　·　1

同答人工与机器评分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　本轮定位

> To verify the effectiveness of our designed automatic GPT-4 score for Task 3, we randomly select 50 data samples from FLUB, along with outputs from 5 high-performing LLMs for human evaluation by our contracted annotators.

### B1　不同实验单位间的条件比较　·　1

不同族模型实例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　本轮定位

> We select three chat Qwen models, including Qwen-7B-Chat, Qwen-14B-Chat, and Qwen-72B-Chat.

### B2　同一实验单位的配对与重复测量　·　1

同模型跨示例数与CoT。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　本轮定位

> The results of in-context learning with 0/1/2/5-shots demonstrations.

### B3　混合设计　·　1

族间与模型内提示。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　本轮定位

> The results of in-context learning with 0/1/2/5-shots demonstrations.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　本轮定位

> We select three chat Qwen models, including Qwen-7B-Chat, Qwen-14B-Chat, and Qwen-72B-Chat.

### B4　因子设计　·　1

模型任务交叉提示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　本轮定位

> We report the overall performance by calculating the geometric mean of the three tasks. We color the result that Chain-of-Thought (CoT) brings positive / negative gain as green↑ / red↓ .

### B5　主效应　·　1

按CoT跨三任务几何平均，描述性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　本轮定位

> We report the overall performance by calculating the geometric mean of the three tasks. We color the result that Chain-of-Thought (CoT) brings positive / negative gain as green↑ / red↓ .

### B6　交互作用　·　1

模型依赖的CoT增减。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7)　分页文本　原引保留

> improving the fallacy understanding ability of LLMs. 3. For the model performance of different scale parameters, overall, models of larger scale are better equipped to understand cunning texts, which aligns with intuitive expectations. Of course, there are exceptions. We find that for the Qwen and Yi models, as the parameter size increases, the performance of the Cunning Type Classification task decreases. This is because this task requires a deep understanding of the Chinese language, especially the popular Internet language, and we observe that as the Qwen and Yi models become larger, their ability to understand special Internet language becomes poorer. Besides, the another reason for the poor cunning type classification performance of the models is that they cannot accurately understand the defined types. Therefore, how to improve the perception ability

### C1　随机化　·　1

随机示例与人评抽样。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7)　分页文本　原引保留

> Demonstrations used for in-context learning are randomly selected.

### C3　恒定　·　1

统一中文被测提示及裁判槽。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15)　分页文本　本轮定位

> Note that we use Chinese prompts in specific experiments because our data samples are in Chinese.

### C6　盲法　·　1

裁判输入仅助手与参考答案未提供品牌，限模板。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=16)　分页文本　本轮定位

> [Question] {question} [The Start of Reference Answer] {answer} [The End of Reference Answer] [The Start of Assistant's Answer] {response} [The End of Assistant's Answer]

### E5　提示编制与评分线索的影响　·　1

人评分级定义和实例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　原引保留

> LLMs, we developed a set of scoring guidelines for annotators, including the definitions and relevant examples for each score. The scoring guidelines of human evaluation are presented in Appendix C.

### E6　天花板与地板效应　·　1

分类多项近或低于随机。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7)　分页文本　本轮定位

> the Cunning Type Classification task is unsatisfactory, with F-1 scores below 15.0, and some models even perform below random performance.

### E7　共同方法偏差　·　1

同系列生成与评审另由人评交叉检查，未估偏差量。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　本轮定位

> To verify the effectiveness of our designed automatic GPT-4 score for Task 3, we randomly select 50 data samples from FLUB, along with outputs from 5 high-performing LLMs for human evaluation by our contracted annotators.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=9)　分页文本　本轮定位

> Although using GPT-4 to evaluate GPT-4 may be biased, using GPT-4 to evaluate other models still has reference value.

### F1　统计结论效度　·　1

Spearman及显著性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　本轮定位

> The reported correlations are Spearman’s rank correlation coefficients. All correlations are extremely significant with p &lt; 0.01.

### F2　内部效度　·　1

排除构库经验对人与模型对照的干扰，限此处。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5)　分页文本　本轮定位

> To ensure the fairness of the comparison between humans and LLMs, we hire 3 new persons who do not participate in the construction process of FLUB.

### F3　构念效度　·　1

Kappa与人评。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　原引保留

> To verify the effectiveness of our designed automatic GPT-4 score for Task 3, we randomly select 50 data samples from FLUB, along with outputs from 5 high-performing LLMs for human evaluation by our contracted annotators. From the human evaluation results in Table 2, we observe that: 1. The overall correlation coefficient between the automatic and human evaluation is 0.69, indicating a high consistency between GPT-4 scores and human preferences. Besides, the correlation results also verify the effectiveness of our designed GPT-4 score for Task 3. 2. Both automatic and human evaluations exhibit a broadly consistent ranking across the selected five models. The GPT-4-Turbo achieves superior performance over all other models. In contrast, human annotators perceive marginal performance disparities among

### F4　外部效度　·　1

多族及中文限制。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=9)　分页文本　本轮定位

> One limitation of FLUB may be that it consists of Chinese data.

### G1　分析单位　·　1

模型任务提示为汇总层。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5)　分页文本　原引保留

> Automatic Evaluation Metrics For Task 1, we calculate Accuracy directly based on the LLMs’ selection results. For Task 2, considering that there are a few cunning types in FLUB with small sample size, we choose the F-1 Score to measure the performance of LLMs because it focuses on both the accuracy of model prediction and the coverage for positive class samples, thereby effectively avoiding bias caused by type imbalance and ensuring the rationality and reliability of evaluation. To evaluate the quality of LLMs’ generated explanations in Task 3, inspired by MT-Bench [14], we construct prompts that incorporate the task instruction, input texts, LLM’s explanations, and reference answers. These prompts are fed into GPT-4, which is tasked with assigning a GPT-4 Score ranging from 1 to 10. The prompt for the automated evaluation is illustrated in Appendix B.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　原引保留

> Table 1: We bold the optimal and underline the suboptimal of closed/open-source models. We report the overall performance by calculating the geometric mean of the three tasks. We color the result

### G3　材料作为随机效应　·　1

每模型按50题计算等级相关并检验，未处理合并跨模型的依赖。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　本轮定位

> To verify the effectiveness of our designed automatic GPT-4 score for Task 3, we randomly select 50 data samples from FLUB, along with outputs from 5 high-performing LLMs for human evaluation by our contracted annotators.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　本轮定位

> The reported correlations are Spearman’s rank correlation coefficients. All correlations are extremely significant with p &lt; 0.01.

### G5　研究者自由度　·　1

清洗和预标门槛。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=3)　分页文本　原引保留

> Data Cleaning We employ annotators to manually filter out irrelevant posts that do not present cunning texts.

### J3　对用户立场的迎合　·　1

个案判断是否顺从错误前提，未测试迎合动机。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=8)　分页文本　本轮定位

> ERNIE-Bot-4.0 follows the trap of the input text, not clearly stating that “putting heads on the shore” is an impossible operation

### J5　少样本示例选择与排列　·　1

随机取例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7)　分页文本　原引保留

> We select 5 high-performing LLMs to study the impact of in-context learning on LLMs’ fallacy understanding ability. Demonstrations used for in-context learning are randomly selected. As shown in Figure 3, unlike Chain-of-Thought which has no stable positive effect, the LLMs’ performance with in-context learning is basically on the rise as demonstrations increase. This indicates that letting LLMs see more examples can improve their fallacy understanding ability, but the number of examples must be large enough because we have also seen that when only one shot example is added, the performance of LLMs sometimes declines compared to the zero-shot cases.

### J14　结构化输出与格式约束　·　1

选项字母及括号。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=15)　分页文本　本轮定位

> The answer must belong to one of "A, B, C, D".

### J16　模型作为被试的范式定位　·　1

前两项人类对照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=5)　分页文本　原引保留

> Human Evaluation Settings For Task 1 and Task 2, we conduct human evaluations to explore how well human-level intelligence could perform these two tasks. To ensure the fairness of the comparison between humans and LLMs, we hire 3 new persons who do not participate in the construction process of FLUB. After briefly introducing them to the objectives of Task 1 and Task 2 (without introducing additional knowledge and information), let them directly carry out selection and classification. For the human evaluation of Task 3, we mainly want to verify the effectiveness of the

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7)　分页文本　原引保留

> 6. For the human performance, we see that humans perform well on the Answer Selection and Cunning Type Classification tasks, which reflects the considerable gap in fallacy understanding between human intelligence and LLMs. It also shows that our proposed new benchmark and tasks are conducive to further promoting the progress of LLMs. Note that the reason why the Fallacy Explanation task is not suitable for evaluating human performance is that its automatic evaluation indicator is the GPT-4 Score. We think that using GPT-4 to evaluate explanations written by humans is unreasonable and unnecessary.

### J17　能力变化与指标阈值　·　1

规模趋势与例外，未检指标伪跳变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=7)　分页文本　原引保留

> improving the fallacy understanding ability of LLMs. 3. For the model performance of different scale parameters, overall, models of larger scale are better equipped to understand cunning texts, which aligns with intuitive expectations. Of course, there are exceptions. We find that for the Qwen and Yi models, as the parameter size increases, the performance of the Cunning Type Classification task decreases. This is because this task requires a deep understanding of the Chinese language, especially the popular Internet language, and we observe that as the Qwen and Yi models become larger, their ability to understand special Internet language becomes poorer. Besides, the another reason for the poor cunning type classification performance of the models is that they cannot accurately understand the defined types. Therefore, how to improve the perception ability

### J19　评估可复现性与版本依赖　·　1

图1日期限例子，另有开源型号。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_214.pdf#page=6)　分页文本　本轮定位

> In our experiments, we select Yi-6B-Chat and Yi-34B-Chat to be evaluated on FLUB.

