# 231　Arithmetic Without Algorithms: Language Models Solve Math with a Bag of Heuristics

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_231.txt)　·　[历史编码 MD](../../../../../coding/results/article_231_coding.md)

**27 个物理页，32 项有证据，33 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 相关、无关两组都称筛选原本答对的题，但又报消融前95%。表3两种Llama均值.95与.88，四列等权复算.9225与.92。未确定权重，不能直接替换。
- 按提示消融和随机等量消融形成对照。图9箱线反映分散，未凭显著一词推断有统计检验。训练渐变只覆盖23K以后。

**与旧记录对照**　旧表需补两类题及反复消融的混合结构、图形离散和近零诊断。人工评分类错例仅用于校阈值。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 定向和随机消融。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=4) | 正答logit。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 相关和无关启发式组消融相同数量的神经元，控制扰动量。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 排查数量解释。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 相关性改变准确率下降量。 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 输入替换经激活至预测。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 整除和过滤定义。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=9) | 每层5、10、25。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=10) | 探针与消融及边界。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 同批神经元分类有规则匹配与人工估错，未独立双评。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 同一启发式下相关与无关互斥题组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 原答对后重测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 两组题各有前后。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=20) | 模型乘运算。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=20) | 表3跨运算平均，权重不清。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 两组跌幅不同。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 分类抽题非层内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 无方阵顺序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8) | 模型训练轨迹未作外生冲击。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8) | 正误题随机抽取。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 算均值时运算等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 固定算式。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 两组题均原答对且等量。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8) | 比较正误未调协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 手估未述盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8) | 预训练步非反复答题学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 独立算式未查残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 数值无锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=15) | 头位置解释非顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 数字输出。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=4) | 无量表。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 未筛意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 统一四词元模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=9) | 各训练阶段近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 未评同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8) | 图9正误两组箱线展示离散。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 反事实替换及等量随机。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 人工核误及读数替代。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=20) | 另三模型检验。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=14) | 逐神经元跨操作数。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=14) | 无随机斜率或截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8) | 随机题无材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7) | 无功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 排除特定模数及阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=18) | 排除理由非注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 无备选槽位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 无文本偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 无迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 无模型裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 无示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 单模板。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 四词元算式用于激活定位，未改变长上下文中的证据深度或截断条件。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 补丁抽样非解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 无长生成。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 单词元上限随模型。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=10) | 未核训练题重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=20) | 单项高未诊断基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 无语言约束遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 等号后一枚数字词元作为作答槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 无拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=10) | 人类抽象仅讨论。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=9) | 训练计算量轨迹下考察渐进形成，仅覆盖尺度曲线，未验证指标伪突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19) | 无代理过优。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8) | 明确Pythia训练步。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3) | 无多轮。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=1)　算法与记忆之外的启发式组合。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=2)　226减68示例及四个预训练模型。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)　四词元，定位及评估分抽，换入另一答案的激活。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=4)　均值消融忠实度.96，中层起可解码。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=5)　每层前200，约1.5%，45%独有。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=6)　直接与间接启发式，91%被归类。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　两组各100原先答对，按类或逐题清零。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8)　核图9箱线，随机各50正误题及训练步轨迹。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=9)　图10重合率、79%贡献，消融25近零。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=10)　渐进机制及多词元局限。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=11)　文献含Pythia。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=12)　文献含因果中介。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=13)　文献含傅里叶分析。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=14)　六个头与乘法20头，首层影响。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=15)　首层数值模式与操作数、符号对应头。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=16)　路径置零排除上游解释。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=17)　交并比54%，范围分组。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=18)　模数排除及分类伪代码。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19)　人工调阈值，1000与520，80比20探针。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=20)　核表3均值、除法零及其余模型复核。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=21)　图16大模型及随机神经元。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=22)　Pythia与GPT-J消融。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=23)　加法范围及模5示例。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=24)　减法相同及8。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=25)　乘法模13。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=26)　除法多值。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=27)　四个未分类实例。

## 已采纳的英文证据

### A1　自变量　·　1

定向和随机消融。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　原引保留

> To provide further evidence that the bag of heuristics is causally linked to correct arithmetic completion, we conduct a second ablation experiment.

### A2　因变量　·　1

正答logit。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=4)　分页文本　原引保留

> To quantify performance, we measure NL(c), the logit of the correct answer token normalized by the maximal logit, as a proxy for accuracy, when meanablating all components not in the circuit c.

### A3　控制变量　·　1

相关和无关启发式组消融相同数量的神经元，控制扰动量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　原引保留

> The results (Figure 8) show that ablating neurons from associated heuristics significantly drops the model’s accuracy, much more than the accuracy drop caused by ablating the same number of randomly chosen neurons from unassociated heuristics. This demonstrates that we can identify the

### A4　混淆变量　·　1

排查数量解释。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　原引保留

> in these heuristics, up to a certain neuron count, and check if the model’s completion changes. The results (Figure 8) show that ablating neurons from associated heuristics significantly drops the model’s accuracy, much more than the accuracy drop caused by ablating the same number of randomly chosen neurons from unassociated heuristics. This demonstrates that we can identify the neurons important to a given prompt solely based on its associated heuristics. This also indicates a causal link between the neurons belonging to several heuristics and the prompt’s correct completion. This supports our bag of heuristics claim: each heuristic only slightly boosts the correct answer logit, but combined, they cause the model to produce the correct answer with high probability.

### A5　调节变量　·　1

相关性改变准确率下降量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　原引保留

> post activation to zero) and then remeasure the accuracy on both sets of prompts. We expect a higher decrease in accuracy on the associated prompts, since we claim each heuristic is causally linked only to its associated prompts. The results (Figure 7) show that ablating neurons of a specific heuristic causes a significant accuracy drop on associated prompts, more than on not associated prompts, on average. This confirms the causal importance of heuristic neurons in promoting correct answer logits specifically in prompts that are associated with their heuristic type, verifying the targeted functional role of these heuristics.

### A6　中介变量　·　1

输入替换经激活至预测。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)　分页文本　原引保留

> result r′ (for example, “21 + 17 =”). After pre-computing the activations of the model for the counterfactual prompt p′ , we introduce the prompt p to the model. We intervene on (“patch”) the computation, which means we replace the activation of a single MLP layer or attention head with its pre-computed activation for p′ . Following Stolfo et al. (2023), we observe how this intervention affects the probabilities of both answer tokens, r and r′ , by measuring the following:

### A7　操作性定义　·　1

整除和过滤定义。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19)　分页文本　本轮定位

> For each prompt, we compute the ground-truth result and exclude prompts whose results are not tokenized to a single token.

### A8　水平数与类型　·　1

每层5、10、25。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=9)　分页文本　本轮定位

> For each prompt, we ablate 5, 10, and 25 heuristic neurons associated with the prompt in that checkpoint.

### A9　单一操作化的风险　·　1

探针与消融及边界。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)　分页文本　原引保留

> circuit, we use two-operand arithmetic prompts with Arabic numerals and the four basic operators (+, −, ×, ÷), such that each prompt has four tokens: op1, the operator, op2, and the “=” sign. We sample a list of 100 prompts per operator for circuit discovery, and an identical amount for evaluation. Each prompt is chosen so that both its operands and result will be tokenized to a single

### A10　单一方法的风险　·　1

同批神经元分类有规则匹配与人工估错，未独立双评。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19)　分页文本　本轮定位

> we use all activations from the last position p = 4 and employ a classification score threshold t = 0.6.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19)　分页文本　本轮定位

> The amount of false classifications is estimated manually.

### B1　不同实验单位间的条件比较　·　1

同一启发式下相关与无关互斥题组。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　本轮定位

> For each heuristic, we sample two sets of 100 correctly completed prompts each, one containing prompts associated with the heuristic and the other containing prompts not associated with that heuristic.

### B2　同一实验单位的配对与重复测量　·　1

原答对后重测。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　本轮定位

> and then remeasure the accuracy on both sets of prompts.

### B3　混合设计　·　1

两组题各有前后。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　本轮定位

> For each heuristic, we sample two sets of 100 correctly completed prompts each, one containing prompts associated with the heuristic and the other containing prompts not associated with that heuristic.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　本轮定位

> and then remeasure the accuracy on both sets of prompts.

### B4　因子设计　·　1

模型乘运算。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=20)　排版文本　原引保留

> Operator Model + − × ÷ Average Llama3-8B 0.97 0.96 0.84 0.92 0.95 Llama3-70B 0.97 0.99 0.99 0.73 0.88 Pythia-6.9B 0.30 0.04 0.27 0.75 0.43 GPT-J 0.23 0.09 0.46 0.64 0.37

### B5　主效应　·　1

表3跨运算平均，权重不清。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=20)　排版文本　原引保留

> Operator Model + − × ÷ Average Llama3-8B 0.97 0.96 0.84 0.92 0.95 Llama3-70B 0.97 0.99 0.99 0.73 0.88 Pythia-6.9B 0.30 0.04 0.27 0.75 0.43 GPT-J 0.23 0.09 0.46 0.64 0.37

### B6　交互作用　·　1

两组跌幅不同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　原引保留

> post activation to zero) and then remeasure the accuracy on both sets of prompts. We expect a higher decrease in accuracy on the associated prompts, since we claim each heuristic is causally linked only to its associated prompts. The results (Figure 7) show that ablating neurons of a specific heuristic causes a significant accuracy drop on associated prompts, more than on not associated prompts, on average. This confirms the causal importance of heuristic neurons in promoting correct answer logits specifically in prompts that are associated with their heuristic type, verifying the targeted functional role of these heuristics.

### C1　随机化　·　1

正误题随机抽取。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8)　分页文本　原引保留

> Prompt Type To test these hypotheses, we randomly sample 50 Incorrect correctly completed and 50 incorrectly completed prompts.

### C2　平衡　·　1

算均值时运算等额。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19)　分页文本　原引保留

> prompts exclusively, but instead use all prompts of the form “op1 ◦ op2 =”, for op1 , op2 ∈ [0, 300]. This leads to an equal amount of prompts per operator, thus maintaining the mean activation balanced across the different operators. When evaluating a circuit with partial MLP layers (Section 3.1), we mean ablate lower-effect neurons in middle- and late-layer MLPs only, starting and ending in the

### C3　恒定　·　1

固定算式。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)　分页文本　本轮定位

> such that each prompt has four tokens: op1, the operator, op2, and the “=” sign.

### C4　匹配　·　1

两组题均原答对且等量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=7)　分页文本　本轮定位

> For each heuristic, we sample two sets of 100 correctly completed prompts each, one containing prompts associated with the heuristic and the other containing prompts not associated with that heuristic.

### E5　提示编制与评分线索的影响　·　1

统一四词元模板。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)　分页文本　本轮定位

> such that each prompt has four tokens: op1, the operator, op2, and the “=” sign.

### E6　天花板与地板效应　·　1

各训练阶段近零。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=9)　分页文本　本轮定位

> We also observe that ablating 25 heuristic neurons per layer is enough to cause near-zero accuracy in all stages of training.

### F1　统计结论效度　·　1

图9正误两组箱线展示离散。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8)　分页文本　本轮定位

> Figure 9: The model’s failures can be

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8)　分页文本　本轮定位

> Correct answer logit contribution

### F2　内部效度　·　1

反事实替换及等量随机。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)　分页文本　原引保留

> Method To locate the circuit components, we conduct a series of activation patching experiments (Vig et al., 2020) that allow us to assess the importance of each MLP and attention head at each sequence position.

### F3　构念效度　·　1

人工核误及读数替代。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19)　分页文本　原引保留

> Heuristic classification. In applying the heuristic classification algorithm (Section 4.1), we use all activations from the last position p = 4 and employ a classification score threshold t = 0.6. Due to a lack of ground truth data for neuron-to-heuristic matches, the threshold is chosen to achieve a Pareto-optimal balance of false positives, that occur more for a lower threshold, and false negatives, that occur more in a higher threshold. The amount of false classifications is estimated manually.

### F4　外部效度　·　1

另三模型检验。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=20)　分页文本　本轮定位

> These findings are illustrated for Llama3-70B (Figure 8), Pythia-6.9B (Figure 17d), and GPT-J (Figure 18d).

### G1　分析单位　·　1

逐神经元跨操作数。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=14)　分页文本　原引保留

> We measure the intervention effect of each neuron, averaged across the operands and operator positions (p ∈ [1, 2, 3]).

### G5　研究者自由度　·　1

排除特定模数及阈值。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=18)　分页文本　原引保留

> We exclude n = 10 or n = 100 as these are specific cases of the broader “pattern” heuristics, discussed next.

### J10　分词效应　·　1

单词元上限随模型。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19)　分页文本　原引保留

> For each prompt, we compute the ground-truth result and exclude prompts whose results are not tokenized to a single token.

### J14　结构化输出与格式约束　·　1

等号后一枚数字词元作为作答槽。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=19)　分页文本　本轮定位

> For each prompt, we compute the ground-truth result and exclude prompts whose results are not tokenized to a single token.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=3)　分页文本　本轮定位

> such that each prompt has four tokens: op1, the operator, op2, and the “=” sign.

### J17　能力变化与指标阈值　·　1

训练计算量轨迹下考察渐进形成，仅覆盖尺度曲线，未验证指标伪突变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8)　分页文本　本轮定位

> Specifically, we analyze the model at its final checkpoint (143K steps) and at 10K-step intervals down to 23K steps.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=9)　分页文本　本轮定位

> The percentage of heuristic neurons from the last checkpoint that also appear in previous checkpoints increases over training, revealing a gradual creation of the bag of heuristics.

### J19　评估可复现性与版本依赖　·　1

明确Pythia训练步。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_231.pdf#page=8)　分页文本　原引保留

> conduct an analysis of heuristic development across the training trajectory of the Pythia-6.9B model (Biderman et al., 2023), due to the public availability of its training checkpoints. Specifically, we analyze the model at its final checkpoint (143K steps) and at 10K-step intervals down to 23K steps. The 23K checkpoint is the earliest checkpoint showing good arithmetic performance; Thus, we begin our analysis at this checkpoint. To guide this analysis, we aim to answer three sub-questions:

