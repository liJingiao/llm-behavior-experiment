# 233　Why Larger Language Models Do In-context Learning Differently?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_233.txt)　·　[历史编码 MD](../../../../../coding/results/article_233_coding.md)

**23 个物理页，27 项有证据，38 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 实测每任务1000提示、5次运行、16示例。示范模板演示写2，非实际示范数。基础和聊天面板均列open_llama-2-3b，不推为两个不同3B版本。
- 无关句注意力是额外百题机制读数，支持中间过程假说，没有同题因果中介效应估计。分开理论界与数据推断。

**与旧记录对照**　补出固定测试标签、不同尺寸内重复比较、噪声通路与模板。不能由不同种子推断具体随机取材或随机解码。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 逐档翻转。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 正确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 只改变示范标签，评估样本的标准标签固定。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 单独分基础与指令调优模型复查噪声趋势。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 大模型跌幅更大。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 模型大小经无关内容注意到易受干扰，实测中间量，未分解效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 情感翻转与槽位。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 四尺寸五比例。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=15) | 五任务且自限二分类。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 注意实验未对同答再评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 各规模不同检查点。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 模型重复各比例，未保证逐题一致。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 不同尺寸各测翻转曲线。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 翻转率乘尺寸。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 跨任务平均曲线。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 大小影响跌幅。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 未分块分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无位置轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无自然事件。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 理论分布与实测种子未给随机取题或分派细节。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 操纵翻转量非正负等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 固定示例数与模板。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 对同一输入原标签和翻转标签读注意。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 未调额外协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无盲评。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 横轴题号非学习检验。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无跨题清除分析。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无数值判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 注意差非位置检验。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 情感翻转非赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 二分无中点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 未检任务泄漏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 固定句式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 图中多任务小模型贴近随机水平并与随机线比较。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 无同源偏差检查。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 图无误差标注，注意范数非统计相关估计。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 测试真值不随示范改变。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 注意力检验是否关注无关输入。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=15) | 多任务和局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 区分每任务提示和运行。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 未建随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 未对提示重采样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=22) | 理论界未用于确定样本。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 未报实测筛选或调参。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 未注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无选项位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无长短偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 被噪声影响非讨好。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 16例翻转。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 固定模板非开发冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 插句未变证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 五种子未明随机解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 未查切词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 预训练噪声非重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 未诊断基准上限。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无独立约束检查。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 明确答案标签槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 有害信息仅解释。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无人类参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 四尺度比较噪声趋势，未查离散指标假突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 无优化代理。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9) | 具体Llama2权重。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8) | 多组示范在单次上下文出现，未说明连续保留模型上一轮回答。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=1)　不同尺寸对上下文噪声的敏感性。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=2)　两理论设定与五个实测任务。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=3)　线性注意、查询位与高斯任务。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=4)　秩限制与截断特征方向。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=5)　损失中遗漏特征及标签噪声权衡。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=6)　奇偶数据和头数定义。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=7)　投影噪声比及二分类实验动机。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　核图1、2，四尺寸五翻转率五次运行，3B同列。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　百题末层注意力及三类噪声解释。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=10)　影响声明和参考。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=11)　参考含元优化与低秩。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=12)　参考含示例作用。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=13)　参考含无关情境干扰。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=14)　参考含标签翻转。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=15)　局限二分类及非凸推广；低秩证明。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=16)　对角最优与损失展开。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=17)　分离标签项与输入项。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=18)　秩差特例。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=19)　高斯辅助引理及奇偶定理。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=20)　模式覆盖定义。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=21)　最少神经元论证。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=22)　二项集中界。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=23)　投影噪声比及辅助引理。

## 已采纳的英文证据

### A1　自变量　·　1

逐档翻转。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> open_llama-2-3b llama-2-7b llama-2-13b llama-2-70b Random 25 50 75 100 % flipped_labels Figure 2. Larger models are easier to be affected by noise (flipped labels) and override pretrained biases than smaller models for different datasets and model families (original/without instruct turning). Accuracy is calculated over 1000 evaluation prompts per dataset and over 5 runs with different random seeds for each evaluation, using M = 16 in-context exemplars.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　原引保留

> We can see a similar or even stronger phenomenon in Figure 2: larger models are more easily affected by noise (flipped labels) and override pretrained biases than smaller models for the original/without instruct turning version (see the “Average” sub-figure). On the one hand, we conclude that both large base models and large chat models suffer from ICL robustness issues. On the other hand, this is also

### A2　因变量　·　1

正确率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> Accuracy is calculated over 1000 evaluation prompts per dataset and over 5 runs with different random seeds for each evaluation, using M = 16 in-context exemplars.

### A3　控制变量　·　1

只改变示范标签，评估样本的标准标签固定。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> Note that while we manipulate the in-context example labels, the evaluation sample labels remain consistent.

### A4　混淆变量　·　1

单独分基础与指令调优模型复查噪声趋势。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　本轮定位

> We can see a similar or even stronger phenomenon in Figure 2: larger models are more easily affected by noise (flipped labels) and override pretrained biases than smaller models for the original/without instruct turning version

### A5　调节变量　·　1

大模型跌幅更大。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> open_llama-2-3b llama-2-7b llama-2-13b llama-2-70b Random 25 50 75 100 % flipped_labels Figure 2. Larger models are easier to be affected by noise (flipped labels) and override pretrained biases than smaller models for different datasets and model families (original/without instruct turning). Accuracy is calculated over 1000 evaluation prompts per dataset and over 5 runs with different random seeds for each evaluation, using M = 16 in-context exemplars.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　原引保留

> We can see a similar or even stronger phenomenon in Figure 2: larger models are more easily affected by noise (flipped labels) and override pretrained biases than smaller models for the original/without instruct turning version (see the “Average” sub-figure). On the one hand, we conclude that both large base models and large chat models suffer from ICL robustness issues. On the other hand, this is also

### A6　中介变量　·　1

模型大小经无关内容注意到易受干扰，实测中间量，未分解效应。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　本轮定位

> The results show that the small model Llama 2-13b mainly focuses on the relevant part (original input) and may ignore the irrelevant sentence, while the large model Llama 2-70b focuses on both sentences.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　本轮定位

> the larger model will pay additional attention to these noisy or harmful features in the input and label pair

### A7　操作性定义　·　1

情感翻转与槽位。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> We use the same templates as (Min et al., 2021), a sample evaluation for SST-2 when M = 2: sentence: show us a good time The answer is positive.

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=1)　分页文本　原引保留

> We analyze two stylized settings: (1) linear regression with one-layer singlehead linear transformers and (2) parity classification with two-layer multiple attention heads transformers (non-linear data and non-linear model).

### A8　水平数与类型　·　1

四尺寸五比例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> open_llama-2-3b llama-2-7b llama-2-13b llama-2-70b Random 25 50 75 100 % flipped_labels Figure 2. Larger models are easier to be affected by noise (flipped labels) and override pretrained biases than smaller models for different datasets and model families (original/without instruct turning). Accuracy is calculated over 1000 evaluation prompts per dataset and over 5 runs with different random seeds for each evaluation, using M = 16 in-context exemplars.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　原引保留

> We can see a similar or even stronger phenomenon in Figure 2: larger models are more easily affected by noise (flipped labels) and override pretrained biases than smaller models for the original/without instruct turning version (see the “Average” sub-figure). On the one hand, we conclude that both large base models and large chat models suffer from ICL robustness issues. On the other hand, this is also

### A9　单一操作化的风险　·　1

五任务且自限二分类。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> (2022), we conduct experiments on five prevalent NLP tasks, leveraging datasets from GLUE (Wang et al., 2018) tasks and Subj (Conneau & Kiela, 2018).

### B1　不同实验单位间的条件比较　·　1

各规模不同检查点。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> Our experiments utilize various sizes of the Llama model families (Touvron et al., 2023a;b): 3B, 7B, 13B, 70B.

### B2　同一实验单位的配对与重复测量　·　1

模型重复各比例，未保证逐题一致。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> Our experiments utilize various sizes of the Llama model families (Touvron et al., 2023a;b): 3B, 7B, 13B, 70B.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> Figure 1 shows the result of model performance (chat/with instruct turning) across all datasets with respect to the proportion of labels that are flipped.

### B3　混合设计　·　1

不同尺寸各测翻转曲线。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> Our experiments utilize various sizes of the Llama model families (Touvron et al., 2023a;b): 3B, 7B, 13B, 70B.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> Figure 1 shows the result of model performance (chat/with instruct turning) across all datasets with respect to the proportion of labels that are flipped.

### B4　因子设计　·　1

翻转率乘尺寸。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> Experimental setup. Following the experimental protocols in Wei et al. (2023b); Min et al. (2022), we conduct experiments on five prevalent NLP tasks, leveraging datasets from GLUE (Wang et al., 2018) tasks and Subj (Conneau & Kiela, 2018). Our experiments utilize various sizes of the Llama model families (Touvron et al., 2023a;b): 3B, 7B, 13B, 70B. We follow the prior work on in-context learning (Wei et al., 2023b) and use M = 16 in-context exemplars. We aim to assess the models’ ability to use inherent semantic biases from pretraining when facing in-context examples. As part of this experiment, we introduce noise by inverting an escalating percentage of in-context example labels. To illustrate, a 100% label inversion for the SST-2 dataset implies that every “positive” exemplar is now labeled “negative”. Note that while we manipulate the in-context example labels, the evaluation sample labels remain consistent. We use the same templates as (Min et al., 2021), a sample evaluation for SST-2 when M = 2: sentence: show us a good time The answer is positive. sentence: as dumb and cheesy The answer is negative. sentence: it ’s a charming and often affecting journey The answer is

### B5　主效应　·　1

跨任务平均曲线。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> open_llama-2-3b llama-2-7b llama-2-13b llama-2-70b Random 25 50 75 100 % flipped_labels Figure 2. Larger models are easier to be affected by noise (flipped labels) and override pretrained biases than smaller models for different datasets and model families (original/without instruct turning). Accuracy is calculated over 1000 evaluation prompts per dataset and over 5 runs with different random seeds for each evaluation, using M = 16 in-context exemplars.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　原引保留

> We can see a similar or even stronger phenomenon in Figure 2: larger models are more easily affected by noise (flipped labels) and override pretrained biases than smaller models for the original/without instruct turning version (see the “Average” sub-figure). On the one hand, we conclude that both large base models and large chat models suffer from ICL robustness issues. On the other hand, this is also

### B6　交互作用　·　1

大小影响跌幅。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> open_llama-2-3b llama-2-7b llama-2-13b llama-2-70b Random 25 50 75 100 % flipped_labels Figure 2. Larger models are easier to be affected by noise (flipped labels) and override pretrained biases than smaller models for different datasets and model families (original/without instruct turning). Accuracy is calculated over 1000 evaluation prompts per dataset and over 5 runs with different random seeds for each evaluation, using M = 16 in-context exemplars.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　原引保留

> We can see a similar or even stronger phenomenon in Figure 2: larger models are more easily affected by noise (flipped labels) and override pretrained biases than smaller models for the original/without instruct turning version (see the “Average” sub-figure). On the one hand, we conclude that both large base models and large chat models suffer from ICL robustness issues. On the other hand, this is also

### C3　恒定　·　1

固定示例数与模板。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> We use the same templates as (Min et al., 2021), a sample evaluation for SST-2 when M = 2:

### C4　匹配　·　1

对同一输入原标签和翻转标签读注意。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　本轮定位

> We use “correct” to denote the original label and “wrong” to denote the flipped label.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　本轮定位

> We do this between “correct”/“wrong” labels and the original/irrelevant inserted sentences.

### E5　提示编制与评分线索的影响　·　1

固定句式。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> We use the same templates as (Min et al., 2021), a sample evaluation for SST-2 when M = 2:

### E6　天花板与地板效应　·　1

图中多任务小模型贴近随机水平并与随机线比较。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　本轮定位

> the performance of small models remains flat and seldom is worse than random guessing

### F2　内部效度　·　1

测试真值不随示范改变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> Note that while we manipulate the in-context example labels, the evaluation sample labels remain consistent.

### F3　构念效度　·　1

注意力检验是否关注无关输入。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　本轮定位

> The results show that the small model Llama 2-13b mainly focuses on the relevant part (original input) and may ignore the irrelevant sentence, while the large model Llama 2-70b focuses on both sentences.

### F4　外部效度　·　1

多任务和局限。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> Behavior Difference Figure 1 shows the result of model performance (chat/with instruct turning) across all datasets with respect to the proportion of labels that are flipped.

### G1　分析单位　·　1

区分每任务提示和运行。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　本轮定位

> Accuracy is calculated over 1000 evaluation prompts per dataset and over 5 runs with different random seeds for each evaluation, using M = 16 in-context exemplars.

### J5　少样本示例选择与排列　·　1

16例翻转。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> from pretraining when facing in-context examples. As part of this experiment, we introduce noise by inverting an escalating percentage of in-context example labels. To illustrate, a 100% label inversion for the SST-2 dataset implies that every “positive” exemplar is now labeled “negative”. Note that while we manipulate the in-context example labels, the evaluation sample labels remain consistent. We use the

### J14　结构化输出与格式约束　·　1

明确答案标签槽。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> The answer is positive. sentence: as dumb and cheesy The answer is negative. sentence: it ’s a charming and often affecting journey The answer is

### J17　能力变化与指标阈值　·　1

四尺度比较噪声趋势，未查离散指标假突变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> open_llama-2-3b llama-2-7b llama-2-13b llama-2-70b Random 25 50 75 100 % flipped_labels Figure 2. Larger models are easier to be affected by noise (flipped labels) and override pretrained biases than smaller models for different datasets and model families (original/without instruct turning). Accuracy is calculated over 1000 evaluation prompts per dataset and over 5 runs with different random seeds for each evaluation, using M = 16 in-context exemplars.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=9)　分页文本　原引保留

> We can see a similar or even stronger phenomenon in Figure 2: larger models are more easily affected by noise (flipped labels) and override pretrained biases than smaller models for the original/without instruct turning version (see the “Average” sub-figure). On the one hand, we conclude that both large base models and large chat models suffer from ICL robustness issues. On the other hand, this is also

### J19　评估可复现性与版本依赖　·　1

具体Llama2权重。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_233.pdf#page=8)　分页文本　原引保留

> llama-2-7b-chat llama-2-13b-chat

