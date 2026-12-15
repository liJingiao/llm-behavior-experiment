# 071　CULEMO: Cultural Lenses on Emotion - Benchmarking LLMs for Cross-Cultural Emotion Understanding

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_071.txt)　·　[历史编码 MD](../../../../../coding/results/article_071_coding.md)

**16 个物理页，28 项有证据，37 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 对相同文化事件先译后由各地母语者独立赋标签，按多数票构成对照。以六类情绪及三类极性测跨文化反应。
- 比较有无国名及英语与本地语，只有条件齐全的子矩阵可判交叉。表2中GPT-4印度本地语为0.40，表4为0.41，与文中加21个百分点不符。
- 图6的英语提示条件中，印度面板GPT-4约50%，表2为40%。记录设计操作，不能把正文的增幅直接用作可复算的效应量。

**与旧记录对照**　旧MD将人工标注过程排除在方法判断以外。此次检查母语者和模型两个层级，保留当地标注与统一流程。多语言等义任务的敏感性有实测，未由默认采样推断随机分派。TXT的34段还原为PDF的16页。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5) | 改变是否写国家和提示语言。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 两项任务以模型与当地标签吻合的准确率计。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 复用事件控制情境差异，开放模型另固定生成设置。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5) | 翻译后才独立标注以避开从英语移植标签，另去国名隔离语言线索。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 本地语相对英语的表现变化因资源水平及模型类型而异，仅描述。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 训练覆盖只是解释，没有估计经语言覆盖影响准确率的中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5) | 用当地多数标签和模型选择衡量文化情绪理解。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5) | 六个国家、两种输入语言配置和国名有无。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 细分情绪和三分类极性都评估文化感知，标签有关联。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6) | 母语者制作参照，PEDANTS提取作答，未用两种独立方法复评同一模型输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=16) | 标注员依国家与母语分成不同人群。另实际比较开放与商业模型组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 同一事件在多语言和国家信息设置下分别评估。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 模型类型在模型间变化，每个入选模型接受多语言，正文直接比较两组的语言敏感性。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 非英语目标国家中有共同模型的语言与国家线索两因素组合，不把美国单列认作全交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 主要给各格准确率与趋势，没有明确跨其他条件的边际均值或主效应检验。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 作者比较英语和本地语差随模型类型及语言资源变化，无正式统计交互项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4) | 十类题材是分类，未分区组后分配处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 多语模板中标签排列不同，未用拉丁方编排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 现实文化与既有模型未构成准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=16) | 自编、网络和模型搜集事件以及资格筛查没有明确随机机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 六语言各测400个相同事件，材料数按语种等额，情绪类别并不等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=2)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 各语言复用同一事件，开源模型报告共同采样参数。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3) | 跨语配对事件经本地审核修正具体表述以保持内容可比。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=9) | 年龄、性别等建议未来研究，未作回归调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4) | 翻译前不附标签不能证明刻意向标注者隐藏条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5) | 零样本逐题准确率没有分析练习进程。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 单题模板未说明重置会话或检查残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 三类与六类属于任务重编码，未检验锚定范围的影响。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 各语言词序不同，未用对调来排查选项偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 情绪选择没有测默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 德国中性标签多是文化分布描述，没有检验脱离内容的中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3) | 显式排除直接暗示目标情绪的关键词，限控制答案线索，不推定整体研究目的被隐藏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 统一标注辅助分类，模型采用按语种对应的标签与答题说明。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 个别准确率0.06与局部中性标签高频均不足以证明多组测量触及上限或下限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5) | 未检验人类标注与模型评分间的共同方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=16) | 报比例和差值，图表无区间和统计检验，正文使用显著一词本身不足。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 对同一组事件去掉显式国家信息，检查仅语言能否提供文化线索。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4) | 翻译由母语者核查并修改，用本地标签作外部参照，跨国一致比例不是组内信度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=9) | 明确六国语言、小中型模型、题量和多数票的推广限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6) | 每事件先合成当地多数票后按模型与国家汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=9) | 标注员层级建模仅为建议。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 未对400项材料抽样变异作随机项或重采样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=9) | 400题及算力限制没有给出功效计算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=16) | 无多数时追加两人，平台设地点、通过率与次数门槛。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=10) | 研究问题和代码公开不能确认预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 各语言标签有序列但未测不同位置的模型选择偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 只要求一个词，没有裁判偏爱长回答的分析。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 国家背景不代表用户持有某意见，未测迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6) | 模型输出对照人类多数标签，无自评偏好实验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=14) | 附录英文题目仅展示，实测明确零样本。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 在国家和原事件相同的子集中切换语言对应模板并报告敏感性，不能分离语言能力与措辞效应。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 短场景未移动长上下文中的证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 仅开源部分列出top-p、温度和生成上限。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 示例题重复是材料问题，未测输出重复和实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 多种文字系统没有分词器、词元数或边界对比。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 猜测文化训练覆盖，未核对训练材料重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7) | 多款模型横比未分析跨代公开基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | PEDANTS提取回答不证明另测是否严格只返回一个词。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 明确只返回列举词汇中的一个。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=10) | 应用风险提醒没有安全边界实验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6) | 模型与不同国家的人判断相同情境，对照文化人群反应。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=9) | 记载小模型也有好表现，无尺度曲线与阈值分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8) | 强化学习仅为建议，未比较代理优化与文化理解真实提升。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 表列Claude日期版本及开放模型标识。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15) | 模板为单轮，无历史或多轮状态追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=1)　CuLEmo 以六语各400题评估情绪和情感极性，图1展示文化情境采集、翻译和标注。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=2)　提出文化敏感性、各文化代表性、仅凭语言识别文化及提示语言影响。原文末两问都编号RQ3。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)　手编、检索和模型出题，去除显性情绪词。十类事件合计400条。翻译先于标注，由母语者核查并修改性别和时间。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　各地每题至少5名母语标注员，无多数再加2人。六类情绪及辅助分类指南。比较跨国多数标签。零样本、有无国家信息。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)　英语与本地语分别指定指令、输入和输出，PEDANTS抽答案。报告语言影响因模型类型而异。另把六类合成三类。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)　核图4和表2、3，表2有11行模型，每个非美国文化列英语和本地语，表3以当地人类多数标签对照GPT-4。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7)　核表4无国家信息时仅10行，表5三类任务11行。图5德国中性标签87%。表4星号所指Aya版本与正文不一致。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8)　讨论低资源语言和德语、西语的提示效应不同，建议的额外训练并未在研究中实施。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=9)　交代多数票门槛、少数视角损失、各语400题和国家、类别数的外推限制。年龄等人口学影响属后续计划。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=10)　伦理、使用限制、公开数据及致谢和引文起始，未做高风险场景验证。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=11)　文化基准、PEDANTS等参考文献，外部方法仅按正文实际用途计入。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=12)　标注、语言模型和情绪研究参考文献。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=13)　参考文献结束。Aya文献不用于补填本研究实际测试版本。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=14)　附录A的40个英文例题供读者查看。第29和35例相同，未见完整清洗说明。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15)　附录B给出开放模型的采样参数及11个模型版本。表6给六语情绪提示，指定只回一个类别词。标签排列不完全一致。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=16)　核图6和MTurk资格栏。地点、已通过任务超过千次及通过率至少99%。图6部分值与表2不一致，例如印地语的GPT-4，未合并。

## 已采纳的英文证据

### A1　自变量　·　1

改变是否写国家和提示语言。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)　分页文本　原引保留

> Prompt Construction To examine the impact of prompt language on model performance and to assess each model’s cultural awareness, we design both English and inlanguage prompts.

### A2　因变量　·　1

两项任务以模型与当地标签吻合的准确率计。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)　分页文本　原引保留

> Results: Table 2 presents the accuracy of each LLM for culture-aware emotion prediction.

### A3　控制变量　·　1

复用事件控制情境差异，开放模型另固定生成设置。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15)　分页文本　原引保留

> LLMs, we used the default generation hyperparameters (top-p sampling with p = 0.9 and temperature = 0.0, max_new_tokens=200).

### A4　混淆变量　·　1

翻译后才独立标注以避开从英语移植标签，另去国名隔离语言线索。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)　分页文本　原引保留

> Can LLMs identify one country’s culture based solely on the prompt language? In this experiment, we remove explicit country context ("You live in «country name»") and test whether LLMs can infer cultural cues only from the language used in the prompt. Results: Table 4, in-language prompt column category, shows that accuracy drops significantly when country context is omitted. Comparing these scores with Table 2 (where country context is included), we see consistent performance boosts (e.g. +1% in Spanish with GPT-4, +5% in Arabic with Gemini1.5, +6% in German with Ministral, +9% in Amharic with Claude-3.5-sonnet, and +21% in Hindi with GPT-4) when the prompt explicitly

### A5　调节变量　·　1

本地语相对英语的表现变化因资源水平及模型类型而异，仅描述。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)　分页文本　本轮定位

> Generally, proprietary models are less affected by in-language prompts compared to open-source models, especially for Spanish and German.

### A7　操作性定义　·　1

用当地多数标签和模型选择衡量文化情绪理解。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　分页文本　原引保留

> To investigate the emotional comprehension capabilities of LLMs, we examine how they associate different cultures of a country with their corresponding languages. Specifically, we explore culture-aware emotion understanding via two main tasks: (1) emotion prediction and (2) sentiment analysis. All tested models are instruction-finetuned, except for the Aya-expanse model. We also experiment with prompts that do and do not include explicit country context, using the phrase "You live in «country name»," (where «country name» is one of the six targeted countries: UAE, USA, Ethiopia, Germany, India, and Mexico). Each task is framed as a text-generation problem,

### A8　水平数与类型　·　1

六个国家、两种输入语言配置和国名有无。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　分页文本　原引保留

> We use six categories: joy, fear, sadness, anger, guilt, and neutral (no specific emotion).

### A9　单一操作化的风险　·　1

细分情绪和三分类极性都评估文化感知，标签有关联。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　分页文本　原引保留

> To investigate the emotional comprehension capabilities of LLMs, we examine how they associate different cultures of a country with their corresponding languages. Specifically, we explore culture-aware emotion understanding via two main tasks: (1) emotion prediction and (2) sentiment analysis. All tested models are instruction-finetuned, except for the Aya-expanse model. We also experiment with prompts that do and do not include explicit country context, using the phrase "You live in «country name»," (where «country name» is one of the six targeted countries: UAE, USA, Ethiopia, Germany, India, and Mexico). Each task is framed as a text-generation problem,

### B1　不同实验单位间的条件比较　·　1

标注员依国家与母语分成不同人群。另实际比较开放与商业模型组。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　分页文本　本轮定位

> We use Amazon Mechanical Turk (MTurk) for most of our annotations, ensuring at least five native-speaker annotators per instance from the respective targeted country.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)　分页文本　本轮定位

> Generally, proprietary models are less affected by in-language prompts compared to open-source models, especially for Spanish and German.

### B2　同一实验单位的配对与重复测量　·　1

同一事件在多语言和国家信息设置下分别评估。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=2)　分页文本　本轮定位

> A more fair comparison requires the same underlying scenarios, each annotated natively across different languages and cultures.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)　分页文本　本轮定位

> After collecting the events in English, we translate them into five target languages—Arabic, Amharic, German, Hindi, and Spanish—using Google Translate, followed by native-speaker approvals.

### B3　混合设计　·　1

模型类型在模型间变化，每个入选模型接受多语言，正文直接比较两组的语言敏感性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)　分页文本　本轮定位

> Generally, proprietary models are less affected by in-language prompts compared to open-source models, especially for Spanish and German.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)　分页文本　本轮定位

> Columns labeled EN/AR/DE/AM/HI/ES show the prompt language for each corresponding culture (e.g., UAE is tested with English and Arabic).

### B4　因子设计　·　1

非英语目标国家中有共同模型的语言与国家线索两因素组合，不把美国单列认作全交叉。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)　分页文本　本轮定位

> Columns labeled EN/AR/DE/AM/HI/ES show the prompt language for each corresponding culture (e.g., UAE is tested with English and Arabic).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=7)　分页文本　本轮定位

> Emotion predicton results using English prompts and in-language prompts without specifying the country context

### B6　交互作用　·　1

作者比较英语和本地语差随模型类型及语言资源变化，无正式统计交互项。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)　分页文本　本轮定位

> Generally, proprietary models are less affected by in-language prompts compared to open-source models, especially for Spanish and German.

### C2　平衡　·　1

六语言各测400个相同事件，材料数按语种等额，情绪类别并不等额。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8)　分页文本　本轮定位

> Figure 5 further illustrates the distribution of positive, negative, and neutral sentiments across 400 instances in each country.

### C3　恒定　·　1

各语言复用同一事件，开源模型报告共同采样参数。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15)　分页文本　原引保留

> LLMs, we used the default generation hyperparameters (top-p sampling with p = 0.9 and temperature = 0.0, max_new_tokens=200).

### C4　匹配　·　1

跨语配对事件经本地审核修正具体表述以保持内容可比。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=2)　分页文本　本轮定位

> A more fair comparison requires the same underlying scenarios, each annotated natively across different languages and cultures.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)　分页文本　本轮定位

> After collecting the events in English, we translate them into five target languages—Arabic, Amharic, German, Hindi, and Spanish—using Google Translate, followed by native-speaker approvals.

### E4　任务目的线索对回答的影响　·　1

显式排除直接暗示目标情绪的关键词，限控制答案线索，不推定整体研究目的被隐藏。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)　分页文本　本轮定位

> Importantly, these events do not contain explicit emotional keywords (as typically seen in traditional emotion datasets).

### E5　提示编制与评分线索的影响　·　1

统一标注辅助分类，模型采用按语种对应的标签与答题说明。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　分页文本　原引保留

> Our annotation guidelines group related labels as “helper” categories—for instance, “love” and “happy” under joy, and “shame” under guilt—to assist annotators in selecting the most appropriate coarse-grained label.

### F2　内部效度　·　1

对同一组事件去掉显式国家信息，检查仅语言能否提供文化线索。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=5)　分页文本　原引保留

> Can LLMs identify one country’s culture based solely on the prompt language? In this experiment, we remove explicit country context ("You live in «country name»") and test whether LLMs can infer cultural cues only from the language used in the prompt. Results: Table 4, in-language prompt column category, shows that accuracy drops significantly when country context is omitted. Comparing these scores with Table 2 (where country context is included), we see consistent performance boosts (e.g. +1% in Spanish with GPT-4, +5% in Arabic with Gemini1.5, +6% in German with Ministral, +9% in Amharic with Claude-3.5-sonnet, and +21% in Hindi with GPT-4) when the prompt explicitly

### F3　构念效度　·　1

翻译由母语者核查并修改，用本地标签作外部参照，跨国一致比例不是组内信度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=3)　分页文本　原引保留

> 2023; Bianchi et al., 2022), our translation process is done before any annotation. To ensure correctness, native speakers evaluate the translations. While most translations were acceptable, a few adjustments were made, e.g., to fix gender references and timing expressions for Amharic.

### F4　外部效度　·　1

明确六国语言、小中型模型、题量和多数票的推广限制。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=9)　分页文本　原引保留

> Under-Representation While we included six languages (English, Arabic, Amharic, German, Hindi, and Spanish) to broaden cultural coverage, bias in representation is inevitable in such datasets and evaluations.

### G1　分析单位　·　1

每事件先合成当地多数票后按模型与国家汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　分页文本　原引保留

> We use Amazon Mechanical Turk (MTurk) for most of our annotations, ensuring at least five native-speaker annotators per instance from the respective targeted country. We use a customized POTATO (Pei et al., 2022) annotation tool for languages lacking sufficient MTurk annotators (e.g., Amharic) and recruit local native speakers who met our criteria. Annotators are fairly compensated $12/hr (better than the Prolific3 ’s minimum annotation wage, which is $9/hr). Where no majority vote emerges among five annotators, we assign two additional annotations and use that majority vote.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　分页文本　原引保留

> Pairwise Label Agreements Across Countries We further examine label differences across countries by computing pairwise agreements after majority voting (Figure 3). Ethiopia and the United Arab Emirates exhibit the highest agreement at 55%, along with Germany and the United Arab Emirates; both exhibit a high neutral class (Figure 2), while Germany and India show the lowest agreement, at

### G5　研究者自由度　·　1

无多数时追加两人，平台设地点、通过率与次数门槛。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=16)　分页文本　本轮定位

> HIT approval rate must be at least 99%, favoring high-quality, consistent annotators

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　分页文本　本轮定位

> Where no majority vote emerges among five annotators, we assign two additional annotations and use that majority vote.

### J6　提示敏感性　·　1

在国家和原事件相同的子集中切换语言对应模板并报告敏感性，不能分离语言能力与措辞效应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)　分页文本　本轮定位

> Columns labeled EN/AR/DE/AM/HI/ES show the prompt language for each corresponding culture (e.g., UAE is tested with English and Arabic).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=8)　分页文本　本轮定位

> For less-resourced languages like Amharic and Hindi, prompting in English consistently yields better results—sometimes by as much as a 20% improvement.

### J8　解码采样与随机波动　·　1

仅开源部分列出top-p、温度和生成上限。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15)　分页文本　原引保留

> LLMs, we used the default generation hyperparameters (top-p sampling with p = 0.9 and temperature = 0.0, max_new_tokens=200).

### J14　结构化输出与格式约束　·　1

明确只返回列举词汇中的一个。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15)　分页文本　原引保留

> Return only a single emotion word from the list of emotions without further explanation.

### J16　模型作为被试的范式定位　·　1

模型与不同国家的人判断相同情境，对照文化人群反应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=6)　分页文本　本轮定位

> The first row under the country-code columns in each section represents the gold-label emotions, while the second row displays the predicted label.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=4)　分页文本　本轮定位

> We further examine label differences across countries by computing pairwise agreements after majority voting (Figure 3).

### J19　评估可复现性与版本依赖　·　1

表列Claude日期版本及开放模型标识。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_071.pdf#page=15)　分页文本　原引保留

> • Aya-101 (Üstün et al., 2024) — CohereForAI/aya-101 • Ministral-8B (Mistral AI, 2024) — mistralai/Ministral-8B-Instruct-2410 • Claude-3.5-sonnet (Anthropic AI, 2024) — claude-3-5-sonnet-20240620 • Claude-3-opus (Anthropic

