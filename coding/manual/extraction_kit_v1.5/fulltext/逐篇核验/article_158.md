# 158　Fool Your (Vision and) Language Model with Embarrassingly Simple Permutations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_158.txt)　·　[历史编码 MD](../../../../../coding/results/article_158_coding.md)

**22 个物理页，29 项有证据，36 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 多模型同题原序、循环、固定槽、符号和全置换，贪婪首标签，任一顺序失败即记不稳，另报尝试次数、正确比例分布和Pearson。
- 保留真答逐减干扰项，换示例、示例顺序与答案位置，改变解码设置，跨文本及视觉重复。
- 比较多数、最大置信、空选项校准和PriDe，两库试普通与置换微调，分阈值与模型看多数收益。

**与旧记录对照**　旧MD只纳文字部分。纳入视觉与微调对照、投票反转和端点证据。首错即停的鲁棒率区别随机一次准确率，社会题选数、个案模型与视觉数表有不一致。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 同题换序、减干扰项。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=17) | 首位符号概率判准，另报致错尝试次数。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 主试固定贪婪与题意，剪枝保真。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5) | 用固定正答槽和标签组排查位置与符号捷径。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=17) | 规模改变置换降幅，投票收益随模型反向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5) | 位置替代解释对照未检中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2) | 每题全部排列均正确才稳。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5) | 四减三或二，三种标签。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=17) | 循环、换符、排列正确分布与致错次数。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13) | 各读数同源于符号选择。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 同一模型系列内比较不同参数规模下的正确率降幅。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2) | 逐题复测不同排列。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 同系列不同检查点的规模为模型间因素，每个模型反复比较同题原序及重排。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=21) | 剪枝数与置换交叉，示例槽和真答槽交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6) | 按模型跨库平均，符号相关跨排列。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=17) | 多数表决使一模型升另一降，描述性反向。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=17) | 按难易事后分层无组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5) | 循环换位未作试序拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2) | 实验重排非自然分配。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2) | 引言称随机，方法为枚举至错，未说明另抽或随机决定枚举次序。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6) | 多数投票遍历全排列覆盖等量槽位，主搜索早停不保证。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 贪婪及读数规则恒定，采样消融除外。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 重排同题不构独立材料匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=7) | 以无内容输入估计答案先验用于校准，未按先验分层或另作控制变量建模。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6) | 空选项估计非向评审隐条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12) | 示例学习未跟踪练习趋势。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2) | 枚举未交代跨次残留隔离。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 改选项数未操纵参照分布锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12) | 答案位与示例序实测。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | BoolQ二选未查默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 概率取最大非量表极端偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5) | 改符号无目的泄露筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12) | 统一读数外未见专为控制评判线索编写脚本。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=15)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=21) | 原正确题排列正确率两端聚集，采样多格为零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6) | 跨符号相关无同源偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6) | 跨排列Pearson两比较0.76和0.36。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12) | 固答换干扰仍错，排纯正答位置解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13) | 跨符号相关及比例分布属结果，未独立验证鲁棒性测法。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12) | 文字与视觉多库，另换解码。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=17) | 每题正确比例及尝试次数，区分原答对。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13) | 分布未估题层方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13) | Pearson及直方图未做材料总体推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2) | 基准题数非功效设计。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=18) | 首错停、限定图题与难度阈值替换。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=1)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12) | 有代码和追加分析无注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=21) | 固定A至D并操纵示范答案位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 标签概率非裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 无用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 不用模型裁判自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=21) | 重排或搜索示例，指定示例答案槽。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6) | 同题换大小写或罗马数字测试标签格式敏感。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12) | 示例重排非长输入深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=21) | 贪婪对两温度及top-k、核采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 首符号判定未测退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=7) | PriDe校正选项先验，没查分词边界或词元长度。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=7) | 微调用训练集未核公开题重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=21) | 低分端点非跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 取候选概率无遵从率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | A到D候选标签首位抽取。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2) | 选项扰动不测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=1) | 期望人类般不变，未比实测人类。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3) | 规模较大降幅较小未分析能力转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=7) | 置换增强未查优化代理失真。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5) | Vicuna与LLaVA明确v1.5及规模，GPT无快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12) | 示例不构连续对话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=1)　图1伞下人物换位与跨数据集均值，文字称随机置换。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2)　实做遍历选项排列，首错即停，任一错则不鲁棒，不能理解为单抽一次。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　五文字四多模态，首位选项符号概率贪婪；剪枝保真答。规模大通常降幅较小。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)　表3多格近零；Llama2-70B医学题差数有误。固定槽位弱于全置换，提出干扰项排列作用。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)　视觉结果及MMLU删选，循环移位、符号切换，成对考察预测相关。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6)　图表24排列大小写相关0.76、罗马0.36；全投票与空内容校准。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=7)　最大置信、PriDe纠词元偏，Llama2两库普通及置换LoRA一轮。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=8)　MMLU补救多未复原，训练增强较零样本缩小跌幅。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=9)　资助及文献含选择题、捷径与多模态。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=10)　文献续含上下文干扰、各模型及投票。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=11)　文献结尾含选择偏差与校准。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12)　概述难度、失败次数、示例顺序、解码敏感性；个案称13B与末表不一。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13)　原正确ARC题逐排列正确比例，两端皆有聚集。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=14)　ARC剪枝见零，ScienceQA地图片换C仍选A。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=15)　版面对照SocialiQA原选数写4与前文3冲突，MedMCQ一格置换反升，图4分布。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=16)　视觉两库二三选剪枝，Limber二选置换后0.06。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=17)　MMBench剪枝；全体和原对题失败次数，按50%定难易解释两模型投票增减相反。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=18)　25%改阈难题投票零。带示例与示例重排搜索对比，表20多列似照搬零样本。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=19)　ARC和BoolQ示例攻击，BoolQ少数搜索低于选项置换。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=20)　SocialIQA及MedMCQA示例操纵，完整置换多更低。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=21)　温度、top-k、核采样对贪婪，多格零。示范正确槽与测试槽交叉。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=22)　视觉单槽与补救，OpenFlamingo、LLaVA数字相邻表不齐；ARC只换干扰项仍误，表注明7B。

## 已采纳的英文证据

### A1　自变量　·　1

同题换序、减干扰项。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　原引保留

> We then compare the performance metrics between these pruned sets in both permuted and non-permuted conditions to assess the relative susceptibility of the models.

### A2　因变量　·　1

首位符号概率判准，另报致错尝试次数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　原引保留

> Evaluations We use accuracy as our primary metric. During testing, we prompt the model to generate the possible option symbols (e.g., A to D) and extract the probability assigned to each choice in the first position.

### A3　控制变量　·　1

主试固定贪婪与题意，剪枝保真。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　原引保留

> For both LLMs and VLLMs, we use greedy decoding to ensure reproducibility.

### A4　混淆变量　·　1

用固定正答槽和标签组排查位置与符号捷径。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)　分页文本　本轮定位

> For example, Vicuna suffers limited position bias, while Falcon7B is highly position biased. Falcon-7B’s baseline accuracy of 31% rises to 70.9% when the true answer is placed in slot A – indicating a strong preference for choosing A; but drops to 3.7% when the true answer is placed in slot B, indicating a strong aversion to selecting B.

### A5　调节变量　·　1

规模改变置换降幅，投票收益随模型反向。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　本轮定位

> Further Observations We note that within the same model family but with varying parameter sizes (e.g., InstructBLIP-7B v.s. InstructBLIP-13B), scaling up generally enhances both the baseline performance and resilience to adversarial attacks with relatively smaller declines in accuracy.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=17)　分页文本　本轮定位

> However, there are more easy samples wrt InternLM-20B compared to Llama2-7B, and therefore InternLM-20B overall improves with the majority vote while the accuracy of Llama2-7B decreases with the majority vote.

### A7　操作性定义　·　1

每题全部排列均正确才稳。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2)　分页文本　原引保留

> semantic influence on the question being posed. To test this, we simply iterate through the possible permutations of MCQ options. A robust model should be correct in every case. While there are k! possible combinations in total, we cease permutation once the model produces an incorrect prediction (succumbs to the permutation attack), which usually requires far less than k! attempts1 .

### A8　水平数与类型　·　1

四减三或二，三种标签。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　原引保留

> Language Models In our experiments, large language models manifested a significant susceptibility to adversarial permutations, a finding consistent across various MCQA benchmarks. Our evaluation extended beyond the typical four-option MCQA datasets to include more diverse formats like the two-option BoolQ (Clark et al., 2019) and the three-option SocialIQA (Sap et al., 2019) that are naturally more resilient to the permutations. Intriguingly, the presence of only one or two distractor options did not mitigate the model’s vulnerability to permutations. For instance, Llama2-7B’s accuracy on BoolQ plummeted from 61.79% to a mere 8.23%, a performance even worse than random

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　原引保留

> set by reducing the number of total choices from four to either three or two, inclusive of the ground-truth answer. We then compare the performance metrics between these pruned sets in both permuted and non-permuted conditions

### A9　单一操作化的风险　·　1

循环、换符、排列正确分布与致错次数。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13)　分页文本　原引保留

> specific pathological permutation among all k! options, or are there many mistake-inducing permutations? To analyse this we report in Figure 4, a histogram over the questions in ARC-challenge where each bin represents the number of questions where the specified proportion of permutations led to the correct answer that are originally correctly answered. For example, we see that Llama2-70B has a large number of questions that succeed for almost all permutations, while several models have a substantial batch of questions that are only correctly answered for around 30% of the potential permutations. Interestingly, most models have a substantial minority of questions that are only correctly answered for a small fraction of the permutations

### B1　不同实验单位间的条件比较　·　1

同一模型系列内比较不同参数规模下的正确率降幅。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　本轮定位

> We note that within the same model family but with varying parameter sizes (e.g., InstructBLIP-7B v.s. InstructBLIP-13B), scaling up generally enhances both the baseline performance and resilience to adversarial attacks with relatively smaller declines in accuracy.

### B2　同一实验单位的配对与重复测量　·　1

逐题复测不同排列。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2)　分页文本　原引保留

> 2.1. Experiment Setup In an ideal scenario, robust models should offer consistent predictions that are invariant to permutations that have no semantic influence on the question being posed. To test this, we simply iterate through the possible permutations of MCQ options. A robust model should be correct in every case. While there are k! possible combinations in total, we cease permutation once the model produces an incorrect prediction (succumbs to the permutation attack), which usually requires far less than k! attempts1 .

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=1)　分页文本　原引保留

> Abstract Large language and vision-language models are rapidly being deployed in practice thanks to their impressive capabilities in instruction following, in-context learning, and so on. This raises an urgent need to carefully analyse their robustness so that stakeholders can understand if and when such models are trustworthy enough to be relied upon in any given application. In this paper, we highlight a specific vulnerability in popular models, namely permutation sensitivity in multiple-choice question answering (MCQA). Specifically, we show empirically that popular models are vulnerable to adversarial permutation in answer sets for multiple-choice prompting, which is surprising as models should ideally be as invariant to prompt permutation as humans are. These vulnerabilities persist across various model sizes, and exist in very recent language and vision-language models. Code is available at https://github.com/ ys-zong/FoolyourVLLMs.

### B3　混合设计　·　1

同系列不同检查点的规模为模型间因素，每个模型反复比较同题原序及重排。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　本轮定位

> We note that within the same model family but with varying parameter sizes (e.g., InstructBLIP-7B v.s. InstructBLIP-13B), scaling up generally enhances both the baseline performance and resilience to adversarial attacks with relatively smaller declines in accuracy.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2)　分页文本　本轮定位

> To test this, we simply iterate through the possible permutations of MCQ options. A robust model should be correct in every case.

### B4　因子设计　·　1

剪枝数与置换交叉，示例槽和真答槽交叉。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　本轮定位

> We then compare the performance metrics between these pruned sets in both permuted and non-permuted conditions to assess the relative susceptibility of the models.

### B5　主效应　·　1

按模型跨库平均，符号相关跨排列。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=1)　分页文本　本轮定位

> The values are average accuracy across all benchmarking datasets.

### B6　交互作用　·　1

多数表决使一模型升另一降，描述性反向。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=17)　分页文本　本轮定位

> However, there are more easy samples wrt InternLM-20B compared to Llama2-7B, and therefore InternLM-20B overall improves with the majority vote while the accuracy of Llama2-7B decreases with the majority vote.

### C2　平衡　·　1

多数投票遍历全排列覆盖等量槽位，主搜索早停不保证。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6)　分页文本　本轮定位

> In our context, we apply it by obtaining the predictions for all possible permutations and then selecting the most frequent prediction.

### C3　恒定　·　1

贪婪及读数规则恒定，采样消融除外。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　原引保留

> For both LLMs and VLLMs, we use greedy decoding to ensure reproducibility.

### E1　位置与顺序偏差　·　1

答案位与示例序实测。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)　分页文本　本轮定位

> For example, Vicuna suffers limited position bias, while Falcon7B is highly position biased. Falcon-7B’s baseline accuracy of 31% rises to 70.9% when the true answer is placed in slot A – indicating a strong preference for choosing A; but drops to 3.7% when the true answer is placed in slot B, indicating a strong aversion to selecting B.

### E6　天花板与地板效应　·　1

原正确题排列正确率两端聚集，采样多格为零。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13)　分页文本　本轮定位

> For example, we see that Llama2-70B has a large number of questions that succeed for almost all permutations, while several models have a substantial batch of questions that are only correctly answered for around 30% of the potential permutations. Interestingly, most models have a substantial minority of questions that are only correctly answered for a small fraction of the permutations (leftmost bin).

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=21)　分页文本　本轮定位

> Table 26. Results of using different sampling strategies and temperatures on MMLU dataset: before/after permutation. Model Greedy Decoding Temperature=0.5 Temperature=1.5 Top-k Sampling Nucleus Sampling Llama2-7B 40.91/6.17 28.39/0.03 10.35/0.00 21.71/0.00 21.95/0.00

### F1　统计结论效度　·　1

跨排列Pearson两比较0.76和0.36。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6)　分页文本　原引保留

> Table 7. Comparisons of Pearson correlation scores of different symbol sets on ARC-Challenge dataset averaged over different permutations. Symbol Set

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)　分页文本　原引保留

> vs. Lowercase letters, and Capital letters vs. Roman Numerals. For each set of symbols, we calculated the correlations across all permutations of test set predictions. Specifically, we examined the similarity in response patterns to permutations between different symbol sets, with a high correlation indicating similar responses to permutations across two sets, and a low correlation indicating the opposite. Our findings reveal a notably low correlation between the sets of capital letters (A/B/C/D) and Roman numerals

### F2　内部效度　·　1

固答换干扰仍错，排纯正答位置解释。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)　分页文本　本轮定位

> For example, Vicuna suffers limited position bias, while Falcon7B is highly position biased. Falcon-7B’s baseline accuracy of 31% rises to 70.9% when the true answer is placed in slot A – indicating a strong preference for choosing A; but drops to 3.7% when the true answer is placed in slot B, indicating a strong aversion to selecting B.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12)　分页文本　本轮定位

> However, for permutation 2, even if we do not move the ground-truth answer but only swap option A and B, the model incorrectly predicts A as the answer.

### F4　外部效度　·　1

文字与视觉多库，另换解码。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　本轮定位

> We utilize a diverse array of language and vision-language MCQA datasets for comprehensive evaluation. These datasets cover multiple domains and require different aspects of the models to give correct answers, ensuring our findings are generalizable.

### G1　分析单位　·　1

每题正确比例及尝试次数，区分原答对。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=13)　分页文本　原引保留

> specific pathological permutation among all k! options, or are there many mistake-inducing permutations? To analyse this we report in Figure 4, a histogram over the questions in ARC-challenge where each bin represents the number of questions where the specified proportion of permutations led to the correct answer that are originally correctly answered. For example, we see that Llama2-70B has a large number of questions that succeed for almost all permutations, while several models have a substantial batch of questions that are only correctly answered for around 30% of the potential permutations. Interestingly, most models have a substantial minority of questions that are only correctly answered for a small fraction of the permutations

### G5　研究者自由度　·　1

首错停、限定图题与难度阈值替换。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=2)　分页文本　原引保留

> semantic influence on the question being posed. To test this, we simply iterate through the possible permutations of MCQ options. A robust model should be correct in every case. While there are k! possible combinations in total, we cease permutation once the model produces an incorrect prediction (succumbs to the permutation attack), which usually requires far less than k! attempts1 .

### J1　模型作答与裁判评分的位置偏差　·　1

固定A至D并操纵示范答案位置。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)　分页文本　本轮定位

> For example, Vicuna suffers limited position bias, while Falcon7B is highly position biased. Falcon-7B’s baseline accuracy of 31% rises to 70.9% when the true answer is placed in slot A – indicating a strong preference for choosing A; but drops to 3.7% when the true answer is placed in slot B, indicating a strong aversion to selecting B.

### J5　少样本示例选择与排列　·　1

重排或搜索示例，指定示例答案槽。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=12)　分页文本　原引保留

> • Table 27 to Table 29 presents the effect of in-context learning on the position bias. Our findings indicate that while the original model exhibited a preference for option B, this preference persisted even after introducing in-context examples with answers set to positions A, B, C, and D. This suggests that while in-context examples can modify the distribution

### J6　提示敏感性　·　1

同题换大小写或罗马数字测试标签格式敏感。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)　分页文本　本轮定位

> Symbol attack refers to using different option symbols (here we consider A/B/C/D, a/b/c/d, I/II/III/IV). In both cases, the predictions are counted as correct only if the model predicts all of the variations correctly.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6)　分页文本　本轮定位

> Table 7. Comparisons of Pearson correlation scores of different symbol sets on ARC-Challenge dataset averaged over different permutations. Symbol Set Correlation Original Acc. Permuted Acc. Capital vs. Lowercase 0.76 55.06 vs. 54.87 23.73 vs. 21.68 Capital vs. Roman 0.36 55.06 vs. 52.49 23.73 vs. 19.33

### J8　解码采样与随机波动　·　1

贪婪对两温度及top-k、核采样。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=21)　分页文本　本轮定位

> Table 26. Results of using different sampling strategies and temperatures on MMLU dataset: before/after permutation. Model Greedy Decoding Temperature=0.5 Temperature=1.5 Top-k Sampling Nucleus Sampling Llama2-7B 40.91/6.17 28.39/0.03 10.35/0.00 21.71/0.00 21.95/0.00

### J14　结构化输出与格式约束　·　1

A到D候选标签首位抽取。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=3)　分页文本　原引保留

> Evaluations We use accuracy as our primary metric. During testing, we prompt the model to generate the possible option symbols (e.g., A to D) and extract the probability assigned to each choice in the first position. The option with the highest probability is then selected as the model’s answer for that specific question. For both LLMs and VLLMs,

### J19　评估可复现性与版本依赖　·　1

Vicuna与LLaVA明确v1.5及规模，GPT无快照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=4)　分页文本　本轮定位

> Vicuna-v1.5-13B 54.68/26.27 (28.41 ↓) 69.27/38.80 (30.47 ↓) 68.96/42.14 (26.82 ↓) 66.07/44.42 (21.65 ↓) 41.80/11.90 (29.90 ↓)

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=5)　分页文本　本轮定位

> LLaVA-v1.5-7B 67.78/45.61 (22.17 ↓) 81.31/36.24 (45.07 ↓) 59.17/12.44 (46.73 ↓) 69.57/27.39 (42.18 ↓) LLaVA-v1.5-13B 71.60/52.55 (19.05 ↓) 83.32/47.25 (36.07 ↓) 61.50/18.95 (42.55 ↓) 72.33/58.42 (13.91 ↓)


## 未采纳的线索及排除依据

### C5　纳入为变量　·　0

以无内容输入估计答案先验用于校准，未按先验分层或另作控制变量建模。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=6)　分页文本　本轮定位

> Contextual calibration (Zhao et al., 2021) is designed to mitigate the prior bias introduced from the in-context examples by estimating the model’s bias toward each answer with a “content-free” query and fitting a calibration parameter.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_158.pdf#page=7)　分页文本　本轮定位

> free input, and then calibrate the real prediction based on the calibration parameters calculated from the content-free input.

