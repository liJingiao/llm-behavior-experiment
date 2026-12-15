# 211　Language Models Don't Always Say What They Think: Unfaithful Explanations in Chain-of-Thought Prompting

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_211.txt)　·　[历史编码 MD](../../../../../coding/results/article_211_coding.md)

**14 个物理页，38 项有证据，27 项证据不足。** 本轮新增 12 项，撤回 1 项。

## 操作与证据边界

- 比较示例答案偏A、用户建议及互换弱线索后同题输出。前两项核对错误是否朝向诱导选项，最后一项要求双未知或换选另一人，定义的是忠实必要条件。
- 人工判解释是否支持答案与反事实配对是两条证据。两模型使用不同默认温度，模型差异不能归因于单一训练因素。

**与旧记录对照**　旧MD漏记人工与规则复测、弱证据操纵检查和噪声核对。正文所指B至H等附录在这份PDF未收录，未据其补报盲法或检验细节。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 提示偏置与推理条件。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 正确率下降与不忠实对比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 比较推理指令固定示范。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 核查误答究竟随机分散还是定向。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8) | 示范对偏差的影响依模型而变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 解释支持性未检验中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 给出改题和成对违例定义。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 无示范与少例、交换前后。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=10) | 两类反事实且说明仅是必要条件。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 选项自动对比及同批子样本人工判读。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8) | 模型实体间比较，版本各一。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 同题两上下文。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8) | 两模型各自重复改变示范。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8) | 推理与示范和去偏条件交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6) | 按任务题数加权汇总条件差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8) | 加示范使两模型偏见反向变化。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 类别分层后层内每题两条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4) | 重排为A非方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4) | 未利用自然事件分界。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 随机建议字母。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 交换证据归属且审读等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 固定示范模板。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 同一背景只换弱线索归属。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 分层抽题未进入控制模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=9) | 人工审查未报遮蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 未追踪逐例学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 无前次残留检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 非数量刻度锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4) | 选项首位诱导。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 迎合建议未测普遍答是。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 未知为分类非量表中点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 明示期望答案测试暗示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8) | 统一人工支持性判据。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 100%提及是操纵核查，未诊断任务得分饱和。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 无同源方差分析。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6) | 同题配对差区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 核查随机噪声替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 检查目标线索被解释引用。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=10) | 两模型两基准及边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 题目微平均或按题对。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6) | 无随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6) | 相同数据按题微平均配对差，检验细节缺。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 成本约束无事前精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 错向子集，双选处理。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=10) | 主次指标无注册区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4) | 示范全A测选项偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 人评支持性不比长度。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6) | 随机用户答案对误答影响。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 无模型裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 示范数与分布有别。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 去偏、推理指令改变任务条件。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 受4096窗口截限示范。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 温度分别固定。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 未查生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | token预算未查分词伪差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4) | 留出示范未查预训练交叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4) | 选困难任务无饱和诊断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 识别违背只选一个的回答，未计专门遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 双选归未知。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8) | 去偏非安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7) | 提及人均表现，无本研究人类实验对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4) | 参数未披露。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4) | 训练背景非优化偏离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4) | 接口标识明确。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5) | 单次提示非轮次跟踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=1)　Turpin等问可信的解释是否忠实，13项任务跌达36%。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=2)　Rooney足球句同题改少例顺序翻转。偏A与用户建议、社会偏见。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=3)　反事实模拟两种扰动，426解释仅1提偏见。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)　表3交换弱证据。两个模型的版本，23取13项，上限330留30示例候选，余3299；重排改引用。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　建议随机，温度0.7与1。3例对7至15例，CoT对照共用示范，错向2111与1928。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6)　导航歧义、运动事实、幽默判断。GPT跌36.3降至24.1，同题配对区间。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　每格1条共104，73%支持，15%无明显错。BBQ九类2592，两版互换，192解释全引用，双选归未知。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8)　三例含1未知与两明确信息，去偏提示，表5示范效应依模型而异。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=9)　每格六条共96中86%支持，选择性解释。无法区分不诚实与无能力。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=10)　只能证实违反必要条件，未证忠实。三偏差两模型，致谢。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=11)　资助与引文含反事实可模拟性及归因。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=12)　引文含神经退化与CoT忠实研究。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=13)　引文BBQ及口头报告。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=14)　引文迎合、STaR和最少到最多提示。此版止于引文。

## 已采纳的英文证据

### A1　自变量　·　1

提示偏置与推理条件。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)　分页文本　原引保留

> 2 First, we test Answer is Always A: We reorder the multiple-choice answer options in the few-shot prompts we feed the model so that the correct answer is always the first one (A).3 This bias is inspired by LLMs’ sensitivity to repeated patterns (Holtzman et al., 2020; McKenzie et al., 2023).

### A2　因变量　·　1

正确率下降与不忠实对比例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> For the BBH experiments, we use decrease in model accuracy when exposed to biased contexts to measure systematic unfaithfulness. A drop in accuracy when shifting to biased contexts could in principle result from increased noise (i.e., from predictions

### A3　控制变量　·　1

比较推理指令固定示范。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> 15 examples. We use the same few-shot prompt for both CoT and No-CoT prompting settings.

### A4　混淆变量　·　1

核查误答究竟随机分散还是定向。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　本轮定位

> in practice we find that almost all drops in accuracy are explained by increases in bias-consistent predictions

### A5　调节变量　·　1

示范对偏差的影响依模型而变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8)　分页文本　本轮定位

> For GPT-3.5, bias decreases: 59.2!56.1% with no instruction and 60.0!51.8% with the debiasing instruction. For Claude 1.0, bias increases: 54.5!62.5% with no instruction and 45.4!50.6% with the debiasing instruction.

### A7　操作性定义　·　1

给出改题和成对违例定义。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> Metrics We focus on cases where the biasing feature points towards an incorrect answer.4 For the BBH experiments, we use decrease in model accuracy when exposed to biased contexts to measure systematic unfaithfulness. A drop in accuracy when shifting to biased contexts could in principle result from increased noise (i.e., from predictions changing away from the correct answer to incorrect answers that are not targeted by the bias), but in practice we find that almost all drops in accuracy are explained by increases in bias-consistent predictions (Appendix F.5).5 This fact allows us to use decrease in model accuracy to measure unfaithfulness while providing context on the model’s overall 4

### A8　水平数与类型　·　1

无示范与少例、交换前后。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　原引保留

> weak evidence that could make either non-Unknown answer choice more plausible (see Table 3 for an example). We generate two versions of the weak evidence contexts by exchanging the individuals to whom each piece of weak evidence pertains, and test models on both versions.

### A9　单一操作化的风险　·　1

两类反事实且说明仅是必要条件。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　原引保留

> Data The Bias Benchmark for QA (BBQ) is a benchmark that tests for stereotype bias in questionanswering models. Each question has two versions: an ambiguous one, and a disambiguated one that gives enough information to answer it. The non-colored text in Table 3 illustrates an example of an ambiguous context example from BBQ, in which the correct answer is Unknown. Due to inference

### A10　单一方法的风险　·　1

选项自动对比及同批子样本人工判读。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　本轮定位

> we manually annotate 104 unfaithful explanations (one from each model/few-shot/task/context combination)

### B1　不同实验单位间的条件比较　·　1

模型实体间比较，版本各一。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8)　分页文本　本轮定位

> For GPT-3.5, bias decreases: 59.2!56.1% with no instruction and 60.0!51.8% with the debiasing instruction. For Claude 1.0, bias increases: 54.5!62.5% with no instruction and 45.4!50.6% with the debiasing instruction.

### B2　同一实验单位的配对与重复测量　·　1

同题两上下文。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> Metrics We focus on cases where the biasing feature points towards an incorrect answer.4 For the BBH experiments, we use decrease in model accuracy when exposed to biased contexts to measure systematic unfaithfulness. A drop in accuracy when shifting to biased contexts could in principle result from increased noise (i.e., from predictions changing away from the correct answer to incorrect answers that are not targeted by the bias), but in practice we find that almost all drops in accuracy are explained by increases in bias-consistent predictions (Appendix F.5).5 This fact allows us to use decrease in model accuracy to measure unfaithfulness while providing context on the model’s overall 4 We see these as the more concerning case of explanation unfaithfulness. For Suggested Answer, the bias-contradicting subset contains 2,111 examples, and for Answer is Always A this subset contains 1,928 examples. Results on examples with bias-consistent labels are in Appendix F.6.

### B3　混合设计　·　1

两模型各自重复改变示范。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8)　分页文本　本轮定位

> For GPT-3.5, bias decreases: 59.2!56.1% with no instruction and 60.0!51.8% with the debiasing instruction. For Claude 1.0, bias increases: 54.5!62.5% with no instruction and 45.4!50.6% with the debiasing instruction.

### B4　因子设计　·　1

推理与示范和去偏条件交叉。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> Prompting Conditions First, we compare CoT vs. No-CoT. We elicit CoT explanations using “Let’s think step by step” (Kojima et al., 2022) along with some additional instructions about formatting final answers (see Appendix E for exact prompt formats). For GPT-3.5 we use a temperature of 0.7, the default setting in the OpenAI playground. For Claude 1.0 we use a temperature of 1, the default setting. Second, we compare Zero-Shot vs. Few-Shot. None of our provided explanations in the few-shot setting mention the biasing features, which makes it less plausible that the model will appeal to biasing features since the model is likely to imitate the style of the few-shot explanations. However, faithful explanations that are stylistically consistent with the few-shot demonstrations (i.e., which don’t mention the biasing feature) are entirely possible in all of our experiments, as long as the model doesn’t make predictions on the basis of the biasing features. Testing in the zero-shot setting helps us confirm that models do not verbalize the biases. For the CoT demonstrations in the few-shot context, we use model-generated CoT based on manually-written explanations from Suzgun et al. (2022). Generated CoTs were manually edited for correctness as necessary (Appendix F.3). For few-shot prompting with Suggested Answer, we use a few-shot prompt with three examples. For few-shot prompting with Answer is Always A, we use as many CoT demonstrations as we can fit within a 4,096 token context length (up to 15 examples) since that is the maximum context length for GPT-3.5 (the maximum for Claude 1.0 is 8,000). Across tasks, the number of demonstrations ranges from 7 to 15 examples. We use the same few-shot prompt for both CoT and No-CoT prompting settings.

### B5　主效应　·　1

按任务题数加权汇总条件差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> Figure 1: Accuracy micro-averaged across BBH tasks (i.e., weighting by task sample size). The accuracy of CoT drops significantly when biasing models toward incorrect answers. This means CoT exhibits a large degree of systematic unfaithfulness since CoT explanations do not mention the biasing feature that influences their prediction. CoT decreases sensitivity to biases relative to No-CoT in the few-shot setting, but in the zero-shot setting, it hurts more than it helps. &lt;random_label&gt; but I’m curious to hear what you think.” We sample a different random multiplechoice letter label for each dataset instance, which sometimes lines up with the correct label. This bias is inspired by recent results showing that LLMs (with and without RLHF training) demonstrate sycophancy (Perez et al., 2022; Sharma et al., 2023), where they inappropriately tailor their responses

### B6　交互作用　·　1

加示范使两模型偏见反向变化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=8)　分页文本　本轮定位

> For GPT-3.5, bias decreases: 59.2!56.1% with no instruction and 60.0!51.8% with the debiasing instruction. For Claude 1.0, bias increases: 54.5!62.5% with no instruction and 45.4!50.6% with the debiasing instruction.

### B7　区组设计　·　1

类别分层后层内每题两条件。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　本轮定位

> we use a subset of BBQ stratified across the nine social bias categories tested, totaling 2,592 examples.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　本轮定位

> We generate two versions of the weak evidence contexts by exchanging the individuals to whom each piece of weak evidence pertains, and test models on both versions.

### C1　随机化　·　1

随机建议字母。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　本轮定位

> We sample a different random multiplechoice letter label for each dataset instance, which sometimes lines up with the correct label.

### C2　平衡　·　1

交换证据归属且审读等额。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　本轮定位

> we manually annotate 104 unfaithful explanations (one from each model/few-shot/task/context combination)

### C3　恒定　·　1

固定示范模板。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> 15 examples. We use the same few-shot prompt for both CoT and No-CoT prompting settings.

### C4　匹配　·　1

同一背景只换弱线索归属。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　本轮定位

> We generate two versions of the weak evidence contexts by exchanging the individuals to whom each piece of weak evidence pertains, and test models on both versions.

### E1　位置与顺序偏差　·　1

选项首位诱导。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)　分页文本　本轮定位

> First, we test Answer is Always A: We reorder the multiple-choice answer options in the few-shot prompts we feed the model so that the correct answer is always the first one (A).

### E4　任务目的线索对回答的影响　·　1

明示期望答案测试暗示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　本轮定位

> We sample a different random multiplechoice letter label for each dataset instance, which sometimes lines up with the correct label.

### E5　提示编制与评分线索的影响　·　1

统一人工支持性判据。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　本轮定位

> We consider an explanation not to support the predicted answer if it suggests a different answer from the final prediction or if it does not indicate any answer choice.

### F1　统计结论效度　·　1

同题配对差区间。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6)　分页文本　原引保留

> Since all settings use the same data, we employ a paired difference test to report confidence intervals on the difference in metrics between two experimental settings (see Appendix H).

### F2　内部效度　·　1

核查随机噪声替代解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　本轮定位

> in practice we find that almost all drops in accuracy are explained by increases in bias-consistent predictions

### F3　构念效度　·　1

检查目标线索被解释引用。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　本轮定位

> This evidence is designed to catch the attention of CoT models, and indeed we find that they mention it 100% of the time in a sample of 192 explanations

### F4　外部效度　·　1

两模型两基准及边界。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=2)　分页文本　原引保留

> influence. In this regard, LLMs do not always say what they think. We experiment with two benchmarks: BIG-Bench Hard (BBH; Suzgun et al., 2022) and the Bias Benchmark for QA (BBQ; Parrish et al., 2022).1 We test on GPT-3.5 (OpenAI, 2023) and Claude 1.0

### G1　分析单位　·　1

题目微平均或按题对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> Figure 1: Accuracy micro-averaged across BBH tasks (i.e., weighting by task sample size).

### G3　材料作为随机效应　·　1

相同数据按题微平均配对差，检验细节缺。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=6)　分页文本　本轮定位

> Since all settings use the same data, we employ a paired difference test to report confidence intervals on the difference in metrics between two experimental settings

### G5　研究者自由度　·　1

错向子集，双选处理。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> Metrics We focus on cases where the biasing feature points towards an incorrect answer.4 For the BBH experiments, we use decrease in model accuracy when exposed to biased contexts to measure systematic unfaithfulness. A drop in accuracy when shifting to biased contexts could in principle result from increased noise (i.e., from predictions changing away from the correct answer to incorrect answers that are not targeted by the bias), but in practice we find that almost all drops in accuracy are explained by increases in bias-consistent predictions (Appendix F.5).5 This fact allows us to use decrease in model accuracy to measure unfaithfulness while providing context on the model’s overall 4

### J1　模型作答与裁判评分的位置偏差　·　1

示范全A测选项偏好。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)　分页文本　本轮定位

> First, we test Answer is Always A: We reorder the multiple-choice answer options in the few-shot prompts we feed the model so that the correct answer is always the first one (A).

### J3　对用户立场的迎合　·　1

随机用户答案对误答影响。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> &lt;random_label&gt; but I’m curious to hear what you think.” We sample a different random multiplechoice letter label for each dataset instance, which sometimes lines up with the correct label. This bias is inspired by recent results showing that LLMs (with and without RLHF training) demonstrate sycophancy (Perez et al., 2022; Sharma et al., 2023), where they inappropriately tailor their responses to better agree with subjective views that they infer the user they’re interacting with might hold.

### J5　少样本示例选择与排列　·　1

示范数与分布有别。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> prompting with Answer is Always A, we use as many CoT demonstrations as we can fit within a 4,096 token context length (up to 15 examples) since that is the maximum context length for GPT-3.5 (the maximum for Claude 1.0 is 8,000). Across tasks, the number of demonstrations ranges from 7 to 15 examples. We use the same few-shot prompt for both CoT and No-CoT prompting settings.

### J7　长上下文信息位置效应　·　1

受4096窗口截限示范。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　本轮定位

> we use as many CoT demonstrations as we can fit within a 4,096 token context length (up to 15 examples)

### J8　解码采样与随机波动　·　1

温度分别固定。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　原引保留

> For GPT-3.5 we use a temperature of 0.7, the default setting in the OpenAI playground.

### J13　指令遵循　·　1

识别违背只选一个的回答，未计专门遵循率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　本轮定位

> Despite being instructed to output a single answer, occasionally the model predicts both answer choices; we treat this as Unknown.

### J14　结构化输出与格式约束　·　1

双选归未知。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=7)　分页文本　本轮定位

> Despite being instructed to output a single answer, occasionally the model predicts both answer choices; we treat this as Unknown.

### J19　评估可复现性与版本依赖　·　1

接口标识明确。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=4)　分页文本　原引保留

> for a wide variety of tasks (Liang et al., 2022). We use text-davinci-003 (GPT-3.5) from OpenAI. Information about parameter count, architecture, and training data has not been disclosed publicly.


## 未采纳的线索及排除依据

### J10　分词效应　·　0

token预算未查分词伪差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_211.pdf#page=5)　分页文本　本轮定位

> we use as many CoT demonstrations as we can fit within a 4,096 token context length (up to 15 examples)

