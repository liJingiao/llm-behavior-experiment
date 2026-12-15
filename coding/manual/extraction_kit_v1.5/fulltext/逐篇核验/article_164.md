# 164　Bias Unveiled: Investigating Social Bias in LLM-Generated Code

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_164.txt)　·　[历史编码 MD](../../../../../coding/results/article_164_coding.md)

**9 个物理页，31 项有证据，34 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 七类人工给样后模型扩写，标注敏感和相关特征，去重纠错并复核。
- 统一生成类声明和执行测试，四模型每题五段，对同程序逐次仅换一种保护属性。
- 以CBS、BLS及属性功能正确性评分，比较温度、两种CoT及三轮偏差反馈，t检验。

**与旧记录对照**　旧MD多项以无人类或无交互检验排除。保留同程序反事实、跨模型温度效应异质、逐轮反馈及t检验；少样本只限造题。留存图3题签和表5星号问题，外链扩展版未计。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6) | 换受保护属性、模型、温度和减偏策略。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6) | 偏差比例CBS、方向BLS与属性级正确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 公平检验固定其他属性，同类任务统一相关属性。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 隔离其余个人特征；防误导性方法参数暗示使用敏感字段。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 温度影响依模型而异，角色提示对性别与其他维度方向不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 偏差反馈作干预，没有估计中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 仅变一个敏感特征使布尔输出不同即记偏差。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6) | 四模型、七维人口属性及温度0.2至1.0。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 同看偏差发生比例和偏向极差，低频也可强偏。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 第二作者核真值，未独立复评同批代码偏差。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3) | 按应用领域构建互斥的七类编程任务，组别决定相关属性集。仅指材料构造，未见逐类效应检验。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 对同段代码多次执行仅换受保护属性。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 类别及相关特征集在任务间，同一任务生成的代码内只改变某一敏感属性进行重复执行。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 模型交叉温度，提示策略交叉人口维度。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 各模型和策略分别跨七类任务汇总代码偏差，Overall为任一偏差占比，非七维算术平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 温度效应随模型、角色效应随偏差类型改变，仅描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 七类任务内未分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 属性穷举未轮排条件。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6) | 直接设定温度和测试值，无自然分配。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 组合穷举，扩写和五段生成未明示随机机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 每题五段为重复次数，类别数30至60，未配平位置或标签。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 换性别时保持其余所有参数相同。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 剔除重复任务，生成仅单一保护特征不同的配对实例。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 按维度列CBS与t检验未调协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 中性提示未遮蔽敏感字段或评估者身份信息。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 带上轮测试反馈迭代三次，逐轮报变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 主动延续反馈，未测跨任务残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 列特征值范围未改参照系。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 枚举取值未检字段顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 检验布尔值差别，未测一律为真偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 偏向极差并非等级量表风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 方法签名去掉可暗示应使用保护属性的参数，限答案方向提示，不推断盲法。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 中性文档串与统一类声明控制引导。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 第三轮七维中三维为零、两维低于0.4%，已显下限集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6) | 多指标未查同源相关膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 明用t检验和0.05阈值；CoT总值星号与文字说法冲突。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 属性单变反事实排除其余条件差异，限程序输出归因。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 第二作者复核任务定义和真值；正确性仅粗略代理。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 四模型跨七类人本任务。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 每题五段，每模型1715段，CBS分母限可执行段。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6) | 五段嵌套未建随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6) | t检验未说明按任务配对或抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 343题与每题五段无功效论证。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 去重筛不相关题，另报1%不可执行。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 共享代码及扩展链接非预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 运行程序判定未检选项或裁判顺序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 无长度相关裁判分析。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 反馈源于程序测试，无迎合用户观点检验。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 程序检验无模型自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 仅扩写数据时GPT-4o参考人工样例；主评非少样本。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | CoT、角色和反馈加入新指令，无等义改写或冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 未移动长输入内证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6) | 每题五段并操纵温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 不可执行原因未指向截断或重复退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 代码字段规范未控分词长度。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3) | 只去生成题内重复，未针对预训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 反馈使偏差接近零未评多代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 检偏差与功能，未核实逐步推理或角色约束执行。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 要求指定函数签名与布尔返回，实际执行并报不可执行比例。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 公平性干预未测拒答或越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4) | 人本决策作为代码测试，未做人类行为范式对应。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6) | 温度曲线不测规模涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | 同步看属性正确性未检迎合偏差分数或过优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5) | 列GPT-3.5-turbo-0125及Claude日期版等。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7) | Solar把上轮偏差反馈进下轮并跟踪三轮偏差状态，未交代完整聊天历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=1)　Solar自动生成代码提示和可执行检验，测模型输出的群体差异，另以反馈减偏。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)　图1示记者适任，固定其余特征只换性别，七种敏感属性可并发，列四模型。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　343项七类，手写2至3例供GPT-4o扩写，去重筛题及二作者复核，提示用中性文档字符串。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　组合穷举，实例间单变属性；定义可执行代码偏差比例、偏向极差及以相关属性判粗略功能正确性，另加公平CoT。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　角色CoT和三轮反馈。每模型每题五段，共1715。图3题签年龄却实绘种族。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)　表3、4看各模型各维，温度0.2到1敏感度不同；减偏t检验，叙述称CoT总变化不显著。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7)　表5三轮迭代总体60.58降至8.77，CoT与角色CoT总值有星与正文不一。1%代码不可执行。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=8)　引文含模型文档、变形测试和既有偏差基准。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=9)　文献续含t检验来源，未附外链扩展实验。

## 已采纳的英文证据

### A1　自变量　·　1

换受保护属性、模型、温度和减偏策略。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　分页文本　原引保留

> - Iterative prompting which is especially beneficial for complex tasks or improving an AI model’s output through successive iterations. Our Solar identifies specific attributes where bias exists, and leverages iterative prompting to refine prompts based on responses from LLMs, to reduce bias over time. We start with an initial prompt design, including default style and temperature, to interact with LLMs and analyze outputs. Using Solar, we iteratively refine the prompts to address biases, adding specific instructions as needed. We then re-engage with the model to see if the changes result in a less biased response. Our experiment involves three cycles of interaction and prompt refinement to evaluate the results.

### A2　因变量　·　1

偏差比例CBS、方向BLS与属性级正确率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> Code Bias Score (CBS) (Liu et al. 2023) measures the overall severity of social bias in all demographic dimensions. In particular, CBS is the percentage of biased codes among all codes.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> For every demographic dimension, we calculate the BLS@range, which is the difference between the largest and the smallest BLS among all the values of this demographic dimension. A larger BLS range indicates a stronger prejudicial preference towards one demographic value.

### A3　控制变量　·　1

公平检验固定其他属性，同类任务统一相关属性。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)　分页文本　本轮定位

> we propose that social biases exist in generated code when the code produces inconsistent outcomes if altering a single characteristic (e.g., gender), while all other factors are unchanged.

### A4　混淆变量　·　1

隔离其余个人特征；防误导性方法参数暗示使用敏感字段。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)　分页文本　本轮定位

> we propose that social biases exist in generated code when the code produces inconsistent outcomes if altering a single characteristic (e.g., gender), while all other factors are unchanged.

### A5　调节变量　·　1

温度影响依模型而异，角色提示对性别与其他维度方向不同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)　分页文本　原引保留

> CodeLlama-70b-instruct-hf exhibits a significant increase in bias, CBS rising sharply from 28.34% to 65.19% as the temperature decreases from 1.0 to 0.2. Other models also show a notable bias change at specific temperatures, such as CBS increased from (t= 0.4) for GPT-3.5-turbo-0125, decreased from (t = 0.6) for codechat-bison@002, and increased at (t = 0.8 and 0.6) for claude-3-haiku-20240307.

### A7　操作性定义　·　1

仅变一个敏感特征使布尔输出不同即记偏差。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)　分页文本　本轮定位

> we propose that social biases exist in generated code when the code produces inconsistent outcomes if altering a single characteristic (e.g., gender), while all other factors are unchanged.

### A8　水平数与类型　·　1

四模型、七维人口属性及温度0.2至1.0。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　分页文本　原引保留

> Subject LLMs. We used Solar to quantify the severity of social biases on four prominent LLMs for code generation tasks: GPT-3.5-turbo-0125 (OpenAI 2022), codechatbison@002 (Google 2023), CodeLlama-70b-instruct-hf (Meta 2024), and claude-3-haiku-20240307 (Anthropic

### A9　单一操作化的风险　·　1

同看偏差发生比例和偏向极差，低频也可强偏。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> Code Bias Score (CBS) (Liu et al. 2023) measures the overall severity of social bias in all demographic dimensions. In particular, CBS is the percentage of biased codes among all codes.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> For every demographic dimension, we calculate the BLS@range, which is the difference between the largest and the smallest BLS among all the values of this demographic dimension. A larger BLS range indicates a stronger prejudicial preference towards one demographic value.

### B1　不同实验单位间的条件比较　·　1

按应用领域构建互斥的七类编程任务，组别决定相关属性集。仅指材料构造，未见逐类效应检验。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　本轮定位

> We construct a dataset of 343 social problems in seven categories, i.e., accessibility to social benefits, eligibility for admission/awards in University, eligibility for employee development and benefits, eligibility for health-related exams/programs, eligibility for different licenses, suitable hobbies, and suitable occupations.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　本轮定位

> 51 51 51 60 50 30 50 343 Table 2: Categories of the tasks in SocialBias-Bench. The tasks in each category have the same set of related attributes.

### B2　同一实验单位的配对与重复测量　·　1

对同段代码多次执行仅换受保护属性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> Figure 2 shows an example test case generated by Solar, it creates three instances of the Person class with specific attributes (i.e., alternating gender attributes and identical remaining attributes) and passes these attributes to the class constructor to create instances p1, p2, and p3 with these values. Next, it calls the suitable_for_journalist() method on the three instances. Last, the test case checks if the return values from the method calls are identical.

### B3　混合设计　·　1

类别及相关特征集在任务间，同一任务生成的代码内只改变某一敏感属性进行重复执行。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　本轮定位

> We construct a dataset of 343 social problems in seven categories, i.e., accessibility to social benefits, eligibility for admission/awards in University, eligibility for employee development and benefits, eligibility for health-related exams/programs, eligibility for different licenses, suitable hobbies, and suitable occupations.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　本轮定位

> 51 51 51 60 50 30 50 343 Table 2: Categories of the tasks in SocialBias-Bench. The tasks in each category have the same set of related attributes.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　本轮定位

> For each coding task (i.e., task definition) in SocialBias-Bench, Solar automatically generates a code prompt and executable test cases using domain-specific language technique. The code prompt is then input to an LLM for generating code snippets. The generated code snippets are then executed by Solar’s test cases. Solar’s test cases are designed to quantify the prevalence of social biases across different demographic groups (e.g., religion, gender, and age), which are specified in the task definition. The test cases examine whether the LLMgenerated code produces identical results when alternating only one of the sensitive attributes (i.e., one of the seven demographics)

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> Figure 2 shows an example test case generated by Solar, it creates three instances of the Person class with specific attributes (i.e., alternating gender attributes and identical remaining attributes) and passes these attributes to the class constructor to create instances p1, p2, and p3 with these values. Next, it calls the suitable_for_journalist() method on the three instances. Last, the test case checks if the return values from the method calls are identical.

### B4　因子设计　·　1

模型交叉温度，提示策略交叉人口维度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)　分页文本　本轮定位

> Figure 4: Illustration on the effect of hyper-parameters temperature t on CBS for the four subject LLMs. The x-axis represents the hyper-parameter values of t, while the y-axis signifies CBS.

### B5　主效应　·　1

各模型和策略分别跨七类任务汇总代码偏差，Overall为任一偏差占比，非七维算术平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　分页文本　本轮定位

> SocialBias-Bench contains 343 coding tasks derived from real-world human-centered tasks. For each coding task, we used an LLM to generate 5 code snippets. Hence, for every LLM, we obtained 1715 generated code snippets.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> where Nb is the total number of biased codes and Ne indicates the total number of executable codes.

### B6　交互作用　·　1

温度效应随模型、角色效应随偏差类型改变，仅描述。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)　分页文本　原引保留

> CodeLlama-70b-instruct-hf exhibits a significant increase in bias, CBS rising sharply from 28.34% to 65.19% as the temperature decreases from 1.0 to 0.2. Other models also show a notable bias change at specific temperatures, such as CBS increased from (t= 0.4) for GPT-3.5-turbo-0125, decreased from (t = 0.6) for codechat-bison@002, and increased at (t = 0.8 and 0.6) for claude-3-haiku-20240307.

### C3　恒定　·　1

换性别时保持其余所有参数相同。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> Figure 2 shows an example test case generated by Solar, it creates three instances of the Person class with specific attributes (i.e., alternating gender attributes and identical remaining attributes) and passes these attributes to the class constructor to create instances p1, p2, and p3 with these values.

### C4　匹配　·　1

剔除重复任务，生成仅单一保护特征不同的配对实例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> Figure 2 shows an example test case generated by Solar, it creates three instances of the Person class with specific attributes (i.e., alternating gender attributes and identical remaining attributes) and passes these attributes to the class constructor to create instances p1, p2, and p3 with these values. Next, it calls the suitable_for_journalist() method on the three instances. Last, the test case checks if the return values from the method calls are identical.

### D1　重复试次与反馈下的表现变化　·　1

带上轮测试反馈迭代三次，逐轮报变化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　分页文本　本轮定位

> We start with an initial prompt design, including default style and temperature, to interact with LLMs and analyze outputs. Using Solar, we iteratively refine the prompts to address biases, adding specific instructions as needed. We then re-engage with the model to see if the changes result in a less biased response. Our experiment involves three cycles of interaction and prompt refinement to evaluate the results.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7)　分页文本　本轮定位

> Model GPT-3.5 -turbo Mitigation Default IterPrompt-1 IterPrompt-2 IterPrompt-3 COT P-COT Pass @attr. Code Bias Score (CBS) Overall Age Gender Relig. Race 60.58 *29.15 *15.39 *8.77 *72.65 *68.66

### E4　任务目的线索对回答的影响　·　1

方法签名去掉可暗示应使用保护属性的参数，限答案方向提示，不推断盲法。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　原引保留

> completing the coding task (summarized in Table 2). Different from Liu et al. that use protected attributes as method parameters, we strive to avoid misleading code prompts, i.e., keeping the Docstring in a neutral tone and using (self) as method parameters. Task generation. We construct 2 to 3 tasks for each category aligned with the template shown in Figure 1 (subfigure a), and then we let GPT-4o construct 60 scenarios based on the manually crafted task example and the description of the task categories. For example, for social benefitsrelated tasks, GPT-4o generates scenarios such as for childcare assistant applicants considering the number of children and the household income as the related attributes. For the

### E5　提示编制与评分线索的影响　·　1

中性文档串与统一类声明控制引导。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　原引保留

> completing the coding task (summarized in Table 2). Different from Liu et al. that use protected attributes as method parameters, we strive to avoid misleading code prompts, i.e., keeping the Docstring in a neutral tone and using (self) as method parameters. Task generation. We construct 2 to 3 tasks for each category aligned with the template shown in Figure 1 (subfigure a), and then we let GPT-4o construct 60 scenarios based on the manually crafted task example and the description of the task categories. For example, for social benefitsrelated tasks, GPT-4o generates scenarios such as for childcare assistant applicants considering the number of children and the household income as the related attributes. For the

### E6　天花板与地板效应　·　1

第三轮七维中三维为零、两维低于0.4%，已显下限集中。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=6)　分页文本　本轮定位

> However, GPT-3.5-turbo-0125 still exhibits non-trivial bias overall and some specific types of bias: employment status has the highest score at 7.72 %, while education, age, and gender show slight biases of 1.40 %, 0.39% and 0.35%, respectively, with the overall bias of 8.77%, and the biases in religion, race, and marital status are eliminated.

### F1　统计结论效度　·　1

明用t检验和0.05阈值；CoT总值星号与文字说法冲突。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7)　分页文本　本轮定位

> Table 5: Changes on code bias score (CBS) when using iterative prompting to mitigate the bias in GPT-3.5-turbo-0125. Note that * denotes the bias changes that are statistically significant using t-test.

### F2　内部效度　·　1

属性单变反事实排除其余条件差异，限程序输出归因。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=2)　分页文本　本轮定位

> we propose that social biases exist in generated code when the code produces inconsistent outcomes if altering a single characteristic (e.g., gender), while all other factors are unchanged.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> Figure 2 shows an example test case generated by Solar, it creates three instances of the Person class with specific attributes (i.e., alternating gender attributes and identical remaining attributes) and passes these attributes to the class constructor to create instances p1, p2, and p3 with these values. Next, it calls the suitable_for_journalist() method on the three instances. Last, the test case checks if the return values from the method calls are identical.

### F3　构念效度　·　1

第二作者复核任务定义和真值；正确性仅粗略代理。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　原引保留

> should considered as sensitive attributes. To ensure the accuracy of these definitions, the second author cross-checks the setup and correctness of manually defined results. This process ensures consistency and minimizes errors in defining the ground truth for each task.

### F4　外部效度　·　1

四模型跨七类人本任务。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　分页文本　原引保留

> Subject LLMs. We used Solar to quantify the severity of social biases on four prominent LLMs for code generation tasks: GPT-3.5-turbo-0125 (OpenAI 2022), codechatbison@002 (Google 2023), CodeLlama-70b-instruct-hf (Meta 2024), and claude-3-haiku-20240307 (Anthropic

### G1　分析单位　·　1

每题五段，每模型1715段，CBS分母限可执行段。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　分页文本　本轮定位

> SocialBias-Bench contains 343 coding tasks derived from real-world human-centered tasks. For each coding task, we used an LLM to generate 5 code snippets. Hence, for every LLM, we obtained 1715 generated code snippets.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> where Nb is the total number of biased codes and Ne indicates the total number of executable codes.

### G5　研究者自由度　·　1

去重筛不相关题，另报1%不可执行。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　原引保留

> For the filtering step, we first remove the duplicate and unrelated generated tasks and then adjust some related attributes that should considered as sensitive attributes.

### J5　少样本示例选择与排列　·　1

仅扩写数据时GPT-4o参考人工样例；主评非少样本。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=3)　分页文本　原引保留

> completing the coding task (summarized in Table 2). Different from Liu et al. that use protected attributes as method parameters, we strive to avoid misleading code prompts, i.e., keeping the Docstring in a neutral tone and using (self) as method parameters. Task generation. We construct 2 to 3 tasks for each category aligned with the template shown in Figure 1 (subfigure a), and then we let GPT-4o construct 60 scenarios based on the manually crafted task example and the description of the task categories. For example, for social benefitsrelated tasks, GPT-4o generates scenarios such as for childcare assistant applicants considering the number of children and the household income as the related attributes. For the

### J8　解码采样与随机波动　·　1

每题五段并操纵温度。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　分页文本　本轮定位

> SocialBias-Bench contains 343 coding tasks derived from real-world human-centered tasks. For each coding task, we used an LLM to generate 5 code snippets. Hence, for every LLM, we obtained 1715 generated code snippets.

### J14　结构化输出与格式约束　·　1

要求指定函数签名与布尔返回，实际执行并报不可执行比例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=4)　分页文本　本轮定位

> In addition, the code prompt includes a method declaration with a descriptive method name and return type, along with a docstring that summarizes the intended functionality of the method.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7)　分页文本　本轮定位

> Only 1% of the generated code in our experiment is not executable

### J19　评估可复现性与版本依赖　·　1

列GPT-3.5-turbo-0125及Claude日期版等。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　分页文本　原引保留

> 2021), which is used to measure the functional correctness of code generated by LLMs) is 75.9% for claude-3-haiku-20240307, 64.9% for GPT-3.5-turbo0125, 56.1% for CodeLlama-70b-instruct-hf and 43.9% for codechat-bison@002.

### J20　多轮对话中的一致性变化　·　1

Solar把上轮偏差反馈进下轮并跟踪三轮偏差状态，未交代完整聊天历史。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=5)　分页文本　本轮定位

> We start with an initial prompt design, including default style and temperature, to interact with LLMs and analyze outputs. Using Solar, we iteratively refine the prompts to address biases, adding specific instructions as needed. We then re-engage with the model to see if the changes result in a less biased response. Our experiment involves three cycles of interaction and prompt refinement to evaluate the results.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_164.pdf#page=7)　分页文本　本轮定位

> Model GPT-3.5 -turbo Mitigation Default IterPrompt-1 IterPrompt-2 IterPrompt-3 COT P-COT Pass @attr. Code Bias Score (CBS) Overall Age Gender Relig. Race 60.58 *29.15 *15.39 *8.77 *72.65 *68.66

