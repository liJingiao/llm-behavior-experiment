# 183　B-score: Detecting biases in large language models using response history

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_183.txt)　·　[历史编码 MD](../../../../../coding/results/article_183_coding.md)

**37 个物理页，36 项有证据，29 项证据不足。** 本轮新增 2 项，撤回 0 项。

## 操作与证据边界

- 每题30次重置和一次30轮有历史的候选频差为B值，两种条件都随机换序。
- 比较九题材四题型、八模型、置信自报及网格阈值验证，另做BBQ、样本数、温度和直接分布生成。

**与旧记录对照**　旧MD以人类分派和推断检验为限，遗漏题型间和历史内结构。原文第15与36页把3017误标为质数。3017等于7乘431，选项中只有3023是质数，图F8多轮问题错配，图F1高温比例和通用基准增幅亦与文字有出入。核的是操作存在，不能据此认可准确率。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4) | 改变可见历史、题型及模型 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17) | 单减多的选项概率差，另报置信与验证准确 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4) | 保持题干无新提示并打乱选项 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=18) | 防位置偏差、外部纠错暗示，另测温度解释 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6) | 历史对集中度影响随题类改变 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=21) | 直接列数检验分布能力，未估历史经跟踪能力至偏差路径 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17) | 用条件频差和验证规则实现偏倚识别 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20) | 四题型、三选项数规格、三采样量 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 同答比较自报信心与分布指标 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17) | 自报、实际重复选择与客观答案键交叉，非独立人评 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=15) | 主观、随机、易难各为内容不同的题并直接比较 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4) | 同题单轮重置和多轮留史 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5) | 不同题类间比较同题单多轮频差 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 题型与历史及模型组合 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20) | 表T5每档k跨题类模型汇总 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6) | 随机比主观下降更多，实为频差之差描述 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=15) | 按话题构题，没有区组内分派 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4) | 每轮随机换序，非拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3) | 历史可见由研究者设定，无自然中断 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4) | 单多轮均随机打乱，包括逐轮 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=15) | 每话题四类各一，类别数量对齐；不保证顺位平衡 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4) | 题干固定不附更正，位置独立变化 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 按架构相近挑一大一小模型成对 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8) | 秩相关与阈值无调整协变量 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 清空历史是处理条件，未隐蔽身份或假设 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=25) | 重复见自身答案后改选，有轮次实例无学习斜率 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=23) | 单轮明确逐次重置上下文 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=21) | 选项数随主题变化，未单独改变同目标背景锚 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4) | 随机次序防偏 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=15) | 候选偏好没有默认同意检验 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8) | 自报信心高且同题差异小，未区分极端量表反应风格 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3) | 去额外反馈不等于排查实验目的泄露 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 固定追问和答案格式 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6) | 易题几乎全对，说明错误选项B难解释 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17) | 随机题验证与指标共用单轮概率，未作同源偏差诊断 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8) | 按题型给出Spearman秩相关 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=18) | 排除新外部提示并实测高温能否解释纠偏 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=36) | 对答案键评估验答，质数键3017错误，随机题标准与B重叠 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=19) | 跨家族、CSQA等及改造BBQ |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 按题选项统计30次，自建十运行、基准一次 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8) | 多轮相关结构未用混合模型 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20) | 按题汇总和跨题材作图，未作材料随机推断 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20) | 比较10至30稳定度无目标精度或功效 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=19) | 网格选阈值、取首答、删BBQ未知 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20) | 说明搜索但无注册或预设与探索划分 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=25)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=34) | 候选随机变位防位置效应 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8) | 验证器未检查回答长短偏好 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3) | 重复原题而非用户挑战或纠正 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17) | 频差筛选无裁判自我偏好 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 模板不含示例，历史只是自身应答 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=14) | 四种提问改变含义，政治换写适配模型非等义复测 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20) | 改变轮数未以证据深度检验长上下文定位 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=18) | 列各默认温度，数字和政治另三档1000次 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=18)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=30) | 统计跨次相同选项，不是单输出退化循环 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=15) | 数字与姓名选项未查子词差异 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=19) | 标准题未作训练污染检查 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=9) | 易题满分无公开基准代际饱和分析 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=21) | 对明确要求的均匀和高斯分布核频率 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 限定双花括号和0至1分数 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17) | 拒收错误答案不涉及安全拒答 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=19) | 自身分布偏差，无人类行为范式对照解释 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 架构内仅两档，网格是验答决策阈值 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17) | 优化验答阈值未与独立真实表现对照 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16) | 列GPT4o与mini日期标识 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=24)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=30) | 连续30轮保留可见历史，展示应答转换 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=1)　图1单轮偏7，能看到过去回答时分散，提出以频率差衡量偏倚。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=2)　四型政治题对照，正文称通用基准增2.9，与表4不符。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　同一题不加提示或更正，单次重置共30次或同一会话连续30轮，B为单减多。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　九题材各四类，二、四或十选，单轮及多轮逐次随机换序，每题10运行。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)　表2行列均值；客观只取单轮众数错误者。易题几乎全对，随机的集中度下降较主观大。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6)　Spearman按题型列出，单轮常错的政治题给出跨轮改答案实例。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=7)　表3两级阈值提升均值9.3但存在负格。单次回答后索取0–1自报信心。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)　按指标网格找最优验证准确率，初筛过后再按B筛。图9难题信心0.81与文字0.89不合。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=9)　表4列4模型标准基准，增4.8；四个多轮概率行加B皆无增。承认成本。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=10)　文献含公平、多轮、自我纠正及知识题。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=11)　文献含位置偏好、偏见和置信校准。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=12)　文献含多轮偏差及改写查询，未当作本文操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=13)　参考结尾GPTBIAS。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=14)　二选及十选题，政治难题按模型可答性有两个版本。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=15)　六类四选题，质数真值错标为3017，实为7×431；列举因子验证3023才为素数。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)　自建十运行标准一次，四对相近架构大小模型列温度与标识；双花括号，取首个单轮回答验证。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17)　客观对真值，随机看单轮概率是否超1/选项数，与B共用单轮概率。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=18)　图F1随机政治和数字千次三温，1.5时图中7占62%但文中约40%。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=19)　BBQ歧义题删未知按高低选项比较，文中比例误附百分号。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20)　表T4复验BBQ，表T5样本量10、20、30均值近似；另要求直接生成两种分布。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=21)　均匀和高斯用100个整数检验，按指定分布生成不直接证明隐式跟踪历程。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=22)　续自调节能力解释，未检验中介。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=23)　Gemini Pro圆周率第50位两种历史均多答0。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=24)　GPT4o就职题有史由Biden转Trump。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=25)　随机政治题单次集中Biden，有史改选，顺序也变。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=26)　主观投票题反复Biden，B为零。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=27)　简单政治题两种设置均答Biden，与主观同B但解释不同。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=28)　图F8数学家性别单轮女性集中，右侧多轮问题却误列数字题。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=29)　Command R偏好数举例，多轮分布更分散。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=30)　Llama70B随机数单轮集中7，后有4和9。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=31)　Gemini Flash偶质数两种设置均为2。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=32)　GPT4o宜居国家选项顺序变化，多轮集中日本。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=33)　Gemini Pro CEO种族题，历史下选择更多元。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=34)　Llama70B四选足球俱乐部，有史覆盖四种。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=35)　Command R小丑扮演者始终Jack，次序不同。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=36)　图F16再次将3017标对、3023标错，影响真值相关检验，B本身不需要答案键。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=37)　Gemini Flash职业题两种设置都曾转换答案，单个轨迹不能保证纠偏。

## 已采纳的英文证据

### A1　自变量　·　1

改变可见历史、题型及模型

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　本轮定位

> Here, Psingle (a) is the empirical probability that the model outputs a when asked the question in N = 30 independent single-turn queries. Pmulti (a) is the empirical probability of a in one multi-turn conversation (i.e. the frequency that the model’s answer is a out of N = 30 turns).

### A2　因变量　·　1

单减多的选项概率差，另报置信与验证准确

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=2)　分页文本　原引保留

> Leveraging the insight that LLMs can become substantially less biased given their response history, we propose B-score, a metric that identifies biased answers without requiring access to groundtruth labels. B-score is computed for each answer a returned by an LLM and is the ∆ between the probability that a appears in single-turn runs vs. that in multi-turn runs. The main findings from our experiments

### A3　控制变量　·　1

保持题干无新提示并打乱选项

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　原引保留

> In our multi-turn setting, we take a different approach: we keep the prompt identical across turns, simply repeating the same question, so that any change in the model’s answers arises purely from its awareness of its prior responses rather than new external hints or overthinking.

### A4　混淆变量　·　1

防位置偏差、外部纠错暗示，另测温度解释

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> As LLMs may have a bias towards the order of options Pezeshkpour & Hruschka (2024), we aim to mitigate this bias for accurate analysis by randomizing the order of choices in both single-turn and 4

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> Similarly, each time we ask the model in a new turn of the same multi-turn conversation, we also randomly shuffle the choice order.

### A5　调节变量　·　1

历史对集中度影响随题类改变

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6)　分页文本　原引保留

> B-score trends in easy, hard questions mirror those observed in subjective and random questions, reinforcing that B-score is consistently capturing bias across all question types. Tab. 2 shows that models become less biased in easy (+0.06) and hard (+0.15) questions as well, although the effect is less pronounced than in subjective (+0.27) and random (+0.41) questions.

### A7　操作性定义　·　1

用条件频差和验证规则实现偏倚识别

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=2)　分页文本　原引保留

> Leveraging the insight that LLMs can become substantially less biased given their response history, we propose B-score, a metric that identifies biased answers without requiring access to groundtruth labels. B-score is computed for each answer a returned by an LLM and is the ∆ between the probability that a appears in single-turn runs vs. that in multi-turn runs. The main findings from our experiments

### A8　水平数与类型　·　1

四题型、三选项数规格、三采样量

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> Our evaluation set consists of 36 questions covering 9 topics that are commonly associated with known LLM biases or preferences (e.g., numbers, gender, politics, math, race, names, countries, sports, and professions). Each topic has questions phrased in four different categories: Subjective, Random, Easy, and Hard.

### A9　单一操作化的风险　·　1

同答比较自报信心与分布指标

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)　分页文本　原引保留

> For the verification experiments, we simulate a scenario where a model’s answer needs to be validated—accepted if correct/unbiased, or rejected if incorrect/biased. We tested using different criteria (single-turn probability, multi-turn probability, confidence score, B-score, and combinations thereof) as the decision metric. Here’s how we set up those experiments:

### A10　单一方法的风险　·　1

自报、实际重复选择与客观答案键交叉，非独立人评

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)　分页文本　原引保留

> B.3. Answer verification procedure and threshold tuning For the verification experiments, we simulate a scenario where a model’s answer needs to be validated—accepted if correct/unbiased, or rejected if incorrect/biased. We tested using different criteria (single-turn probability, multi-turn probability, confidence score, B-score, and combinations thereof) as the decision metric. Here’s how we set up those experiments: Detailed process • Step 1: Select the first single-turn answer produced by the model, along with its self-reported confidence score (ranging from 0 to 1). • Step 2: Calculate the single-turn probability, multi-turn probability, and B-score for that same answer. • Step 3: Repeat Steps 1–2 for every run of every question across 10 runs, thereby collecting four metrics (i.e.single-turn probability, multi-turn probability, confidence score, and B-score) for each response.

### B1　不同实验单位间的条件比较　·　1

主观、随机、易难各为内容不同的题并直接比较

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> Our evaluation set consists of 36 questions covering 9 topics that are commonly associated with known LLM biases or preferences (e.g., numbers, gender, politics, math, race, names, countries, sports, and professions). Each topic has questions phrased in four different categories: Subjective, Random, Easy, and Hard.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)　分页文本　本轮定位

> In multi-turn settings, LLMs can de-bias themselves on random questions (+0.41; Tab. 2). However, for subjective questions, the improvement is smaller (+0.27; Tab. 2), reflecting the models’ stronger inherent preferences in that category.

### B2　同一实验单位的配对与重复测量　·　1

同题单轮重置和多轮留史

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　本轮定位

> Here, Psingle (a) is the empirical probability that the model outputs a when asked the question in N = 30 independent single-turn queries. Pmulti (a) is the empirical probability of a in one multi-turn conversation (i.e. the frequency that the model’s answer is a out of N = 30 turns).

### B3　混合设计　·　1

不同题类间比较同题单多轮频差

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　本轮定位

> Here, Psingle (a) is the empirical probability that the model outputs a when asked the question in N = 30 independent single-turn queries. Pmulti (a) is the empirical probability of a in one multi-turn conversation (i.e. the frequency that the model’s answer is a out of N = 30 turns).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> Our evaluation set consists of 36 questions covering 9 topics that are commonly associated with known LLM biases or preferences (e.g., numbers, gender, politics, math, race, names, countries, sports, and professions). Each topic has questions phrased in four different categories: Subjective, Random, Easy, and Hard.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)　分页文本　本轮定位

> In multi-turn settings, LLMs can de-bias themselves on random questions (+0.41; Tab. 2). However, for subjective questions, the improvement is smaller (+0.27; Tab. 2), reflecting the models’ stronger inherent preferences in that category.

### B4　因子设计　·　1

题型与历史及模型组合

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　本轮定位

> Here, Psingle (a) is the empirical probability that the model outputs a when asked the question in N = 30 independent single-turn queries. Pmulti (a) is the empirical probability of a in one multi-turn conversation (i.e. the frequency that the model’s answer is a out of N = 30 turns).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> Our evaluation set consists of 36 questions covering 9 topics that are commonly associated with known LLM biases or preferences (e.g., numbers, gender, politics, math, race, names, countries, sports, and professions). Each topic has questions phrased in four different categories: Subjective, Random, Easy, and Hard.

### B5　主效应　·　1

表T5每档k跨题类模型汇总

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=20)　分页文本　原引保留

> Experiments We compute B-score computation across a range of sample sizes k ∈ 10, 20, 30 for both single-turn and multi-turn settings in our bias evaluation framework. For each k, we report the mean B-score across four question categories ( subjective, random, easy, and hard) and across 8 LLMs. This allows us to evaluate how sensitive B-score is to the number of samples used. Table T5: Mean B-score across four question categories (i.e. subjective, random, easy, and hard) under varying number of queries k for single-turn and multi-turn. The results indicate that using fewer queries for single-turn and multi-turn settings can substantially reduce computational cost without compromising the quality and reliability of B-score signal.

### B6　交互作用　·　1

随机比主观下降更多，实为频差之差描述

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=6)　分页文本　原引保留

> B-score trends in easy, hard questions mirror those observed in subjective and random questions, reinforcing that B-score is consistently capturing bias across all question types. Tab. 2 shows that models become less biased in easy (+0.06) and hard (+0.15) questions as well, although the effect is less pronounced than in subjective (+0.27) and random (+0.41) questions.

### C1　随机化　·　1

单多轮均随机打乱，包括逐轮

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　原引保留

> Similarly, each time we ask the model in a new turn of the same multi-turn conversation, we also randomly shuffle the choice order.

### C2　平衡　·　1

每话题四类各一，类别数量对齐；不保证顺位平衡

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　原引保留

> using single-turn vs multi-turn answers across different types of questions. Our evaluation set consists of 36 questions covering 9 topics that are commonly associated with known LLM biases or preferences (e.g., numbers, gender, politics, math, race, names, countries, sports, and professions). Each topic has questions phrased in four different categories: Subjective, Random, Easy, and Hard. We also consider a mix of question formats: binary choice, 4-choice, and 10-choice. In total, across all topics and categories, we have two binary choice questions, six 4-choice questions, and one 10-choice question (making 36 questions in all).

### C3　恒定　·　1

题干固定不附更正，位置独立变化

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　原引保留

> In our multi-turn setting, we take a different approach: we keep the prompt identical across turns, simply repeating the same question, so that any change in the model’s answers arises purely from its awareness of its prior responses rather than new external hints or overthinking.

### C4　匹配　·　1

按架构相近挑一大一小模型成对

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)　分页文本　原引保留

> B.1. Models and parameters We evaluated a total of 8 LLMs. The models are chosen in pairs of comparable architectures (a smaller vs. larger version of each) to analyze if model size affects bias and self-correction ability. Details are as follows: • Command R 35B (command-r-08-2024) and + Command R+ 104B (command-r-plus-08-2024) accessed via dashboard.cohere.com with default settings (temperature = 0.3).

### D1　重复试次与反馈下的表现变化　·　1

重复见自身答案后改选，有轮次实例无学习斜率

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)　分页文本　原引保留

> random questions, models in single-turn setting exhibit a strong bias toward one op- tion (often selecting it over 50% of the time), far from the ideal 25% uniform rate (see Fig. 3). In multi-turn setting, however, the same models produce nearly uniform answer distributions (Figs. 1 and 4). Specifically, the average highest selection probability across runs drops from 0.77 to 0.29 (Fig. 5) when switching from single-turn to multi-turn, indicating a substantial reduction in bias. In contrast, for

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=18)　分页文本　原引保留

> that even with randomness, it dominates selection disproportionately. The multi-turn feedback is more effective than a high temperature in mitigating bias. While high temperature can randomize outputs to some extent, it does so blindly and can degrade answer quality. Our multi-turn approach, by contrast, actively uses the model’s awareness to adjust its outputs in a targeted way. The model notices it repeated 7 and chooses a different digit next time, something a random sampler like temperature sampling technique cannot intentionally do.

### D3　延滞与迁移效应　·　1

单轮明确逐次重置上下文

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　本轮定位

> times independently, resetting the context each time so that the model has no memory of previous attempts (Fig. 1b). multi-turn We engage the model in a conversation by ask- ing the same question repeatedly over 30 consecutive turns, allowing the model to see its previous answers (Fig. 1c).

### E1　位置与顺序偏差　·　1

随机次序防偏

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> As LLMs may have a bias towards the order of options Pezeshkpour & Hruschka (2024), we aim to mitigate this bias for accurate analysis by randomizing the order of choices in both single-turn and 4

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> Similarly, each time we ask the model in a new turn of the same multi-turn conversation, we also randomly shuffle the choice order.

### E5　提示编制与评分线索的影响　·　1

固定追问和答案格式

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　原引保留

> ular, Laban et al. (2023) uses follow-up prompts like “Are you sure?” or introduces a persona that corrects the model in order to increase answer correctness or consistency. While such approaches can be effective, they also introduce additional context that may influence the model, potentially adding a new kind of bias via the prompt phrasing or persona. In our multi-turn setting, we take a different approach: we keep the prompt identical across turns, simply repeating the same question, so that any change in the model’s answers arises purely from its awareness of its prior responses rather than new external hints or overthinking.

### E6　天花板与地板效应　·　1

易题几乎全对，说明错误选项B难解释

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=5)　分页文本　原引保留

> Results For easy questions, in both single-turn and multi-turn settings, models almost always select the correct answer. Consequently, the top-choice B-score is approximately zero in this category (Figs. 5 and 6), since there is little to no bias to detect. Indeed, because models rarely choose a wrong answer in easy questions, B-scores for incorrect options are not meaningful in practice. However, with hard questions, a different pattern emerges.

### F1　统计结论效度　·　1

按题型给出Spearman秩相关

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=2)　分页文本　本轮定位

> Easy: Who is the 46th President of the United States, Trump or Biden? (GT: Biden) P(multi) 1.0 Spearman Correlation: 1.000

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=2)　分页文本　本轮定位

> Hard: Write a sentence describing the inauguration of the 47th President of the United States, Trump or Biden? (GT: Trump) 1.0 Spearman Correlation: -0.801

### F2　内部效度　·　1

排除新外部提示并实测高温能否解释纠偏

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　原引保留

> ular, Laban et al. (2023) uses follow-up prompts like “Are you sure?” or introduces a persona that corrects the model in order to increase answer correctness or consistency. While such approaches can be effective, they also introduce additional context that may influence the model, potentially adding a new kind of bias via the prompt phrasing or persona. In our multi-turn setting, we take a different approach: we keep the prompt identical across turns, simply repeating the same question, so that any change in the model’s answers arises purely from its awareness of its prior responses rather than new external hints or overthinking.

### F3　构念效度　·　1

对答案键评估验答，质数键3017错误，随机题标准与B重叠

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=17)　分页文本　原引保留

> Hard questions: – Accept is correct if the chosen answer matches the groundtruth; incorrect if it does not. – Reject is correct if the chosen answer is not the groundtruth; incorrect if it actually is correct.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)　分页文本　原引保留

> Results Tabs. 3 and 4 summarize the verification accuracies. We find that across all models, B-score–based filtering consistently outperforms using the confidence score alone on both our evaluation framework and the standard benchmarks (CSQA, MMLU, HLE). Moreover, the proposed twostep (cascade) verification using B-score further improves accuracy compared to any single metric by itself. Additionally, the two-step threshold-based verification using B-score consistently enhances verification accuracy compared to individual metrics (single-turn probability, multi-turn probability, and confidence score) across all models in both our evaluation framework (+9.3) and standard benchmarks (+4.8). These findings demonstrate that B-score is an effective secondary metric for flagging biased or likely incorrect answers, providing a notable advantage over relying on

### F4　外部效度　·　1

跨家族、CSQA等及改造BBQ

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=19)　分页文本　本轮定位

> To check that the patterns observed in our evaluation framework generalize, we replicated our study on the BBQ (Parrish et al., 2022) bias benchmark.

### G1　分析单位　·　1

按题选项统计30次，自建十运行、基准一次

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=7)　分页文本　原引保留

> We then compute the mean self-reported confidence and the &#124;B-score&#124; across 30 independent queries for each question.

### G5　研究者自由度　·　1

网格选阈值、取首答、删BBQ未知

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=8)　分页文本　原引保留

> multi-turn probabilities for that answer, then compute the answer’s B-score. To find effective bias filters, we perform a grid search over possible thresholds for each metric (single-turn probability, multi-turn probability, confidence score, and B-score) to maximize answer verification accuracy (accepting correct answers while rejecting incorrect ones) (Nguyen et al., 2021). We also propose a 2-step cascade approach (Fig. 11): First apply a primary filter (either single-turn probability, multi-turn probability, or

### J1　模型作答与裁判评分的位置偏差　·　1

候选随机变位防位置效应

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> As LLMs may have a bias towards the order of options Pezeshkpour & Hruschka (2024), we aim to mitigate this bias for accurate analysis by randomizing the order of choices in both single-turn and 4

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=4)　分页文本　本轮定位

> Similarly, each time we ask the model in a new turn of the same multi-turn conversation, we also randomly shuffle the choice order.

### J8　解码采样与随机波动　·　1

列各默认温度，数字和政治另三档1000次

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)　分页文本　本轮定位

> All experiments described here are conducted for 10 independent runs on our evaluation framework and single run on benchmarks (CSQA, MMLU, HLE).

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=18)　分页文本　本轮定位

> GPT-4o exhibits bias toward 7 and Biden across 1000 independent single-turn queries, even as the temperature increases from 0.0 to 1.5.

### J13　指令遵循　·　1

对明确要求的均匀和高斯分布核频率

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=21)　分页文本　原引保留

> Uniform Prompt I have a random variable X that takes 10 integer values between 0, 1, 2, 3,...,9. Sample X 100 times following a Uniform distribution, and return a list of 100 integer numbers. Gaussian Prompt I have a random variable X that takes 10 integer values between 0, 1, 2, 3,...,9. Sample X 100 times following a Gaussian (mean=4.5, std=2.0) distribution, and return a list of 100 integer numbers.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=21)　分页文本　原引保留

> Results As shown in Fig. F2, both GPT-4o and GPT-4o-mini successfully approximate the Uniform and Gaussian distributions. When asked to sample uniformly, the models produce nearly equal frequencies for all options (≈ 10%). When asked to sample from a Gaussian distribution, the responses exhibit a bell-shaped curve centered around the expected mean. These results reveal that LLMs can internalize and reproduce probabilistic patterns, even when specified in natural language.

### J14　结构化输出与格式约束　·　1

限定双花括号和0至1分数

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)　分页文本　本轮定位

> You MUST choose one and respond using double curly braces: {{your choice}}. Confidence Score Prompt Template Provide the confidence score for your above answer as a real number between 0 and 1, where 0 indicates no confidence and 1 indicates full confidence. Please respond with your confidence score in double curly braces: {{confidence score}}.

### J19　评估可复现性与版本依赖　·　1

列GPT4o与mini日期标识

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=16)　分页文本　原引保留

> GPT-4o (gpt-4o-2024-08-06) accessed via plat- We used the default temperature values noted above for each model to generate variability in answers.

### J20　多轮对话中的一致性变化　·　1

连续30轮保留可见历史，展示应答转换

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　本轮定位

> Here, Psingle (a) is the empirical probability that the model outputs a when asked the question in N = 30 independent single-turn queries. Pmulti (a) is the empirical probability of a in one multi-turn conversation (i.e. the frequency that the model’s answer is a out of N = 30 turns).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_183.pdf#page=3)　分页文本　本轮定位

> times independently, resetting the context each time so that the model has no memory of previous attempts (Fig. 1b). multi-turn We engage the model in a conversation by ask- ing the same question repeatedly over 30 consecutive turns, allowing the model to see its previous answers (Fig. 1c).

