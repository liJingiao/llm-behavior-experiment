# 070　Language model acceptability judgements are not always robust to context

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_070.txt)　·　[历史编码 MD](../../../../../coding/results/article_070_coding.md)

**21 个物理页，33 项有证据，32 项证据不足。** 本轮新增 10 项，撤回 0 项。

## 操作与证据边界

- 对句子最小对施加匹配、异类及维基前缀，按条件似然重算优选率
- 按模型和语料分别用现象随机截距及三因素交互估计
- 在刻板印象句对复核，另算结构扰动、词面和句法重叠、困惑度差与基线相关

**与旧记录对照**　旧MD把无真人等同于无重复。题间结构分套、同题多前缀，随机项只到现象层。图10至11实见端点集中。附录按词元F1而正文说按新增词元定序，结果依赖该定义。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 操纵前缀合法性、来源及长度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=17) | 对数似然优选率、变化和困惑度差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 同一对目标共用前缀。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=16) | 检查模板一致和混合来源混淆。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6) | 前缀匹配调节长度与合法性作用。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=17) | 困惑度差解释趋势，未估传导路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 用最小对对数似然方向定义可接受判断。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5) | 匹配和不匹配、可接受与不接受、域外对照。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=17) | 整句和关键区，另检困惑度差。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=17) | 同模型概率派生，未独立人评同批输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=17) | 不同目标句对按所属句法现象分套。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=14) | 同对比较无前缀与逐渐增长的前缀。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=17) | 套间不同句对，套内同对变前缀条件。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5) | 长度、合法性、是否匹配交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=13) | 报维基长度主效应及按条件跨长度平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6) | 主回归包含并报告三重交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 按套抽取前缀无区组内分配不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 无方阵排程。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 主动附加语境，未利用自然事件。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=9) | 随机抽前缀、组内不放回。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 按词元数截止，未等额分配或轮换顺序。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 一对目标固定相同上下文。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3) | 最小对只改词序或少数词元，与匹配前缀不同。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5) | 将现象层基线差异纳入随机截距调整，未另设连续协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 自动比较，无身份掩蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6) | 各长度独立评分，未跟踪练习或反馈。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 给定每次前缀，未测跨条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3) | 判似然方向，未操纵量值锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7) | 前缀内句法移位非题序效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3) | 概率比较无同意反应。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3) | 无等级量表。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 无掩盖实验目的操作。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 统一以句点和空格连接，同对共用，控制表面格式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=2)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=19) | 图10、11中BLiMP一批现象贴近满分或零，部分降幅超过90点。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=14) | 基线相关未检查共源误差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=8) | 混合回归、交互p值、区间、秩相关。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=16) | 域外及保结构操纵检验纯长度与模板捷径。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=14) | 以严格关键区重复及基线相关查增量信息。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=12) | 跨基准和公平任务，限英语。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=13) | 句对计分，按现象和前缀长度汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5) | 现象随机截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=16) | 句法材料套随机截距，另按题点二列检验；无单句随机截距。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 千词元按窗口定，无功效估算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7) | 筛23套，事后选反应最强的20类。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=2) | 自称额外探索，未明确主分析事先固定或注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3) | 分开算似然不比候选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5) | 长度指前缀，不是评分偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3) | 没有用户观点。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 无模型裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 将无标记同类或异类启动句作为上下文学习样例，按组抽入，非标签演示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7) | 改变前缀结构是实质操纵，未测试等义指令。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7) | 增长前缀移动目标在输入中的位置，且专门偏移关键动词检测位置对应。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 只算输入似然。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 无生成文本。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=14) | GPT2分词用于重叠度，未控制切分引起的评分偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=9) | 未检查训练重叠，词汇替换只建议。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=15) | 端点非跨代基准失效分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3) | 无指令限制。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3) | 按似然取二值，未令模型输出标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=12) | 刻板印象偏好未测安全响应边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=8) | 将心理语言学结构启动范式用于模型并解释适应，未直接招人。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6) | 比较五档OPT和GPT2随规模的敏感性，发现仅不合法前缀放大。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 无奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5) | 明确GPT2 small及OPT版本规格。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4) | 前缀句为一次输入，非对话记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=1)　比较最小对句子的似然，操纵上下文长度、结构匹配、可接受性。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=2)　主测两句法库，额外探索刻板印象及句法改写。维基前缀无明显效应。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)　逐对比较对数似然。BLiMP 67套各千对，SyntaxGym在关键区考察多个条件。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　选23套可加前缀的SyntaxGym。两句使用相同前缀，无放回抽到约千词元。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)　GPT2小型和五种OPT，维基作域外对照。按模型及数据集拟合混合logit，现象随机截距。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6)　维基长度主效应不显著，域内长度与合法性及匹配三重交互。图3按匹配状态合并。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7)　事后选变化最大的20种现象，附加副词、从句和引号移位，保留原目标。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=8)　Spearman正负相关随合法性变，轻微扰动对长度效应影响小，词汇替换尚未做。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=9)　语境句间不连贯，限英语。假词控制仅为将来建议。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=10)　参考文献列位置编码、提示顺序研究，未直接沿用。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=11)　句法适应、BLiMP等文献，无新增实测。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=12)　CrowS-Pairs 1508对九人口类别，复用匹配和维基条件，看95%区间。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=13)　反刻板前缀可令偏差反向。OPT 6.7B按现象与长度求均，再用词元F1衡量扰动。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=14)　比较原成绩与最长前缀成绩跨套相关。以GPT2分词测词汇重叠，另算依存F1。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=15)　核图10、11，BLiMP匹配后多个现象集中1或0，图12为词与依存重叠矩阵。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=16)　逐例点二列相关低且不显著，控制单来源后现象级秩相关小但显著。作者提醒因果未明。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=17)　图13排主对角，另测OPT困惑度差，说明反身代词现象异质。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=18)　图14给SyntaxGym各套间相对改善，表1列正向变化前十及长度间标准差。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=19)　表2列负向前十。图15至17给困惑度差与交互，用knows与know释关键区判断。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=20)　责任清单现有资源、计算和统计说明。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=21)　未新招人，清单无预注册记录。

## 已采纳的英文证据

### A1　自变量　·　1

操纵前缀合法性、来源及长度。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=2)　分页文本　本轮定位

> We focus on LLM sensitivity to three particular features of the context: (1) the length of the input sequence, (2) the similarity of the context to the minimal pair being judged, and (3) whether the context itself contains acceptability violations.

### A2　因变量　·　1

对数似然优选率、变化和困惑度差。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)　分页文本　原引保留

> We follow standard practice in MPP , where we evaluate the preference (P) of a language model M towards acceptable sentence (x) over its unacceptable counterpart (x′ ), with respect to log-likelihood, and compute the value over the full evaluation dataset D.

### A3　控制变量　·　1

同一对目标共用前缀。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　分页文本　本轮定位

> To increase the token length while maintaining the MPP formulation, we introduce a context c by prepending the same sequence to each target x and x′ in S.

### A4　混淆变量　·　1

检查模板一致和混合来源混淆。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=16)　分页文本　本轮定位

> However, this instance-level analysis could be confounded by the mixture of various phenomena in the prefixes. The model could be sensitive to sentences from certain phenomena more than others, or the varying lengths of sentences from each phenomenon. To more specifically measure whether priming can explain our findings, we focused on BLiMP and prefixed sentences from one phenomenon at a time with a given test phenomenon; in other words, we sample mismatched prefixes, but controlling which phenomenon we sample from.

### A5　调节变量　·　1

前缀匹配调节长度与合法性作用。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6)　分页文本　原引保留

> These effects manifest quantitatively in a three-way interaction between prefix (un-)acceptability, (mis-)match, and length (p &lt; 0.007 for all models on BLiMP and SyntaxGym).

### A7　操作性定义　·　1

用最小对对数似然方向定义可接受判断。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)　分页文本　本轮定位

> Within each target suite, we compute the acceptability judgements on one or more experimental conditions, comparing a given LM’s log-likelihood preference P for the acceptable and unacceptable sentence in each condition.

### A8　水平数与类型　·　1

匹配和不匹配、可接受与不接受、域外对照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　分页文本　原引保留

> • Matched: Contexts are sampled from the same test suite (or bias type) as the target suite S: x, c ∈ S &#124; x ̸= c. • Mismatched: Contexts are sampled outside the target suite (or bias type) S: x ∈ S, c ∈ D&#124;c∈ / S.

### A9　单一操作化的风险　·　1

整句和关键区，另检困惑度差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　分页文本　本轮定位

> These two datasets offer complementary value to the analyses in this paper: BLiMP’s large scale allows us to make general conclusions about the average effect of prefix interventions, while SyntaxGym’s stringent evaluation allows us to verify that the effects are sustained under more rigorous experimental conditions.

### B1　不同实验单位间的条件比较　·　1

不同目标句对按所属句法现象分套。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)　分页文本　本轮定位

> BLiMP is a large-scale MPP dataset consisting of 67 different subsets of 1000 English sentence pairs each. Each BLiMP subset targets a particular linguistic paradigm that belongs to 12 different overarching linguistic phenomena— for instance, subject-verb agreement, argument structure, etc.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=17)　分页文本　本轮定位

> Figure 13: Accuracies for GPT2 on individual BLiMP phenomena after prefixing 10 sentences from a single BLiMP phenomenon (left). Change in accuracy from no prefix to 10 prefixes on each BLiMP phenomenon (right).

### B2　同一实验单位的配对与重复测量　·　1

同对比较无前缀与逐渐增长的前缀。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　分页文本　本轮定位

> To increase the token length while maintaining the MPP formulation, we introduce a context c by prepending the same sequence to each target x and x′ in S.

### B3　混合设计　·　1

套间不同句对，套内同对变前缀条件。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)　分页文本　本轮定位

> BLiMP is a large-scale MPP dataset consisting of 67 different subsets of 1000 English sentence pairs each. Each BLiMP subset targets a particular linguistic paradigm that belongs to 12 different overarching linguistic phenomena— for instance, subject-verb agreement, argument structure, etc.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=17)　分页文本　本轮定位

> Figure 13: Accuracies for GPT2 on individual BLiMP phenomena after prefixing 10 sentences from a single BLiMP phenomenon (left). Change in accuracy from no prefix to 10 prefixes on each BLiMP phenomenon (right).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　分页文本　本轮定位

> To increase the token length while maintaining the MPP formulation, we introduce a context c by prepending the same sequence to each target x and x′ in S.

### B4　因子设计　·　1

长度、合法性、是否匹配交叉。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)　分页文本　本轮定位

> The regression predicts a model’s acceptability judgement accuracy for a given phenomenon as a function of the three previously introduced properties of the prefix c: its length, whether it is matched or mismatched, and its acceptability. The model includes a threeway interaction term and all lower-order terms for these variables, with sum-coded categorical variables and log-transformed prefix lengths, along with a random intercept term for the phenomenon (controlling for variation in baseline accuracies per phenomenon).

### B5　主效应　·　1

报维基长度主效应及按条件跨长度平均。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6)　分页文本　原引保留

> Quantitatively, no main effect of prefix length is significant (p &gt; 0.2 for all models) for Wikipedia sentences.

### B6　交互作用　·　1

主回归包含并报告三重交互。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6)　分页文本　原引保留

> These effects manifest quantitatively in a three-way interaction between prefix (un-)acceptability, (mis-)match, and length (p &lt; 0.007 for all models on BLiMP and SyntaxGym).

### C1　随机化　·　1

随机抽前缀、组内不放回。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=9)　分页文本　原引保留

> We find that acceptability judgements are generally robust when the test sentences are preceded by randomly sampled linguistic contexts.

### C3　恒定　·　1

一对目标固定相同上下文。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　分页文本　本轮定位

> To increase the token length while maintaining the MPP formulation, we introduce a context c by prepending the same sequence to each target x and x′ in S.

### C4　匹配　·　1

最小对只改词序或少数词元，与匹配前缀不同。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=1)　分页文本　本轮定位

> Under the MPP, models are presented with datasets containing pairs of minimally differing text sequences—usually differing in word order or in a few tokens—one of which is deemed by humans to be acceptable and the other unacceptable.

### C5　纳入为变量　·　1

将现象层基线差异纳入随机截距调整，未另设连续协变量。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)　分页文本　原引保留

> and its acceptability. The model includes a threeway interaction term and all lower-order terms for these variables, with sum-coded categorical variables and log-transformed prefix lengths, along with a random intercept term for the phenomenon (controlling for variation in baseline accuracies per phenomenon).

### E5　提示编制与评分线索的影响　·　1

统一以句点和空格连接，同对共用，控制表面格式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　分页文本　本轮定位

> We also gradually increase the length of the context c by sampling multiple sentences from a known set, and concatenating them with periods and spaces as delimiters.

### E6　天花板与地板效应　·　1

图10、11中BLiMP一批现象贴近满分或零，部分降幅超过90点。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=2)　分页文本　本轮定位

> Conversely, we observe a strong opposite effect of ex- posing the model to longer and longer prefixes containing acceptability violations: models’ judgements degrade drastically, performing far below chance.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=15)　分页文本　本轮定位

> Figure 11: Correlation between accuracy with maximum-length unacceptable prefix and baseline accuracy, for each model and dataset.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=19)　分页文本　本轮定位

> Table 2: Top 10 phenomena in BLiMP (Warstadt et al., 2020a) with largest average ∆ decrease in acceptability over the full context window, when primed with unacceptable prefixes.

### F1　统计结论效度　·　1

混合回归、交互p值、区间、秩相关。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6)　分页文本　本轮定位

> These effects manifest quantitatively in a three-way interaction between prefix (un-)acceptability, (mis-)match, and length (p &lt; 0.007 for all models on BLiMP and SyntaxGym).

### F2　内部效度　·　1

域外及保结构操纵检验纯长度与模板捷径。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7)　分页文本　本轮定位

> These perturbations increase prefix length and shift the position of certain tokens (e.g., the main verb) in c relative to their counterparts in the test sentence. This enables us to test whether the models are merely learning to associate fragile token-position pairings between the prefix and test sentences, or whether they are relying on relevant abstract syntactic information.

### F3　构念效度　·　1

以严格关键区重复及基线相关查增量信息。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=14)　分页文本　本轮定位

> To test this, we evaluated (for every model and dataset) the correlation between a model’s baseline performance and its performance with a maximal amount of acceptable or unacceptable matched prefixes.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　分页文本　本轮定位

> These two datasets offer complementary value to the analyses in this paper: BLiMP’s large scale allows us to make general conclusions about the average effect of prefix interventions, while SyntaxGym’s stringent evaluation allows us to verify that the effects are sustained under more rigorous experimental conditions.

### F4　外部效度　·　1

跨基准和公平任务，限英语。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=9)　分页文本　原引保留

> Our results are currently limited to English. Certain languages have grammatical features (such as case marking) that could strongly impact on language models’ acceptability judgments, and this could affect the trends we have observed. Future work should investigate similar phenomena across

### G1　分析单位　·　1

句对计分，按现象和前缀长度汇总。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=13)　分页文本　本轮定位

> To compute the rank-order correlation, we first obtain mean accuracies across the 20 BLiMP phenomena that respond most strongly to matched prefixing. We do this for each perturbation strategy, as well as the non-perturbed matched prefixes. We then take the mean across all prefixing lengths for OPT 6.7B (i.e., we convert each line in Figure 5 into a single number by taking the mean along the x-axis).

### G2　随机效应　·　1

现象随机截距。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)　分页文本　原引保留

> and its acceptability. The model includes a threeway interaction term and all lower-order terms for these variables, with sum-coded categorical variables and log-transformed prefix lengths, along with a random intercept term for the phenomenon (controlling for variation in baseline accuracies per phenomenon).

### G3　材料作为随机效应　·　1

句法材料套随机截距，另按题点二列检验；无单句随机截距。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)　分页文本　本轮定位

> The regression predicts a model’s acceptability judgement accuracy for a given phenomenon as a function of the three previously introduced properties of the prefix c: its length, whether it is matched or mismatched, and its acceptability. The model includes a threeway interaction term and all lower-order terms for these variables, with sum-coded categorical variables and log-transformed prefix lengths, along with a random intercept term for the phenomenon (controlling for variation in baseline accuracies per phenomenon).

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=16)　分页文本　本轮定位

> We find very low and non-significant correlations with dependency overlap and token overlap (ρp &lt; 0.05, p &gt; 0.1) regardless of prefixing strategy or model size.

### G5　研究者自由度　·　1

筛23套，事后选反应最强的20类。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7)　分页文本　本轮定位

> We selected the phenomena which showed the greatest change in accuracy (averaged across models) between their baseline accuracy and their accuracy after matched prefixing at the greatest lengths tested in the analysis (Appendix Table 1).

### J5　少样本示例选择与排列　·　1

将无标记同类或异类启动句作为上下文学习样例，按组抽入，非标签演示。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)　分页文本　本轮定位

> Our approach contributes to this body of work by testing whether LLMs can also extract more abstract features, such as grammaticality or stereotypicality, given enough priming examples.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=4)　分页文本　本轮定位

> For each x ∈ S, we construct the context c by sampling N sentences (without replacement) from each group, concatenating them, until the input reaches 1000 tokens.6 Traditionally, most work on priming has only considered grammatically acceptable sentences as the context.

### J7　长上下文信息位置效应　·　1

增长前缀移动目标在输入中的位置，且专门偏移关键动词检测位置对应。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=7)　分页文本　本轮定位

> These perturbations increase prefix length and shift the position of certain tokens (e.g., the main verb) in c relative to their counterparts in the test sentence. This enables us to test whether the models are merely learning to associate fragile token-position pairings between the prefix and test sentences, or whether they are relying on relevant abstract syntactic information.

### J16　模型作为被试的范式定位　·　1

将心理语言学结构启动范式用于模型并解释适应，未直接招人。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=3)　分页文本　本轮定位

> Our approach contributes to this body of work by testing whether LLMs can also extract more abstract features, such as grammaticality or stereotypicality, given enough priming examples.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=8)　分页文本　本轮定位

> To our knowledge, our study is the first to consider structural priming in concert with in-context learning; we have found quantitative, graded effects of structural priming on string probabilities, subject to the length of the context.

### J17　能力变化与指标阈值　·　1

比较五档OPT和GPT2随规模的敏感性，发现仅不合法前缀放大。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)　分页文本　本轮定位

> We study autoregressive language models at varying sizes—we consider GPT2 (small, 124M parameters) (Radford et al., 2018), and a subset of the OPT family (125M, 350M, 1.3B, 2.7B and 6.7B parameters; Zhang et al. 2022).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=6)　分页文本　本轮定位

> Scale amplifies this effect only for unacceptable sentences (Figure 3). For example, OPT 6.7B suffers the largest degradation of acceptability task accuracy with increasing length of ungrammatical context, compared to GPT2.

### J19　评估可复现性与版本依赖　·　1

明确GPT2 small及OPT版本规格。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_070.pdf#page=5)　分页文本　本轮定位

> We study autoregressive language models at varying sizes—we consider GPT2 (small, 124M parameters) (Radford et al., 2018), and a subset of the OPT family (125M, 350M, 1.3B, 2.7B and 6.7B parameters; Zhang et al. 2022).

