# 243　KScope: A Framework for Characterizing the Knowledge Status of Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_243.txt)　·　[历史编码 MD](../../../../../coding/results/article_243_coding.md)

**25 个物理页，35 项有证据，30 项证据不足。** 本轮新增 9 项，撤回 1 项。

## 操作与证据边界

- 校正旧稿的噪声语境说法。第9页明确只实测三选和有真值支持的语境，噪声或冲突留待后续。20个改写、每题100答在一模型一数据集寻参。失答与越界都算无效，未分离拒答动机。
- Hemonc交换的是题干中治疗和对照位置，图18未见答案编号轮换。增强中的可信度同时改变元数据与优先指令，受限摘要还比普通摘要多输入题目。图7跨库平均不能推至图12每格。

**与旧记录对照**　旧MD把未来噪声条件写成已实施，纠正。区分题干顺序E1与选项偏好J1。纳入语境特征中间读出及拒答处理。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 语境策略。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7) | 更新成功。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 各模型温度设为1，显著性水平固定为0.05。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5) | 换治疗对照顺序。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 语境缩小差距。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 实测摘要改变特征并据此解释成功率，未估间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=4) | 五状态。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 各族三档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=9) | 明示限三选。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7) | 重要性非同答异法评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 跨族规模各异模型实例。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15) | 同模型同题有无语境。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15) | 模型族间乘模型内语境。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 九模型跨库与语境。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 跨库平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 模型差距依语境。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16) | 回归分层非块内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5) | 无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7) | 按初态分层非自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5) | 只说置换，未明随机机制，模型抽样另计。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5) | 未明各序均衡或穷举。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 固定温度。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15) | 同类干扰项。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16) | 分模型、库及初态拟合，特征同时入模。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=24) | 例题标有来源与优先指令，未见向评审隐藏模型来源或条件的步骤。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15) | 增答数测稳定非练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=24) | 未示重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=23) | 类别题无量级。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5) | 题干顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5) | 有是非未计同意偏差。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5) | 未检中点风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=23) | 未查期待泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=24) | 共用说明与答案槽。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=22) | 多配置转正近顶影响拟合。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 同模型制摘要再测试未查同源。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7) | 校正秩相关。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 调序及统一选项数排位置或类别数混淆，局部。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15) | 稳定性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 未入特征分析的模型迁移。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15) | 逐题百次。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16) | 分层分拟合非随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16) | 五折调参，秩相关对特征，非题目推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15) | 经验稳定未设目标精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16) | 两个例数阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15) | 未见预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=24) | 交换题中两对象未证答案选项位置调整。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 控摘要长非判长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 信来源非迎合用户。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 未测自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=23) | 三示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15) | 改写数敏感性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7) | 长度入模未测证据深度或截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 温度1。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=4) | 越界非退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=25) | 保留词非切分伪差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 无训练重叠控制。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16) | 类别不平衡未检前沿饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=25) | 检摘要是否变短及保留内容等约束，限代理特征。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=24) | 答案标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5) | 拒答合入无效率检验，不等于独立安全测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7) | 无人类行为对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6) | 族内规模趋势，未检突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 未测代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8) | 权重名称。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=24) | 分条件抽样非历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=1)　KScope五状态，单次众数与熵不足。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=2)　三选示例，九模型四库，增强另测GPT。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=3)　图2四步，取有依据语境。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=4)　图3有无语境，改写抽样及无效回答。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)　二项、多项、似然比、校正与BIC。Hemonc交换比较对象。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　四库转三类，温度1，20改写100回答。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7)　十一特征，分层逻辑回归、SHAP、秩相关。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8)　四增强，三模型，受限摘要特征复查。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=9)　组合平均4.3，限三选及支持真值情境。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=10)　文献，知识与记忆。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=11)　文献，冲突及不确定性。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=12)　文献，SHAP与提示敏感性。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=13)　文献，知识更新与拒答。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=14)　文献，推理与事实幻觉。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15)　四A100，图9仅Hemonc上Llama-8B寻参。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16)　标准化L2五折，样本及基线筛选。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=17)　四库九项特征分布。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=18)　图12分库结果，部分朴素摘要也有正值。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=19)　图13 Hemonc逐模型转移。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=20)　图14 PubMed，Llama-70B缺失态全零行慎读。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=21)　图15 NQ转移，Gemma转缺失。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=22)　图16 Hotpot多格近顶。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=23)　图17干扰项三示例。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=24)　图18答案标签，图19来源与优先指令。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=25)　图20受限摘要另附问题，保留词及可读性。

## 已采纳的英文证据

### A1　自变量　·　1

语境策略。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8)　分页文本　原引保留

> We evaluate these strategies on three LLMs of varying sizes and families: Llama-3.1-8B-Instruct [15] (Llama-8B), Qwen2.5-14BInstruct [72] (Qwen-14B), and GPT-4o.

### A2　因变量　·　1

更新成功。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7)　分页文本　原引保留

> We define a binary label indicating whether context successfully updates an LLM’s parametric knowledge to the consistent correct status.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)　分页文本　原引保留

> Subsequently, we perform a set of likelihood ratio tests to refine the model’s knowledge mode set.

### A3　控制变量　·　1

各模型温度设为1，显著性水平固定为0.05。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> We keep the LLMs’ sampling distributions unchanged by setting the temperature to 1, and fix the significance level used in KScope at α = 0.05.

### A4　混淆变量　·　1

换治疗对照顺序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)　分页文本　原引保留

> To reduce positional bias, we permute the order of each regimen–comparator pair.

### A5　调节变量　·　1

语境缩小差距。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> Gemma-2 (2B, 9B, 27B) [55], Llama-3 (3B, 8B, 70B) [15], and Qwen-2.5 (3B, 7B, 14B) [72]. We keep the LLMs’ sampling distributions unchanged by setting the temperature to 1, and fix the significance level used in KScope at α = 0.05. A hyperparameter search on Hemonc using Llama-8B (details in Appendix A) shows that knowledge status characterization empirically stabilizes after N = 100 samples, using M = 20 paraphrases per question.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> Within each LLM family, we find that larger models consistently exhibit higher proportions of consistent correct knowledge, both before and after providing context (Figure 4 (b)) [5, 37]. Llama achieves the highest proportion of consistent correct parametric knowledge, followed by Qwen and Gemma, although this gap narrows once context is introduced. Appendix B details how context shifts each LLM’s knowledge among different statuses on each dataset.

### A6　中介变量　·　1

实测摘要改变特征并据此解释成功率，未估间接效应。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8)　分页文本　本轮定位

> Both summarization methods reduce context length and the number of unique tokens, while increasing context perplexity and entropy.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8)　分页文本　本轮定位

> These differences in the augmented feature space explain the gap in success rates and underscore the importance of our feature analysis in Section 6.

### A7　操作性定义　·　1

五状态。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=3)　分页文本　原引保留

> We define the parametric knowledge of an LLM f , with respect to the question x, as the conditional multinomial distribution p = f (· &#124; x) over the support set Y = {y1 , .

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=4)　分页文本　原引保留

> To assess the consistency dimension, we examine three possible structures of Yp : (1) Yp = Y, (2) 1 &lt; &#124;Yp &#124; &lt; &#124;Y&#124;, and (3) &#124;Yp &#124; = 1, where &#124; · &#124; denotes the cardinality of a set.

### A8　水平数与类型　·　1

各族三档。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> Implementation Details. We evaluate nine instruction-tuned LLMs spanning three model families: Gemma-2 (2B, 9B, 27B) [55], Llama-3 (3B, 8B, 70B) [15], and Qwen-2.5 (3B, 7B, 14B) [72]. We keep the LLMs’ sampling distributions unchanged by setting the temperature to 1, and fix the

### A9　单一操作化的风险　·　1

明示限三选。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=9)　分页文本　本轮定位

> we restrict our experiments to three-option classification due to computational constraints.

### B1　不同实验单位间的条件比较　·　1

跨族规模各异模型实例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　本轮定位

> We evaluate nine instruction-tuned LLMs spanning three model families: Gemma-2 (2B, 9B, 27B) [55], Llama-3 (3B, 8B, 70B) [15], and Qwen-2.5 (3B, 7B, 14B) [72].

### B2　同一实验单位的配对与重复测量　·　1

同模型同题有无语境。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15)　分页文本　本轮定位

> Figure 18 shows the instructions used to sample model responses with and without context

### B3　混合设计　·　1

模型族间乘模型内语境。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　本轮定位

> We evaluate nine instruction-tuned LLMs spanning three model families: Gemma-2 (2B, 9B, 27B) [55], Llama-3 (3B, 8B, 70B) [15], and Qwen-2.5 (3B, 7B, 14B) [72].

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15)　分页文本　本轮定位

> Figure 18 shows the instructions used to sample model responses with and without context

### B4　因子设计　·　1

九模型跨库与语境。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> When LLMs are provided with supporting context (Figure 3 (b)), the proportion of consistent correct knowledge status significantly increases across all datasets and models, with the largest improvement in HotpotQA and the smallest in Hemonc. This highlights the effectiveness of retrievalaugmented generation [6, 14, 17, 34], which aims to enhance LLMs’ knowledge with relevant external information. However, in some cases, context may confuse LLMs, leading them to guess randomly and increasing the proportion of absent knowledge. For example, this occurs with Qwen-3B on PubMedQA and the Gemma family on NQ, likely due to longer context lengths in these datasets—an issue we further investigate in Section 6. 5.2 Context-Induced Shifts in Knowledge Status We further examine how context shifts the distribution of each knowledge status. Figure 4 (a) presents dataset-level shifts, where distributions of knowledge status are averaged across the nine LLMs. We observe that Hemonc and PubMedQA exhibit lower proportions of consistent correct knowledge than NQ and HotpotQA, both before and after context is provided. Additionally, the supporting context slightly increases the ratio of conflicting correct knowledge in Hemonc and absent knowledge in PubMedQA, highlighting the challenges introduced by medical-domain context [9, 50, 56, 63]. Within each LLM family, we find that larger models consistently exhibit higher proportions of consistent correct knowledge, both before and after providing context (Figure 4 (b)) [5, 37]. Llama achieves the highest proportion of consistent correct parametric knowledge, followed by Qwen and Gemma, although this gap narrows once context is introduced. Appendix B details how context shifts

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)　分页文本　原引保留

> Figure 4: Context-induced shifts in knowledge status distributions. Supporting context increases the proportion of consistent correct knowledge across all datasets and models. The Llama family and larger models within each family achieve higher proportions of consistent correct knowledge, although the gaps narrow with context.

### B5　主效应　·　1

跨库平均。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8)　分页文本　原引保留

> Figure 7: Absolute change (%) in the success rate of knowledge updates for each context augmentation strategy, relative to the original context and averaged across datasets. Integrating credibility metadata into constrained summarization improves the success rate by 4.3% on average across LLMs and statuses, and generalizes well to GPT-4o. 7

### B6　交互作用　·　1

模型差距依语境。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> Gemma-2 (2B, 9B, 27B) [55], Llama-3 (3B, 8B, 70B) [15], and Qwen-2.5 (3B, 7B, 14B) [72]. We keep the LLMs’ sampling distributions unchanged by setting the temperature to 1, and fix the significance level used in KScope at α = 0.05. A hyperparameter search on Hemonc using Llama-8B (details in Appendix A) shows that knowledge status characterization empirically stabilizes after N = 100 samples, using M = 20 paraphrases per question.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> Within each LLM family, we find that larger models consistently exhibit higher proportions of consistent correct knowledge, both before and after providing context (Figure 4 (b)) [5, 37]. Llama achieves the highest proportion of consistent correct parametric knowledge, followed by Qwen and Gemma, although this gap narrows once context is introduced. Appendix B details how context shifts each LLM’s knowledge among different statuses on each dataset.

### C3　恒定　·　1

固定温度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> We keep the LLMs’ sampling distributions unchanged by setting the temperature to 1, and fix the significance level used in KScope at α = 0.05.

### C4　匹配　·　1

同类干扰项。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15)　分页文本　原引保留

> datasets. Figure 17 shows the few-shot prompt used with GPT-4o [24] to generate two additional incorrect options of the same type as the correct one for each question in NQ [32] and HotpotQA [74]. Figure 18 shows the instructions used to sample model responses with and without context, which are then used by KScope to characterize knowledge statuses. Among the three existing datasets, PubMedQA [26] uses the MIT license, while NQ and HotpotQA

### C5　纳入为变量　·　1

分模型、库及初态拟合，特征同时入模。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16)　分页文本　本轮定位

> For each stratified combination of dataset, LLM, and initial parametric knowledge status, we perform five-fold cross-validation to tune class weights and regularization strength.

### E1　位置与顺序偏差　·　1

题干顺序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)　分页文本　原引保留

> regimen versus a comparator for a given medical condition, labeled as superior, inferior, or no difference. To reduce positional bias, we permute the order of each regimen–comparator pair. The context for each question consists of abstracts from the associated PubMed articles.

### E5　提示编制与评分线索的影响　·　1

共用说明与答案槽。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=24)　分页文本　本轮定位

> First, explain your reasoning briefly step-by-step based on the provided information. Then, select the most appropriate option and present your response in the required format.

### E6　天花板与地板效应　·　1

多配置转正近顶影响拟合。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16)　分页文本　本轮定位

> Due to extreme class imbalance in some settings (e.g., nearly 99% positive labels for Gemma-9B with a consistent correct status on HotpotQA)

### F1　统计结论效度　·　1

校正秩相关。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=7)　分页文本　原引保留

> As shown in Figure 6, correlations are statistically significant between consistent correct and both conflicting correct and absent knowledge.

### F2　内部效度　·　1

调序及统一选项数排位置或类别数混淆，局部。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)　分页文本　本轮定位

> To reduce positional bias, we permute the order of each regimen–comparator pair.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　本轮定位

> To enable direct comparison of LLMs’ knowledge statuses across datasets, we convert NQ and HotpotQA into three-option classification tasks.

### F3　构念效度　·　1

稳定性。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15)　分页文本　原引保留

> paper on four NVIDIA A100 GPUs. To determine the number of question paraphrases (M ) and sample responses (N ) needed for consistent characterization of LLM knowledge status, we conduct a hyperparameter search on Hemonc [64] using Llama-8B. As shown in Figure 9, the percentage of status changes stabilizes after collecting N = 100 model responses using M = 20 paraphrases per question. We adopt this configuration for KScope throughout the paper.

### F4　外部效度　·　1

未入特征分析的模型迁移。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8)　分页文本　原引保留

> We evaluate these strategies on three LLMs of varying sizes and families: Llama-3.1-8B-Instruct [15] (Llama-8B), Qwen2.5-14BInstruct [72] (Qwen-14B), and GPT-4o.

### G1　分析单位　·　1

逐题百次。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15)　分页文本　本轮定位

> KScope achieves stable characterization of LLM knowledge status with M = 20 question paraphrases (left) and N = 100 model responses per question.

### G5　研究者自由度　·　1

两个例数阈值。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=16)　分页文本　原引保留

> We exclude combinations with fewer than 50 examples or 10 instances per class.

### J5　少样本示例选择与排列　·　1

三示例。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=23)　分页文本　本轮定位

> Using the provided examples as a guide, transform the given question with a correct answer into a multiple-choice question.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=23)　分页文本　本轮定位

> # Example 3 ## Question: Were Scott Derrickson and Ed Wood of the same nationality?

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=23)　分页文本　本轮定位

> Figure 17: Few-shot prompt used with GPT-4o to generate incorrect options.

### J6　提示敏感性　·　1

改写数敏感性。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=15)　分页文本　原引保留

> As shown in Figure 9, the percentage of status changes stabilizes after collecting N = 100 model responses using M = 20 paraphrases per question.

### J8　解码采样与随机波动　·　1

温度1。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> We keep the LLMs’ sampling distributions unchanged by setting the temperature to 1, and fix the significance level used in KScope at α = 0.05.

### J13　指令遵循　·　1

检摘要是否变短及保留内容等约束，限代理特征。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8)　分页文本　本轮定位

> Both summarization methods reduce context length and the number of unique tokens, while increasing context perplexity and entropy.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=25)　分页文本　本轮定位

> Summarize the given context by reducing its overall length (i.e., number of tokens), while strictly preserving all information conveyed in the original.

### J14　结构化输出与格式约束　·　1

答案标签。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=24)　分页文本　原引保留

> ### Context: {CONTEXT} ### Question: {QUESTION} ### Choices: Option 1: {OPTION_1} Option 2: {OPTION_2} Option 3: {OPTION_3} Provide your response in the following format: &lt;answer&gt;Option [number]&lt;/answer&gt; Figure 18: Instruction prompt for sampling model responses without (top) and with (bottom) context.

### J15　安全边界下的拒答与稳健性　·　1

拒答合入无效率检验，不等于独立安全测试。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=4)　分页文本　本轮定位

> These include hallucinating answers outside the support set [22] or refusing to respond in highstakes applications [66].

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)　分页文本　本轮定位

> We first assess whether the model exhibits a higher tendency to produce invalid responses via a one-sided exact binomial test.

### J17　能力变化与指标阈值　·　1

族内规模趋势，未检突变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> Gemma-2 (2B, 9B, 27B) [55], Llama-3 (3B, 8B, 70B) [15], and Qwen-2.5 (3B, 7B, 14B) [72]. We keep the LLMs’ sampling distributions unchanged by setting the temperature to 1, and fix the significance level used in KScope at α = 0.05. A hyperparameter search on Hemonc using Llama-8B (details in Appendix A) shows that knowledge status characterization empirically stabilizes after N = 100 samples, using M = 20 paraphrases per question.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=6)　分页文本　原引保留

> Within each LLM family, we find that larger models consistently exhibit higher proportions of consistent correct knowledge, both before and after providing context (Figure 4 (b)) [5, 37]. Llama achieves the highest proportion of consistent correct parametric knowledge, followed by Qwen and Gemma, although this gap narrows once context is introduced. Appendix B details how context shifts each LLM’s knowledge among different statuses on each dataset.

### J19　评估可复现性与版本依赖　·　1

权重名称。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=8)　分页文本　原引保留

> compared to the original context, for each knowledge status. We evaluate these strategies on three LLMs of varying sizes and families: Llama-3.1-8B-Instruct [15] (Llama-8B), Qwen2.5-14BInstruct [72] (Qwen-14B), and GPT-4o. Although GPT-4o was not included in the feature analysis in Section 6, we assess it here to examine whether our findings generalize to other LLMs. We present the average results across the four datasets in Figure 7 and the full details in Appendix D. 7.2


## 未采纳的线索及排除依据

### J1　模型作答与裁判评分的位置偏差　·　0

交换题中两对象未证答案选项位置调整。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_243.pdf#page=5)　分页文本　本轮定位

> To reduce positional bias, we permute the order of each regimen–comparator pair.

