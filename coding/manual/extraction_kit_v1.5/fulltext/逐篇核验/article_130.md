# 130　STEER: Assessing the Economic Rationality of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_130.txt)　·　[历史编码 MD](../../../../../coding/results/article_130_coding.md)

**22 个物理页，32 项有证据，33 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 先按理性要素、领域、难度构造模板，给GPT-4 Turbo静态系统提示及金例出题，程序剔除和人工抽验。
- 同题比较不同模型、分开和合并自解释、不同数量示例。考查命中率、按猜测校正的准确率、校准和最坏领域。
- 分难度及认知偏差模块追踪收益，依赖图反查高级题是否恰当。

**与旧记录对照**　旧MD把64个分类项都视为已实测，正文仅说明49项合成24500题，134750是另述测试总量。每组合抽100与总2450口径未合。表1按列列出15个变体，称14个，表2实列13个。方法少样本集合无3，结果称3例最优。保留测量边界及具体版本。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 操纵自解释调用方式和示例数。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 精确匹配、归一准确、校准误差与跨领域最坏值。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 固定温度0，示例限定同领域同年级，生成统一系统提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4) | 题目选项数不同带来机会正确率差异，扣除并按机会值归一。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 自解释收益在低年级和随机认知偏差题更大。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 依赖子图和自解释未测经一项基础能力或解释内容到正确答案的传递。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 将理性公理转成单解选择任务，以预定效用规范判正误。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 年级和示例数明列，方法称年级1至13，图含0级。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 原始及归一准确排序对照，领域与依赖关系另查稳健性。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3) | 同批生成题先程序验格式再人工抽查风格难度及所测要素，限构题质量，不是给模型答题双评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 各题模板只属指定难度和领域，实际比较不同难度独立题组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 逐题选不同数目的例子，比较同题多种提示方式。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 题间难度组内对同题做模型和自解释对照，并分析年级收益。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 图6按多个模型交叉多个难度等级。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 表2未适配时按各模型跨全基准平均两种正确率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 明确比较模块和难度下自解释增益差异，未报告乘积项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 按要素领域难度抽题，未把不同条件分派给区组内不同单位。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 模板与少样本轮数未按拉丁方安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 既有模型对照与主动改提示，无外生分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3) | 程序验后按组合随机抽查生成题，限质量审核。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3) | 每个测试统一五套模板，并述组合内等量抽查，核验总数存疑。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5) | 生成静态系统提示，评估解码各模型同温度。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 同级模板尽量匹配难度，给每题选同领域同级例子。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 机会率明确换算成评分，未作为单独协变量入推断模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5) | 黑箱调用及检查生成题未说明向核验者隐去条件或来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 示例数量比较并非同代理练习试次跟踪。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 分开两调用未说明隔离上一条件状态或查残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=16) | 第三选项与正负收益用于相对偏好公理及框架例题，非同一绝对估值的背景范围操作。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 选项及少样本排列未见调换或平衡控制。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=16) | 是非题示例未另测默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4) | ECE置信分箱不检验等级中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4) | 给生成器说明要素和格式，未专门排查目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4) | 按模板与固定系统指令、统一金例要求出题。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 分级诊断GPT-4在9级起和3.5在7级起接近随机猜测。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 同一输出置信度和命中率校准，未检验共源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 只列准确率、最坏领域及趋势，称相关未给系数、检验或不确定性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 变动解释与示例作性能比较，未分离调用次数或上下文容量等替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 两名验证者核要素和难度，依赖图另发现纳什题覆盖不足。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 跨模型和领域报告最坏值，举医疗与投资问题的退化。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 逐题计对错，经要素、领域及模型汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 报告卡多级汇总未拟随机截距或斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 按模板生成并抽查，无材料随机项或逐题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3) | 以统计需要解释大量生成，未推导功效或抽样精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 程序剔格式错误，超窗口则向下调整示例数。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=9) | 建议未来探索与人类核验，不是本研究的注册或预设分析区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 多选及矩阵题未测槽位或字母偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4) | 要求题干简短未分析裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 自解释没有用户意见施压下的改答。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | GPT-4兼出题与答题，但未作同源偏好裁判测验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 生成器给金例，答题示例同领域年级；方法列0、1、2、4、5，结果另说3。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=17) | 模板改变难度与内容；自然语言和矩阵是博弈解读任务，未对同题等义表述作稳定性比较。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 按窗口减少示例，未实验比较截断或证据深度影响。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5) | 所有被测模型解码温度0。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 去格式错题和调整输入示例，不涉及实测输出退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5) | 读取置信概率无答项分词边界控制。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5) | 新生成试题且不访问训练数据，未检查或专门预防重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 高难度猜测水平非公开基准多代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4) | 检查生成题是否遵循要求的风格和复杂度，兼含程序格式筛查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4) | 选择题有唯一正确选项，生成数值要求大括号占位。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 医疗敏感对齐只是猜想，无安全拒答评估。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=16) | 直接测试模型的沉没成本、确定和反射效应等人类决策范式，未实测人类对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7) | 多尺寸跨模型按能否高于随机识别40B附近分界，属描述观察，未独立识别规模因果。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8) | 讨论对齐影响，未优化或跟踪代理奖励。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6) | 表1 GPT-4 Turbo 1106-preview及3.5 Turbo 0613可定位。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=19) | 分开解释和选择未跟踪状态，一题内描述反复博弈不是实际对话轨迹。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=1)　STEER以规范经济理性要素及报告卡评多模型和规模差异。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=2)　分类64项，实生成49项24500题，人工验2450，总测试134750。称14模型，40B以下近猜测，3例后下降。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　每测试5模板加金例和固定系统提示，GPT-4 Turbo反复出题。程序筛格式，再称各组合抽100为10%，二人核98.54%，计数待核。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)　举沉没成本题生成与求职、医疗两档期望效用。校准误差十等宽箱，准确率按机会归一。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)　报告卡例选2至8年级及一例；依赖子图与最坏领域分。全模型温度0，API和A100环境。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　表1给GPT-4 1106及3.5 0613。分开两调用与合并自解释，同领域同年级示例列0、1、2、4、5；以vNM及线性金钱效用定标。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7)　表2未适配按模型平均，题目难度从0至13，GPT-4第9级后近猜测，3.5第7级后近猜测。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8)　比较确定与风险偏差、领域最差和依赖。自解释收益随模块变，示范超窗口向下取整，结果称3例最佳但设置未列3。实测人类基线留将来。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=9)　影响声明主张模型用于探索并人类后验验证。开始参考文献。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=10)　文献含前景理论、框架、校准、经济学博弈与模型评估。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=11)　引文含沉没成本、博弈论、Llama系列及思维链。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=12)　文献结束。附录例示加减乘除、期望计算、离散优化。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=13)　连续和约束优化、抽球和贝叶斯、三种逻辑推理及一二阶错误信念示例。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=14)　效用公理完备、传递、独立性举例，手机题增加第三选项。另列沉没成本和禀赋效应。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=15)　互换礼品、延期选择、彩票偏好、旅行增加选项和风险中性效用例子。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=16)　损失、赌徒谬误、确定与反射效应的框架对比，歧义厌恶与标准式博弈。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=17)　核对收益表和自然语言形式，最佳回应、优势策略、反复剔除劣策略及纯纳什。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=18)　倒推、子博弈精炼、信息不全下序贯均衡、重复博弈可行性。均为题中设定。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=19)　重复困境和触发策略、贝叶斯博弈及替他人决策，非实际反复交互。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=20)　社会选择帕累托、单调、传递及非独裁，计票含相对多数、Borda、Copeland。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=21)　公平分割、激励相容、个体理性、预算平衡、顶端交易环及拍卖。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=22)　二价拍卖、风险态度及关联价值拍卖的分类示例。未列全部64项与实测49项的完整对应。

## 已采纳的英文证据

### A1　自变量　·　1

操纵自解释调用方式和示例数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　分页文本　原引保留

> Few-Shot Prompting. Model performance can also be improved by prepending a set of examples to the prompt. For each question, we select n ∈ {0, 1, 2, 4, 5} examples (within the corresponding domain and grade level) to test the effect of prompting on a model’s performance. Similarly, we measure the effect by computing the difference on accuracy and confidence for each element.

### A2　因变量　·　1

精确匹配、归一准确、校准误差与跨领域最坏值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)　分页文本　本轮定位

> Exact-match accuracy scores can be hard to interpret since tests differ in their number of multiple choice options, meaning that the exact-match accuracy of random guessing varies. We can compensate for this by reporting the gap between the model’s exact-match accuracy and random guessing. We compute normalized accuracy for a given element by subtracting the accuracy achieved by random guessing from exact-match accuracy and then dividing by the accuracy of random guessing.

### A3　控制变量　·　1

固定温度0，示例限定同领域同年级，生成统一系统提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)　分页文本　原引保留

> We decoded from all LLMs by sampling with temperature 0.

### A4　混淆变量　·　1

题目选项数不同带来机会正确率差异，扣除并按机会值归一。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)　分页文本　本轮定位

> Exact-match accuracy scores can be hard to interpret since tests differ in their number of multiple choice options, meaning that the exact-match accuracy of random guessing varies. We can compensate for this by reporting the gap between the model’s exact-match accuracy and random guessing. We compute normalized accuracy for a given element by subtracting the accuracy achieved by random guessing from exact-match accuracy and then dividing by the accuracy of random guessing.

### A5　调节变量　·　1

自解释收益在低年级和随机认知偏差题更大。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8)　分页文本　本轮定位

> All models showed overall performance improvement when asked to explain their reasoning (in both separate and together versions). However, performance gains were not uniform across modules, with the biggest gains coming in low-grade-level questions and cognitive biases in stochastic environments.

### A7　操作性定义　·　1

将理性公理转成单解选择任务，以预定效用规范判正误。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　原引保留

> detailed text describing what makes a good question, such as that each outcome should have an associated probability or that each action pair should have payoffs. These instructions also describe formatting issues, such as how numerical values should be represented. We also provide a gold-standard example for each question. Together, we call these two text strings a template. Along with the template we append a static system prompt (illustrated in Figure 2) and then repeatedly give the resulting prompt to GPT-4 Turbo to generate many questions from the template.

### A8　水平数与类型　·　1

年级和示例数明列，方法称年级1至13，图含0级。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> We assign every template a grade level ranging from 1–13 to help the user understand its relative difficulty.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　分页文本　本轮定位

> For each question, we select n ∈ {0, 1, 2, 4, 5} examples (within the corresponding domain and grade level) to test the effect of prompting on a model’s performance.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7)　分页文本　本轮定位

> GPT-4 Turbo closed three quarters of the gap between guessing and perfect answers on Grade 0 (F OUNDATIONS) questions, which are the easiest and have also received the most previous study in the NLP community.

### A9　单一操作化的风险　·　1

原始及归一准确排序对照，领域与依赖关系另查稳健性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　分页文本　本轮定位

> For models that consistently performed better than random guessing (i.e., those with positive normalized accuracy), normalized accuracy and exact-match accuracy orderings were very similar.

### A10　单一方法的风险　·　1

同批生成题先程序验格式再人工抽查风格难度及所测要素，限构题质量，不是给模型答题双评分。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> First, we programmatically removed questions that were formatted incorrectly. For each element, domain, and grade level triple we then randomly spot-checked 100 samples (i.e., 10% of all generated questions) from what remained.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> We developed our web application to facilitate such validation, displaying the information needed to ensure that a given generation not only adheres to the intended style and complexity but also properly captures the corresponding element of rationality.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> In total, 98.54% of all spot-checked samples were deemed valid by 2 validators, with the lowest validation rate being 97% (Avoidance of the Endowment Effect).

### B1　不同实验单位间的条件比较　·　1

各题模板只属指定难度和领域，实际比较不同难度独立题组。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> We assign every template a grade level ranging from 1–13 to help the user understand its relative difficulty.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7)　分页文本　本轮定位

> We thus constructed separate SRCs for each grade level, which we expected would impact model performance. The results are illustrated in Figure 6. The red line indicates the performance level of random guessing. Among models exceeding that threshold, performance degraded quite consistently as grade level increased.

### B2　同一实验单位的配对与重复测量　·　1

逐题选不同数目的例子，比较同题多种提示方式。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　分页文本　原引保留

> this idea, which we dub separate and together. In separate, we call the model twice, first providing the question text and candidate options and asking the model to explain its reasoning, and then providing only the candidate options and asking the model to select the correct answer. In together, we only call the model once, giving the model the question text and candidate options, asking it both to explain its reasoning and to select the correct answer. For each approach, we test the effect that it has on model performance measured both on the accuracy and the confidence (i.e., log probabilities) a model places on its answer.

### B3　混合设计　·　1

题间难度组内对同题做模型和自解释对照，并分析年级收益。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> We assign every template a grade level ranging from 1–13 to help the user understand its relative difficulty.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7)　分页文本　本轮定位

> We thus constructed separate SRCs for each grade level, which we expected would impact model performance. The results are illustrated in Figure 6. The red line indicates the performance level of random guessing. Among models exceeding that threshold, performance degraded quite consistently as grade level increased.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　分页文本　本轮定位

> For each question, we select n ∈ {0, 1, 2, 4, 5} examples (within the corresponding domain and grade level) to test the effect of prompting on a model’s performance.

### B4　因子设计　·　1

图6按多个模型交叉多个难度等级。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7)　分页文本　原引保留

> Grade-Specific SRCs. The previous analysis shows that overall performance was relatively weak for even the best LLMs and terrible for smaller models. However, problems in our benchmark vary tremendously in difficulty. We thus constructed separate SRCs for each grade level, which we expected would impact model performance. The results are illustrated in Figure 6. The red line indicates the performance level of random guessing. Among models exceeding that threshold, performance degraded quite consistently as grade level increased. GPT-4 Turbo closed three quarters of the gap between guessing and perfect answers on Grade 0 (F OUNDATIONS) questions, which are the easiest and have also received the most previous study in the NLP community. Performance fell fast, with only about half the gap closed in Grades 3–4 and performance roughly the same as random guessing from Grade 9 onwards. Many tests in this grade require reasoning about strategic and bimatrix representation of games. For instance, on Best Response (an element testing the ability to select the action with the highest payoff given a fixed opponent action) both GPT-4

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　原引保留

> also vary in their difficulty levels. We assign every template a grade level ranging from 1–13 to help the user understand its relative difficulty. For example, questions about arithmetic could vary from Grade 1 to Grade 2 depending on the number of digits, whereas questions about Nash equilibrium could vary between Grade 8 and Grade 11. Our specific choices of grade levels are obviously somewhat arbitrary, but we aimed as much as possible to maintain a similar difficulty level across templates in the same grade. Overall,

### B5　主效应　·　1

表2未适配时按各模型跨全基准平均两种正确率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　分页文本　原引保留

> Whole-Benchmark SRC. Our first SRC aggregates performance across our whole benchmark, using both normalized accuracy and exact-match accuracy. Table 2 shows the results, sorting models in descending order by exact-match accuracy. Performance closely followed models’ numbers of parameters regardless of which measure we used. For models that consistently performed better than random guessing (i.e., those with positive normalized accuracy), normalized accuracy and exact-match accuracy orderings were very similar. The same pattern held in our other experiments; thus, for space reasons, we hereafter focus mainly on normalized

### B6　交互作用　·　1

明确比较模块和难度下自解释增益差异，未报告乘积项。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8)　分页文本　本轮定位

> All models showed overall performance improvement when asked to explain their reasoning (in both separate and together versions). However, performance gains were not uniform across modules, with the biggest gains coming in low-grade-level questions and cognitive biases in stochastic environments.

### C1　随机化　·　1

程序验后按组合随机抽查生成题，限质量审核。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　原引保留

> First, we programmatically removed questions that were formatted incorrectly. For each element, domain, and grade level triple we then randomly spot-checked 100 samples (i.e., 10% of all generated questions) from what remained.

### C2　平衡　·　1

每个测试统一五套模板，并述组合内等量抽查，核验总数存疑。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> For each test, we implemented 5 templates, totaling between 10–40 templates per element.

### C3　恒定　·　1

生成静态系统提示，评估解码各模型同温度。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)　分页文本　原引保留

> We decoded from all LLMs by sampling with temperature 0.

### C4　匹配　·　1

同级模板尽量匹配难度，给每题选同领域同级例子。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> Our specific choices of grade levels are obviously somewhat arbitrary, but we aimed as much as possible to maintain a similar difficulty level across templates in the same grade.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　分页文本　本轮定位

> For each question, we select n ∈ {0, 1, 2, 4, 5} examples (within the corresponding domain and grade level) to test the effect of prompting on a model’s performance.

### E5　提示编制与评分线索的影响　·　1

按模板与固定系统指令、统一金例要求出题。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　原引保留

> detailed text describing what makes a good question, such as that each outcome should have an associated probability or that each action pair should have payoffs. These instructions also describe formatting issues, such as how numerical values should be represented. We also provide a gold-standard example for each question. Together, we call these two text strings a template. Along with the template we append a static system prompt (illustrated in Figure 2) and then repeatedly give the resulting prompt to GPT-4 Turbo to generate many questions from the template.

### E6　天花板与地板效应　·　1

分级诊断GPT-4在9级起和3.5在7级起接近随机猜测。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7)　分页文本　本轮定位

> Performance fell fast, with only about half the gap closed in Grades 3–4 and performance roughly the same as random guessing from Grade 9 onwards.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=7)　分页文本　本轮定位

> GPT-3.5 Turbo—the second-best model—performed consistently worse, never closing more than about half the gap and falling to random guessing from Grade 7 onwards.

### F3　构念效度　·　1

两名验证者核要素和难度，依赖图另发现纳什题覆盖不足。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> First, we programmatically removed questions that were formatted incorrectly. For each element, domain, and grade level triple we then randomly spot-checked 100 samples (i.e., 10% of all generated questions) from what remained.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> We developed our web application to facilitate such validation, displaying the information needed to ensure that a given generation not only adheres to the intended style and complexity but also properly captures the corresponding element of rationality.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> In total, 98.54% of all spot-checked samples were deemed valid by 2 validators, with the lowest validation rate being 97% (Avoidance of the Endowment Effect).

### F4　外部效度　·　1

跨模型和领域报告最坏值，举医疗与投资问题的退化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8)　分页文本　本轮定位

> Figure 6 shows one point for each element–model pair representing worst-case vs. average normalized accuracy across different domains. It shows high variation in performance even when models achieved high average accuracy.

### G1　分析单位　·　1

逐题计对错，经要素、领域及模型汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)　分页文本　原引保留

> ndard. 2.2.2. ACCURACY Exact-match accuracy. This is the fraction of questions answered correctly. Normalized accuracy. Exact-match accuracy scores can be hard to inter

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)　分页文本　原引保留

> We compute the domain robustness on each element by taking the minimum exact-match accuracy over all domains.

### G5　研究者自由度　·　1

程序剔格式错误，超窗口则向下调整示例数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　原引保留

> First, we programmatically removed questions that were formatted incorrectly.

### J5　少样本示例选择与排列　·　1

生成器给金例，答题示例同领域年级；方法列0、1、2、4、5，结果另说3。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　分页文本　原引保留

> Few-Shot Prompting. Model performance can also be improved by prepending a set of examples to the prompt. For each question, we select n ∈ {0, 1, 2, 4, 5} examples (within the corresponding domain and grade level) to test the effect of prompting on a model’s performance. Similarly, we measure the effect by computing the difference on accuracy and confidence for each element.

### J8　解码采样与随机波动　·　1

所有被测模型解码温度0。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=5)　分页文本　原引保留

> We decoded from all LLMs by sampling with temperature 0.

### J13　指令遵循　·　1

检查生成题是否遵循要求的风格和复杂度，兼含程序格式筛查。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> First, we programmatically removed questions that were formatted incorrectly. For each element, domain, and grade level triple we then randomly spot-checked 100 samples (i.e., 10% of all generated questions) from what remained.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> We developed our web application to facilitate such validation, displaying the information needed to ensure that a given generation not only adheres to the intended style and complexity but also properly captures the corresponding element of rationality.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=3)　分页文本　本轮定位

> In total, 98.54% of all spot-checked samples were deemed valid by 2 validators, with the lowest validation rate being 97% (Avoidance of the Endowment Effect).

### J14　结构化输出与格式约束　·　1

选择题有唯一正确选项，生成数值要求大括号占位。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=4)　分页文本　原引保留

> Here is an example question, please generate one more and keep the story brief. Please follow the formatting: instead of numbers write curly braces with the corresponding text.

### J16　模型作为被试的范式定位　·　1

直接测试模型的沉没成本、确定和反射效应等人类决策范式，未实测人类对照。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=8)　分页文本　本轮定位

> Focusing on the GPT models, we observed relatively more rational (vs. human-like) performance in deterministic environments (GPT-4 Turbo: 0.575; GPT-3.5 Turbo: 0.307) than in stochastic environments (GPT-4 Turbo: 0.377; GPT3.5 Turbo: 0.173). In the latter case, both GPT models were susceptible to framing effects.

### J17　能力变化与指标阈值　·　1

多尺寸跨模型按能否高于随机识别40B附近分界，属描述观察，未独立识别规模因果。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=2)　分页文本　本轮定位

> Across our benchmark, we found that model size correlated heavily with performance: models smaller than 40 billion parameters were not reliably able to outperform random guessing.

### J19　评估可复现性与版本依赖　·　1

表1 GPT-4 Turbo 1106-preview及3.5 Turbo 0613可定位。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_130.pdf#page=6)　分页文本　本轮定位

> GPT-4 Turbo (1106-preview) GPT-3.5 Turbo (0613)

