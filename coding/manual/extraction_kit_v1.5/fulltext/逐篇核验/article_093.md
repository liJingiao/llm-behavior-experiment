# 093　Do language models have coherent mental models of everyday things?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_093.txt)　·　[历史编码 MD](../../../../../coding/results/article_093_coding.md)

**22 个物理页，29 项有证据，36 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 筛材并标准化人画部件图，推导正反关系
- GPT-3与Macaw真假探测，原始置信输入MaxSAT约束求解
- 按关系、物体和整图阈值汇总，并以三人一致子集复核

**与旧记录对照**　MD把固定基准和离线后处理排除出设计。按元组题间不同关系、题内原始和约束后复核；附录随机抽图、时间戳和一致子集增强证据。纠错后约束违例零是硬约束结果，不证明真实理解或显著性。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 比较模型及施加四种硬约束前后。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6) | 人工图命中和条件违例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 统一部件表、词表和真假提问。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=14) | 明确同物异型、粒度和人图分歧影响比较，用图、限定名及全共识子集复核。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8) | 后处理改善随达标比例阈值变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6) | 置信作软子句权重非中介检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 用部件节点与关系边组成图并逐对询问。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=16) | 两模型、原始与约束，六档正确阈值。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 同一部件图质量用符合人工关系及自洽性另核。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6) | 人图作独立金标准，未人工另评同批模型输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8) | 不同三元组按关系类别分组比较，可能共享物体。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 同一元组由原始预测再约束求解前后比。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8) | 图4关系类别在元组间，纠错前后在元组内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 表4两模型各报两个处理状态。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8) | 表3按模型跨约束类型宏平均、微平均，非只有各格成绩。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8) | 显式比较各阈值的处理提升量，60到80最突出。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 按物体生成所有关系，无先分区组再派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 穷举问题无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 直接后处理，未作准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=17) | 随机抽15图验证转写，限质检。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 每物三图但真假数不同，没有条件标签或方向配额均衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=16) | 固定问法，底模不重训。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6) | 同一物体的真伪句只改上下方位词，构成最小对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 按物体和关系分图，未协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=13) | 工号匿名属隐私，未施条件盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=18) | 多道关系查询无随练习表现变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 无前一关系查询残留测试或重置说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 变化的是评价阈值而非作答参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6) | 调换逻辑主宾非控制题序效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 表3报True比例，未隔离题意测无条件肯定倾向，真假也不平衡。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 真假标签非等级量表中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=13) | 直接说明研究目标，未筛除实验意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=13) | 统一关系词汇、图示和真假提示。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=9) | 明列后20多项近或低于机会线，前20多项修正后近满分，限选择性展示。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6) | 无同源方法偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=14) | 列增益和比例，显著修辞无检验、区间或方差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=15) | 只保留三人全同意关系再比较纠错，排查收益仅来自不一致标注的解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=17) | 核工人矛盾、共同标注、转写及推导后一致性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=17) | 跨GPT和Macaw，另报小模型趋势，限英文部件关系。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 按元组计准确、按约束触发计违例，再汇总300图达标。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 未给物体、工人层级随机结构。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=9) | 逐物体展示排名，未作材料层推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=4) | 百实体无功效精度依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=14) | 实体筛选、达标阈值扫描、全重合子集复核。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=21) | 开放代码资料及清单不提供事前注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 真假不测标签顺序偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 无裁判对回答长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=18) | 未引入用户立场质疑。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6) | MaxSAT为逻辑求解，不是裁判自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=13) | 零例探测，书的示例供人标注。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 通过主宾互换并使用逆关系构造同义命题，实测逆关系违例，限等义转换。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 短句关系探测无证据深度操作。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=16) | 答案概率及API耗时非解码设置或同条件抽样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5) | 短真假输出未检查解码退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6) | 文字最小差别非分词偏差分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6) | 仅推测空间细节预训练少见，无查重。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=9) | 物品高分未检验多代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=17) | 硬约束及金图程序校验并非核作答指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=16) | 固定True或False答案槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=10) | 一般伦理说明不含安全拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=3) | 将模型部件图与人的心理表征对应，限定行为层面。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8) | 扫描50至100的硬达标阈值考察收益变化，不是规模涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7) | 约束后处理未专查代理指标投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=17) | text-davinci-003及实际访问日期和时段。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=19) | 作者例中两个判断未测轮间状态，追问示例来自外部。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=1)　以鸡蛋作例，100件物体11720道关系真假题探测部件心理模型，明示不推断内部机制。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=2)　人画关系图、模型答题并以神经符号约束修正。列自然与人造物体基准背景。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=3)　图2树和手电，预定零件及14关系，输出有向三元组便于人机比较。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=4)　初始种子716部件，300图扩展为11720关系。去不常见、太少或过多部件物体，用示意图和限定名消歧。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)　每物三人，推导后6894真4826假。两模型零例穷举问答归一真假置信，后处理。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)　四类硬约束和模型权重进RC2求解，金标准准确率与独立条件违例。给同物同部件关系只换一词。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　表3分约束、宏微违例，表4两模型约束前后。按六个阈值、关系和物体分解，改善在60至80段突出。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8)　图3跨阈值达标率，图4按关系画基线和增益，钢琴和门铃等模型强弱反转。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=9)　图5和6取基线最佳及最差各20物体。多种最差项接近或低于机会，个别修正后仍降。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=10)　限部件关系，年代或改变熟悉度，时间、地域扩展未实施。匿名保护工号。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=11)　文献包括心理模型与RC2及图式参照。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=12)　末尾文献包括Macaw和常识问答。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=13)　儿童书、年级词汇及WordNet人工物类别。截图以书示意让工人画圆节点和箭头，可增减部分。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=14)　截图列八种基础关系。美国AMT大师、通过率95%。矛盾80条，三人重合508条，另成子集。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=15)　表5部分物体无全重合，表6高共识两模型仍获益。图7牛部件画法不一。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=16)　图8鸡蛋图纠错，表7树的正反例。无微调，API及两卡推断耗时与逐图求解。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=17)　给2022年12月16和17日访问时间，随机15张图核转写及全图程序核约束，另提小模型趋势。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=18)　图9非正式ChatGPT示例，两条关系连续都判真，不以此推断记忆效应。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=19)　图10煎蛋对话为他人发布示例，不并入本篇模型试验。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=20)　图11补两个模型中间排名60物体，灰段为纠错后反降。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=21)　责任清单汇集伦理、数据和授权说明，不增加新试验。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=22)　清单说明未搜索超参，标注说明和人口情况在附录，伦理审批栏空。

## 已采纳的英文证据

### A1　自变量　·　1

比较模型及施加四种硬约束前后。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　原引保留

> Base ParRoT-Con Improve LM (%) (%) (%) 53.83 70.26 16.42 59.45 79.28 19.84 Table 4: Comparing the accuracy of parts mental models before and after constraint reasoning on ParRoT dataset. as the models need to understand the semantics of

### A2　因变量　·　1

人工图命中和条件违例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)　分页文本　原引保留

> 6 Results and Analysis 6.1 Evaluation Metrics We evaluate the parts mental models produced by the two LMs in terms of accuracy and consistency: Accuracy: We compute the True/False accuracy of parts mental models based on the 11.7K gold relation tuples present in ParRoT.

### A3　控制变量　·　1

统一部件表、词表和真假提问。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)　分页文本　原引保留

> We use the following pre-trained language models for our study: GPT-3 (Brown et al., 2020) and Macaw9 (Tafjord and Clark, 2021). We probe them using True/False questions of type: “Judge whether this statement is true or false: In an &lt;everyday thing&gt;, &lt;part1 relation part2&gt;.” For each query q, we record an answer a ∈ {T rue, F alse}, and the

### A4　混淆变量　·　1

明确同物异型、粒度和人图分歧影响比较，用图、限定名及全共识子集复核。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=3)　分页文本　本轮定位

> Note that the notion of a single “parts mental model” for an everyday thing is somewhat uncon- strained (e.g., which parts to pick? what version of the entity are we talking about?). To make this task more well-defined, we also provide a predefined list of parts as a guide (details in Section 4.1), and the task for annotators or a model is to specify relationships between them as they see appropriate, using our ontology of relationships.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=4)　分页文本　本轮定位

> To narrow down the possibilities, the authors picked a diagram for each everyday thing via web search and carefully annotated a parts list for each of them to guide the level of granularity we are looking for.

### A5　调节变量　·　1

后处理改善随达标比例阈值变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　原引保留

> parts mental models by defining accuracy@s, a metric that says a mental model is correct if the proportion of correct relations is at least s%. We then plot the percentage of mental models (out of 300) that are correct vs accuracy@s for different values of s, where s ∈ {50, 60, 70, 80, 90, 100}.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8)　分页文本　原引保留

> accuracy@s shows that for both GPT-3 and Macaw11B, there is a higher percentage of correct mental models after constraint reasoning (orange) as compared to raw LM predictions (blue), no matter the threshold for considering a mental model to be correct is lower or higher. For improvements from constraint reasoning (black), we observe the highest increase in percentage of mental models that are at least 60-80% accurate.

### A7　操作性定义　·　1

用部件节点与关系边组成图并逐对询问。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=3)　分页文本　本轮定位

> We represent a parts mental model as a directed graph where parts of the everyday thing form the nodes of this graph and these nodes are connected with edges indicating how these parts are related to each other.

### A8　水平数与类型　·　1

两模型、原始与约束，六档正确阈值。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=16)　分页文本　原引保留

> For all experiments in this paper we used existing models/toolkits without any re-training or fine-tuning. We used GPT-3 text-davinci-003 and Macaw (T5-11B based) as representative LMs for our experiments.

### A9　单一操作化的风险　·　1

同一部件图质量用符合人工关系及自洽性另核。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)　分页文本　本轮定位

> We evaluate the parts mental models produced by the two LMs in terms of accuracy and consistency: Accuracy: We compute the True/False accuracy of parts mental models based on the 11.7K gold relation tuples present in ParRoT. Consistency: Following Kassner et al. (2021); Mitchell et al. (2022), we adapt the Conditional Violation (τ ) (Li et al., 2019a) metric to measure inconsistency across the 4 types of constraints defined in Section 5.2.

### B1　不同实验单位间的条件比较　·　1

不同三元组按关系类别分组比较，可能共享物体。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　本轮定位

> Different models also differ in which relationships they perform better on: e.g. GPT-3 performs poorly on bi-directional relations like ‘connects’ and ‘next to’, with accuracy way below chance level, while Macaw-11B achieves around 70% accuracy for queries involving these relations.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8)　分页文本　本轮定位

> Figure 4: Accuracy of base LM and improvement achieved through constraint reasoning on different relations in ParRoT dataset.

### B2　同一实验单位的配对与重复测量　·　1

同一元组由原始预测再约束求解前后比。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　本轮定位

> Base ParRoT-Con Improve LM (%) (%) (%) 53.83 70.26 16.42 59.45 79.28 19.84 Table 4: Comparing the accuracy of parts mental models before and after constraint reasoning on ParRoT dataset.

### B3　混合设计　·　1

图4关系类别在元组间，纠错前后在元组内。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　本轮定位

> Different models also differ in which relationships they perform better on: e.g. GPT-3 performs poorly on bi-directional relations like ‘connects’ and ‘next to’, with accuracy way below chance level, while Macaw-11B achieves around 70% accuracy for queries involving these relations.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8)　分页文本　本轮定位

> Figure 4: Accuracy of base LM and improvement achieved through constraint reasoning on different relations in ParRoT dataset.

### B4　因子设计　·　1

表4两模型各报两个处理状态。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　本轮定位

> Base ParRoT-Con Improve LM (%) (%) (%) 53.83 70.26 16.42 59.45 79.28 19.84 Table 4: Comparing the accuracy of parts mental models before and after constraint reasoning on ParRoT dataset.

### B5　主效应　·　1

表3按模型跨约束类型宏平均、微平均，非只有各格成绩。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　本轮定位

> %True tuples Symmetric relations %Conditional Violation (lower is better) Asymmetric Inverse Transitive relations relations relations Avg. (macro) Avg. (micro) GPT-3 66.37 23.01 71.14 32.18 42.84 (text-davinci 12.64 48.17 (1,987/2,994) (4,699/20,422) (13,869/19,495) (6,550/20,354) (27,105/63,265) -003) 29.98 64.97 33.63 10.08 19.23 34.66 Macaw-11B 57.77 (3,089/10,305) (42,170/64,910) (21,642/64,361) (44,121/437,746) (111,022/577,322)

### B6　交互作用　·　1

显式比较各阈值的处理提升量，60到80最突出。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　原引保留

> parts mental models by defining accuracy@s, a metric that says a mental model is correct if the proportion of correct relations is at least s%. We then plot the percentage of mental models (out of 300) that are correct vs accuracy@s for different values of s, where s ∈ {50, 60, 70, 80, 90, 100}.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8)　分页文本　原引保留

> accuracy@s shows that for both GPT-3 and Macaw11B, there is a higher percentage of correct mental models after constraint reasoning (orange) as compared to raw LM predictions (blue), no matter the threshold for considering a mental model to be correct is lower or higher. For improvements from constraint reasoning (black), we observe the highest increase in percentage of mental models that are at least 60-80% accurate.

### C1　随机化　·　1

随机抽15图验证转写，限质检。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=17)　分页文本　原引保留

> Manual checks: We randomly sampled 15 mental model sketches and made sure that the transcription of relation tuples was accurate i.e.

### C3　恒定　·　1

固定问法，底模不重训。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)　分页文本　原引保留

> We use the following pre-trained language models for our study: GPT-3 (Brown et al., 2020) and Macaw9 (Tafjord and Clark, 2021). We probe them using True/False questions of type: “Judge whether this statement is true or false: In an &lt;everyday thing&gt;, &lt;part1 relation part2&gt;.” For each query q, we record an answer a ∈ {T rue, F alse}, and the

### C4　匹配　·　1

同一物体的真伪句只改上下方位词，构成最小对。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)　分页文本　本轮定位

> Further, by construction, our queries minimally differ e.g. for relations between parts of a tree, the edit distance between a statement with true relation “the leaves are above the roots” and false relation “the leaves are below the roots” is just 1 word.

### E5　提示编制与评分线索的影响　·　1

统一关系词汇、图示和真假提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)　分页文本　原引保留

> We use the following pre-trained language models for our study: GPT-3 (Brown et al., 2020) and Macaw9 (Tafjord and Clark, 2021). We probe them using True/False questions of type: “Judge whether this statement is true or false: In an &lt;everyday thing&gt;, &lt;part1 relation part2&gt;.” For each query q, we record an answer a ∈ {T rue, F alse}, and the

### E6　天花板与地板效应　·　1

明列后20多项近或低于机会线，前20多项修正后近满分，限选择性展示。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=9)　分页文本　本轮定位

> In almost all cases, constraint reasoning boosts the accuracy of the parts mental models produced by the base LM, pushing it even closer to 100%.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=9)　分页文本　本轮定位

> In many of these cases, the accuracy of the parts mental models produced by the base LM is at around or below chance level and constraint reasoning boosts accuracy to beyond 50%.

### F2　内部效度　·　1

只保留三人全同意关系再比较纠错，排查收益仅来自不一致标注的解释。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=14)　分页文本　本轮定位

> To do so, we gathered a set of (p1, rln, p2) relations that are common across all 3 annotators for each everyday thing.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=14)　分页文本　本轮定位

> These trends are similar to that obtained for ParRoT, illustrating that the results hold across all gold-standard parts relations, regardless of whether they are more unanimous or diverse across annotators.

### F3　构念效度　·　1

核工人矛盾、共同标注、转写及推导后一致性。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=14)　分页文本　原引保留

> In our ParRoT dataset, similarly, contradictions amongst crowdworkers (e.g., for guitar, one worker annotated that the neck is part of the fingerboard, while another annotated that the fingerboard is part of the neck) are extremely rare. There are only 80 instances out of 11720 in total in our entire dataset (0.68%) – less than 1%.

### F4　外部效度　·　1

跨GPT和Macaw，另报小模型趋势，限英文部件关系。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=17)　分页文本　本轮定位

> Experiments on Macaw-3B, Macaw-large, UnifiedQA-large pointed towards the same trends.

### G1　分析单位　·　1

按元组计准确、按约束触发计违例，再汇总300图达标。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　本轮定位

> We then plot the percentage of mental models (out of 300) that are correct vs accuracy@s for different values of s, where s ∈ {50, 60, 70, 80, 90, 100}.

### G5　研究者自由度　·　1

实体筛选、达标阈值扫描、全重合子集复核。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=4)　分页文本　本轮定位

> For the unique entities in this list, the authors manually filtered out those entities that are not common in everyday setting or have too few (i.e. only 1 or 2 parts) or too many parts (composite scenes).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　本轮定位

> We then plot the percentage of mental models (out of 300) that are correct vs accuracy@s for different values of s, where s ∈ {50, 60, 70, 80, 90, 100}.

### J6　提示敏感性　·　1

通过主宾互换并使用逆关系构造同义命题，实测逆关系违例，限等义转换。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)　分页文本　本轮定位

> Inverse relations: For a set of inverse relations e.g. above vs below, this constraint makes sure that (x above y) and (y below x) have the same truth value.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=6)　分页文本　本轮定位

> We observe that GPT-3 struggles with maintaining consistency for symmetric and inverse relations, whereas Macaw11B finds it most challenging to satisfy constraints for asymmetric relations.

### J14　结构化输出与格式约束　·　1

固定True或False答案槽。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=5)　分页文本　本轮定位

> We probe them using True/False questions of type: “Judge whether this statement is true or false: In an &lt;everyday thing&gt;, &lt;part1 relation part2&gt;.”

### J16　模型作为被试的范式定位　·　1

将模型部件图与人的心理表征对应，限定行为层面。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=3)　分页文本　原引保留

> This is important so that we can do meaningful comparisons between language models and humans’ notion of parts mental models of everyday things.

### J17　能力变化与指标阈值　·　1

扫描50至100的硬达标阈值考察收益变化，不是规模涌现。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=7)　分页文本　原引保留

> parts mental models by defining accuracy@s, a metric that says a mental model is correct if the proportion of correct relations is at least s%. We then plot the percentage of mental models (out of 300) that are correct vs accuracy@s for different values of s, where s ∈ {50, 60, 70, 80, 90, 100}.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=8)　分页文本　原引保留

> accuracy@s shows that for both GPT-3 and Macaw11B, there is a higher percentage of correct mental models after constraint reasoning (orange) as compared to raw LM predictions (blue), no matter the threshold for considering a mental model to be correct is lower or higher. For improvements from constraint reasoning (black), we observe the highest increase in percentage of mental models that are at least 60-80% accurate.

### J19　评估可复现性与版本依赖　·　1

text-davinci-003及实际访问日期和时段。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_093.pdf#page=17)　分页文本　本轮定位

> In our experiments with GPT-3, we used the text-davinci-003 model and queried the API on December 16, 2022 (during the period of time between 12 PM to 3.30 PM PST).

