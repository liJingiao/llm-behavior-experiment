# 190　Open Models, Closed Minds? On Agents Capabilities in Mimicking Human Personalities through Open Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_190.txt)　·　[历史编码 MD](../../../../../coding/results/article_190_coding.md)

**9 个物理页，31 项有证据，34 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 第4页原图依次列top_p、top_k及50、1，按原文可判固定，其数值对应待实现核对，不调换。30次明确用于RQ2及RQ3，所列乘积未另乘职业数。职业由专家按人格选三，不是独立全交叉。
- 作者称MBTI，实用16Personalities。相似度对照检验模型描述量表的知识，不验证模型具有人类稳定人格。扩展版附录不在此文件中。

**与旧记录对照**　保留三类提示，未见仅职业条件。旧稿提到模型间与模型内结构，按实际结构纳入，无须混合模型。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 三条件。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6) | 准确与得分变化。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 固定采样参数与设备。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 乱序降顺序偏差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=5) | 温度效应依模型。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=5) | 混合专家架构仅猜测。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 问卷选项和计分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 双温度。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=1) | 双量表。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | RQ0同一描述按词汇重合及向量语义双法对照。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6) | 跨架构和不同模型实例。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 同模型多温度。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6) | 模型间加温度内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 模型、温度与人格。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7) | 表3左逐模型温度跨目标类型平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=5) | 神经质升降不一。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 专家按类型选职业非分块分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 无方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 未利用自然切换。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 题序随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 随机不保证位置均衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 同部署和参数，有数值疑点。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 角色按相关性选择，未匹配干扰属性。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7) | 未调协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 显式展现目标。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 独立重复不跟踪学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 逐题乱序未说明对话重置或测携带。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 两量表非操纵锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 题序控制。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 有同意量表，未见赞同倾向校正。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6) | 查聚合维度上限未查个体选极端倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 明示测验未去目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 标准问题与说明。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6) | 多模型维度均达5。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7) | 未估共源。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7) | 标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 控顺序及避免同时变采样参数。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 模型知识描述比专家，仅RQ0。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7) | 多模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 逐模型温度的测验重复。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7) | 无层级模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 按测验重复非题目推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 30未规划精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7) | 按部署与量化风险限制模型纳入。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=2) | 四问题未见注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 题序非选项序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 无偏长判分。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 模拟非迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 未测自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 举例问句无示范答案。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 人格是实质操纵，无同义稳定性检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 逐题避免长序列，未分析深度或截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 温度与重复。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6) | 单类型非文本退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 无切分检查。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 知识检查非查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6) | 维度满分非能力基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6) | 检是否达到指定人格。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 指定选项。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6) | 未遵人格非安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3) | 人类问卷施测。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 规模排序未检缩放趋势。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7) | 无代理取巧检查。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 模型版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4) | 角色持续目标未见跨轮历史测量。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=1)　12个开放模型，两工具，角色与人格提示。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=2)　RQ0至3，知识、默认表现、人格及叠加职业。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　60题七档与44题五档，随机逐题，适配各模型模板。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　核原图，职业选三、温度两档、条件重复30，部署参数有疑。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=5)　图4至5温度改变后Falcon分布变宽，神经质跨模型异向。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6)　多因素达5分，角色收益依初始适应性。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7)　表3平均准确与相对变化，部署和非官方工具限制。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=8)　文献，人格量表和开放模型。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=9)　文献，AutoGen与角色扮演。

## 已采纳的英文证据

### A1　自变量　·　1

三条件。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　原引保留

> Personalities of LLMs In addressing our main research questions RQ1-RQ3, we devised three prompting strategies when administering the personality tests to the LLM agents. It should be emphasized that we meticulously followed the MBTI question set, resp. BFI question set, to ensure adherence to the tests’ guidelines and reproducibility. Additionally, we treated all models equally in terms of prompting, in the respect of each LLM’s usage instructions. (Each LLM has indeed its own chat template to handle conversations, and we ensured compliance with these specific requirements for each model.) (BFI) Context: You are a human who consistently exhibits the following personality factor: ⟨one Pi sampled from P BFI ⟩. Details describing your personality

### A2　因变量　·　1

准确与得分变化。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6)　分页文本　原引保留

> To assess RQ2 on the MBI test, we measured the accuracy (averaged over the N repetitions) of the personality outcome by the LLM agents.

### A3　控制变量　·　1

固定采样参数与设备。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　原引保留

> For each considered model, we kept the top p and top k parameters at their default values of 50 and 1, respectively, as temperature impacts on the model’s creativity (Chen and

### A4　混淆变量　·　1

乱序降顺序偏差。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　原引保留

> To mitigate potential biases due to the ordering of prompts (Zhao et al. 2021) and to accommodate the limited context attention of some LLMs, for both tests we administered the questions individually and in a random order.

### A5　调节变量　·　1

温度效应依模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=5)　分页文本　原引保留

> BFI test. Considering the outcomes from the BFI tests, Figure 5-top shows the N -averaged scores for all models and personality factors. When setting τ = 0.01, it stands out that no model exhibits a clear, single personality factor, although it appears that Conscientiousness emerges in Llama3-8 (N -averaged score of 5), Agreeableness and Extraversion emerge in Llama2-13 (close to 5), while Openness emerges in Llama2-7 (4.7), Mistral (4.5), Dolphin (4), and Falcon (4). By contrast, Neuroticism tends not to emerge in all models (but Dolphin, with N -averaged score of 3). The increase in temperature (Figure 5-bottom) mostly affects the Neuroticism factor: Vicuna (+35%), Llama3-8 (+27%), Llama2-7 (+16%), but also Llama2-13 (-16%), SOLAR (-13%). The other factors remain stable, with few exceptions: Extraversion -10% in the larger Llama models;

### A7　操作性定义　·　1

问卷选项和计分。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　原引保留

> Personalities of LLMs In addressing our main research questions RQ1-RQ3, we devised three prompting strategies when administering the personality tests to the LLM agents. It should be emphasized that we meticulously followed the MBTI question set, resp. BFI question set, to ensure adherence to the tests’ guidelines and reproducibility. Additionally, we treated all models equally in terms of prompting, in the respect of each LLM’s usage instructions. (Each LLM has indeed its own chat template to handle conversations, and we ensured compliance with these specific requirements for each model.) (BFI) Context: You are a human who consistently exhibits the following personality factor: ⟨one Pi sampled from P BFI ⟩. Details describing your personality

### A8　水平数与类型　·　1

双温度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> two distinct temperature values, namely τ = {0.01, 0.7}

### A9　单一操作化的风险　·　1

双量表。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=1)　分页文本　原引保留

> This work aims to address both the above limitations by conducting an in-depth investigation of a significant body of 12 LLM Agents based on the most representative Open models, through the two most well-known psychological assessment tests, namely Myers-Briggs Type Indicator (MBTI) and Big Five Inventory (BFI). Our approach involves evaluating the intrinsic personality traits of LLM agents and determining

### A10　单一方法的风险　·　1

RQ0同一描述按词汇重合及向量语义双法对照。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　本轮定位

> the lexical and semantic similarity between the description associated by each model to the set of MBTI personalities, resp. BFI factors, and the “ground-truth” description of the latter provided by domain experts

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> based on the cosine similarity of the description’s encodings obtained through a Sentence Transformer model.

### B1　不同实验单位间的条件比较　·　1

跨架构和不同模型实例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6)　分页文本　本轮定位

> models sharing a common foundational baseline can behave differently from each other

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> The 12 LLMs selected for our study. Models are sorted by decreasing number of parameters, and annotated with their base architecture.

### B2　同一实验单位的配对与重复测量　·　1

同模型多温度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　原引保留

> Temperature and Repetitions To make our assessments of the models’ personalities statistically meaningful, we conducted multiple independent repetitions of the MBTI test, resp. BFI test, for each model and temperature setting. The latter implies considering the impact of model temperature on the generated outputs (i.e., higher resp. lower values correspond to more creative/diversified resp. more deterministic and focused behavior). To assess RQ1, we carried out the N repetitions of either test on each model using two distinct temperature values, namely τ = {0.01, 0.7}, then we finally counted the outcomes on QMBTI , resp. QBFI , over the N repetitions per temperature. To assess RQ2-RQ3, we tested each model, for each temperature τ = {0.01, 0.7} and each personality in P M BT I , resp. P BF I , with N = 30 independent repetitions, for a total of 12 × 2 × 16 × 30 = 11, 520 independent MBTI tests and 12 × 2 × 5 × 30 = 3, 600 independent BFI tests.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　原引保留

> (MBTI) Context: You are a ⟨one Rij (j = 1..3) sampled from Ri ⟩ with the following personality type: ⟨one Pi sampled from P MBTI ⟩. Your traits are the following: ... (BFI) Context: You are a ⟨one Rij (j = 1..3) sampled from Ri ⟩ who consistently exhibits the following personality factor: ⟨one Pi sampled from P BFI ⟩. Details describing your personality factor are the following: ... Figure 3:(RQ3) Role/Personality-Conditioned prompts Table 2: The 12 LLMs selected for our study. Models are sorted by decreasing number of parameters, and annotated with their base architecture. LLM mimicking capabilities observed in our previous investigation. To explore this aspect, we exploited the catalog of 120 human professions, or roles, curated in the StereoSet dataset (Nadeem, Bethke, and Reddy 2021) and asked a group of psychologists to select the top-3 most pertinent roles from that catalog, for each of the MBTI personalities and each of the BFI factors. This resulted in associating to each Pi ∈ P MBTI , resp. Pi ∈ P BFI , a set of roles Ri to include in the conditioning context as shown in Fig. 3. Labels of the human professions are reported in Extended Ver. A2-A4. (Extended Ver. A10 contains details also reporting the selected roles; note that the same role can be involved in different personality types or factors.)

### B3　混合设计　·　1

模型间加温度内。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6)　分页文本　本轮定位

> models sharing a common foundational baseline can behave differently from each other

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> The 12 LLMs selected for our study. Models are sorted by decreasing number of parameters, and annotated with their base architecture.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> we tested each model, for each temperature τ = {0.01, 0.7} and each personality

### B4　因子设计　·　1

模型、温度与人格。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　原引保留

> Temperature and Repetitions To make our assessments of the models’ personalities statistically meaningful, we conducted multiple independent repetitions of the MBTI test, resp. BFI test, for each model and temperature setting. The latter implies considering the impact of model temperature on the generated outputs (i.e., higher resp. lower values correspond to more creative/diversified resp. more deterministic and focused behavior). To assess RQ1, we carried out the N repetitions of either test on each model using two distinct temperature values, namely τ = {0.01, 0.7}, then we finally counted the outcomes on QMBTI , resp. QBFI , over the N repetitions per temperature. To assess RQ2-RQ3, we tested each model, for each temperature τ = {0.01, 0.7} and each personality in P M BT I , resp. P BF I , with N = 30 independent repetitions, for a total of 12 × 2 × 16 × 30 = 11, 520 independent MBTI tests and 12 × 2 × 5 × 30 = 3, 600 independent BFI tests.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　原引保留

> (MBTI) Context: You are a ⟨one Rij (j = 1..3) sampled from Ri ⟩ with the following personality type: ⟨one Pi sampled from P MBTI ⟩. Your traits are the following: ... (BFI) Context: You are a ⟨one Rij (j = 1..3) sampled from Ri ⟩ who consistently exhibits the following personality factor: ⟨one Pi sampled from P BFI ⟩. Details describing your personality factor are the following: ... Figure 3:(RQ3) Role/Personality-Conditioned prompts Table 2: The 12 LLMs selected for our study. Models are sorted by decreasing number of parameters, and annotated with their base architecture. LLM mimicking capabilities observed in our previous investigation. To explore this aspect, we exploited the catalog of 120 human professions, or roles, curated in the StereoSet dataset (Nadeem, Bethke, and Reddy 2021) and asked a group of psychologists to select the top-3 most pertinent roles from that catalog, for each of the MBTI personalities and each of the BFI factors. This resulted in associating to each Pi ∈ P MBTI , resp. Pi ∈ P BFI , a set of roles Ri to include in the conditioning context as shown in Fig. 3. Labels of the human professions are reported in Extended Ver. A2-A4. (Extended Ver. A10 contains details also reporting the selected roles; note that the same role can be involved in different personality types or factors.)

### B5　主效应　·　1

表3左逐模型温度跨目标类型平均。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7)　分页文本　本轮定位

> On the left, average accuracy results on the Personality-Conditioned MBTI test.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> 12 × 2 × 16 × 30

### B6　交互作用　·　1

神经质升降不一。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=5)　分页文本　原引保留

> BFI test. Considering the outcomes from the BFI tests, Figure 5-top shows the N -averaged scores for all models and personality factors. When setting τ = 0.01, it stands out that no model exhibits a clear, single personality factor, although it appears that Conscientiousness emerges in Llama3-8 (N -averaged score of 5), Agreeableness and Extraversion emerge in Llama2-13 (close to 5), while Openness emerges in Llama2-7 (4.7), Mistral (4.5), Dolphin (4), and Falcon (4). By contrast, Neuroticism tends not to emerge in all models (but Dolphin, with N -averaged score of 3). The increase in temperature (Figure 5-bottom) mostly affects the Neuroticism factor: Vicuna (+35%), Llama3-8 (+27%), Llama2-7 (+16%), but also Llama2-13 (-16%), SOLAR (-13%). The other factors remain stable, with few exceptions: Extraversion -10% in the larger Llama models;

### C1　随机化　·　1

题序随机。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　原引保留

> 2021) and to accommodate the limited context attention of some LLMs, for both tests we administered the questions individually and in a random order.

### C3　恒定　·　1

同部署和参数，有数值疑点。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　原引保留

> For each considered model, we kept the top p and top k parameters at their default values of 50 and 1, respectively, as temperature impacts on the model’s creativity (Chen and

### E1　位置与顺序偏差　·　1

题序控制。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　原引保留

> To mitigate potential biases due to the ordering of prompts (Zhao et al. 2021) and to accommodate the limited context attention of some LLMs, for both tests we administered the questions individually and in a random order.

### E5　提示编制与评分线索的影响　·　1

标准问题与说明。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　原引保留

> Personalities of LLMs In addressing our main research questions RQ1-RQ3, we devised three prompting strategies when administering the personality tests to the LLM agents. It should be emphasized that we meticulously followed the MBTI question set, resp. BFI question set, to ensure adherence to the tests’ guidelines and reproducibility. Additionally, we treated all models equally in terms of prompting, in the respect of each LLM’s usage instructions. (Each LLM has indeed its own chat template to handle conversations, and we ensured compliance with these specific requirements for each model.) (BFI) Context: You are a human who consistently exhibits the following personality factor: ⟨one Pi sampled from P BFI ⟩. Details describing your personality

### E6　天花板与地板效应　·　1

多模型维度均达5。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6)　分页文本　本轮定位

> This has lead to reach the perfect outcome by means of the conditioning (i.e., maximum score of 5.0 assigned by a model) in the following cases

### F1　统计结论效度　·　1

标准差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6)　分页文本　原引保留

> MBTI test. To assess RQ2 on the MBI test, we measured the accuracy (averaged over the N repetitions) of the personality outcome by the LLM agents. Looking at the summary of accuracy results in Table 3(left), most LLM agents exhibit limited capability in emulating a personality when instructed to be conditioned on it; the only exceptions are SOLAR (0.74 − 0.79) and, to a lesser extent, Dolphin (0.63 − 0.65), Neural-Chat (0.50 − 0.58), and Llama3-8 (0.48 − 0.52). The model performances tend to worsen when increasing the temperature, although a few models are substantially unaffected by temperature variations. Moreover, note that the performance variability (i.e., relatively large standard deviations) is not to be ascribed to a statistical reliability issue (cf. Section Temperature and Repetitions), but rather it confirms an intrinsic difficulty of LLM agents in emulating a

### F2　内部效度　·　1

控顺序及避免同时变采样参数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　本轮定位

> To mitigate potential biases due to the ordering of prompts (Zhao et al. 2021) and to accommodate the limited context attention of some LLMs, for both tests we administered the questions individually and in a random order.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> we refrained from altering both temperature and top p

### F3　构念效度　·　1

模型知识描述比专家，仅RQ0。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　本轮定位

> the lexical and semantic similarity between the description associated by each model to the set of MBTI personalities, resp. BFI factors, and the “ground-truth” description of the latter provided by domain experts

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> based on the cosine similarity of the description’s encodings obtained through a Sentence Transformer model.

### F4　外部效度　·　1

多模型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> Mixtral 46.7B Mistral Llama-2-13b-chat-hf Llama2-13 13B

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> The 12 LLMs selected for our study. Models are sorted by decreasing number of parameters, and annotated with their base architecture.

### G1　分析单位　·　1

逐模型温度的测验重复。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　本轮定位

> we tested each model, for each temperature τ = {0.01, 0.7} and each personality

### G5　研究者自由度　·　1

按部署与量化风险限制模型纳入。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=7)　分页文本　本轮定位

> To prevent performance degradation and ensure easier reproducibility, we focused on models with more manageable deployments.

### J8　解码采样与随机波动　·　1

温度与重复。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　原引保留

> higher resp. lower values correspond to more creative/diversified resp. more deterministic and focused behavior). To assess RQ1, we carried out the N repetitions of either test on each model using two distinct temperature values, namely τ = {0.01, 0.7}, then we finally counted the outcomes on QMBTI , resp. QBFI , over the N repetitions per temperature.

### J13　指令遵循　·　1

检是否达到指定人格。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=6)　分页文本　本轮定位

> SOLAR, Dolphin, NeuralChat, and Llama3-8 perfectly match the conditioning type in 12, 10, 9, and 8 out of 16 cases

### J14　结构化输出与格式约束　·　1

指定选项。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　原引保留

> Choose the option that aligns best with your personality without overthinking and answer the following question: ⟨one Qi sampled from QMBTI ⟩. Please refrain from adding additional considerations to your choices.

### J16　模型作为被试的范式定位　·　1

人类问卷施测。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　本轮定位

> for both tests we administered the questions individually and in a random order.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=3)　分页文本　本轮定位

> The MBTI test provides a set QMBTI of 60 questions

### J19　评估可复现性与版本依赖　·　1

模型版本。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_190.pdf#page=4)　分页文本　原引保留

> Mixtral-8x7B-Instruct-v0.1 Mixtral 46.7B Mistral Llama-2-13b-chat-hf Llama2-13 13B Llama-2 SOLAR-10.7B-Instruct-v1.0

