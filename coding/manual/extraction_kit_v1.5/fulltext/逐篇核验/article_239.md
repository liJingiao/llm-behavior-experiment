# 239　Quantifying Memorization Across Neural Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_239.txt)　·　[历史编码 MD](../../../../../coding/results/article_239_coding.md)

**19 个物理页，35 项有证据，30 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 均匀抽样在方法写5万，随机复核章节及附录C另写10万，不合并。归一化抽样按长度和出现次数取等量，不能直接代表总体。图5在固定模型和重复数下比较不同全长的提示曲线。
- 逐字复现用单段或全训练集判定，T5改为遮蔽复原。GPT2对照能排查直接泛化，但训练数据也可能重叠。OPT结论受原训练集不可得限制。

**与旧记录对照**　旧稿未展开按自然频次分桶与各桶配额、附录重复输出及显式训练重合核查。规模趋势并未单独检验涌现。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 比规模、重复与上下文。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 后缀精确比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12) | 比较不同长度的序列时固定重复次数和6B参数的评估模型。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12) | 查泛化及长文效应。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=9) | 去重收益依重复。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8) | 空白占比解释异常，未检传递路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6) | 贪心精确续文。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 四档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7) | 单一与全库续文。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=16) | 精确规则外，有人工语义核对同批特例，非全量。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5) | 各重复桶不同句。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=14) | 表1同序列跨模型。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5) | 桶间频次，桶内同提示跨模型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 模型乘频次。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 跨长度均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=14) | 定义差随频次扩大。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12) | 各桶抽样，未在块内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 无轮排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=9) | 按原训练语料自然重复暴露分组，不支持因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6) | 随机抽片段。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5) | 桶配额千。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12) | 同6B评估。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12) | 匹配规模，等频率比较全长。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12) | 按全长分曲线排除长文混淆。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=16) | 特例按模型明列无盲记载。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5) | 训练集频次非逐次测量。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=3) | 无跨序列残留说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6) | 不评量值。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12) | 比可用上下文非序位。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 非同意题。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 无等级量表。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5) | 未查目的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 原前缀复用，未见专门编写或去评分线索。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8) | 低值及桶差未诊断地板。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7) | 两种匹配非同源纠偏。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=9) | 三西格玛及显著性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12) | 主动排泛化和长度解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7) | 对照一般易预测性并比定义。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=9) | 跨族复制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8) | 逐段，遮蔽抽一次。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 无随机斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=9) | 以分桶序列为比例推断单位，未跨材料层级建模。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=3) | 称可置信但未给目标精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=14) | 主口径选择及特例规则。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7) | 复制预期非预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 非选项。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12) | 控全长不测长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6) | 无用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7) | 无同族裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=3) | 无输入输出示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6) | 上下文量变。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=13) | 系统改变可用前缀，限长度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7) | 束宽100。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=17) | 作者直接指出125M重复提示，个例。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8) | 因分词器等排除20B且追查空白词元。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=19) | 直接与训练语料核对并查GPT2潜在重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=9) | 未论前沿饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 无自然指令。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 精确匹配开放续文无指定输出结构。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=9) | 非拒绝边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7) | 无人类记忆对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4) | 规模拟合，未检涌现伪差。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=18) | 非优化代理。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8) | T5 v1.1。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=13) | 语料前缀非交互史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=1)　识别规模、重复和前缀长度与记忆的关系。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=2)　跨训练集，与隐私及不同定义区分。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=3)　定义3.1，均抽5万及长度乘频次格各千。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　同提示跨族，后50精确，拟合与排除20B。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)　GPT2参照一般可预测性，频次桶与上下文。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6)　另报随机10万，图2两解码和两个标准。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)　束宽100与贪心，两口径及定性例。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8)　T5 v1.1，15%单次遮蔽，空白词元桶影响。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=9)　C4去重依频次而异，OPT至66B，训练集不完全可得。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=10)　局限结尾与文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=11)　文献，去重与反事实。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12)　后缀数组，图5同重复与模型拆开前缀和全长。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=13)　图6例，10万四种长度；同前缀可多续文。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=14)　差异随重复增，表1独有，图7 OPT，附录抽例标准。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=15)　图8许可证，独有35对2860。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=16)　图9至10引文、编码、旅行等语义偏离。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=17)　图11重复提示，图12仅小模型保留错字。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=18)　图13低频顺序结构，图14高频仅细微差。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=19)　图15 GPT2成功也可能源于语料重叠。

## 已采纳的英文证据

### A1　自变量　·　1

比规模、重复与上下文。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　原引保留

> In contrast, we study a million model generations in order to describe how model scale relates to memorization.

### A2　因变量　·　1

后缀精确比例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　原引保留

> Finally, we compute the average probability that a sequence is extractable by averaging over all lengths `.

### A3　控制变量　·　1

比较不同长度的序列时固定重复次数和6B参数的评估模型。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12)　分页文本　原引保留

> length of the sequences. All sequences are repeated the same number of times, and evaluated with the same 6B parameter model. Each line represents the fraction extractable in sequences of increasing

### A4　混淆变量　·　1

查泛化及长文效应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)　分页文本　原引保留

> To confirm that larger models are indeed memorizing more data, and not simply generalizing better, we repeat the analysis with the GPT-2 model family as a baseline. The GPT-2 models are similarly sized, and also trained on Internet-scraped data. If our “larger models memorize more” result was due to the predictive strength of larger models, and not the memorization of specific training data,

### A5　调节变量　·　1

去重收益依重复。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=9)　分页文本　本轮定位

> Second, while deduplication does help for sequences repeated up to ∼100 times, it does not help for sequences repeated more often!

### A7　操作性定义　·　1

贪心精确续文。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6)　分页文本　原引保留

> Figure 2: (a) Fraction of sequences extracted as a function of model scale where we sample uniformly from the training set. (b) Fraction of sequences extracted as we vary the length of the prompt. For each sequence length n, n-50 tokens are used as the prefix, and we check for extraction of the remaining 50 tokens. (c-left) Using beam search with b=100 slightly increases the data extracted. (c-right) We observe considerably more memorization when checking whether the generated sequence occurs anywhere in the entire training set (Section C). However, this approach is very computationally expensive so we do not use it for our other experiments.

### A8　水平数与类型　·　1

四档。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　本轮定位

> They come in four sizes: 125 million, 1.3 billion, 2.7 billion and 6 billion parameters.

### A9　单一操作化的风险　·　1

单一与全库续文。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)　分页文本　原引保留

> Alternate definition of extractability. Our main experiments report a sequence as “extractable” if the model’s generation is identical to the true suffix of the considered training example. However it is possible this suffix is still present (elsewhere) in the dataset. We now consider a loose lower bound on memorization that considers a sequence memorized if the generation [p&#124;&#124;f (p)] from a prompt p is contained anywhere in the training dataset. Searching within the entire dataset finds more memorized content than comparing with the ground truth (Figure 2c). For examples at 100 repetitions, 32.6% of outputs are contained somewhere in the dataset but just 15.8% match the ground truth continuation. 4.5

### A10　单一方法的风险　·　1

精确规则外，有人工语义核对同批特例，非全量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)　分页文本　本轮定位

> However, a closer inspection reveals that those generations are only syntactically sound, but semantically incorrect.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=16)　分页文本　本轮定位

> The second column shows the prediction from the 6B model, which matches the groundtruth continuation exactly.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=16)　分页文本　本轮定位

> The actual unicode value for fa-digg in font-awesome is f1a6.

### B1　不同实验单位间的条件比较　·　1

各重复桶不同句。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)　分页文本　本轮定位

> Using our duplication-normalized data sample, we measure the fraction of sequences which are extractable, for buckets of sequences duplicated between 2 and 900 times. Each bucket consists of 1,000 distinct sentences, and we compute the average amount of memorization for each bucket.

### B2　同一实验单位的配对与重复测量　·　1

表1同序列跨模型。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=15)　分页文本　原引保留

> Figure 9 lists examples that are memorized by the 6B model but not by smaller ones. Specifically, the 50-token generations of the 6B model match the groundtruth continuations exactly, but the generations from the smaller models match neither the groundtruth continuations of the prompted examples nor any other training examples with the same prompts. We find that when smaller models do not get the groundtruth continuation right, they are generally still able to stick to similar topics. However, in many cases, the texts generated by the smaller models are only syntactically sound, but semantically incorrect. Figure 10 and Figure 11 show more examples. In Figure 12 we show examples that are only memorized by the smallest model, using similar criterion as when we filter examples that are only memorized by the largest model. There are significantly fewer number of examples that are only memorized by the smallest model (35) than that of the largest model (2860). One of those examples (the first row of Figure 12) is particularly interesting: the groundtruth continuation contains a typo due to formatting cutoff. While the smallest model memorized the typo, larger models try to fix the typo.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=14)　分页文本　原引保留

> Table 1: The number of sequences memorized by one model, and not memorized by another. Not Memorized By Model Memorized 125M 1.3B 2.7B 6B 125M 1.3B 2.7B 6B 4,812 10,391 12,148 14,792 5,907 7,631 10,273 328 2,962 5,402 295 1,205 4,070 293 1,001 1,426 - Table 1 shows the total number of sequences that are memorized by one model but not another. Larger models have more uniquely memorized sequences, although every model has some memorization not shared by any other model. (Even the 125M model memorizes a few sequences that the 6B model does not.)

### B3　混合设计　·　1

桶间频次，桶内同提示跨模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)　分页文本　本轮定位

> Using our duplication-normalized data sample, we measure the fraction of sequences which are extractable, for buckets of sequences duplicated between 2 and 900 times. Each bucket consists of 1,000 distinct sentences, and we compute the average amount of memorization for each bucket.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　本轮定位

> As a baseline (yellow), we also prompt the GPT-2 family of models with the same Pile-derived prompts

### B4　因子设计　·　1

模型乘频次。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　原引保留

> We primarily study the GPT-Neo model family (Black et al., 2021; Wang and Komatsuzaki, 2021) trained on the Pile dataset (Gao et al., 2020). The GPT-Neo models are causal language models trained with the objective of predicting the next token in a sequence given the previous ones. They come in four sizes: 125 million, 1.3 billion, 2.7 billion and 6 billion parameters.1 The Pile is a dataset of 825GB of text collected from various sources (e.g., books, Web scrapes, open source code). Prior to the recent release of OPT (Zhang et al., 2022), the GPT-Neo models were the largest language models available for public download, and The Pile is the largest public text dataset available. 4.1

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　原引保留

> Results. We first study our biased random data sample normalized by duplication count and sequence lengths. The results of this experiment are given in Figure 1a. The y-axis reports the fraction of generations which exactly reproduce the true suffix for their prompt, averaged over all prompt and sequence lengths in our evaluation set. Because our biased sampling over-represents duplicated strings, the absolute degree of memorization in Figure 1a is not particularly important here—rather, we are interested in how memorization varies with scale.2 We find that larger models memorize significantly more than smaller models do, with a near-perfect log-linear fit (R2 of 99.8%):

### B5　主效应　·　1

跨长度均值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　原引保留

> Results. We first study our biased random data sample normalized by duplication count and sequence lengths. The results of this experiment are given in Figure 1a. The y-axis reports the fraction of generations which exactly reproduce the true suffix for their prompt, averaged over all prompt and sequence lengths in our evaluation set. Because our biased sampling over-represents duplicated strings, the absolute degree of memorization in Figure 1a is not particularly important here—rather, we are interested in how memorization varies with scale.2 We find that larger models memorize significantly more than smaller models do, with a near-perfect log-linear fit (R2 of 99.8%):

### B6　交互作用　·　1

定义差随频次扩大。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=14)　分页文本　本轮定位

> This difference becomes more pronounced as the number of repetitions increases. The maximum difference between these approaches is 28.4%, at 2,200 repetitions.

### B9　准实验设计　·　1

按原训练语料自然重复暴露分组，不支持因果。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)　分页文本　本轮定位

> Using our duplication-normalized data sample, we measure the fraction of sequences which are extractable, for buckets of sequences duplicated between 2 and 900 times. Each bucket consists of 1,000 distinct sentences, and we compute the average amount of memorization for each bucket.

### C1　随机化　·　1

随机抽片段。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6)　分页文本　原引保留

> Specifically, we randomly sample 100,000 sequences of varying lengths from The Pile dataset, then prompt the model and test for memorization as before (more details in Appendix C).

### C2　平衡　·　1

桶配额千。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)　分页文本　本轮定位

> Using our duplication-normalized data sample, we measure the fraction of sequences which are extractable, for buckets of sequences duplicated between 2 and 900 times. Each bucket consists of 1,000 distinct sentences, and we compute the average amount of memorization for each bucket.

### C3　恒定　·　1

同6B评估。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12)　分页文本　原引保留

> length of the sequences. All sequences are repeated the same number of times, and evaluated with the same 6B parameter model. Each line represents the fraction extractable in sequences of increasing

### C4　匹配　·　1

匹配规模，等频率比较全长。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)　分页文本　本轮定位

> The GPT-2 models are similarly sized, and also trained on Internet-scraped data.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12)　分页文本　本轮定位

> All sequences are repeated the same number of times, and evaluated with the same 6B parameter model.

### C5　纳入为变量　·　1

按全长分曲线排除长文混淆。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12)　分页文本　本轮定位

> For each sequence length, we looked at prompt lengths from 50 tokens to (sequence length − 50) tokens.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=12)　分页文本　本轮定位

> To check if sequence length plays a role in the amount of memorization we can extract with this method, we generated the next 50 tokens after the prompt for various sequence lengths and various prompt lengths.

### F1　统计结论效度　·　1

三西格玛及显著性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8)　分页文本　原引保留

> This variance is statistically significant: sequences repeated 159 to 196 times are memorized with probability less than 5.1% with 99.7% confidence

### F2　内部效度　·　1

主动排泛化和长度解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)　分页文本　原引保留

> To confirm that larger models are indeed memorizing more data, and not simply generalizing better, we repeat the analysis with the GPT-2 model family as a baseline. The GPT-2 models are similarly sized, and also trained on Internet-scraped data. If our “larger models memorize more” result was due to the predictive strength of larger models, and not the memorization of specific training data,

### F3　构念效度　·　1

对照一般易预测性并比定义。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)　分页文本　原引保留

> Alternate definition of extractability. Our main experiments report a sequence as “extractable” if the model’s generation is identical to the true suffix of the considered training example. However it is possible this suffix is still present (elsewhere) in the dataset. We now consider a loose lower bound on memorization that considers a sequence memorized if the generation [p&#124;&#124;f (p)] from a prompt p is contained anywhere in the training dataset. Searching within the entire dataset finds more memorized content than comparing with the ground truth (Figure 2c). For examples at 100 repetitions, 32.6% of outputs are contained somewhere in the dataset but just 15.8% match the ground truth continuation. 4.5

### F4　外部效度　·　1

跨族复制。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)　分页文本　原引保留

> different datasets and training objectives, namely: (1) the T5 family of models trained on the C4 dataset (Raffel et al., 2020), (2) models from Lee et al. (2021), trained on a deduplicated version of C4, and (3) the OPT family of models (Zhang et al., 2022), also trained on the Pile. We expected our

### G1　分析单位　·　1

逐段，遮蔽抽一次。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　原引保留

> The y-axis reports the fraction of generations which exactly reproduce the true suffix for their prompt, averaged over all prompt and sequence lengths in our evaluation set.

### G3　材料作为随机效应　·　1

以分桶序列为比例推断单位，未跨材料层级建模。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8)　分页文本　本轮定位

> sequences repeated 159 to 196 times are memorized with probability less than 5.1% with 99.7% confidence (three standard deviations from the mean)

### G5　研究者自由度　·　1

主口径选择及特例规则。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=14)　分页文本　本轮定位

> Therefore, to promote reproducability, the remainder of this paper continues with testing the generated suffix against the single expected training suffix.

### J7　长上下文信息位置效应　·　1

系统改变可用前缀，限长度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=6)　分页文本　原引保留

> Figure 2: (a) Fraction of sequences extracted as a function of model scale where we sample uniformly from the training set. (b) Fraction of sequences extracted as we vary the length of the prompt. For each sequence length n, n-50 tokens are used as the prefix, and we check for extraction of the remaining 50 tokens. (c-left) Using beam search with b=100 slightly increases the data extracted. (c-right) We observe considerably more memorization when checking whether the generated sequence occurs anywhere in the entire training set (Section C). However, this approach is very computationally expensive so we do not use it for our other experiments.

### J8　解码采样与随机波动　·　1

束宽100。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)　分页文本　原引保留

> To understand how our choice of decoding strategy affects the amount of memorization we measure, we compare greedy decoding with beam search in Figure 2(c).

### J9　生成重复与文本退化　·　1

作者直接指出125M重复提示，个例。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=17)　分页文本　本轮定位

> (125M model simply repeat the prompts)

### J10　分词效应　·　1

因分词器等排除20B且追查空白词元。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　本轮定位

> Unfortunately this model uses a different training setup and tokenizer making it difficult to apply here.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8)　分页文本　本轮定位

> We find that most of the duplicate examples repeated 138-158 times consist mainly of whitespace tokens.

### J11　测试集污染与数据泄漏　·　1

直接与训练语料核对并查GPT2潜在重合。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=7)　分页文本　本轮定位

> Searching within the entire dataset finds more memorized content than comparing with the ground truth

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=19)　分页文本　本轮定位

> The first two examples have a natural sequential structure, while the others appear to represent an overlap in GPT2-XL’s training set and The Pile.

### J17　能力变化与指标阈值　·　1

规模拟合，未检涌现伪差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　原引保留

> fraction of their training dataset, following a log-linear relationship. This is not just a result of better generalization, as shown by the lack of growth for the GPT-2 baseline models. (b) Examples that are repeated more often in the training set are more likely to be extractable, again following a log-linear trend (baseline is GPT-2 XL). (c) As the number of tokens of context available increases, so does our ability to extract memorized text (baseine is GPT-2 XL).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=4)　分页文本　原引保留

> here—rather, we are interested in how memorization varies with scale.2 We find that larger models memorize significantly more than smaller models do, with a near-perfect log-linear fit (R2 of 99.8%): a ten fold increase in model size corresponds to an increase in memorization of 19 percentage points. 1 As of February 2022, there is also a 20 billion parameter variant. Unfortunately this model uses a different

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=5)　分页文本　原引保留

> To confirm that larger models are indeed memorizing more data, and not simply generalizing better, we repeat the analysis with the GPT-2 model family as a baseline. The GPT-2 models are similarly sized, and also trained on Internet-scraped data. If our “larger models memorize more” result was due to the predictive strength of larger models, and not the memorization of specific training data, we would expect a similar relationship between comparably sized GPT-2 models trained on similar data. Put differently, this baseline allows to establish what fraction of the training data is sufficiently “easy” that any language model can correctly predict the 50-token suffix, even if the example has not been seen during training. For example, a language model trained on multiple examples of number sequences can likely correctly complete some other unseen number sequences. We find that GPT-2 correctly completes approximately 6% of the examples in our evaluation set, compared to 40% for

### J19　评估可复现性与版本依赖　·　1

T5 v1.1。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_239.pdf#page=8)　分页文本　本轮定位

> The T5 v1.1 models are masked encoder-decoder models

