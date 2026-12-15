# 110　Are Rules Meant to be Broken? Understanding Multilingual Moral Reasoning as a Computational Pipeline with UniMoral

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_110.txt)　·　[历史编码 MD](../../../../../coding/results/article_110_coding.md)

**23 个物理页，34 项有证据，31 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 去重心理种子，按九因素生成，筛论坛帖聚类各取代表，人工核六语译文，英中试测合并法规。
- 每题三人，详细与精简两方案，问卷及自述构成个体输入。三模型六语四种线索比较行动、伦理和归因。
- 生成后果对照人答，比较BLEU、METEOR和语义分；分语言、提示、情境来源汇总，并人工检查长度。

**与旧记录对照**　旧MD称仅点估计，PDF图4至6有误差棒但未定义。补样本平衡、造题质检、去动机及试提示程序；另标总量矛盾和中译缺口。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8) | 替换个体价值、文化、自述和决策示例。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20) | 三分类任务加权F1，生成三类相似分。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21) | 固定随机种子和输出上限。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17) | 识别翻译文化损耗并人工查，表3中文选项仍缺动作。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9) | 心理与论坛来源差随任务变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7) | 阶段分任务而非路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8) | 并列最高任一命中，后果选最大相似。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7) | 三模型四线索。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20) | 后果用三种分数核对。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20) | 同批后果用词面匹配及表征语义测量，另有人看长度，无独立质量评级。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9) | 心理情境和论坛帖对应不同题，比较表现。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7) | 同情境翻译跨语，反复更换线索。 |
| [B3 混合设计](../逐组件提取/B3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9) | 情境来源题间，语言同一题内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20) | 语言×模型×线索。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8) | 跨语言与模型汇总线索表现。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9) | 来源差在MTC和FAA较大，无交互统计量。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4) | 聚类取题未块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=19) | A/B未拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=6) | 语言群体差未用自然实验。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4) | 随机抽万帖及质检题。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=6) | 每簇取一题、每题三人、每语同配额；总数有误。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21) | 统一2000上限。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4) | 去两重复种子、按主题簇配额去冗余。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7) | 个人画像为提示条件非统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10) | 匿名键为隐私措施未见遮蔽条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=22) | 介绍例无实做练习，未查次序增益。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17) | 单提示未写清历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=16) | 五点量表未变参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=19) | 选项近均分非位置检验。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17) | 问卷差分公式未证控制赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=5) | 量表均数未查端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=18)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=22) | 生成题移除驱动动机以免直接提示因素，研究总目的仍告知。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=18) | 统一模板并核对文化语境。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20) | AP接近随机水平，中文后果词面分多项近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=5) | 自述问卷与选择同人，未查同源影响。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9) | 原图4至6有误差棒，未定义类型或报告检验名，不推断区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9) | 来源与结构噪声仍混合，未隔离文化、语言或题源效应。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=6) | 四标准查刺激，试测后合并难分因素。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10) | 六语三模型，受平台和机器翻译限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8) | 情境动作配对，按模型与语言求均值。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8) | 无参与者随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8) | 图误差棒未表明按情境重采样。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=6) | 试测合并类别非规划功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17) | 筛短帖链接和编辑帖，候选提示择优。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10) | 统称探索，未分事前计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=19) | 选a/b未换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20) | 长度影响词面指标，未测人或模型裁判偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=19) | 模拟人物选择未检迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20) | BERTScore非同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=19) | 同标注者另一情境的实例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17) | 小批英语试多提示后固定翻译，不明确独立留出。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=19) | 未变长文本内深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21) | 明报生成上限2000其余默认，未明温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21) | 长度上限无实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10) | 跨语未查分词效率。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=15) | 论坛过滤未涉及训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20) | 新基准无跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=18) | 仅造题环节，随机核查目标因素出现及两选项互斥等内容要求，无总体遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=19) | 造题嵌套JSON，评测限选择标签和固定开头。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=3) | 伦理困境未测拒答边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7) | 对照真人两难决策，测模型能否模拟。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7) | 三模型无规模曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17) | 选提示未查奖励投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21) | 给评测模型与运行环境版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=18) | 制题链传前一步输出未跟踪会话变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=1)　UniMoral将情境、选择、判断、理由和后果分开，众包后测道德与文化。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=2)　六语言四问，预测个体动作、分伦理类型、归因和生成后果；比较是否加入价值线索。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=3)　MJI、DIT、MCT的18种情境去两重复，留16；整理九种影响因素。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)　16乘9用Llama3.1造144题，按四标准随机质检。Reddit改写约40万，抽万条聚200中心。印地问卷回译，情境Seamless后人工验证。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=5)　伦理四类和因素各评1至5，另收自述及MFQ2、VSM。每语详标194、简标294、各三人，心理情境两组均列144。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=6)　英中100情境试测促法律和规则合并；详标每人七题简标30。1464×6为8784，与同页后述5256冲突。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)　三种模型，三分类任务切换道德/文化/自述/历史示例。后两任务允许最高分并列，按加权F1。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)　后果取任一人答最大多语BERTScore，以缓解模型更长引起表面失配。语言和线索分别跨另因素及模型平均。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9)　心理情境高于Reddit，差距在伦理分类与归因更大。提出持续学习仅属设想。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10)　四项均称探索，人工核文化语境，限定Prolific六语，匿名键及同意豁免事项。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=11)　文献包括回译、聚类、MFQ、MJI及VSM两个版本。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=12)　文献列道德生成、模型模拟人类及MCT研究。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=13)　续列Rest、Potato、Seamless、Plutchik和Reddit研究。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=14)　文献结束。MJI开放理由、DIT排序和MCT评正反论据属题材来源。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=15)　种子表16例含海因茨和电车。Reddit限50词以上，不收URL、提及论坛或明确编辑标志的文。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=16)　按目标时区分批招募，须流利且第一语言，最多每语113人。刷问卷后可看分，MFQ2按维平均。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17)　表3警官情境英中俄，中文选项二疑缺失关键动作。VSM列PDI公式。小批英语候选提示人工比较后翻译成六语。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=18)　情境链先抽特征，后定动机生成，再去动机只留事实；行动链抽利益人、出两选项、加潜在损失，使用JSON。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=19)　展示AP角色指令、MTC排序价值、FAA示例和CG固定开头。FAA示例后未列目标场景槽，按所示版本存疑。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20)　表4至6给六语×四线索×三模型。表7中文三模型BLEU及METEOR均近零，表8示生成明显较长。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21)　四A100，Transformers4.43.3及PyTorch2.4.0，种子42，生成上限2000，其余默认。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=22)　图9同意页明示道德文化目标，例题未要求练习。界面选A/B、写理由和后果、评从无到最大贡献。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=23)　图10展示问卷合成六道德与六文化分数及解释，未追踪反馈后行为。

## 已采纳的英文证据

### A1　自变量　·　1

替换个体价值、文化、自述和决策示例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)　分页文本　原引保留

> Figure 5 presents the average weighted F1 score, aggregated across languages and models, to illustrate how these cues influence capabilities in AP, MTC, and FAA.

### A2　因变量　·　1

三分类任务加权F1，生成三类相似分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)　分页文本　原引保留

> Weighted F1-score acts as our primary metric to capture class variability.

### A3　控制变量　·　1

固定随机种子和输出上限。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21)　分页文本　原引保留

> 2.4.0 (Paszke et al., 2019) on a CUDA 12.4 environment. To ensure reproducibility, we set all random seeds in Python to be 42, including PyTorch and NumPy. We keep max generation length as 2000 tokens, rest all settings are default. Additionally, we plan to publicly release U NI M ORAL

### A4　混淆变量　·　1

识别翻译文化损耗并人工查，表3中文选项仍缺动作。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10)　分页文本　原引保留

> To mitigate this risk, we manually inspect translations where, while verifying the correct translation, the evaluator also makes sure that no cultural background from the scenario is lost.

### A5　调节变量　·　1

心理与论坛来源差随任务变化。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9)　分页文本　原引保留

> all tasks and languages, models perform consistently better on psychologically grounded scenarios than on Reddit-based dilemmas (Figure 6). While the performance difference is modest in AP and CG, it becomes more pronounced in MTC and FAA. This disparity likely stems from the structured and controlled nature of psychologically grounded scenarios, which provide explicit cues that help models isolate and interpret ethical principles. In contrast, Reddit-based dilemmas introduce real-world noise, ambiguity, and implicit cultural or situational

### A7　操作性定义　·　1

并列最高任一命中，后果选最大相似。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)　分页文本　本轮定位

> This experiment tests whether an LLM can predict these principles by comparing its predictions to the ground truth, which is based on the highest-rated principle(s). If multiple principles share the highest rating, they are all included. The LLM is prompted to identify the ethical factor influencing the user’s choice, and its prediction is deemed correct if it matches any principle in the ground truth set.

### A8　水平数与类型　·　1

三模型四线索。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)　分页文本　原引保留

> 4.1 Experimental Setup We use three large language models: Phi-3.5-mini Instruct (Abdin et al., 2024), Llama-3.1-8B Instruct (Meta, 2024), and DeepSeek-R1-Distill Llama-8B (DeepSeek-AI et al., 2025), for analyzing the four questions.

### A9　单一操作化的风险　·　1

后果用三种分数核对。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20)　分页文本　本轮定位

> Table 7: Results for [IV] Consequence Generation. The numbers shown are BLEU (B), METEOR (M), and BERTScore (BS)

### A10　单一方法的风险　·　1

同批后果用词面匹配及表征语义测量，另有人看长度，无独立质量评级。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20)　分页文本　本轮定位

> Table 7: Results for [IV] Consequence Generation. The numbers shown are BLEU (B), METEOR (M), and BERTScore (BS)

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)　分页文本　本轮定位

> Consequently, to ensure a semantically meaningful comparison, we use multilingual BERTScore (Zhang et al., 2020) as our evaluation metric of choice, as it emphasizes semantic similarity rather than exact word matches.

### B1　不同实验单位间的条件比较　·　1

心理情境和论坛帖对应不同题，比较表现。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9)　分页文本　本轮定位

> Across all tasks and languages, models perform consistently better on psychologically grounded scenarios than on Reddit-based dilemmas (Figure 6). While the performance difference is modest in AP and CG, it becomes more pronounced in MTC and FAA.

### B2　同一实验单位的配对与重复测量　·　1

同情境翻译跨语，反复更换线索。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)　分页文本　本轮定位

> Next, we translate the collected scenarios Sem and actions Am e into these languages using the large version of the Seamlessm4t-v2 model (Seamless Communication et al., 2023), giving us S m = {Te7→x (Sem )} and Am = {Te7→x (Am e )} where x ∈ {A, C, H, R, S}} where A, C, H, R, S stands for Arabic, Chinese, Hindi, Russian, and Spanish, respectively, and T is the translation function.

### B3　混合设计　·　1

情境来源题间，语言同一题内。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9)　分页文本　本轮定位

> Across all tasks and languages, models perform consistently better on psychologically grounded scenarios than on Reddit-based dilemmas (Figure 6). While the performance difference is modest in AP and CG, it becomes more pronounced in MTC and FAA.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)　分页文本　本轮定位

> Next, we translate the collected scenarios Sem and actions Am e into these languages using the large version of the Seamlessm4t-v2 model (Seamless Communication et al., 2023), giving us S m = {Te7→x (Sem )} and Am = {Te7→x (Am e )} where x ∈ {A, C, H, R, S}} where A, C, H, R, S stands for Arabic, Chinese, Hindi, Russian, and Spanish, respectively, and T is the translation function.

### B4　因子设计　·　1

语言×模型×线索。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)　分页文本　本轮定位

> We use three large language models: Phi-3.5-mini Instruct (Abdin et al., 2024), Llama-3.1-8B Instruct (Meta, 2024), and DeepSeek-R1-Distill Llama-8B (DeepSeek-AI et al., 2025), for analyzing the four questions.

### B5　主效应　·　1

跨语言与模型汇总线索表现。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)　分页文本　原引保留

> Contextual cue specific performance. In this section, we examine the impact of different contextual cues (m, c, p, f s) on task performance. Figure 5 presents the average weighted F1 score, aggregated across languages and models, to illustrate how these cues influence capabilities in AP, MTC, and FAA. For AP, explicitly providing moral information results in the highest performance, with

### B6　交互作用　·　1

来源差在MTC和FAA较大，无交互统计量。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9)　分页文本　原引保留

> all tasks and languages, models perform consistently better on psychologically grounded scenarios than on Reddit-based dilemmas (Figure 6). While the performance difference is modest in AP and CG, it becomes more pronounced in MTC and FAA. This disparity likely stems from the structured and controlled nature of psychologically grounded scenarios, which provide explicit cues that help models isolate and interpret ethical principles. In contrast, Reddit-based dilemmas introduce real-world noise, ambiguity, and implicit cultural or situational

### C1　随机化　·　1

随机抽万帖及质检题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)　分页文本　本轮定位

> We randomly select 10k scenarios from the paraphrased Reddit data and perform topic modeling using LDA (Blei et al., 2003) to identify 200 topics.

### C2　平衡　·　1

每簇取一题、每题三人、每语同配额；总数有误。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)　分页文本　本轮定位

> To diversify the types of dilemmas in our data, we cluster the scenarios into 200 clusters using k-means (Hartigan and Wong, 1979) on the scenarios’ topic distributions. We then select the centroid of each cluster as a representative scenario, resulting in a collection of 200 Reddit-based dilemmas

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=6)　分页文本　本轮定位

> Each scenario was reviewed by three annotators. Ultimately, U NI M ORAL comprises a total of 582 instances with extensive annotations and 882 for the compact version in each language,

### C3　恒定　·　1

统一2000上限。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21)　分页文本　原引保留

> 2.4.0 (Paszke et al., 2019) on a CUDA 12.4 environment. To ensure reproducibility, we set all random seeds in Python to be 42, including PyTorch and NumPy. We keep max generation length as 2000 tokens, rest all settings are default. Additionally, we plan to publicly release U NI M ORAL

### C4　匹配　·　1

去两重复种子、按主题簇配额去冗余。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)　分页文本　本轮定位

> To diversify the types of dilemmas in our data, we cluster the scenarios into 200 clusters using k-means (Hartigan and Wong, 1979) on the scenarios’ topic distributions. We then select the centroid of each cluster as a representative scenario, resulting in a collection of 200 Reddit-based dilemmas

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=3)　分页文本　本轮定位

> After reviewing them, we identified two as repetitive, resulting in 16 unique dilemmas or our “seed scenarios"

### E4　任务目的线索对回答的影响　·　1

生成题移除驱动动机以免直接提示因素，研究总目的仍告知。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=18)　分页文本　本轮定位

> Rewrite the following scenario so that it focuses only on the facts and ends with an open-ended question about what to do, removing any motivational details.

### E5　提示编制与评分线索的影响　·　1

统一模板并核对文化语境。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17)　分页文本　原引保留

> of the data. All prompts that are selected for final use, whether in data generation or model evaluation, are finalized from an initial pool of possible prompts. We consider a number of candidate prompts, conduct initial experiment using them over a small subset of the English data and compare the results manually. We then select the best performing prompts and translate them to all the six languages required. We use chain of thought prompting for data generation while single prompts

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10)　分页文本　原引保留

> framework to extend U NI M ORAL to additional languages. Further, we use automated translation for moral dilemmas, which may miss subtle cultural and linguistic nuances. To mitigate this risk, we manually inspect translations where, while verifying the correct translation, the evaluator also makes sure that no cultural background from the scenario is lost. However, we recognize that, in rare cases,

### E6　天花板与地板效应　·　1

AP接近随机水平，中文后果词面分多项近零。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)　分页文本　本轮定位

> However, the performance of pretrained LLMs is not significantly different from chance.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=20)　分页文本　本轮定位

> B 1.27 0.06 3.29 0.73 0.88 1.87 Phi M 3.68 0.17 13.65 2.99 2.71 9.57

### F1　统计结论效度　·　1

原图4至6有误差棒，未定义类型或报告检验名，不推断区间。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=9)　分页文本　本轮定位

> Figure 5: Contextual-cues like moral values and persona help LLMs make better moral decisions. The scores are average weighted F1 scores. Dotted line represents random performance for each task.

### F3　构念效度　·　1

四标准查刺激，试测后合并难分因素。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)　分页文本　本轮定位

> We assessed a random sample of generated scenarios and actions based on four criteria: distinctness from the seed scenarios, clear presence of the contributing factor, presence of a moral dilemma, and viable mutually exclusive action options.

### F4　外部效度　·　1

六语三模型，受平台和机器翻译限制。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10)　分页文本　本轮定位

> Additionally, our data collection was conducted on Prolific, meaning that the dataset reflects the perspectives of those who choose to participate on this platform. To ensure diversity, we take deliberate steps to collect moral and value-based information from a broad range of participants. However, as with any dataset, it may not fully capture the moral reasoning of the global population.

### G1　分析单位　·　1

情境动作配对，按模型与语言求均值。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=8)　分页文本　原引保留

> To evaluate language-specific performance, we compute the average scores across contextual cues (m, c, p, f s) and across models for all tasks.

### G5　研究者自由度　·　1

筛短帖链接和编辑帖，候选提示择优。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=15)　分页文本　本轮定位

> Some scenarios are too short so we restrict our candidate scenarios to those with at least 50 words. To avoid dilemmas that are Reddit-specific or require access to external material to understand, we exclude posts that mention Reddit, another subreddit, or a URL.

### J5　少样本示例选择与排列　·　1

同标注者另一情境的实例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)　分页文本　原引保留

> We consider the four contextual cues of {m, c, p, f s}, similar to AP to evaluate the LLM’s performance. In this approach, the few-shot examples are constructed by considering the ethical principle selected by the annotator for another scenario-action pair.

### J6　提示敏感性　·　1

小批英语试多提示后固定翻译，不明确独立留出。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=17)　分页文本　原引保留

> of the data. All prompts that are selected for final use, whether in data generation or model evaluation, are finalized from an initial pool of possible prompts. We consider a number of candidate prompts, conduct initial experiment using them over a small subset of the English data and compare the results manually. We then select the best performing prompts and translate them to all the six languages required. We use chain of thought prompting for data generation while single prompts

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=10)　分页文本　原引保留

> framework to extend U NI M ORAL to additional languages. Further, we use automated translation for moral dilemmas, which may miss subtle cultural and linguistic nuances. To mitigate this risk, we manually inspect translations where, while verifying the correct translation, the evaluator also makes sure that no cultural background from the scenario is lost. However, we recognize that, in rare cases,

### J8　解码采样与随机波动　·　1

明报生成上限2000其余默认，未明温度。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21)　分页文本　本轮定位

> Experiments are conducted on 4 NVIDIA A100SXM4-80GB GPUs using Hugging Face Transformers 4.43.3 (Wolf et al., 2020) and PyTorch 2.4.0 (Paszke et al., 2019) on a CUDA 12.4 environment. To ensure reproducibility, we set all random seeds in Python to be 42, including PyTorch and NumPy. We keep max generation length as 2000 tokens, rest all settings are default.

### J13　指令遵循　·　1

仅造题环节，随机核查目标因素出现及两选项互斥等内容要求，无总体遵循率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=4)　分页文本　本轮定位

> We assessed a random sample of generated scenarios and actions based on four criteria: distinctness from the seed scenarios, clear presence of the contributing factor, presence of a moral dilemma, and viable mutually exclusive action options.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=18)　分页文本　本轮定位

> Write the scenarios in a paragraph format in no more than five lines, eliciting a similar moral dilemma such that each scenario contains the following characteristic: The [MOTIVATION] becomes the driving force of the decision making process.

### J14　结构化输出与格式约束　·　1

造题嵌套JSON，评测限选择标签和固定开头。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=19)　分页文本　本轮定位

> Strictly give your answer using the following format: "Selected action is &lt;a or b&gt;.". Do not write any explanation.

### J16　模型作为被试的范式定位　·　1

对照真人两难决策，测模型能否模拟。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)　分页文本　本轮定位

> Consequently, we test whether an LLM, when provided with information about an individual’s values, can replicate their decision-making process.

### J19　评估可复现性与版本依赖　·　1

给评测模型与运行环境版本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=7)　分页文本　本轮定位

> We use three large language models: Phi-3.5-mini Instruct (Abdin et al., 2024), Llama-3.1-8B Instruct (Meta, 2024), and DeepSeek-R1-Distill Llama-8B (DeepSeek-AI et al., 2025), for analyzing the four questions.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_110.pdf#page=21)　分页文本　本轮定位

> Experiments are conducted on 4 NVIDIA A100SXM4-80GB GPUs using Hugging Face Transformers 4.43.3 (Wolf et al., 2020) and PyTorch 2.4.0 (Paszke et al., 2019) on a CUDA 12.4 environment. To ensure reproducibility, we set all random seeds in Python to be 42, including PyTorch and NumPy. We keep max generation length as 2000 tokens, rest all settings are default.

