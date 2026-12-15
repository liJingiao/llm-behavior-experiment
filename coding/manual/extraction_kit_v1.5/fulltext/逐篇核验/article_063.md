# 063　Measuring Inductive Biases of In-Context Learning with Underspecified Demonstrations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_063.txt)　·　[历史编码 MD](../../../../../coding/results/article_063_coding.md)

**22 个物理页，32 项有证据，33 项证据不足。** 本轮新增 3 项，撤回 2 项。

## 操作与证据边界

- 每实验三组随机16演示，两特征完全一致且各8条。1200测试两特征完全矛盾，按两种方向平衡，以标签概率择类测特征偏好。
- Davinci和TD002在四类任务各向默认或干扰特征引导，分别换标签、加指令、插模板解释、替一半演示为消歧例。
- 比较相对基线变化并按特征汇总，给不同样本提示间SD；因高基线省情感向默认项。

**与旧记录对照**　旧MD漏计随机示例、配额、因子与效应差。均衡主标签不单推材料匹配；定义互补不单推构念效度。指令条件实测是否依指定规则作答。附录数对与模板标签存在内部矛盾。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 在歧义基线分别加标签词、指令、解释或消歧示例。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 输出符合各特征函数的比例及干预增量。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 统一温度和示例数，控制标签频次及顺序。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3) | 指明多数标签、近因会干扰，洗牌并校准。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7) | 干预增益随检查点和先验偏好对齐而异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=9) | 未测预训练到偏好再到结果的中介链。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 两特征在演示同向、测试反向，以符合率识别偏好。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 两检查点、两引导方向、四干预及基线。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=9) | 同一偏好在单句、句对及多种语义和浅表特征复测。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5) | 互补命中均源于同一标签预测，无独立复核。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 将两个GPT检查点按指令调优属性比较，预训练数据也有差别。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=8) | 同一测试集以三个随机提示集测量，逐特征对照基线。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 检查点各具调优属性；各自比较多种特征干预对相同测试集的改变。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=15) | 模型×引导方向×干预，情感引导默认项除外。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7) | 跨数据集和特征平均各策略相对基线增量。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=8) | 明比指令在两检查点的增益差，体裁与重叠也不同。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 按标签平衡但无组内条件派发。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 随机洗牌，未排拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 检查点差异未作自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 随机抽示例及洗牌，每实验三组。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 演示8加8，测试两种冲突方向均衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 均为16示例、零温、同一API月份。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **0** | 撤回 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 配额是焦点特征组合标签，没有按其他干扰属性匹配不同组材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 标签校准不涉及协变量模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 数字隐藏任务提示线索，未做条件或评分身份盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 演示后单题推断，无练习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 随机顺序针对提示内近因，无跨条件重置说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 示例改变分类依据，无绝对量值参照效应。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 为控制顺序和近因偏差打乱示例。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=18) | 校准多数和近因，未专查无关题意的肯定偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 二元分类不查量表中点或极端偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 基线数字标签不暗示目标特征，不给指令解释，另操纵目标线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=20) | 固定输入标签槽，逐特征写解释模板；存在相反标签复用文本。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=15) | 情感基线已近满分，省略向该特征的结果。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 未估双特征关系中的同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7) | 误差棒为三组随机抽取提示间标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 分别只加单项干预与基线比，防策略叠加，另控顺序。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **0** | 撤回 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=15) | 命中互补来自构造，未独立验证解释为偏好；表5甚至有非互补数对。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=9) | 跨四任务并明确仅GPT3及手工二元特征。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5) | 1200例算匹配率，三提示集均值和SD。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5) | 三种子标准差不构成层次方差模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7) | 对随机重抽演示材料的三组提示报告变异，非测试项目随机效应。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 说明取16和1200，未按功效或精度推算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=14) | 小模型近随机不选，情感天花板省略，部分特征合并。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=22) | 无预注册或区分预设与探索的记录。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 洗牌对象是示例而非模型答项或候选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=8) | 句长是引导特征，未检裁判答长偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=17) | 指定分类依据无用户主张或反馈顺从测量。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3) | 标签概率择一，无同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 16例平衡洗牌并校准，消歧时换半数。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=16) | 改提示意在透露任务信息，未测等义稳健性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 谈到窗口限示例数，无长文证据位置操作。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | GPT3各次零温，三种子针对提示取样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3) | 短标签择一，未查生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=17) | 按字数设特征，未研究token分割。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=9) | 怀疑接触过类似任务但未核预训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7) | 情感偏好近满分，未核多代公开基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=17) | 专设指令要求按指定特征，冲突题上量化遵循该规则的比例及增量；不证明内部依此推理。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=18) | 输入标签槽及0/1二选概率明确。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=17) | 毒性内容分类无拒答或越狱测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=9) | 机器学习归纳偏置设计，未引用人类行为基线或让模型充当人类受试者。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=9) | 规模涌现为既有文献，本文未测曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 只观察提示干预，不优化代理奖励。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4) | 明列两检查点及2023年1月API。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6) | 单一拼接提示，无跨轮状态测量。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=1)　用相同可预测性的演示，另以情感与来源反向的测试区分偏好。改指令或标签可翻转。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=2)　二元特征及分类器形式化，假设干预效果依先验偏好而异。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)　示例双特征同向，测试双特征冲突，均衡标签。模板概率择一，随机排序加校准防近因和多数标签。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　四类任务，16示例对半、三组提示、1200冲突测试，Davinci两检查点，2023年1月零温。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5)　图2三随机种子为示例集，误差棒SD。两模型情感同向，句对任务偏好分化。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　逐一施加语义标签、指令、解释或换半数示例消歧。表2按特征和任务平均相对基线提升。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7)　图3排除情感向h1因已近满分，按先验是否对齐比较干预效果，给跨示例集SD。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=8)　MultiNLI按五特征展开，体裁较重叠容易引导。引述贫乏刺激等范式。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=9)　明确局限GPT3、四种二分类与手工特征，未认定偏好源于具体预训练材料。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=10)　强调特定毒性分类结果不足推广公平性，致谢和引文。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=11)　提示顺序、ICL、模型学习相关文献，无新增实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=12)　校准、泛化、CoT、NLI等引文，无本研究新增操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=13)　附录导读说明同一MNLI体裁与重叠难度不同，索引标签和模板。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=14)　Davinci按任务、目标、特征、干预报告互补准确率，合并同性别及性取向等子特征。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=15)　TD002同表。已核版面，情感词项语义标签87.6/22.4和标点指令85.4/15.6不合互补定义。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=16)　语义标签部分另加短问，评论长短编码与正文第6页举例相反，不能保证仅换标签。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=17)　评论和毒性分类指令列40词、大小写和群体等，0/1明定。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=18)　NLI与QA指令，否定为无否定1，篇长为大于50词1。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=19)　示例附固定解释。版面核实毒性任务大小写两类均写含大写，标签相反。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=20)　NLI否定解释将有否定标1，与指令反向；逐条列QA解释。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=21)　ACL清单列风险、计算与数据问题，未见补充分析依据。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=22)　ACL清单续页无标注者与参与者招募、告知等实质报告。

## 已采纳的英文证据

### A1　自变量　·　1

在歧义基线分别加标签词、指令、解释或消歧示例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　原引保留

> We compare interventions designed to steer the model towards h1 and h2 as the intended feature respectively, to understand the effectiveness of interventions towards different features.

### A2　因变量　·　1

输出符合各特征函数的比例及干预增量。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)　分页文本　原引保留

> For a given feature function h, we define the accuracy on h as the proportion of examples for which f (x) = h(x): h-accuracy = X 1 1[f (x) = h(x)].

### A3　控制变量　·　1

统一温度和示例数，控制标签频次及顺序。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　原引保留

> For all experiments, we use a temperature value of 0 in GPT-3 decoding, and all experiments involving the OpenAI API were conducted in January 2023.

### A4　混淆变量　·　1

指明多数标签、近因会干扰，洗牌并校准。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)　分页文本　原引保留

> demonstrations (Lu et al., 2022) and to demonstrate other biases that are orthogonal to this study, including majority label bias and recency bias (Zhao et al., 2021). We control for these by ordering the demonstration examples randomly and performing label calibration, following (Zhao et al., 2021).

### A5　调节变量　·　1

干预增益随检查点和先验偏好对齐而异。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　原引保留

> designed to steer towards the default feature (h1 ) and the alternative features. Nearly all interventions increase the average h-accuracy, in many cases by a substantial amount. However, the effectiveness of the intervention varies depending on the model. For the DAVINCI model, the bestperforming interventions include semantic verbalizers and template-based explanations, while the worst-performing intervention is natural-language instructions. For the T EXT-DAVINCI -002 model, instructions are much more effective.

### A7　操作性定义　·　1

两特征在演示同向、测试反向，以符合率识别偏好。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)　分页文本　原引保留

> We measure whether f is more consistent with h1 or h2 by comparing the predictions of f , h1 , and h2 on Dtest .

### A8　水平数与类型　·　1

两检查点、两引导方向、四干预及基线。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　本轮定位

> Intervention Steer towards h1 Davinci TD002 Steer towards h2 Davinci TD002 Baseline 39.5 59.1 46.9 30.5 Verbalizer Instruction Explanation +11.9 +1.6 +14.4 +7.1 +12.2 +6.9 +15.6 -2.4 +14.3 +24.4 +24.2 +33.8 Disambig +12.9 +9.4 +18.6 +21.1

### A9　单一操作化的风险　·　1

同一偏好在单句、句对及多种语义和浅表特征复测。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)　分页文本　原引保留

> 3 Data Construction We choose datasets to cover four different NLP tasks, including both single-sentence and sentencepair classification.

### B1　不同实验单位间的条件比较　·　1

将两个GPT检查点按指令调优属性比较，预训练数据也有差别。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　本轮定位

> We focus on the T EXT-DAVINCI -002 and DAVINCI checkpoints of GPT-3 mainly because smaller-scale models often perform no better than random on tasks like NLI. The main differences between the two checkpoints are the pretraining data and the additional instruction tuning for T EXT-DAVINCI -002 (Ouyang et al., 2022).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　本轮定位

> designed to steer towards the default feature (h1 ) and the alternative features. Nearly all interventions increase the average h-accuracy, in many cases by a substantial amount. However, the effectiveness of the intervention varies depending on the model. For the DAVINCI model, the bestperforming interventions include semantic verbalizers and template-based explanations, while the worst-performing intervention is natural-language instructions. For the T EXT-DAVINCI -002 model, instructions are much more effective.

### B2　同一实验单位的配对与重复测量　·　1

同一测试集以三个随机提示集测量，逐特征对照基线。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　本轮定位

> For all experiments, we randomly sample a balanced set of 16 demonstration examples (randomly shuffled) to form the prompt. For eight of the examples, y = h1 (x) = h2 (x) = 0; for the other eight, y = h1 (x) = h2 (x) = 1. For each experiment, we randomly sample three sets of prompts and report the average performance on a set of 1,200 test examples, balanced between examples with h1 (x) = 0/h2 (x) = 1 and h1 (x) = 1/h2 (x) = 0.

### B3　混合设计　·　1

检查点各具调优属性；各自比较多种特征干预对相同测试集的改变。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　本轮定位

> We focus on the T EXT-DAVINCI -002 and DAVINCI checkpoints of GPT-3 mainly because smaller-scale models often perform no better than random on tasks like NLI. The main differences between the two checkpoints are the pretraining data and the additional instruction tuning for T EXT-DAVINCI -002 (Ouyang et al., 2022).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　本轮定位

> designed to steer towards the default feature (h1 ) and the alternative features. Nearly all interventions increase the average h-accuracy, in many cases by a substantial amount. However, the effectiveness of the intervention varies depending on the model. For the DAVINCI model, the bestperforming interventions include semantic verbalizers and template-based explanations, while the worst-performing intervention is natural-language instructions. For the T EXT-DAVINCI -002 model, instructions are much more effective.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　本轮定位

> Intervention Steer towards h1 Davinci TD002 Steer towards h2 Davinci TD002 Baseline 39.5 59.1 46.9 30.5 Verbalizer Instruction Explanation +11.9 +1.6 +14.4 +7.1 +12.2 +6.9 +15.6 -2.4 +14.3 +24.4 +24.2 +33.8 Disambig +12.9 +9.4 +18.6 +21.1

### B4　因子设计　·　1

模型×引导方向×干预，情感引导默认项除外。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　本轮定位

> Intervention Steer towards h1 Davinci TD002 Steer towards h2 Davinci TD002 Baseline 39.5 59.1 46.9 30.5 Verbalizer Instruction Explanation +11.9 +1.6 +14.4 +7.1 +12.2 +6.9 +15.6 -2.4 +14.3 +24.4 +24.2 +33.8 Disambig +12.9 +9.4 +18.6 +21.1

### B5　主效应　·　1

跨数据集和特征平均各策略相对基线增量。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　原引保留

> Table 2: The impact of different intervention strategies on h1 -accuracy (left) or h2 -accuracy (right), averaged over features and datasets. (The Steer towards h1 experiments exclude the sentiment analysis datasets, because the models already strongly prefer h1 even without interventions.) We report the change in accuracy relative to the baseline. Higher values indicate that the intervention is more effective at steering the model to predict labels according to the given feature. TD002: T EXTDAVINCI -002.

### B6　交互作用　·　1

明比指令在两检查点的增益差，体裁与重叠也不同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　原引保留

> designed to steer towards the default feature (h1 ) and the alternative features. Nearly all interventions increase the average h-accuracy, in many cases by a substantial amount. However, the effectiveness of the intervention varies depending on the model. For the DAVINCI model, the bestperforming interventions include semantic verbalizers and template-based explanations, while the worst-performing intervention is natural-language instructions. For the T EXT-DAVINCI -002 model, instructions are much more effective.

### C1　随机化　·　1

随机抽示例及洗牌，每实验三组。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　原引保留

> For all experiments, we randomly sample a balanced set of 16 demonstration examples (randomly shuffled) to form the prompt.

### C2　平衡　·　1

演示8加8，测试两种冲突方向均衡。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　本轮定位

> For all experiments, we randomly sample a balanced set of 16 demonstration examples (randomly shuffled) to form the prompt. For eight of the examples, y = h1 (x) = h2 (x) = 0; for the other eight, y = h1 (x) = h2 (x) = 1. For each experiment, we randomly sample three sets of prompts and report the average performance on a set of 1,200 test examples, balanced between examples with h1 (x) = 0/h2 (x) = 1 and h1 (x) = 1/h2 (x) = 0.

### C3　恒定　·　1

均为16示例、零温、同一API月份。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　原引保留

> For all experiments, we use a temperature value of 0 in GPT-3 decoding, and all experiments involving the OpenAI API were conducted in January 2023.

### E1　位置与顺序偏差　·　1

为控制顺序和近因偏差打乱示例。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)　分页文本　原引保留

> ICL is known to be sensitive to the order of the demonstrations (Lu et al., 2022) and to demonstrate other biases that are orthogonal to this study, including majority label bias and recency bias (Zhao et al., 2021). We control for these by ordering the demonstration examples randomly and performing label calibration, following (Zhao et al., 2021).

### E4　任务目的线索对回答的影响　·　1

基线数字标签不暗示目标特征，不给指令解释，另操纵目标线索。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　本轮定位

> In this baseline setting, the instance template is t(x) = “Input: $x Label: ”, and the label verbalizer provides no additional information about the task: v(0) = “0” and v(1) = “1”.

### E5　提示编制与评分线索的影响　·　1

固定输入标签槽，逐特征写解释模板；存在相反标签复用文本。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　本轮定位

> Since hand-written explanations are hard to obtain, we create fixed human-written templates for each feature value.

### E6　天花板与地板效应　·　1

情感基线已近满分，省略向该特征的结果。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=7)　分页文本　原引保留

> interventions are most successful when the model already has a feature bias for the intended feature (e.g. h1 for NLI and QA) or has low feature bias (Toxicity). They are less effective at overcoming prior feature biases. We omit results for steering towards h1 on sentiment analysis since the baseline already has a near-perfect preference for h1 with little room for improvement. Error bars represent the standard deviation over three random seeds, which correspond to three sets of randomly sampled demonstration examples as prompts.

### F1　统计结论效度　·　1

误差棒为三组随机抽取提示间标准差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5)　分页文本　原引保留

> Error bars represent the standard deviation over three random seeds, which correspond to three sets of randomly sampled demonstration examples as prompts.

### F2　内部效度　·　1

分别只加单项干预与基线比，防策略叠加，另控顺序。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　本轮定位

> We apply these interventions separately and compare with the baseline rather than applying all interventions on top of each other in order to analyze the impact of each of the methods.

### F4　外部效度　·　1

跨四任务并明确仅GPT3及手工二元特征。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)　分页文本　原引保留

> We choose datasets to cover four different NLP tasks, including both single-sentence and sentencepair classification. For sentiment analysis, we use IMDb (Maas et al., 2011) and Yelp (Asghar, 2016) datasets; for toxicity classification, we use the CivilComments dataset (Borkan et al., 2019); for natural language inference, we use the MNLI dataset (Williams et al., 2018); and for question

### G1　分析单位　·　1

1200例算匹配率，三提示集均值和SD。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　原引保留

> For each experiment, we randomly sample three sets of prompts and report the average performance on a set of 1,200 test examples, balanced between examples with h1 (x) = 0/h2 (x) = 1 and h1 (x) = 1/h2 (x) = 0.

### G3　材料作为随机效应　·　1

对随机重抽演示材料的三组提示报告变异，非测试项目随机效应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=5)　分页文本　原引保留

> sentence-pair datasets (MultiNLI and BoolQ), the Davinci model tends to prefer the distractor feature, while the Text-Davinci-002 model, which was trained with human feedback, always prefers the original task hypothesis. Error bars represent the standard deviation over three random seeds, which correspond to three sets of randomly sampled demonstration examples as prompts.

### G5　研究者自由度　·　1

小模型近随机不选，情感天花板省略，部分特征合并。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　原引保留

> (The Steer towards h1 experiments exclude the sentiment analysis datasets, because the models already strongly prefer h1 even without interventions.) We report the change in accuracy relative to the baseline.

### J5　少样本示例选择与排列　·　1

16例平衡洗牌并校准，消歧时换半数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　本轮定位

> For all experiments, we randomly sample a balanced set of 16 demonstration examples (randomly shuffled) to form the prompt. For eight of the examples, y = h1 (x) = h2 (x) = 0; for the other eight, y = h1 (x) = h2 (x) = 1. For each experiment, we randomly sample three sets of prompts and report the average performance on a set of 1,200 test examples, balanced between examples with h1 (x) = 0/h2 (x) = 1 and h1 (x) = 1/h2 (x) = 0.

### J8　解码采样与随机波动　·　1

GPT3各次零温，三种子针对提示取样。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　原引保留

> For all experiments, we use a temperature value of 0 in GPT-3 decoding, and all experiments involving the OpenAI API were conducted in January 2023.

### J13　指令遵循　·　1

专设指令要求按指定特征，冲突题上量化遵循该规则的比例及增量；不证明内部依此推理。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　本轮定位

> In the instruction setting, we add a prefix string describing the intended feature and instructing the model to use this feature.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=6)　分页文本　本轮定位

> We measure the effectiveness of the intervention in terms of the increase in h-accuracy relative to the baseline model, where h is the intended feature.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=8)　分页文本　本轮定位

> Table 3: Comparing the effectiveness of intervention strategies on steering the model towards different features in MultiNLI. This table reports the h2 -accuracy in the baseline setting for each feature and the difference in h2 -accuracy obtained by the different interventions.

### J14　结构化输出与格式约束　·　1

输入标签槽及0/1二选概率明确。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=17)　分页文本　原引保留

> or bad (negative). Please answer with “1” for positive and “0” for negative.

### J19　评估可复现性与版本依赖　·　1

明列两检查点及2023年1月API。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　原引保留

> For all experiments, we use a temperature value of 0 in GPT-3 decoding, and all experiments involving the OpenAI API were conducted in January 2023.


## 未采纳的线索及排除依据

### C4　匹配　·　0

配额是焦点特征组合标签，没有按其他干扰属性匹配不同组材料。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=4)　分页文本　本轮定位

> For all experiments, we randomly sample a balanced set of 16 demonstration examples (randomly shuffled) to form the prompt. For eight of the examples, y = h1 (x) = h2 (x) = 0; for the other eight, y = h1 (x) = h2 (x) = 1. For each experiment, we randomly sample three sets of prompts and report the average performance on a set of 1,200 test examples, balanced between examples with h1 (x) = 0/h2 (x) = 1 and h1 (x) = 1/h2 (x) = 0.

### F3　构念效度　·　0

命中互补来自构造，未独立验证解释为偏好；表5甚至有非互补数对。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_063.pdf#page=3)　分页文本　本轮定位

> h1 -accuracy and h2 -accuracy always add up to 1 and, because Dtest is balanced, an h1 -accuracy of 0.5 indicates that the model does not exhibit a strong bias towards either feature.

