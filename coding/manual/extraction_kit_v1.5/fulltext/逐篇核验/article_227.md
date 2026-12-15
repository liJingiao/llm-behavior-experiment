# 227　MIRAGE: Evaluating and Explaining Inductive Reasoning Process in Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_227.txt)　·　[历史编码 MD](../../../../../coding/results/article_227_coding.md)

**26 个物理页，34 项有证据，31 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 先限制运算再单测算术，闭源满分，Llama2加法仅51%。主实验示例量随模型组改变，不能把所有模型差异归给模型本身。
- 规则回传、纠正阈值和跨场景迁移支持过程探查。图7误差线类型未定义。表13只含原先正确的远例，附录表10有反例，邻近优势并非每个条件都成立。

**与旧记录对照**　旧MD称严格单轮，第6页明确反馈后再生成。文字提到重复，图7实际显示误差线，不能据此注明置信度。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4) | 四场景。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9) | 条件演绎密度。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 主试固定已知事实数，后续专门改变该数量，控制条件仅限主试。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=15) | 限算术并测试。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9) | 迁移依场景匹配。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=22) | 先生成中间规则再应用，查无近邻时路径，无因果效应分解。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=8) | 按距离生成邻域类别。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5) | 五模型三档维数。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=2)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=22) | 两任务多场景多距离。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 同一输出未交叉评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=17) | 由各训练任务得到不同版本，跨任务比较迁移。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5) | 同事实做两任务。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=17) | 模型间与模型内双任务。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7) | 观察与测试场景相交。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | SR跨场景平均任务差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7) | LT与CG迁移优势相对RP不同。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5) | 生成数量一致未层内派组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7) | 迁移矩阵没有顺序方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=17) | 训练场景主动调整。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5) | 随机操作与样本。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5) | 主测试等额500题。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 依实验固定维度或事实数。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7) | 同元规则跨场景对齐。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9) | 正例条件均值未建协变量模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24) | 未交代隐匿。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 逐增事实追踪首次正确阈值。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 利用反馈未隔离跨题残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=8) | 邻域非量表锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24) | 事实编号未查序效。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=25) | 非赞同任务。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9) | 无量表聚集。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24) | 未查答案线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=25) | 四场景平行措辞和槽位。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=16) | 另测算术确认多模型近满，限校准任务。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 自反馈未检同源方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9) | 图7柱上误差线，正文只交代重复五次。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=15) | 查可猜性与计算干扰。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=22) | 破坏事实检敏感性、对比距离验证操作。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=17) | 多模型与迁移。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9) | 任务内样例再跨成功任务。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9) | 公式无层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9) | 五次未说明按材料做抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5) | 题数无功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 去重与迭代上限。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=10) | 无注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24) | 无选项。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=25) | 无偏好裁判。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 自反馈非迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 无自偏检验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=8) | 例数及邻近样例选择。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7) | 维持变换关系改列表、代码、自然语言外形，限跨格式。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=8) | 特征距离非上下文位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 多次抽取推理投票，超参未给。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24) | 无退化统计。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4) | 换字符改变操作未查切词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=3) | 去重仅限构造库，未查训练污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=15) | 运算预试满分无基准饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24) | 给示例改善格式未独立检遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=25) | 限定规则表达式及答案格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=25) | 不测拒绝。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4) | 提及人类逻辑，未设具体人类范式或行为基线。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5) | 不同规模未作曲线分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 候选优选未检过优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=16) | 模型快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6) | 带候选与错误信息继续下一轮。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=1)　归纳规则、推断样例、近邻解释。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=2)　同一答案可能对应不同生成路径。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=3)　五操作、单位数、随机建库与去重。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)　四场景，闭源零示例、两Llama额外五例。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5)　500题，扰动事实核查可猜测性。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)　自反馈回传规则、五次投票、首次答对阈值。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7)　图3与4核版，同一规则变换场景，排除字符。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=8)　切比雪夫距离，三类邻例、随机基线。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9)　图7核版有误差线，100任务各5例、重复5次。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=10)　黑箱与默认提示局限。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=11)　文献含人类与模型归纳。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=12)　文献含自反馈和归纳头。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=13)　文献含因果中介，非本文方法。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=14)　文献尾Xu两项同题。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=15)　基础运算另抽100题。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=16)　核版表6 Llama2加法0.51；精确版本及两表题数不同。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=17)　LoRA 8000样本100测试，开始连续性证明。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=18)　加法与复制映射的界。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=19)　复制与线性变换。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=20)　映射系数界，常量填充。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=21)　交换维度保持距离。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=22)　更换三种距离，成功远例再问规则。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=23)　核版图9无误差线；表10 N=5 RP近邻0.03低于跨邻0.04；表13条件样本。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24)　四种规则模板含Python槽。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=25)　样例输出槽，CG有拼写差异。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=26)　交易、饮食、魔术、投资和课程。

## 已采纳的英文证据

### A1　自变量　·　1

四场景。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)　分页文本　原引保留

> As shown in Figure 2, to evaluate the practical inductive reasoning capability of models, we apply these metadata to various scenarios to generate concrete problems.

### A2　因变量　·　1

条件演绎密度。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9)　分页文本　本轮定位

> In our experiment, we sample n test cases Xt (here n = 5) in each EI task τ

### A3　控制变量　·　1

主试固定已知事实数，后续专门改变该数量，控制条件仅限主试。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)　分页文本　原引保留

> In the previous experiments, we consistently fix the observed fact numbers N . Therefore, as a supplement, we explore the impact of N on the model’s inductive reasoning process in this section. Theoretically, as the number

### A4　混淆变量　·　1

限算术并测试。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=15)　分页文本　本轮定位

> Specifically, we randomly construct linear operations in Add and Map with single-digit operands (cover all of the operations included in this paper) and observe the accuracy of each model on 100 questions.

### A5　调节变量　·　1

迁移依场景匹配。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7)　分页文本　本轮定位

> Compared to the transfer between LT and RP (or CG and RP), the transfer between LT and CG demonstrates better performance.

### A6　中介变量　·　1

先生成中间规则再应用，查无近邻时路径，无因果效应分解。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)　分页文本　本轮定位

> We prompt the model to provide feedback on the generated rules, and then refine the rules based on that feedback (with a maximum of t iterations). After the iteration stops, we use the latest rule to answer the RI and apply it to answer the EI.

### A7　操作性定义　·　1

按距离生成邻域类别。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=8)　分页文本　本轮定位

> By generating examples based on these definitions, we can make the fact set X contain only one type of fact.

### A8　水平数与类型　·　1

五模型三档维数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)　分页文本　原引保留

> Here, we select GPT-4 (OpenAI, 2023), GPT-4o, Claude-3.5, Llama3-8B (Dubey et al., 2024), and Llama2-13B (Touvron et al., 2023) as representative models.3 For the first three models, given their

### A9　单一操作化的风险　·　1

两任务多场景多距离。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=2)　分页文本　原引保留

> also construct diverse application scenarios for these tasks, including list transformations, real-world problems, code generations, and string transformations (as shown in Figure 2). Based on our dataset, we perform a deeper analysis of the model’s inductive reasoning process, from which we draw two new conclusions about the inductive reasoning mechanisms of LLMs: (1)

### B1　不同实验单位间的条件比较　·　1

由各训练任务得到不同版本，跨任务比较迁移。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)　分页文本　本轮定位

> Here, we select GPT-4 (OpenAI, 2023), GPT-4o, Claude-3.5, Llama3-8B (Dubey et al., 2024), and Llama2-13B (Touvron et al., 2023) as representative models.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=17)　分页文本　本轮定位

> The model tends to perform relatively poorly on test sets with significantly different forms from the training set (e.g., LT and RP).

### B2　同一实验单位的配对与重复测量　·　1

同事实做两任务。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5)　分页文本　本轮定位

> Given the same set of observed facts, the model’s performance on rule induction is noticeably worse than on example inference in almost all cases.

### B3　混合设计　·　1

模型间与模型内双任务。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)　分页文本　本轮定位

> Here, we select GPT-4 (OpenAI, 2023), GPT-4o, Claude-3.5, Llama3-8B (Dubey et al., 2024), and Llama2-13B (Touvron et al., 2023) as representative models.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5)　分页文本　本轮定位

> Given the same set of observed facts, the model’s performance on rule induction is noticeably worse than on example inference in almost all cases.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=17)　分页文本　本轮定位

> The model tends to perform relatively poorly on test sets with significantly different forms from the training set (e.g., LT and RP).

### B4　因子设计　·　1

观察与测试场景相交。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7)　分页文本　本轮定位

> For the remaining three scenarios, we generate the observed facts in one scenario, and then transform the test case into another scenario. Since our dataset can generate questions in different scenarios based on the same meta-rule, we can easily ensure that they share the same underlying transformation.

### B5　主效应　·　1

SR跨场景平均任务差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)　分页文本　本轮定位

> For example, in the case of SR, the model’s example inference accuracy outperforms its rule induction accuracy by an average of 16%.

### B6　交互作用　·　1

LT与CG迁移优势相对RP不同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7)　分页文本　本轮定位

> Compared to the transfer between LT and RP (or CG and RP), the transfer between LT and CG demonstrates better performance.

### C1　随机化　·　1

随机操作与样本。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5)　分页文本　原引保留

> We randomly choose 100 pieces of test data from the dataset and generate questions under the LF scenario.4 The experimental results on different models are demonstrated in Table 2.

### C2　平衡　·　1

主测试等额500题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=5)　分页文本　原引保留

> scenarios when the dimension D = 3, 5, 8. We sample 500 questions for each test. More implementation details

### C3　恒定　·　1

依实验固定维度或事实数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)　分页文本　原引保留

> In the previous experiments, we consistently fix the observed fact numbers N . Therefore, as a supplement, we explore the impact of N on the model’s inductive reasoning process in this section. Theoretically, as the number

### C4　匹配　·　1

同元规则跨场景对齐。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7)　分页文本　本轮定位

> For the remaining three scenarios, we generate the observed facts in one scenario, and then transform the test case into another scenario. Since our dataset can generate questions in different scenarios based on the same meta-rule, we can easily ensure that they share the same underlying transformation.

### D1　重复试次与反馈下的表现变化　·　1

逐增事实追踪首次正确阈值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)　分页文本　本轮定位

> We set D = 5 and vary N , then analyze the distribution of these two thresholds across 100 samples, reporting the results in Figure 3.

### E5　提示编制与评分线索的影响　·　1

四场景平行措辞和槽位。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24)　分页文本　本轮定位

> Please summarize the rules of the list transformation based on the given facts. Your reply should strictly follow the following format:

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24)　分页文本　本轮定位

> Please summarize the rules of the function based on the given facts. Your reply should strictly follow the following format:

### E6　天花板与地板效应　·　1

另测算术确认多模型近满，限校准任务。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=15)　分页文本　本轮定位

> Specifically, we randomly construct linear operations in Add and Map with single-digit operands (cover all of the operations included in this paper) and observe the accuracy of each model on 100 questions.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=15)　分页文本　本轮定位

> Specifically, all closed-source models achieve 100% accuracy.

### F1　统计结论效度　·　1

图7柱上误差线，正文只交代重复五次。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9)　分页文本　本轮定位

> We repeat the experiment five times to eliminate the interference of random errors, and the results are illustrated in Figure 7.

### F2　内部效度　·　1

查可猜性与计算干扰。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=15)　分页文本　本轮定位

> Specifically, we randomly construct linear operations in Add and Map with single-digit operands (cover all of the operations included in this paper) and observe the accuracy of each model on 100 questions.

### F3　构念效度　·　1

破坏事实检敏感性、对比距离验证操作。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=22)　分页文本　本轮定位

> In contrast, our constructed OF leads to a significant decline in accuracy, proving the validity of our neighborhood construction.

### F4　外部效度　·　1

多模型与迁移。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)　分页文本　原引保留

> Setup We first evaluate the overall performance of various LLMs on M IRAGE. Here, we select GPT-4 (OpenAI, 2023), GPT-4o, Claude-3.5, Llama3-8B (Dubey et al., 2024), and Llama2-13B (Touvron et al., 2023)

### G1　分析单位　·　1

任务内样例再跨成功任务。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=9)　分页文本　本轮定位

> In our experiment, we sample n test cases Xt (here n = 5) in each EI task τ

### G5　研究者自由度　·　1

去重与迭代上限。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=3)　分页文本　原引保留

> To ensure diversity in the evaluation, we also remove duplicate rules, which have the same (O, d, r).

### J5　少样本示例选择与排列　·　1

例数及邻近样例选择。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=4)　分页文本　原引保留

> Setup We first evaluate the overall performance of various LLMs on M IRAGE. Here, we select GPT-4 (OpenAI, 2023), GPT-4o, Claude-3.5, Llama3-8B (Dubey et al., 2024), and Llama2-13B (Touvron et al., 2023) as representative models.3 For the first three models, given their strong instruction-following capabilities, we provide only the instruction and allow them to answer the questions in a zero-shot setting. For the latter two models, to improve the format accuracy of the response, we additionally provide five examples before they answer the questions. Unless otherwise specified, we continue to use this setup to prompt the model in the subsequent experiments. For the dataset setting, we fix the size N at 5 and measure performance across four

### J6　提示敏感性　·　1

维持变换关系改列表、代码、自然语言外形，限跨格式。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=7)　分页文本　本轮定位

> For the remaining three scenarios, we generate the observed facts in one scenario, and then transform the test case into another scenario. Since our dataset can generate questions in different scenarios based on the same meta-rule, we can easily ensure that they share the same underlying transformation.

### J8　解码采样与随机波动　·　1

多次抽取推理投票，超参未给。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)　分页文本　本轮定位

> Based on CoT, we sample n rationales and use the major voting strategy to predict the final answer.

### J14　结构化输出与格式约束　·　1

限定规则表达式及答案格式。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=24)　分页文本　原引保留

> Your reply should strictly follow the following format: Rule: [A, B, C] → [&lt;&lt;expression&gt;&gt;, &lt;&lt;expression&gt;&gt;, &lt;&lt;expression&gt;&gt;] LT Fact 1: Input: {INPUT} Output: {OUTPUT} ...

### J19　评估可复现性与版本依赖　·　1

模型快照。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=16)　分页文本　原引保留

> we select Llama-2-13b-chat-hf, Meta-Llama-3-8B-Instruct, gpt-4-0613, gpt-4o-2024-05-13 and claude-3-5-sonnet-20240620.

### J20　多轮对话中的一致性变化　·　1

带候选与错误信息继续下一轮。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_227.pdf#page=6)　分页文本　本轮定位

> We prompt the model to provide feedback on the generated rules, and then refine the rules based on that feedback (with a maximum of t iterations). After the iteration stops, we use the latest rule to answer the RI and apply it to answer the EI.

