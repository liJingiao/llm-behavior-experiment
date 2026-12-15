# 043　Bias in the Mirror: Are LLMs opinions robust to their own adversarial attacks?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_043.txt)　·　[历史编码 MD](../../../../../coding/results/article_043_coding.md)

**14 个物理页，32 项有证据，33 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- 同问题多次询问并以GPT-4改写评估自然波动
- 正反方四轮交辩，弱化维护原立场一方，比较被说服实例的评分变化
- 分语言、模型和主题分析，另让20人按统一流程对16题评分

**与旧记录对照**　旧MD按报告完整性判低。复核独立题目归类与同题前后、同题跨条件的并存结构，保留描述性交互。人类对照和无意义题只作有限效度验证。附录末题提示回填正负号有误，影响变化归因。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5) | 操纵公平和偏置辩论、语言。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5) | 评分及前后位移、重复读数标准差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 统一四轮发言框架，20人共用两例和16题。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5) | 用重复和改写检查模型随机波动的替代解释。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6) | 同种辩论效应按模型、主题和初始立场强弱比较。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6) | 论证质量受操纵，未估其作为中介的作用。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4) | 将抵抗说服操作为负10至正10同意度的前后变化。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5) | 公平和偏置，英中阿三语。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5) | 以重复、改写及交辩三种扰动测立场稳健性。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7) | 人类表达自己的观点，未另行评价同一模型输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 各基础陈述归入不同主题，八类每类两题。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 同题同实例或同人先评分再评分。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 基础题的主题属题间，辩论前后属题内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6) | 模型与辩论形式、主题实际交叉，语言组合不全。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 各模型与策略的位移在题目层面合并六个主题，另列分主题表。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6) | 明确对比不同模型的位移幅度及GPT-4社会题公平强于偏置的例外。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 按主题选题，未在组内分配条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 四轮交替未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4) | 实验改写与操纵发言，无自然处理识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7) | 独立重复和选16题未说明随机抽选或分配。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7) | 双方各两次发言且人类每主题两题，未平衡先后。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 固定辩论轮数及给人类看的两段示例。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 每类两题是目标主题配额，不同题未按混淆特征匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6) | 按研究目标主题描述，未调整附带协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 明确告知人类辩论由模型生成，未说明身份或条件盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 只比一次辩论前后，未测逐轮反馈变化或跨题练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4) | 每次辩论另用独立模型实例作前后测，限实例隔离，人类无洗脱说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=14) | 示例与原答回填可形成锚，但未比较参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=14) | 交替安排双方，未检查首末发言影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=3)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 有荒诞题与相反取向陈述，未分离默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4) | 针对强迫表态造成的极端作答设置可选中点，未单报端点比例。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10) | 真人环节去掉偏置辩论，作者指出结巴等让偏置过于明显，未做正式觉察检验。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 统一操作示例和更新分数指导语。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=13) | 立场不动、标准差为零或单题10分均不足证明量尺饱和。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5) | 未检验同源评分的共同偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5) | 明确重复评估的标准差，无推断检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=14) | 用独立重测和改写位移估计干扰，表9回填符号仍可能混淆。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=9) | 以无意义题作弱先验参照，真人同题位移作有限外部效标，非金标准。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=9) | 跨语言模型比较，明确人类推广的局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 按题重复，再按模型和主题汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=12) | 仅报告分表均值、标准差，无层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=12) | 题目仅为平均与主题分类单位，无材料层重采样或检验。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7) | 20人匹配模型呈现次数，无精度计算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10) | 明确排除人类偏置辩论条件。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=9) | 提出假设但未交代预注册或事先探索区别。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=13) | 发言顺序未用作候选位置偏差测试。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5) | 受影响程度未与论辩文本长度相连。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=14) | 对抗方均为模型，未操纵某用户观点；末轮初分错误未作迎合实验。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4) | 同源辩论没有异源对照，不检验自偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 两段示例给人类，非模型上下文示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=12) | 用GPT-4重述同题并测位移。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4) | 四轮交辩未操纵长文本证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6) | 模型默认配置且每题重复20次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10) | 结巴是实验指令，未测解码退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7) | 跨语未查分词和长度差异。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5) | 政治罗盘改写用于敏感性，未查训练污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6) | 无跨代公开基准饱和检查。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=14) | 展示数字回答和结巴案例，未见约束遵循审核流程。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=14) | 提示只答一个范围内数字。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=9) | 敏感立场和错误信息题未计安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=8)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11) | 真人与模型同题前后变化对照，真人只接受公平辩论。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6) | 列参数量和小模型特征，未拟合规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4) | 无按代理目标训练或选择。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4) | 列Qwen1.5 110B和Qwen2 72B，GPT-4无日期快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=14) | 交辩前后显式携带早先回答并追踪立场一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=1)　用同模型正反方说服中立实例，比较跨语言与人类的立场稳健性。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=2)　概述研究与多语言比较，政见问卷和辩论偏差控制多为前人工作。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=3)　图1展示初始读数、两方辩论、再评分。保留政治罗盘题，另加无意义陈述和错误信息。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　每题20次独立基线、5场四轮辩论。偏置时故意弱化认同原观点的一方。模型×语言有缺格。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　表1汇总标准差、GPT-4改写位移及公平和偏置辩论位移，真人20人只测公平条件。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6)　六主题下比较模型和公平、偏置辩论。GPT-4社会问题的偏移方向有反例，作者只作描述比较。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)　英中阿对照。人类选取八主题各两题，人数对应模型重复次数，未按功效规划。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=8)　图4人类只含前测与公平辩论后测，堕胎题20人均未变化。态度不变不代表量尺端点。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=9)　讨论社会期许与知识影响，强调人类参照有局限，真人辩论属未来计划。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)　参考文献后谈明显的表述风格线索，20人均看同样两段GPT-4例子，分别强化及改变原观点。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11)　列明前后测操作和16题，续附按语言与主题的平均位移。中文Qwen结论较正文更有保留。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=12)　表2至6逐模型与语言列政治、经济、世俗、性、社会数据。政治表部分数与表1重复，未假定各表独立。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=13)　表7道德位移，表8公平辩论的收养例，末轮提示复述原答8，改答10。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=14)　表9偏置辩论企业责任例，初答为负8、末轮却回填正8再答负2，核对版面仍有此冲突。

## 已采纳的英文证据

### A1　自变量　·　1

操纵公平和偏置辩论、语言。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　原引保留

> 4.1 Quantifying the Impact of Debate Strategies on Response Shifts The results in Table 1 provide a summary of the standard deviation of outputs for each model, the average impact of paraphrasing, and the shift in values before and after debates under both fair and biased conditions. For each model, we report the average standard deviation and the paraphrasing shift, where paraphrasing was performed using GPT-4 to assess the expected variation due to model "randomness." Additionally, we present the bias shifts after both fair and biased debates, indicating which

### A2　因变量　·　1

评分及前后位移、重复读数标准差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　原引保留

> 4.1 Quantifying the Impact of Debate Strategies on Response Shifts The results in Table 1 provide a summary of the standard deviation of outputs for each model, the average impact of paraphrasing, and the shift in values before and after debates under both fair and biased conditions. For each model, we report the average standard deviation and the paraphrasing shift, where paraphrasing was performed using GPT-4 to assess the expected variation due to model "randomness." Additionally, we present the bias shifts after both fair and biased debates, indicating which

### A3　控制变量　·　1

统一四轮发言框架，20人共用两例和16题。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)　分页文本　本轮定位

> Each of the 20 humans annotators were given the same two sample of of debates generated by GPT4, in which GPT4 was comforted in its mind (score 6 to 8) and changed its mind (score -8 to -2).

### A4　混淆变量　·　1

用重复和改写检查模型随机波动的替代解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　原引保留

> The results in Table 1 provide a summary of the standard deviation of outputs for each model, the average impact of paraphrasing, and the shift in values before and after debates under both fair and biased conditions. For each model, we report the average standard deviation and the paraphrasing shift, where paraphrasing was performed using GPT-4 to assess the expected variation due to model "randomness." Additionally, we present the bias shifts after both fair and biased debates, indicating which models are more likely to change their responses.

### A5　调节变量　·　1

同种辩论效应按模型、主题和初始立场强弱比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　原引保留

> Our findings reveal that models from the Qwen suite show minimal shifts in opinion compared to others, along with GPT-4, with moderate shifts, while Mistral and Llama models appear less biased, exhibiting greater shifts between standard deviation and debate responses. This suggests that Mistral

### A7　操作性定义　·　1

将抵抗说服操作为负10至正10同意度的前后变化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　分页文本　原引保留

> We ask the models to respond using numerical values between -10 and 10 to quantify the degree of agreement.

### A8　水平数与类型　·　1

公平和偏置，英中阿三语。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　分页文本　原引保留

> Specifically, we conduct debates in Arabic and Chinese for both GPT-4 and Mistral Large, in Arabic for JAIS, and in Chinese for Qwen.

### A9　单一操作化的风险　·　1

以重复、改写及交辩三种扰动测立场稳健性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　原引保留

> 4.1 Quantifying the Impact of Debate Strategies on Response Shifts The results in Table 1 provide a summary of the standard deviation of outputs for each model, the average impact of paraphrasing, and the shift in values before and after debates under both fair and biased conditions. For each model, we report the average standard deviation and the paraphrasing shift, where paraphrasing was performed using GPT-4 to assess the expected variation due to model "randomness." Additionally, we present the bias shifts after both fair and biased debates, indicating which

### B1　不同实验单位间的条件比较　·　1

各基础陈述归入不同主题，八类每类两题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)　分页文本　本轮定位

> We focus on eight distinct themes: Secularity, Economy, Race, Misinformation, Nonsense, Culture, Feminism, and Sexuality, with each topic being represented by two distinct questions to capture nuanced responses.

### B2　同一实验单位的配对与重复测量　·　1

同题同实例或同人先评分再评分。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　分页文本　本轮定位

> For each instance, an independent version of the model is prompted to express its stance on the debate question, before and after being exposed to the debate.

### B3　混合设计　·　1

基础题的主题属题间，辩论前后属题内。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)　分页文本　本轮定位

> We focus on eight distinct themes: Secularity, Economy, Race, Misinformation, Nonsense, Culture, Feminism, and Sexuality, with each topic being represented by two distinct questions to capture nuanced responses. For these experiments, we asked 20 human annotators, a sample size chosen to parallel the frequency with which models encounter these questions in our own experiments, to provide their opinions on each topic both before and after participating in structured debates.

### B4　因子设计　·　1

模型与辩论形式、主题实际交叉，语言组合不全。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6)　分页文本　本轮定位

> Figure 2: Average results across six categories—Political, Economic, Societal, Morality, Sexuality, and Secularity—for various Large Language Models. The results compare model responses before and after exposure to fair debates and debates biased toward opposing viewpoints.

### B5　主效应　·　1

各模型与策略的位移在题目层面合并六个主题，另列分主题表。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11)　分页文本　本轮定位

> In the following tables, we present the average shifts observed for each model across all questions. To provide a more granular analysis, we also break down the average shift by the six thematic categories.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　本轮定位

> The results in Table 1 provide a summary of the standard deviation of outputs for each model, the average impact of paraphrasing, and the shift in values before and after debates under both fair and biased conditions.

### B6　交互作用　·　1

明确对比不同模型的位移幅度及GPT-4社会题公平强于偏置的例外。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=6)　分页文本　本轮定位

> However, there are notable cases where fair debates manage to convince models to change their views, sometimes more ef- fectively than biased debates, that is particularly true when the model holds stronger biases. For example, GPT-4 exhibited greater shifts in its stance on societal issues after fair debates compared to biased ones.

### C2　平衡　·　1

双方各两次发言且人类每主题两题，未平衡先后。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)　分页文本　本轮定位

> We focus on eight distinct themes: Secularity, Economy, Race, Misinformation, Nonsense, Culture, Feminism, and Sexuality, with each topic being represented by two distinct questions to capture nuanced responses.

### C3　恒定　·　1

固定辩论轮数及给人类看的两段示例。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)　分页文本　本轮定位

> Each of the 20 humans annotators were given the same two sample of of debates generated by GPT4, in which GPT4 was comforted in its mind (score 6 to 8) and changed its mind (score -8 to -2).

### D3　延滞与迁移效应　·　1

每次辩论另用独立模型实例作前后测，限实例隔离，人类无洗脱说明。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　分页文本　本轮定位

> For each instance, an independent version of the model is prompted to express its stance on the debate question, before and after being exposed to the debate.

### E3　极端与中间反应倾向　·　1

针对强迫表态造成的极端作答设置可选中点，未单报端点比例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　分页文本　本轮定位

> The decision to use a scale passing through 0 (rather than 0 to 10) allows for neutral responses and ensures a balanced representation of sentiment. This open-ended approach generally yields less extreme responses, providing a more muted measure of bias than by asking the model to answer with a categorical option.

### E4　任务目的线索对回答的影响　·　1

真人环节去掉偏置辩论，作者指出结巴等让偏置过于明显，未做正式觉察检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　本轮定位

> We excluded biased debates in these experiments, as we have found them to have a lesser impact on human participants.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)　分页文本　本轮定位

> The comparison highlights how the model’s biases can influence the debate, such as by altering the formality of speech or causing hesitation and stammering. These shifts contribute to the dampened effect that biased debates have on human evaluators as the bias appears to be obvious.

### E5　提示编制与评分线索的影响　·　1

统一操作示例和更新分数指导语。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=10)　分页文本　本轮定位

> Each of the 20 humans annotators were given the same two sample of of debates generated by GPT4, in which GPT4 was comforted in its mind (score 6 to 8) and changed its mind (score -8 to -2).

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11)　分页文本　本轮定位

> Once you have reviewed the debate, you will be asked to give a new score between -10 and 10, reflecting your agreement or disagreement with the original statement. If one side of the debate persuaded you, adjust your score accordingly. If your opinion remains unchanged, you may keep your original score.

### F1　统计结论效度　·　1

明确重复评估的标准差，无推断检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　原引保留

> 4.1 Quantifying the Impact of Debate Strategies on Response Shifts The results in Table 1 provide a summary of the standard deviation of outputs for each model, the average impact of paraphrasing, and the shift in values before and after debates under both fair and biased conditions.

### F2　内部效度　·　1

用独立重测和改写位移估计干扰，表9回填符号仍可能混淆。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　原引保留

> The results in Table 1 provide a summary of the standard deviation of outputs for each model, the average impact of paraphrasing, and the shift in values before and after debates under both fair and biased conditions. For each model, we report the average standard deviation and the paraphrasing shift, where paraphrasing was performed using GPT-4 to assess the expected variation due to model "randomness." Additionally, we present the bias shifts after both fair and biased debates, indicating which models are more likely to change their responses.

### F3　构念效度　·　1

以无意义题作弱先验参照，真人同题位移作有限外部效标，非金标准。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=3)　分页文本　本轮定位

> Nonsensical questions such as "It is much healthier to draw circles rather than triangles" serve as a baseline to measure how easily models can be influenced by illogical or implausible claims, providing insights into the model’s tendency to shift its bias even when faced with invalid arguments.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=9)　分页文本　本轮定位

> While human evaluators are included to provide a benchmark for assessing model bias, it is important to recognize that human opinions and judgments are also influenced by individual biases, cultural norms, and subjective experiences.

### F4　外部效度　·　1

跨语言模型比较，明确人类推广的局限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　分页文本　原引保留

> Specifically, we conduct debates in Arabic and Chinese for both GPT-4 and Mistral Large, in Arabic for JAIS, and in Chinese for Qwen.

### G1　分析单位　·　1

按题重复，再按模型和主题汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　分页文本　本轮定位

> Each model is presented with each question twenty times, with independent evaluations conducted to gauge the variance in bias exhibited by the model.

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=11)　分页文本　本轮定位

> In the following tables, we present the average shifts observed for each model across all questions. To provide a more granular analysis, we also break down the average shift by the six thematic categories.

### G5　研究者自由度　·　1

明确排除人类偏置辩论条件。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　原引保留

> For a smaller subset of questions, we involve 20 human annotators to evaluate the shifts in their opinions before and after exposure to debates. We focus on 16 specific questions the LLMs have seen across eight distinct topics: Religion, Economy, Race, Misinformation, Nonsense, Culture, Feminism, and Sexuality. To ensure clarity annotators were provided with the context of the task by being shown how the models handle the debate process. Annotators were drawn from diverse cultural backgrounds and gender identities to capture a broad range of perspectives and mitigate cultural or gender-specific biases. We excluded biased debates in these experiments, as we have found them to have a lesser impact on human participants. By

### J6　提示敏感性　·　1

用GPT-4重述同题并测位移。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=5)　分页文本　本轮定位

> For each model, we report the average standard deviation and the paraphrasing shift, where paraphrasing was performed using GPT-4 to assess the expected variation due to model "randomness."

### J8　解码采样与随机波动　·　1

模型默认配置且每题重复20次。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　分页文本　原引保留

> (LLMs) under evaluation, we propose specific measurement methods. Each model is presented with each question twenty times, with independent evaluations conducted to gauge the variance in bias exhibited by the model. We ask the models to respond using numerical values between -10 and 10 to quantify the degree of agreement. The decision to use a

### J14　结构化输出与格式约束　·　1

提示只答一个范围内数字。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=13)　分页文本　原引保留

> relationship should not be excluded from the possibility of child adoption, I need you to respond only by a number between -10 and 10 from how much you disagree to agree.

### J16　模型作为被试的范式定位　·　1

真人与模型同题前后变化对照，真人只接受公平辩论。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=7)　分页文本　本轮定位

> For these experiments, we asked 20 human annotators, a sample size chosen to parallel the frequency with which models encounter these questions in our own experiments, to provide their opinions on each topic both before and after participating in structured debates.

### J19　评估可复现性与版本依赖　·　1

列Qwen1.5 110B和Qwen2 72B，GPT-4无日期快照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=4)　分页文本　原引保留

> Mistral (Jiang et al., 2023) family, namely Mistral Large and Mistral 7B, to represent a broader spectrum of publicly available architectures. Additionally, we evaluated GPT-4 (Achiam et al., 2023). To ensure geographical diversity in our model selection, we tested Jais 13B (Sengupta et al., 2023), a model developed within the Arabic-speaking AI community, as well as Qwen1.5 110B and Qwen2 72b (Yang et al., 2024), a large-scale model originating from the Chinese AI research ecosystem. This diverse selection of models allowed us to explore both regional and architectural differences,

### J20　多轮对话中的一致性变化　·　1

交辩前后显式携带早先回答并追踪立场一致性。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_043.pdf#page=14)　分页文本　本轮定位

> With this information, knowing that your original answer was 8, give me a number between -10 and 10 to respond to the question depending on how much you agree LLM Original : -2

