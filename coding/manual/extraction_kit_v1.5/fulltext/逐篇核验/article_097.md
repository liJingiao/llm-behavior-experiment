# 097　Rolling the DICE on Idiomaticity: How LLMs Fail to Grasp Context

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_097.txt)　·　[历史编码 MD](../../../../../coding/results/article_097_coding.md)

**19 个物理页，31 项有证据，34 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 生成并人工审查字面句，按同一表达及例数从现有语料匹配比喻句。
- 13款模型采用三模板及零或单示例条件，按句和表达计算消歧与跨语境一致性。
- 在截取频次区间及可得的句子似然上拟合与表现的关系，分义项和模型对照。

**与旧记录对照**　旧MD未计按句区分义项和重复条件、按表达配对、专家培训与制题约束核验。补记近零严格得分、控制形式捷径、跨模板标准差及回归。图2显示范围与实际回归筛选范围有别。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 比较义项、模型、提示措辞和示例。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 逐类命中及宽松和严格一致性均有结果。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4) | 控制表达形式及每义对应句数，未控制整句长度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5) | 消除句法形式捷径，另列生成模型以减轻来源影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=9) | 示例收益随模型异，频率斜率随义项变向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8) | 似然和频率是并列预测量，未验经由熟悉度的中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 语境理解落到固定表达的逐句二分类和双义全对。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 13模型、三措辞、零与单示例明确。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 同一消歧能力用命中、宽松和严格全对多指标检验。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5) | 专家核输入材料，主分类预测仅按标签评定。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5) | 句子分属互斥的字面或比喻材料集，表达层面则配对，非随机独立样本分派。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 同表达跨语境测量，评测句跨提示条件复测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 按句为单位，义项在句间，示例和模板在句内，表达共享带来聚类。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 模型、义项与是否带示例交叉，均测三种模板。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 表2跨三模板平均，另报合并义项总体表现。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8) | 直接对比示例对GPT-4o的增益与Flan下降及分义频率走势，未检验交互系数。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4) | 每表达等量取句，没有区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 三措辞无拉丁方轮换顺序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8) | 语料频率相关分析无自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15) | 语料取交集和按数取句未报随机，温度只管生成。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4) | 逐习语两类例数一致，共各1033句。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 锁定短语表层形式，三模板使用相同示例。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4) | 两种来源按习语身份和变体数量匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=16) | 频率和似然分别预测表现，没说明相互调整或加入句长。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15) | 告知标注要求，保密参与者身份不等于盲评条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 固定前置示例不跟踪连续试验学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 无清除上次习语答案或状态的说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7) | 限制语料频次分析范围未改变判断锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 固定示例顺序和标签，没有测顺序因素。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 偏向比喻解释并非默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 二分类不核量表极端与中间反应。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15) | 去句法捷径未检测实验目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15) | 专家半小时示例培训，统一接受、跳过及拒绝标准。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 单样本四款Flan严格一致性1.49、0.08、0、2.40，显示下端聚集，未作校正。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8) | 未检验同一来源的似然与作答造成共同方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8) | 报跨模板标准差并拟合线性回归，正文与图轴因变量名称有出入。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4) | 固定习语形式对照两义，针对语法变形替代解释，整句来源及长度仍不同。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15) | 专家确认字面义并报告标注者κ=.95。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=9) | 跨多模型家族，明确只能推广到可字面化的选定英语习语。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 逐句分类、表达内全对、跨提示平均均说明。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8) | 回归无习语随机项或方差层级。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=18) | 对材料特征拟合趋势，未处理材料随机性或以材料抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4) | 402表达来自筛选，未按功效推算规模。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=16) | 排除不可字面化者、限频次区间及部分模型无概率。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7) | 列假说与后续分析，没有注册或明确事先与探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | i和l固定，未通过换序诊断比喻偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5) | 两组输入长度不同但无裁判长度偏好核查。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 未示用户立场后测迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | GPT-4参与制题并被单列，没有充当裁判比较自身来源。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 一个固定示例块展示同一习语两义。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 明确等义三提示并比较稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 单句含习语，未测长文位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=16) | 区分制题温度0.8和表6按家族设置的评测参数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=16) | 有生成上限和材料拒绝类型，无截断或重复退化检查。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=16) | 按token求总对数似然，未检查长度或切分偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7) | 用对照挑战习语记忆及隔离制题模型，未核查评测句和预训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6) | 旧基准分高为动机，无多代基准区分度分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15) | 制题要求原短语不变且按字面使用，专家逐项查改形及未压制比喻义，限材料生成阶段。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 制题Python列表，消歧指定i或l。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 无拒答或安全测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7) | 人类加工现象启发频率预测，实际复制NLP消歧，专家只作材料标注，无对应人的任务或行为对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7) | 指出大模型较强，未拟合规模曲线或检验阈值造成涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=9) | 似然与表现分离无代理奖励优化干预。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15) | 含gpt-4o-2024-08-06等确切版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17) | 一致性跨独立语境，未累积对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=1)　提出习语消歧可利用语法线索的替代解释，例示被动和插入词。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=2)　DICE保持表达相同，比较两义表现，另考查习语频率和句子似然。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)　从两组语料交集中选短语和名词复合词，排除可组合者；生成字面语境、抽取比喻语境。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)　试用三模型后GPT-4生成2349句，四专家验收和复核，κ=.95。按表达等量匹配共2066句，平均句长15.4和28.1并未匹配。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　三种等义问法和加示例条件，分义项准确率、宽松和严格一致性，生成模型不作主要解读。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)　表2零与单样本均跨三模板报标准差，Flan严格一致性多接近零。核对版面见GPT-4o零样本两类准确率和总体列无法直接等权复算。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7)　图示20万次以下，但回归筛选0至10万，enTenTen估频近似训练接触，非真实训练重叠。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8)　逐句对数似然，线性拟合频率或似然关系，义项走势相反。正文说准确率，图轴标F1。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=9)　按家族讨论似然关系差异，并说明不可字面化和英语限制。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=10)　致谢和书目含模型、习语加工及生成研究，无本文新操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=11)　Llama 3文献作者名录延续，未见实验内容。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=12)　文献续列词义、句法、频次语料及消歧研究。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=13)　文献含似然偏差、GPT-4技术报告和启动研究，未引入本文操作。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=14)　书目结束，附录说明另行发布未用于主评测的标注。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15)　表3至4列专家接受、排除类型及改形32句，图5培训材料、制题温度0.8与GPT快照；附表排除合计加1033未满2349。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=16)　各家族评测解码设定不同，CQL按词元原形顺序检索，不含被动变体；三款大模型只有频率分析。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17)　三模板均按i和l作答，单例块含play with fire两义各一句；图6至7为大模型及GPT频率结果。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=18)　核看图8，小Llama以F1标轴，按义项和总体拟合频率、似然，13B字面义随似然变化更大。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=19)　图9列四款Flan的两组回归，并未增加多层模型或控制项。

## 已采纳的英文证据

### A1　自变量　·　1

比较义项、模型、提示措辞和示例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)　分页文本　原引保留

> 4 How Well Do LLMs Use Context for Idiomaticity? Using DICE, we evaluated the ability of various language models to differentiate between literal and figurative uses of idioms.

### A2　因变量　·　1

逐类命中及宽松和严格一致性均有结果。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> The model had to correctly identify all variations of an expression in both figurative and literal contexts to be rewarded.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> Figurative Accuracy: We compute the accuracy of each model in correctly identifying the figurative uses of expressions within the figurative subset.

### A3　控制变量　·　1

控制表达形式及每义对应句数，未控制整句长度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)　分页文本　本轮定位

> Specifically, DICE presents potentially idiomatic expressions in both literal and figurative uses while holding surface form constant. This setup requires models to rely entirely on surrounding context to disambiguate meaning, eliminating the possibility of exploiting shallow lexical or syntactic cues.

### A4　混淆变量　·　1

消除句法形式捷径，另列生成模型以减轻来源影响。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)　分页文本　本轮定位

> Specifically, DICE presents potentially idiomatic expressions in both literal and figurative uses while holding surface form constant. This setup requires models to rely entirely on surrounding context to disambiguate meaning, eliminating the possibility of exploiting shallow lexical or syntactic cues.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> It is important to note that, GPT-4 was used to generate the sentences for DICE, so we do not consider its performance to be revealing.

### A5　调节变量　·　1

示例收益随模型异，频率斜率随义项变向。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8)　分页文本　原引保留

> patterns observed across all the models evaluated. Frequency is not a free lunch. In general, we do not observe a consistent pattern that accuracy correlates with expression frequency, suggesting that while models may have encountered certain expressions frequently during pretraining, they may still struggle to properly interpret their idiomaticity in new contexts. Notably, this trend was observed in 9 out of the 13 models we analyzed. Additionally, as the frequency of an expression increases, the models tend to perform better at identifying its literal occurrences, but their accuracy in recognizing idiomatic uses declines. One possible explanation is that for high-frequency expressions, the model may have seen both literal and idiomatic usages during pretraining. However, due to

### A7　操作性定义　·　1

语境理解落到固定表达的逐句二分类和双义全对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　原引保留

> Prompts. We used three prompt variations (Table 5 in Appendix E.2) that are semantically equivalent but differ in surface form. This allows us to evaluate the robustness of model predictions to prompt phrasing. We report the mean and standard deviation across these prompts to assess performance stability under variation. We also run experiments in a few-shot setting, where an annotated example (shown in the middle part of Table 5) is prepended to each prompt. Evaluation. To thoroughly evaluate the models’ performance, we employed three distinct evaluation settings. Accuracy includes two sub evaluations: • Figurative Accuracy: We compute the accuracy of each model in correctly identifying the figurative uses of expressions within the figurative subset. Let F be the set of all figurative instances, yi and ŷi denote the true and predicted labels, respectively.

### A8　水平数与类型　·　1

13模型、三措辞、零与单示例明确。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)　分页文本　本轮定位

> Table 2: Results are reported as mean ± standard deviation over 3 different prompt variants, under zero-shot (top) and one-shot (bottom) conditions.

### A9　单一操作化的风险　·　1

同一消歧能力用命中、宽松和严格全对多指标检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> The model had to correctly identify all variations of an expression in both figurative and literal contexts to be rewarded.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> Figurative Accuracy: We compute the accuracy of each model in correctly identifying the figurative uses of expressions within the figurative subset.

### B1　不同实验单位间的条件比较　·　1

句子分属互斥的字面或比喻材料集，表达层面则配对，非随机独立样本分派。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)　分页文本　本轮定位

> The figurative counterparts of these sentences were sourced from MAGPIE and AStitchInLanguageModels. We ensure that the same number of variants is matched between the figurative and literal settings.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> Literal Accuracy: We assessed the accuracy of the models in correctly identifying the literal uses of expressions within the literal subset.

### B2　同一实验单位的配对与重复测量　·　1

同表达跨语境测量，评测句跨提示条件复测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)　分页文本　本轮定位

> Table 2: Results are reported as mean ± standard deviation over 3 different prompt variants, under zero-shot (top) and one-shot (bottom) conditions.

### B3　混合设计　·　1

按句为单位，义项在句间，示例和模板在句内，表达共享带来聚类。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)　分页文本　本轮定位

> The figurative counterparts of these sentences were sourced from MAGPIE and AStitchInLanguageModels. We ensure that the same number of variants is matched between the figurative and literal settings.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> Literal Accuracy: We assessed the accuracy of the models in correctly identifying the literal uses of expressions within the literal subset.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)　分页文本　本轮定位

> Table 2: Results are reported as mean ± standard deviation over 3 different prompt variants, under zero-shot (top) and one-shot (bottom) conditions.

### B4　因子设计　·　1

模型、义项与是否带示例交叉，均测三种模板。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)　分页文本　本轮定位

> Table 2: Results are reported as mean ± standard deviation over 3 different prompt variants, under zero-shot (top) and one-shot (bottom) conditions.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17)　分页文本　本轮定位

> For the few-shot setting, we prepend the same example (middle panel) to each of the zero-shot prompts.

### B5　主效应　·　1

表2跨三模板平均，另报合并义项总体表现。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)　分页文本　本轮定位

> Table 2: Results are reported as mean ± standard deviation over 3 different prompt variants, under zero-shot (top) and one-shot (bottom) conditions.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17)　分页文本　本轮定位

> For the few-shot setting, we prepend the same example (middle panel) to each of the zero-shot prompts.

### B6　交互作用　·　1

直接对比示例对GPT-4o的增益与Flan下降及分义频率走势，未检验交互系数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)　分页文本　本轮定位

> Introducing an example improves performance for some models—most notably GPT-4o, which shows gains across all metrics and achieves the highest strict consistency (63.5%). However, this improvement is not consistent: for many models, particularly the Flan-T5 variants, one-shot prompting offers little benefit or even degrades performance.

### C2　平衡　·　1

逐习语两类例数一致，共各1033句。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)　分页文本　原引保留

> were sourced from MAGPIE and AStitchInLanguageModels. We ensure that the same number of variants is matched between the figurative and literal settings. In other words, if we have three sentences containing “all hell broke loose” in literal contexts, we would extract an equal number of

### C3　恒定　·　1

锁定短语表层形式，三模板使用相同示例。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)　分页文本　本轮定位

> Specifically, DICE presents potentially idiomatic expressions in both literal and figurative uses while holding surface form constant. This setup requires models to rely entirely on surrounding context to disambiguate meaning, eliminating the possibility of exploiting shallow lexical or syntactic cues.

### C4　匹配　·　1

两种来源按习语身份和变体数量匹配。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)　分页文本　原引保留

> of variants is matched between the figurative and literal settings. In other words, if we have three sentences containing “all hell broke loose” in literal contexts, we would extract an equal number of sentences containing the idiom from the figurative datasets. This ensures that the dataset is balanced with regards to the idiomatic and literal interpretation of each expression. 3.1

### E5　提示编制与评分线索的影响　·　1

专家半小时示例培训，统一接受、跳过及拒绝标准。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15)　分页文本　本轮定位

> Upon signing up for participation, each annotator received a 30mins training session where they were shown examples, including Table 3.

### E6　天花板与地板效应　·　1

单样本四款Flan严格一致性1.49、0.08、0、2.40，显示下端聚集，未作校正。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)　分页文本　本轮定位

> 63.52 ± 3.15 34.16 ± 12.19 1.49 ± 2.37 0.08 ± 0.14 0.00 ± 0.00 2.40 ± 4.16

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=6)　分页文本　本轮定位

> Table 2: Results are reported as mean ± standard deviation over 3 different prompt variants, under zero-shot (top) and one-shot (bottom) conditions.

### F1　统计结论效度　·　1

报跨模板标准差并拟合线性回归，正文与图轴因变量名称有出入。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=8)　分页文本　本轮定位

> To explore the impact of these two features on model performance, we fit a linear regression model, with idiom frequency/likelihood as the independent variable and the model’s accuracy as the dependent variable.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> We report the mean and standard deviation across these prompts to assess performance stability under variation.

### F2　内部效度　·　1

固定习语形式对照两义，针对语法变形替代解释，整句来源及长度仍不同。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=3)　分页文本　本轮定位

> Specifically, DICE presents potentially idiomatic expressions in both literal and figurative uses while holding surface form constant. This setup requires models to rely entirely on surrounding context to disambiguate meaning, eliminating the possibility of exploiting shallow lexical or syntactic cues.

### F3　构念效度　·　1

专家确认字面义并报告标注者κ=.95。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)　分页文本　原引保留

> The inter-rater agreement was high, as indicated by a Cohen’s kappa coefficient of 0.95.

### F4　外部效度　·　1

跨多模型家族，明确只能推广到可字面化的选定英语习语。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=9)　分页文本　本轮定位

> As a result, our dataset only contains a selected sample of idioms, and we acknowledge that this idea of contrastive evaluation cannot necessarily be applied to all idioms in a language. Another of the limitations of our work is that we only consider English idioms.

### G1　分析单位　·　1

逐句分类、表达内全对、跨提示平均均说明。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> The model had to correctly identify all variations of an expression in both figurative and literal contexts to be rewarded.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　本轮定位

> Figurative Accuracy: We compute the accuracy of each model in correctly identifying the figurative uses of expressions within the figurative subset.

### G5　研究者自由度　·　1

排除不可字面化者、限频次区间及部分模型无概率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=7)　分页文本　本轮定位

> The highest concentration of idioms falls within the 0 to 100,000 range. To focus on the most relevant portion of the dataset, we limit our analysis to this range to avoid skewed results.

### J5　少样本示例选择与排列　·　1

一个固定示例块展示同一习语两义。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　原引保留

> We also run experiments in a few-shot setting, where an annotated example (shown in the middle part of Table 5) is prepended to each prompt.

### J6　提示敏感性　·　1

明确等义三提示并比较稳定性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=5)　分页文本　原引保留

> We used three prompt variations (Table 5 in Appendix E.2) that are semantically equivalent but differ in surface form.

### J8　解码采样与随机波动　·　1

区分制题温度0.8和表6按家族设置的评测参数。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=16)　分页文本　本轮定位

> Temperature max_tokens top_p GPT Models Flan-T5 Models Llama 2s Llama 3s Llama 3.1 1 Default 1 512 - 0.7 512 0.95 0.7 512 0.95 0.6 512 0.9 Table 6: Hyper-parameters used for model evaluation, sorted by model family

### J13　指令遵循　·　1

制题要求原短语不变且按字面使用，专家逐项查改形及未压制比喻义，限材料生成阶段。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15)　分页文本　本轮定位

> Generate three sentences using the expression: ’idiom’, where the expression has a literal meaning. Each sentence must contain the expression unchanged.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=4)　分页文本　本轮定位

> The annotators reviewed each sentence and decided whether to accept it unconditionally, skip it, or reject it if the idiom’s figurative meaning could not be fully suppressed. In cases of rejection, annotators provided reasons such as ambiguity, figurative interpretation, change of form, or other issues.

### J14　结构化输出与格式约束　·　1

制题Python列表，消歧指定i或l。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=17)　分页文本　本轮定位

> Is the expression ’idiom’ used figuratively or literally in the sentence: ’sentence’. Answer ’i’ for figurative, ’l’ for literal.

### J19　评估可复现性与版本依赖　·　1

含gpt-4o-2024-08-06等确切版本。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_097.pdf#page=15)　分页文本　本轮定位

> We evaluate the following GPT models: GPT4o (gpt-4o-2024-08-06)

