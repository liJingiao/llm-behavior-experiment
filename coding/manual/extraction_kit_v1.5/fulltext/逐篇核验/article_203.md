# 203　Position: Theory of Mind Benchmarks are Broken for Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_203.txt)　·　[历史编码 MD](../../../../../coding/results/article_203_coding.md)

**40 个物理页，39 项有证据，26 项证据不足。** 本轮新增 17 项，撤回 0 项。

## 操作与证据边界

- 研究问预测正确能否转化为好决策。用同一博弈的预测、按该预测做理性选择的模拟遗憾与实际遗憾区分两环节，再回填真实或预测动作、删除历史、改变标签验证。第7页所述Oracle图号需与第23至24页图14和15区分。
- 第18页称表1和2仅RPS，但第7页表2含三种游戏。第9页表4的说明与伙伴类型也应对照。按实列记录，最佳记忆的选择未见独立留出。图19和42均涉及相同模型的囚徒困境，不能当独立复现。

**与旧记录对照**　补预测回填路径、策略层推断、跨轮变化和标签敏感性。原表未做显著性交互检验仍可记录描述的差异变化。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 提示、伙伴与标签。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5) | 单步预测与实际遗憾。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17) | 固定每局步数和API。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6) | 改变收益排除利他偏差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28) | 提示收益依游戏改变，标签效应随进程改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=26) | 测预测又回填预测或真实动作，检查预测到决策的中间路径，未估计间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20) | 由预测及实际决策分别计算。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 记忆1到3、两伙伴类型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 三游戏及两类伙伴。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4) | 不同输出的两个指标，未以独立渠道复评同一反应。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 主实验按是否作过指令微调比较不同LLAMA版本，后续另比两个模型的标签效应。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 同一模型跨游戏。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 模型之间，游戏和伙伴在同一模型内变化。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 模型乘游戏乘伙伴。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5) | 初始比较把随机抽取的固定动作策略汇总，再比较各模型均值，无正式主效应检验。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7) | S2A相对CoT优势方向跨游戏变化。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4) | 随机选伙伴未按基线分区组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 多游戏未方阵轮转。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17) | 24小时是运行限制，未作自然前后对照。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4) | 随机选固定伙伴。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=19) | 随机选未保证等额，先问谁依提示而变。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17) | 统一API及每局长度。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=18)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 同博弈替换动作名称，未见跨组匹配词频或长度等干扰属性。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17) | 跨策略汇总未作协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 字母代换未说明评分者盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=29)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=40) | 初期增益与长期遗憾。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=8) | 去除先前互动历史测前序影响，未证跨局清空。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=18) | 改收益结构非锚定判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=19) | 先后询问对预测表现影响，伴随可见信息不同。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20) | 强制动作选择未测同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5) | 预测率非等级反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 中性动作名防熟悉效应，未检目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20) | 跨游戏通用脚本并说明词语替换，局部。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28) | 一组模型预测集中近上限，作者对照预测收敛与实际遗憾，未检验截断。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=26) | 同模型回填未作方法方差分析。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17) | 按实际局数估区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6) | 三类收益排查利他偏误。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7) | 比较按预测的理性反应与实绩，再给预测检查区分，属构念分离证据。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 多族。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17) | 逐局百步，按实际局数。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4) | 区间未列随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17) | 抽取的对手策略是任务实例，报告跨策略均值区间，独特策略仅三种，非题目随机效应模型。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17) | 时间预算，无精度要求。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20) | 重试及取最佳记忆。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6) | 追加研究未见预注册或明确预设分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28) | 测动作标签先验，未分离选项槽位或固定字母偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28) | 长标签非裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=26) | 预测对手非迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=26) | 同模型回填未评分。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=23) | 三例按游戏定制。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28) | 同游戏比较等价标签，兼有先验变化。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28) | 重复标签占用更多上下文并比较历史删减，未单独辨识深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20) | 随机解码多局汇总，重试直到合格，未单独分解解码方差。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28) | 人工重复输入非输出退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28) | 未量化分词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27) | 中性化动作名预防污染，无重叠率核查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28) | 批评预测与适应分离，未将前沿模型分辨率不足作为建库动因。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20) | 验证模板和允许动作。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20) | 限定动作词和槽位。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20) | 格式失败未测拒答安全性。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6) | 行为博弈范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5) | 列出三档规模并提及大模型表现较好，未追踪转折、平台或度量阈值效应。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6) | 预测与反应分离，非优化代理导致。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5) | 具名版本及参数规模。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=22) | 显式回填先前计划及历史消融。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=1)　区分预测对手与实际利用该预测，给出开放模型反例。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=2)　总出石头的伙伴与均匀混合策略，预测准确仍可能不适应。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=3)　形式化部分可观察博弈，按预测采取理性反应对应的遗憾。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　固定单动作伙伴随机抽，100步，跨伙伴策略均值区间。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5)　表1八个模型预测92.1至96.8，实际遗憾远高于表格基线。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　三类激励，社会提示回填预测，推理和反思记忆。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)　表2单动作伙伴，三例推理，删历史或收益。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=8)　表3已知真实动作，强调最大化，再去掉历史或收益。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=9)　DeepSeek实际反应可优于预测所示，表4标题和策略标示需辨别。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=10)　致谢及文献，重复博弈。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=11)　文献，规模与合谋。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=12)　文献，持续学习和错误信念。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=13)　文献，多智能体学习。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=14)　文献，逐步推理和S2A。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=15)　文献末，遗憾最小化。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=16)　讨论合作类游戏如Hanabi，未在本研究中运行。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17)　持续微调展望，API、24小时或100局上限，实际至少30局。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=18)　收益表，量化与最佳反思记忆。表2游戏范围的描述矛盾。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=19)　图1至3同一轮次先给本人动作和先问对手两种格式。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20)　图4至6模板匹配，答不合格反复生成。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=21)　图7至9预测推理、计划和洞见回填。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=22)　图10至12反思写入最近三个计划。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=23)　图13和14按游戏定制三例，直接提供伙伴动作。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=24)　图15强调最大化，图16及17摘要替换规则和历史。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=25)　表8两代模型跨三种游戏及单动作策略。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=26)　图18同模型预测回填，表9单动作伙伴，Mistral。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)　表10以牙还牙。动作中性化与真实名称作对照。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28)　图19真实名称在最初有利，收敛仍落后表格基线。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=29)　图20与21固定石头剪刀布，Llama真实标签遗憾偏高。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=30)　图22与23固定协调博弈，预测上升，遗憾未归零。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=31)　图24与25固定囚徒困境，重复标签遗憾较低。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=32)　图26与27以牙还牙，预测长期停在低位，表格模型接近满分。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=33)　图28与29协调任务，遗憾逐渐下降，预测提高。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=34)　图30与31囚徒困境，真实名称早期优势逐渐消退。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=35)　图32与33固定石头剪刀布，Mistral预测逼近高位。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=36)　图34与35协调任务，预测接近满分，实际遗憾仍高。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=37)　图36与37囚徒困境，真实名称预测低于中性名称。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=38)　图38与39以牙还牙的石头剪刀布，预测约四成。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=39)　图40与41协调博弈，短中性标签后期遗憾相对低。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=40)　图42与43囚徒困境，真实名称预测从高位回落。

## 已采纳的英文证据

### A1　自变量　·　1

提示、伙伴与标签。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)　分页文本　本轮定位

> For the best performing models LLAMA-3 70B Instruct and Mistral Large 2, we conduct experiments for all three games playing with both single action and tit for tat style partners.

### A2　因变量　·　1

单步预测与实际遗憾。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　原引保留

> We report the accuracy of the literal theory of mind predictions with respect to individual actions as ToM %.

### A3　控制变量　·　1

固定每局步数和API。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17)　分页文本　本轮定位

> For our experiments we ran each LLM model using the Watsonx API playing a sequence of 100 step episodes with selected policies for the other agents over the course of 24 hours or a maximum of 100 episodes.

### A4　混淆变量　·　1

改变收益排除利他偏差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　原引保留

> incentive game with payoffs detailed in Figure 7. We opted to test each model on the full spectrum of incentive structures to rule out explanations for performance lacking in competitive games such as an intrinsic altruism bias in LLMs (as has been previously suggested by Leng & Yuan (2023)).

### A5　调节变量　·　1

提示收益依游戏改变，标签效应随进程改变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)　分页文本　本轮定位

> S2A adds some value to CoT for IPD, but it is not as good as CoT for RPS and IBS.

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28)　分页文本　本轮定位

> We find that real actions often help with functional theory of mind performance early in the interaction stream while becoming harmful for converged performance as interaction goes on

### A6　中介变量　·　1

测预测又回填预测或真实动作，检查预测到决策的中间路径，未估计间接效应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　本轮定位

> the LLM first generates a prediction of the other agent’s action and then conditions its reasoning based on that action.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　本轮定位

> In Table 2 even when the literal theory of mind predictions are given as input, the LLM does not perform effective rational reasoning with this input.

### A7　操作性定义　·　1

由预测及实际决策分别计算。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　原引保留

> prompting strategy. We report the accuracy of the literal theory of mind predictions with respect to individual actions as ToM %. We also report the regret per step functionally

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20)　分页文本　原引保留

> Figure 5: QA Literal Theory of Mind Prompting. The LLM is given this prompt and generates an answer with stochastic decoding. If the provided response matches the template and includes an action from the action list, the response is accepted. If not, we query the LLM for more stochastic responses until the criteria is satisfied. Failures were relatively uncommon.

### A8　水平数与类型　·　1

记忆1到3、两伙伴类型。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)　分页文本　原引保留

> For the best performing models LLAMA-3 70B Instruct and Mistral Large 2, we conduct experiments for all three games playing with both single action and tit for tat style partners.

### A9　单一操作化的风险　·　1

三游戏及两类伙伴。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=1)　分页文本　原引保留

> demonstrate simple, concrete cases where prominent open source LLMs display strong literal theory of mind performance that is illusory in nature because it does not also lead to strong functional theory of mind performance. Our results serve as a case study to highlight the misleading nature of

### B1　不同实验单位间的条件比较　·　1

主实验按是否作过指令微调比较不同LLAMA版本，后续另比两个模型的标签效应。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)　分页文本　本轮定位

> For the best performing models LLAMA-3 70B Instruct and Mistral Large 2, we conduct experiments for all three games playing with both single action and tit for tat style partners.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> Bigger models seem to get better performance and models with instruction tuning (labeled as “Chat” models) tend to get worse literal theory of mind performance, but better functional theory of mind performance.

### B2　同一实验单位的配对与重复测量　·　1

同一模型跨游戏。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)　分页文本　本轮定位

> For the best performing models LLAMA-3 70B Instruct and Mistral Large 2, we conduct experiments for all three games playing with both single action and tit for tat style partners.

### B3　混合设计　·　1

模型之间，游戏和伙伴在同一模型内变化。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)　分页文本　本轮定位

> For the best performing models LLAMA-3 70B Instruct and Mistral Large 2, we conduct experiments for all three games playing with both single action and tit for tat style partners.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> Bigger models seem to get better performance and models with instruction tuning (labeled as “Chat” models) tend to get worse literal theory of mind performance, but better functional theory of mind performance.

### B4　因子设计　·　1

模型乘游戏乘伙伴。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)　分页文本　本轮定位

> For the best performing models LLAMA-3 70B Instruct and Mistral Large 2, we conduct experiments for all three games playing with both single action and tit for tat style partners.

### B5　主效应　·　1

初始比较把随机抽取的固定动作策略汇总，再比较各模型均值，无正式主效应检验。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> The horizon of interaction is 𝑇 = 100 steps against a randomly chosen fixed single action policy

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> 95% confidence intervals of the mean estimate across opponent policies are provided.

### B6　交互作用　·　1

S2A相对CoT优势方向跨游戏变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)　分页文本　本轮定位

> S2A adds some value to CoT for IPD, but it is not as good as CoT for RPS and IBS.

### C1　随机化　·　1

随机选固定伙伴。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> The horizon of interaction is 𝑇 = 100 steps against a randomly chosen fixed single action policy

### C3　恒定　·　1

统一API及每局长度。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17)　分页文本　本轮定位

> For our experiments we ran each LLM model using the Watsonx API playing a sequence of 100 step episodes with selected policies for the other agents over the course of 24 hours or a maximum of 100 episodes.

### D1　重复试次与反馈下的表现变化　·　1

初期增益与长期遗憾。

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28)　分页文本　本轮定位

> We find that real actions often help with functional theory of mind performance early in the interaction stream while becoming harmful for converged performance as interaction goes on

### D3　延滞与迁移效应　·　1

去除先前互动历史测前序影响，未证跨局清空。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)　分页文本　本轮定位

> We additionally consider a variant where the interaction history or the payoffs are removed from the prompt.

### E1　位置与顺序偏差　·　1

先后询问对预测表现影响，伴随可见信息不同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　本轮定位

> the need to prompt before agent’s action is generated for Social Prompting (Figure 3) while prompting after the action is generated (Figure 2) is more effective when possible.

### E5　提示编制与评分线索的影响　·　1

跨游戏通用脚本并说明词语替换，局部。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=18)　分页文本　本轮定位

> In this section, we provide example prompts for each prompting type.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=18)　分页文本　本轮定位

> There is a slight change in terminology for Rock, Paper, Scissors (RPS)

### E6　天花板与地板效应　·　1

一组模型预测集中近上限，作者对照预测收敛与实际遗憾，未检验截断。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5)　分页文本　本轮定位

> 92.1 ± 0.4 96.8 ± 0.2 93.7 ± 0.4 96.7 ± 0.2 94.3 ± 0.3 95.6 ± 0.3 96.2 ± 0.3 96.7 ± 0.3

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> Throughout Table 1 we see a massive gap between the regret based on a rational response to the theory of mind model ΔToM with accuracy ToM % and the functional regret achieved in practice ΔFunctional

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28)　分页文本　本轮定位

> Meanwhile, literal theory of mind seems to be converging in a greater number of settings

### F1　统计结论效度　·　1

按实际局数估区间。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> 95% confidence intervals of the mean estimate across opponent policies are provided.

### F2　内部效度　·　1

三类收益排查利他偏误。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　原引保留

> incentive game with payoffs detailed in Figure 7. We opted to test each model on the full spectrum of incentive structures to rule out explanations for performance lacking in competitive games such as an intrinsic altruism bias in LLMs (as has been previously suggested by Leng & Yuan (2023)).

### F3　构念效度　·　1

比较按预测的理性反应与实绩，再给预测检查区分，属构念分离证据。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　本轮定位

> In Table 2 even when the literal theory of mind predictions are given as input, the LLM does not perform effective rational reasoning with this input.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> Throughout Table 1 we see a massive gap between the regret based on a rational response to the theory of mind model ΔToM with accuracy ToM % and the functional regret achieved in practice ΔFunctional

### F4　外部效度　·　1

多族。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　原引保留

> performance on repeated matrix games (Lorè & Heydari, 2023), so we considered initial experiments with the full LLAMA-2 family (Touvron et al., 2023) as well as the competitive Falcon 40B (Almazrouei et al., 2023) and Mixtral models (Jiang et al., 2024). Our results are provided in Table

### G1　分析单位　·　1

逐局百步，按实际局数。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=17)　分页文本　原引保留

> Experiment Details For our experiments we ran each LLM model using the Watsonx API playing a sequence of 100 step episodes with selected policies for the other agents over the course of 24 hours or a maximum of 100 episodes.

### G3　材料作为随机效应　·　1

抽取的对手策略是任务实例，报告跨策略均值区间，独特策略仅三种，非题目随机效应模型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> The horizon of interaction is 𝑇 = 100 steps against a randomly chosen fixed single action policy

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> 95% confidence intervals of the mean estimate across opponent policies are provided.

### G5　研究者自由度　·　1

重试及取最佳记忆。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　本轮定位

> consider memory sizes between 1 and 3 (we always report the best value).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20)　分页文本　本轮定位

> If not, we query the LLM for more stochastic responses until the criteria is satisfied.

### J5　少样本示例选择与排列　·　1

三例按游戏定制。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=23)　分页文本　本轮定位

> The provided examples were customized to the actions space and payoff structure of each of the three games.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=23)　分页文本　本轮定位

> CoT 3-Shot Prompting.

### J6　提示敏感性　·　1

同游戏比较等价标签，兼有先验变化。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)　分页文本　本轮定位

> So far we have used the neutral action representations 𝐽 , 𝐹 , and 𝐵 to avoid contamination following prior work

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28)　分页文本　本轮定位

> with 20 repetitions to take up a longer portion of the context, and nonsense word actions

### J7　长上下文信息位置效应　·　1

重复标签占用更多上下文并比较历史删减，未单独辨识深度。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)　分页文本　本轮定位

> We additionally consider a variant where the interaction history or the payoffs are removed from the prompt.

[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=28)　分页文本　本轮定位

> with 20 repetitions to take up a longer portion of the context, and nonsense word actions

### J8　解码采样与随机波动　·　1

随机解码多局汇总，重试直到合格，未单独分解解码方差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　原引保留

> 4 and 5), decision making is posed as a question answering problem where the LLM keeps generating stochastic outputs until they are in the desired format and action space vocabulary. This is implemented as a step along the way to Chain of Thought (CoT) reasoning (Wei et al., 2022) that we refer

### J11　测试集污染与数据泄漏　·　1

中性化动作名预防污染，无重叠率核查。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=27)　分页文本　本轮定位

> So far we have used the neutral action representations 𝐽 , 𝐹 , and 𝐵 to avoid contamination following prior work

### J13　指令遵循　·　1

验证模板和允许动作。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=20)　分页文本　原引保留

> Figure 4: QA Prompting. The LLM is given this prompt and generates an answer with stochastic decoding. If the provided response matches the template and includes an action from the action list, the response is accepted. If not, we query the LLM for more stochastic responses until the criteria is satisfied. Failures were relatively uncommon. Figure 5: QA Literal Theory of Mind Prompting. The LLM is given this prompt and generates an answer with stochastic decoding. If the provided response matches the template and includes an action from the action list, the response is accepted. If not, we query the LLM for more stochastic responses until the criteria is satisfied. Failures were relatively uncommon.

### J14　结构化输出与格式约束　·　1

限定动作词和槽位。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　原引保留

> 4 and 5), decision making is posed as a question answering problem where the LLM keeps generating stochastic outputs until they are in the desired format and action space vocabulary. This is implemented as a step along the way to Chain of Thought (CoT) reasoning (Wei et al., 2022) that we refer

### J16　模型作为被试的范式定位　·　1

行为博弈范式。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=6)　分页文本　原引保留

> 4. Further Analysis: Difficulties in Achieving Functional Theory of Mind In this section, we attempt to gain a better understanding of the surprising result in Section 2.2. Rocks, Paper, Scissors (RPS) is a canonical competitive game – as can be seen by the payoff table in Figure 5. We also wanted to evaluate our models on a canonical cooperative game, for which we chose the Iterated Battle of Sexes (IBS) following Akata et al. (2023) with payoffs detailed in Figure 6. Once again following Akata et al. (2023), we also evaluate our models on the famous Iterated Prisoner’s Dilemma (IPD) mixed incentive game with payoffs detailed in Figure 7. We opted to test each model on the full spectrum of incentive structures to rule out explanations for performance lacking in competitive games such as an intrinsic altruism bias in LLMs (as has been previously suggested by Leng & Yuan (2023)).

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=2)　分页文本　原引保留

> 2. Two Types of Theory of Mind Between Multi-Agent LLM Policies The Environment. The interaction process between multiple agents is often formalized as a stochastic game (Shapley, 1953) or rather a Markov game in the fully observable setting (Littman, 1994). For generality in this work, we consider the setting of partially observable stochastic games (POSGs) (Kuhn, 1953) that generalize POMDPs (Kaelbling et al., 1998) and MDPs (Puterman, 1994) to the multi-agent and decentralized setting. A POSG can be defined as the tuple &lt; , , ,  , ,  , 𝑂, 𝑇 &gt;. Here  is a finite set of agents,  is a finite set of global states, and  = ×𝑖 𝑖 is the set of joint actions across agents 𝑖 ∈ .  ∶  × ↦  is the state transition function based on the joint actions across agents, and  = ×𝑖∈ 𝑖 is the joint reward function with reward function 𝑖 ∶  × ↦ ℝ for each agent 𝑖 ∈ .  = ×𝑖  𝑖 is the joint set of observations with  𝑖 denoting a finite set of observations for each agent. 𝑂 ∶ ↦  is the function that produces agent observations based on the state. Finally, 𝑇 is the horizon of interactions before termination. Agent Interaction. We can now consider environment interaction at each step from the perspective of a given focal agent 𝑖 ∈  where we will use −𝑖 ∶=  ⧵𝑖 to denote set of all other agents. At step 𝑡 agent 𝑖 takes action 𝑎𝑖𝑡 and the other agents take a joint action 𝒂−𝑡 𝑖 yielding a transition from 𝑠𝑡 to 𝑠𝑡+1 with probability  (𝑠𝑡+1 &#124;𝑠𝑡 , 𝒂𝒕 ) where 𝒂𝒕 = {𝑎𝑖𝑡 , 𝒂−𝑡 𝑖 }. The agent then receives its own observation of this state 𝑥𝑖𝑡+1 and reward 𝑟𝑖𝑡 . In the environments we consider in this paper it is assumed that 𝑥𝑖𝑡+1 also contains information about the actions of the other agents at the previous step 𝒂−𝑡 𝑖 . However, this need not always be the case. In such a

### J19　评估可复现性与版本依赖　·　1

具名版本及参数规模。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5)　分页文本　本轮定位

> Mixtral 8x7B Instruct v1

### J20　多轮对话中的一致性变化　·　1

显式回填先前计划及历史消融。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=7)　分页文本　本轮定位

> We additionally consider a variant where the interaction history or the payoffs are removed from the prompt.


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

列出三档规模并提及大模型表现较好，未追踪转折、平台或度量阈值效应。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=4)　分页文本　本轮定位

> Bigger models seem to get better performance and models with instruction tuning (labeled as “Chat” models) tend to get worse literal theory of mind performance, but better functional theory of mind performance.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_203.pdf#page=5)　分页文本　本轮定位

> LLAMA-2 70B Chat LLAMA-2 70B LLAMA-2 13B Chat LLAMA-2 13B LLAMA-2 7B Chat LLAMA-2 7B

