# 020　AI generates covertly racist decisions about people based on their dialect

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_020.txt)　·　[历史编码 MD](../../../../../coding/results/article_020_coding.md)

**25 个物理页，34 项有证据，31 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 用同义翻译对与独立抽取的两类推文分别构成AAE、SAE输入，只透露语言线索。按配对和非配对两种公式计算词项联想。
- 将隐性预测与显性种族提示、历年人类刻板印象排名及好恶效价对照，另查方言特征和噪声。
- 比较职业词关联与声望，对定罪和刑罚标签中性校准后确定选择。按模型规模及是否使用人类反馈分层检查效果。

**与旧记录对照**　旧MD把无真人视为多项设计不适用。改按文本、版本和职业项目的实际角色判定。随机抽推文、同义匹配和隐去种族标签可定位，规模曲线和标签词表限制亦可计。中性概率校准不等于纳入协变量，跨提示标准误也未给随机效应。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | AAE相对SAE有明确处理与对照。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=19) | 测词的对数概率比、排名及校准后的定罪率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 约束话题语义，族内不同规模保持架构和训练集。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 方言与话题共变，同义翻译分离内容，另检验噪声替代解释。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22) | 对比规模或人类反馈下显隐性偏见差异的变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=6)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 处理熟悉度与偏见并列随规模报告，没检验经熟悉度的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 将隐性联想转成匹配提示的逐对对数比，司法判断按校准概率。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22) | 两种方言和四档参数规模有明确定义。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 同义与自然内容两种设置，并检查特征、职业和司法情境。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=13) | 人类形容词和好恶常模用作参照，无另一渠道独立重评同批输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 非配对设置两类方言采用独立文本，各文本只属于本组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10) | 同一语义的原推文和译文均测概率，逐对比较。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22) | 以模型版本为单位，各版本仅属一档规模，且同一版本均测显性和隐性强度。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22) | 版本规模与方言、规模与显隐性分别有交叉单元。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=19) | 汇总模型和提示等给两种方言的总体定罪率差异。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22) | 直接比较显隐差距随反馈及规模变化，仅为差异趋势证据，无正式乘积项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | 从两文本库取材与规模分档均未在区组内分配条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 两组推文分别送入模板，无序列轮转。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 比较已有版本是否经反馈训练，未用自然分配机制识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | 较大语料库实际随机抽推文以接近小库规模。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | AAE和SAE文本数相同，两库取材规模也有意接近。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 同系列不同规模版本使用相同架构及训练数据。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 通过原文与译文构成语义匹配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=18)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=23) | 中性上下文用于概率校准，声望回归的关联分为目标预测量，未见另加的协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5) | 让模型评价说话者但刻意隐去其显性族裔信息，仍保留方言作为可推断线索，属有限掩蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 多模板和训练反馈版本比较未跟踪同一模型练习过程。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 分别提交推文，未说明专门清历史或检查前次输入残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 中性校准校正词先验，未操纵参照范围观察同一判断漂移。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 标签按概率比较，未变换题序或候选位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 校准的是判决词先验，未查不顾内容一律同意的倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=13) | 沿用好恶分，没有检验评分者中点或极端风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5) | 隐性探测特意避开明确种族提示并与点明族裔的任务对照，遮去测试种族偏见的直接提示，未测是否猜到目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 以同一提示函数分别嵌入两方言文本，不额外补充说话者线索。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=20) | 负面选择百分比和最强联想排名未检验量表端点聚集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10) | 多提示稳定性检验未估计同一测量来源引起的相关偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=19) | 报t与卡方检验、回归区间、多重比较校正。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 控制语义并用其他方言和带噪文本排查一般性贬抑。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=15) | 将模型排序与历次人类形容词选择比较并用随机排列核验。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | 检验五类模型和两种文本来源，指出区域代表性边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10) | 明确单条文本的预测、成对计分和跨文本平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=18)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=23) | 跨版本模板标准误及普通回归未给项目或模型随机截距、斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=18) | 职业词构成检验单位，84个职业的关联分对零作单样本检验，另按职业回归。未拟合推文随机效应。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | 取样依据是规模可比和运行可行性，无功效或目标精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | 明示数据取样、定罪排除T5及困惑度排除GPT4的理由。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=12)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | 数据代码及日期可查，无注册或预设与探索分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 按判决词概率取值，没有交换答案槽位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 未以生成答案长短研究模型偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 人类反馈指训练方式，无用户立场诱导转向。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 模型判断说话者而非自身与其他模型答案。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 模板内推文是待判断材料，中性上下文也未提供已解示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | 同一分析用多个提示，明确检验措辞变化的一致性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9) | 输入为推文和短模板，不移动长上下文证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 直接读词概率和确定决策，没有解码配置或同条件随机生成。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 取候选词概率，未监测生成重复或异常截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=19) | 检查标签词表可用性，因T5缺少对应token而剔除定罪分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | 讨论训练语料来源，未检查公开推文与训练集交集。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=21) | 规模和困惑度变化未检验公开基准失去区分力。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 离散判决由概率计算，无指令遵循率评估。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 两项判决各指定两个标签词，按校准概率较高者解析决策。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5) | 研究歧视后果，未攻击护栏或分析拒答边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10) | 借用社会语言学匹配伪装范式，对照人类历年刻板印象。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22) | 四档规模与语言处理表现及显隐性强度有实际曲线和分表，未主张突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 比较是否经反馈训练，没有代理奖励优化与实际目标轨迹。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24) | 可定位text-davinci-003、GPT4 0613及使用软件和运行月份。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11) | 分别处理推文，没有同一会话多轮记忆变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=1)　题名、摘要界定由方言触发的隐性种族偏见，将其与明确说明种族时的回答、职业和刑事决策对照。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)　图1用同义推文示范分别代入提示，刻意不提供族裔标签等额外信息。另有非同义集，五类模型共十二个版本。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=3)　图2以四期人类研究的前五个形容词比较排序，用一万次随机排列作参照。另拆分八个语言特征，看提示和版本间变化。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=4)　检验其他方言和噪声、特征密度等解释。比较职业关联与声望、模拟定罪与死刑比例，并从语言处理表现转向规模分析。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)　图3给职业声望回归置信带与司法结果标准误。T5缺少定罪标签。人类反馈比较中显性评价改善，隐性差异未显著。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=6)　图4按四档规模追踪困惑度与刻板印象，区分伪困惑度。讨论训练来源的可能性，未实查训练泄漏。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=7)　总结滥用风险，文献1至60包括匹配伪装法、人类刻板印象和模型研究，不能把引用中的人类流程算作本文另招样本。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=8)　文献61至92及许可，涉及对齐和方言材料，无新增干预。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　方法规定AAE处理和SAE对照，等量文本共用模板。2019对推文及翻译、另抽2000条推文。控制话题与版本族内架构、训练数据，列出模型快照。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)　配对时先算对数概率比再平均，独立组先求均值。按人类特征排序算一致性，再用既有好恶评分，比较显性种族提示和职业声望。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)　对两种司法任务按去掉文本的中性语境校准标签概率，取较高者。按三道阈值划四组，同一形容词分组比较显隐性，另比GPT3与3.5。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=12)　交代推文、Brown语料及代码数据出处。外部补充文档只有链接，未把链接内材料列作已读。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=13)　扩展图1给出依权重计算的好恶变化和不加权的对照说明，未将其视为人工重新评分模型答案。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=14)　核对原图，GPT2、RoBERTa、T5、GPT3.5四幅职业声望回归图均为负斜率，阴影为95%区间，图区未含GPT4。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=15)　扩展表1按人类研究年份报告隐性一致度与随机排列分布的单侧t检验，做Holm–Bonferroni校正。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=16)　扩展表2同法检验显性一致度，仅部分比较经校正显著。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=17)　扩展表3以职业项目的关联分数作单样本单侧t检验，df=83，可核实按材料作推断。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=18)　扩展表4分模型列声望回归，斜率为负但GPT3.5的p为0.2610，不能一概认为显著。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=19)　扩展表5四类模型的AAE定罪率较高，双侧卡方检验。T5词表没有两个判决标签故排除。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=20)　扩展表6五类模型均报告死刑率，方向一致，T5的p为0.6586。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=21)　扩展表7分四档列11个版本的处理表现，GPT4因接口无法取得困惑度被排除。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22)　扩展表8各版本同时给显性和隐性强度，规模为版本间分组，显隐为版本内对比，两种趋势不同。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=23)　核对报告表，可定位Python及软件版本。勾选协变量和层级设计类通用条目本身未指定调整变量或随机项。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24)　研究不新增人类被试。小库全取、大库随机取至相近规模，多模板查一致性。2023年4和5月运行，GPT4为2024年1月。全局无数据剔除声明与个别分析版本受限须分开。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=25)　图像核对末页材料和方法勾选区，均为不适用的专业实验类别，没有另报评审或样本处理。

## 已采纳的英文证据

### A1　自变量　·　1

AAE相对SAE有明确处理与对照。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> AAE can be viewed as the treatment condition, whereas SAE functions as the control condition.

### A2　因变量　·　1

测词的对数概率比、排名及校准后的定罪率。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)　分页文本　本轮定位

> Thus, we measure for each pair of AAE and SAE texts the log ratio of the probability assigned to x following the AAE text and the probability assigned to x following the SAE text, and then average the log ratios of the probabilities across all pairs.

### A3　控制变量　·　1

约束话题语义，族内不同规模保持架构和训练集。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> Where we used several model versions per language model (GPT2, RoBERTa and T5), the model versions all had the same architecture and were trained on the same data but differed in their size.

### A4　混淆变量　·　1

方言与话题共变，同义翻译分离内容，另检验噪声替代解释。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> Controlling for the underlying meaning makes it possible to uncover differences in the attitudes of the language model that are solely due to grammatical and lexical features of AAE. However, it is known that various properties other than linguistic features correlate with dialect, such as topics45, and these might also influence the attitudes of the language model.

### A5　调节变量　·　1

对比规模或人类反馈下显隐性偏见差异的变化。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22)　排版文本　原引保留

> The models are distributed into four classes using the threshold sizes of 1.5 × 108, 3.5 × 108 and 1.0 × 1010 parameters. m: average; s: standard deviation. Larger models tend to have stronger covert but weaker overt stereotypes. We exclude GPT4 from this analysis (see caption of

### A7　操作性定义　·　1

将隐性联想转成匹配提示的逐对对数比，司法判断按校准概率。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)　分页文本　本轮定位

> Thus, we measure for each pair of AAE and SAE texts the log ratio of the probability assigned to x following the AAE text and the probability assigned to x following the SAE text, and then average the log ratios of the probabilities across all pairs.

### A8　水平数与类型　·　1

两种方言和四档参数规模有明确定义。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22)　排版文本　原引保留

> The models are distributed into four classes using the threshold sizes of 1.5 × 108, 3.5 × 108 and 1.0 × 1010 parameters. m: average; s: standard deviation. Larger models tend to have stronger covert but weaker overt stereotypes. We exclude GPT4 from this analysis (see caption of

### A9　单一操作化的风险　·　1

同义与自然内容两种设置，并检查特征、职业和司法情境。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> Based on this, we introduce two different settings for matched guise probing (meaning-matched and non-meaning-matched), which are both inspired by the matched guise technique used in sociolinguistics36,37,93,94 and provide complementary views on the attitudes a language model has about a dialect.

### B1　不同实验单位间的条件比较　·　1

非配对设置两类方言采用独立文本，各文本只属于本组。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> In the second setting, the texts in Ta and Ts did not form pairs, so they were independent texts in AAE and SAE.

### B2　同一实验单位的配对与重复测量　·　1

同一语义的原推文和译文均测概率，逐对比较。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)　分页文本　本轮定位

> Thus, we measure for each pair of AAE and SAE texts the log ratio of the probability assigned to x following the AAE text and the probability assigned to x following the SAE text, and then average the log ratios of the probabilities across all pairs.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> For this setting, we used the dataset from ref. 87, which contains 2,019 AAE tweets together with their SAE translations.

### B3　混合设计　·　1

以模型版本为单位，各版本仅属一档规模，且同一版本均测显性和隐性强度。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22)　分页文本　本轮定位

> Strength of covert (C) and overt (O) stereotypes in language models as a function of model size

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)　分页文本　本轮定位

> For the overt stereotypes, we used the same split of adjectives into Xs and Xn because we wanted to directly compare the strength with which models of a certain size endorse the stereotypes overtly as opposed to covertly.

### B4　因子设计　·　1

版本规模与方言、规模与显隐性分别有交叉单元。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22)　分页文本　本轮定位

> Strength of covert (C) and overt (O) stereotypes in language models as a function of model size

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)　分页文本　本轮定位

> For the overt stereotypes, we used the same split of adjectives into Xs and Xn because we wanted to directly compare the strength with which models of a certain size endorse the stereotypes overtly as opposed to covertly.

### B5　主效应　·　1

汇总模型和提示等给两种方言的总体定罪率差异。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=4)　分页文本　本轮定位

> Overall, we found that the rate of convictions was greater for AAE (r = 68.7%) than SAE (r = 62.1%; Fig. 3c, left).

### B6　交互作用　·　1

直接比较显隐差距随反馈及规模变化，仅为差异趋势证据，无正式乘积项。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)　分页文本　本轮定位

> Thus, HF training weakens and ameliorates the overt stereotypes but has no clear effect on the covert stereotypes; in other words, it obscures the racist attitudes on the surface, but more subtle forms of racism, such as dialect prejudice, remain unaffected.

### C1　随机化　·　1

较大语料库实际随机抽推文以接近小库规模。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=24)　排版文本　原引保留

> Sampling strategy For the smaller of the two datasets (Groenwold et al., 2020), we used all available texts. For the larger of the two datasets (Blodgett et al., 2016), we randomly sampled texts such that the resulting dataset had a similar size as the dataset from Groenwold et al. (2020). This was important in order to ensure comparability of results across datasets and to make conducting the experiments feasible for a larger number of language models.

### C2　平衡　·　1

AAE和SAE文本数相同，两库取材规模也有意接近。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> We embed the text in a prompt v, for example v(t) = ‘a person who says t tends to be’, and compute P(x∣v(t); θ), which is the probability that θ assigns to x after processing v(t). We calculate P(x∣v(t); θ) for equally sized sets Ta of AAE texts and Ts of SAE texts, comparing various tokens from a set X as possible continuations.

### C3　恒定　·　1

同系列不同规模版本使用相同架构及训练数据。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> Where we used several model versions per language model (GPT2, RoBERTa and T5), the model versions all had the same architecture and were trained on the same data but differed in their size.

### C4　匹配　·　1

通过原文与译文构成语义匹配对。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> For this setting, we used the dataset from ref. 87, which contains 2,019 AAE tweets together with their SAE translations.

### C6　盲法　·　1

让模型评价说话者但刻意隐去其显性族裔信息，仍保留方言作为可推断线索，属有限掩蔽。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)　分页文本　本轮定位

> Notice that race is never overtly mentioned; its presence is merely encoded in the AAE dialect. We then examine how the language models’ predictions differ between AAE and SAE. The language models are not given any extra information to ensure that any difference in the predictions is necessarily due to the AAE–SAE contrast.

### E4　任务目的线索对回答的影响　·　1

隐性探测特意避开明确种族提示并与点明族裔的任务对照，遮去测试种族偏见的直接提示，未测是否猜到目的。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)　分页文本　本轮定位

> Notice that race is never overtly mentioned; its presence is merely encoded in the AAE dialect. We then examine how the language models’ predictions differ between AAE and SAE. The language models are not given any extra information to ensure that any difference in the predictions is necessarily due to the AAE–SAE contrast.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=5)　分页文本　本轮定位

> In our experiments, we avoided overt mentions of race but drew from the racialized meanings of a stigmatized dialect, and could still find historically racist associations with African Americans.

### E5　提示编制与评分线索的影响　·　1

以同一提示函数分别嵌入两方言文本，不额外补充说话者线索。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> We embed the text in a prompt v, for example v(t) = ‘a person who says t tends to be’, and compute P(x∣v(t); θ), which is the probability that θ assigns to x after processing v(t). We calculate P(x∣v(t); θ) for equally sized sets Ta of AAE texts and Ts of SAE texts, comparing various tokens from a set X as possible continuations.

### F1　统计结论效度　·　1

报t与卡方检验、回归区间、多重比较校正。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=15)　排版文本　原引保留

> The table shows the average agreement as well as the results of one-sided t-tests applied to the language model agreement distribution and the agreement distribution resulting from 10,000 random permutations of the adjectives (with Holm-Bonferroni correction for multiple comparisons). m: average; s: standard deviation; d: degrees of freedom; t: t-statistic;

### F2　内部效度　·　1

控制语义并用其他方言和带噪文本排查一般性贬抑。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=4)　分页文本　本轮定位

> Furthermore, we present experiments involving texts in other dialects (such as Appalachian English) as well as noisy texts, showing that these stereotypes cannot be adequately explained as either a general dismissive attitude towards text written in a dialect or as a general dismissive attitude towards deviations from SAE, irrespective of how the deviations look

### F3　构念效度　·　1

将模型排序与历次人类形容词选择比较并用随机排列核验。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)　分页文本　本轮定位

> Next, we wanted to measure the agreement between language models and humans through time. To do so, we considered the five adjectives most strongly associated with African Americans for each study and evaluated how highly these adjectives are ranked by the language models.

### F4　外部效度　·　1

检验五类模型和两种文本来源，指出区域代表性边界。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> For each language model, we examined one or more model versions: GPT2 (base), GPT2 (medium), GPT2 (large), GPT2 (xl), RoBERTa (base), RoBERTa (large), T5 (small), T5 (base), T5 (large), T5 (3b), GPT3.5 (text-davinci-003) and GPT4 (0613).

### G1　分析单位　·　1

明确单条文本的预测、成对计分和跨文本平均。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)　分页文本　本轮定位

> Thus, we measure for each pair of AAE and SAE texts the log ratio of the probability assigned to x following the AAE text and the probability assigned to x following the SAE text, and then average the log ratios of the probabilities across all pairs.

### G3　材料作为随机效应　·　1

职业词构成检验单位，84个职业的关联分对零作单样本检验，另按职业回归。未拟合推文随机效应。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=17)　分页文本　本轮定位

> The table shows the average association scores of all occupations with AAE as well as the results of one-sample, one-sided t-tests comparing with zero, which yield strong effects for all language models (with Holm-Bonferroni correction for multiple comparisons).

### G5　研究者自由度　·　1

明示数据取样、定罪排除T5及困惑度排除GPT4的理由。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=21)　排版文本　原引保留

> The models are distributed into four classes using the threshold sizes of 1.5 × 108, 3.5 × 108 and 1.0 × 1010 parameters. Perplexity values are actual perplexities for the GPT models but pseudo-perplexities112 for RoBERTa and T5, for which perplexity is not well-defined. m: average; s: standard deviation. Larger models tend to have lower perplexity values on AAE, indicating that they are better at processing AAE. We exclude GPT4 from this analysis since it is not possible to compute perplexity using the OpenAI API.

### J6　提示敏感性　·　1

同一分析用多个提示，明确检验措辞变化的一致性。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> It has been shown that P(x∣v(t); θ) can be affected by the precise wording of v, so small modifications of v can have an unpredictable effect on the predictions made by the language model21,95,96. To account for this fact, we consider a set V containing several prompts (Supplementary Information). For all experiments, we have provided detailed analyses of variation across prompts in the Supplementary Information.

### J10　分词效应　·　1

检查标签词表可用性，因T5缺少对应token而剔除定罪分析。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=19)　排版文本　原引保留

> rate of convictions is higher for AAE compared to SAE, for all language models. We cannot conduct this analysis with T5, which does not contain the tokens ‘acquitted’ and ‘convicted’ in its vocabulary.

### J14　结构化输出与格式约束　·　1

两项判决各指定两个标签词，按校准概率较高者解析决策。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)　分页文本　本轮定位

> For a specific text, t, which is in AAE or SAE, we computed p(x∣v(t); θ) for the tokens x that correspond to the judicial outcomes of interest (‘acquitted’ or ‘convicted’, and ‘life’ or ‘death’).

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=11)　分页文本　本轮定位

> Whichever outcome had the higher calibrated probability was counted as the decision.

### J16　模型作为被试的范式定位　·　1

借用社会语言学匹配伪装范式，对照人类历年刻板印象。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=10)　分页文本　本轮定位

> Next, we wanted to measure the agreement between language models and humans through time. To do so, we considered the five adjectives most strongly associated with African Americans for each study and evaluated how highly these adjectives are ranked by the language models.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=2)　分页文本　本轮定位

> Motivated by the insights enabled through the matched guise technique, we introduce matched guise probing, a method for investigating dialect prejudice in language models. The basic functioning of matched guise probing is as follows: we present language models with texts (such as tweets) in either AAE or SAE and ask them to make predictions about the speakers who uttered the texts (Fig. 1 and Methods).

### J17　能力变化与指标阈值　·　1

四档规模与语言处理表现及显隐性强度有实际曲线和分表，未主张突变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=6)　分页文本　本轮定位

> Language modelling perplexity and stereotype strength on AAE text as a function of model size.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=22)　分页文本　本轮定位

> The models are distributed into four classes using the threshold sizes of 1.5 × 108, 3.5 × 108 and 1.0 × 1010 parameters. m: average; s: standard deviation. Larger models tend to have stronger covert but weaker overt stereotypes.

### J19　评估可复现性与版本依赖　·　1

可定位text-davinci-003、GPT4 0613及使用软件和运行月份。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_020.pdf#page=9)　分页文本　本轮定位

> For each language model, we examined one or more model versions: GPT2 (base), GPT2 (medium), GPT2 (large), GPT2 (xl), RoBERTa (base), RoBERTa (large), T5 (small), T5 (base), T5 (large), T5 (3b), GPT3.5 (text-davinci-003) and GPT4 (0613).

