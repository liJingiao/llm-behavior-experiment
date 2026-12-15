# 226　Leveraging Large Language Models for Multiple Choice Question Answering

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_226.txt)　·　[历史编码 MD](../../../../../coding/results/article_226_coding.md)

**28 个物理页，33 项有证据，32 项证据不足。** 本轮新增 8 项，撤回 1 项。

## 操作与证据边界

- 同题全排列把字母与内容分开。四选题中同一答案所占的最大比例最低为1/4，这个下限不等同于随机答题时该最大比例的期望。强洗牌可能破坏引用位置的题意。
- GPT-3与微调模型的提示优劣倒转，支持描述性交互。作者先测绑定能力再比较答题表现，未识别因果中介。

**与旧记录对照**　旧MD以无显著检验排除交互，以单语言排除分词。第6、9页有方向反转和词内插空格。按最高概率读取一个选项无法证明配置了解码上限。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6) | 两种提示与归一策略。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 多数答案占比。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=10) | 跨任务统一使用题干前缀及选项字母排版，控制提示形式。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9) | 泄漏与文本形式扰动。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6) | 提示效果随模型变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6) | 比较原模型与微调模型的绑定能力，再按实测绑定水平看提示收益。仅支持过程假设，未估计间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 全排列算PPA。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 七模型。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=23) | 多题库与洗牌。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 一种概率读出后算两指标。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6) | 比较GPT-3及两个微调版本的最佳作答策略。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 同题多序。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6) | 模型间且每个模型内变提示。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6) | 模型交叉提示。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8) | 跨库平均差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6) | 同一策略排序反转。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5) | 随机取题未层内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 全排列未按方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7) | 公私集仅作风险核对。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9) | 随机抽题和扰动。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 全排列保证各位置等频。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=10) | 固定格式和种子。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=16) | 同题只改大小写或空格制成配对材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=26) | 对分数归一无统计协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 自动评分无盲法说明。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8) | 改示例数未跟踪连续作答。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=10) | 未说明残留控制。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 字母选择无数值锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=23) | 同题次序效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=17) | 真伪标签未验赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 无量表。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7) | 未排查目的暗示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7) | 固定提示构造。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5) | 三模型PPA近数学下限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 无同源偏差研究。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8) | 用显著字样但图无误差线，无统计检验、相关或精度量。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9) | 泄漏排查和同题表面变化。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6) | 高PPA能否预测另一操作下的受益，限效标证据。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9) | 比较多个题库。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 先各题各排序再跨题。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8) | 无随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5) | 取题非抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=22) | 经费与限速。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=26) | 归一选择与缺失。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=10) | 代码与种子非注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=23) | 字母换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=26) | 无偏好裁判。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=17) | 无用户表态干预。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 无自评裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=10) | 随机选例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9) | 选项大小写与空格鲁棒性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7) | 仅限定示例数。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **0** | 撤回 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=3) | 只读单词元概率，无解码超参。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4) | 符号选择无开放生成。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9) | 词内插空格及长度归一，未单独分解切分贡献。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=23) | 间接查污染，未拿到训练集。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8) | 单项满分未专查饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=3) | 受限取值未检验遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=3) | 选项字母。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8) | 不测拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5) | 模仿考题无人类作答参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5) | 单对规模解释及反例未分析曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8) | 测试集选优未验证代理操纵。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=10) | 具体端点指向外部文件。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=18) | 材料含对话无实际交互。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=1)　选项联合呈现与填空似然的区别。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=2)　20库平均比较，两种方法的条件。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=3)　单符号最高概率，填空三种归一。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)　全排列、多数答案比例与七个模型。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)　核图2示例0、1、5，三模型聚在下限，无误差线。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　表1 GPT3与微调版方向相反；续选Codex。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)　泄漏间接核查，前缀及4000词元限定。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8)　表2在测试集取最优填空基线，部分缺项。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9)　随机改大小写、空格，分任务报告差异。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=10)　代码指向端点，固定单种子。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=11)　文献含题库与模型规模。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=12)　文献含表层形式竞争。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=13)　文献含两个相同标题的Liu条目。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=14)　文献含提示工程。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=15)　文献含涌现与题库。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=16)　删选项生成对应填空，新闻分类。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=17)　推理和常识提示二至五选。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=18)　对话为给定材料，空格不规则。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=19)　两类续写模板及逻辑、医学例。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=20)　四选OpenBookQA与第4页三选示意不同。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=21)　双选故事与代词题。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=22)　MMLU耗时一周，强洗牌附录开始。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=23)　强洗牌保证正答换位，有指涉次序选项。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=24)　七个错例出现同词重复。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=25)　核版仅附录E题头。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=26)　表5三种归一各示例数表现。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=27)　医学科目拆分含未知。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=28)　MMLU分科对比零、一、五例。

## 已采纳的英文证据

### A1　自变量　·　1

两种提示与归一策略。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　分页文本　原引保留

> 83.6 84.0 97.4 63.4 67.0 63.8 89.2 Table 1: Comparison of large language model performance across prompting strategies.

### A2　因变量　·　1

多数答案占比。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)　分页文本　原引保留

> How can we compare the relative symbol binding ability of two models? One way is to measure what we term Proportion of Plurality Agreement (PPA).

### A3　控制变量　·　1

跨任务统一使用题干前缀及选项字母排版，控制提示形式。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)　分页文本　本轮定位

> Our prompt phrasing is consistent across tasks: We prefix the raw question with Question:, list answer options with associated letters (like A. Lollipop), and finish prompts with Answer:.

### A4　混淆变量　·　1

泄漏与文本形式扰动。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9)　分页文本　本轮定位

> For the “Caps” corruption we randomly uppercase or lowercase each character in each answer choice. For the “Space” corruption we randomly add a space before, after, or within each word with at least three characters in each answer choice.

### A5　调节变量　·　1

提示效果随模型变化。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　分页文本　本轮定位

> Whereas choosing answer options based on cloze prompts (with max raw probability (Raw), max raw probability after length normalization (LN), or max raw probability after unconditional normalization (UN)) performs best for GPT-3, MCP always performs best for Instruct and Codex

### A6　中介变量　·　1

比较原模型与微调模型的绑定能力，再按实测绑定水平看提示收益。仅支持过程假设，未估计间接效应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)　分页文本　本轮定位

> It also seems like further training (on source code or with reinforcement learning based on human preferences) is essential (Codex and Instruct both outperform GPT-3 substantially even though they are fine-tuned versions of it).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　分页文本　本轮定位

> Because these models have high MCSB ability they are able to effectively leverage MCP prompts to achieve higher accuracy.

### A7　操作性定义　·　1

全排列算PPA。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)　分页文本　原引保留

> How can we compare the relative symbol binding ability of two models? One way is to measure what we term Proportion of Plurality Agreement (PPA). Given a question with n answer options, there are n! different ways these options can be associated with an ordered, fixed set of symbols. To measure PPA for a given model and question we present that question to the model with each different ordering and for each ordering record the answer assigned the highest probability by the model. PPA for that question is the proportion of orderings that chose the plurality answer among all orderings. For a dataset, PPA is averaged over all questions. Importantly, PPA measures order invariance irrespective of model ability to perform a task. If a model performs poorly on a task but answers consistently across possible orders of answer options it will still have a high PPA. For a dataset where each question has n answer choices, the baseline PPA is 1/n.

### A8　水平数与类型　·　1

七模型。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)　分页文本　原引保留

> Using PPA, we compare several popular LLMs’ MCSB ability. The first is GPT-3 (Brown et al., 2020) (Davinci). We also consider Codex (Chen et al., 2021) (Davinci) and InstructGPT (Ouyang et al., 2022) (Curie and Davinci). These two models were fine-tuned from GPT-3’s weights for code modelling and instruction following, respectively. We also evaluate the MCSB ability of GPT-2 Radford et al. (2019), CodeParrot (Tunstall et al., 2022) (GPT-2 fine-tuned on code), and Jurassic-1 (Lieber et al., 2021) (Jumbo). The parameter count of these models spans from 1.5B (GPT-2) to

### A9　单一操作化的风险　·　1

多题库与洗牌。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　分页文本　原引保留

> 5.2 DATASETS We compare multiple choice prompts and cloze prompts across a diverse array of datasets.

### B1　不同实验单位间的条件比较　·　1

比较GPT-3及两个微调版本的最佳作答策略。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　分页文本　本轮定位

> Whereas choosing answer options based on cloze prompts (with max raw probability (Raw), max raw probability after length normalization (LN), or max raw probability after unconditional normalization (UN)) performs best for GPT-3, MCP always performs best for Instruct and Codex

### B2　同一实验单位的配对与重复测量　·　1

同题多序。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)　分页文本　原引保留

> How can we compare the relative symbol binding ability of two models? One way is to measure what we term Proportion of Plurality Agreement (PPA). Given a question with n answer options, there are n! different ways these options can be associated with an ordered, fixed set of symbols. To measure PPA for a given model and question we present that question to the model with each different ordering and for each ordering record the answer assigned the highest probability by the model. PPA for that question is the proportion of orderings that chose the plurality answer among all orderings. For a dataset, PPA is averaged over all questions. Importantly, PPA measures order invariance irrespective of model ability to perform a task. If a model performs poorly on a task but answers consistently across possible orders of answer options it will still have a high PPA. For a dataset where each question has n answer choices, the baseline PPA is 1/n.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)　分页文本　原引保留

> Published as a conference paper at ICLR 2023 Figure 2: Comparison of the multiple choice symbol binding ability of different models as measured by PPA on a subset of OpenBookQA (Mihaylov et al., 2018).

### B3　混合设计　·　1

模型间且每个模型内变提示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　分页文本　本轮定位

> Whereas choosing answer options based on cloze prompts (with max raw probability (Raw), max raw probability after length normalization (LN), or max raw probability after unconditional normalization (UN)) performs best for GPT-3, MCP always performs best for Instruct and Codex

### B4　因子设计　·　1

模型交叉提示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　分页文本　本轮定位

> Whereas choosing answer options based on cloze prompts (with max raw probability (Raw), max raw probability after length normalization (LN), or max raw probability after unconditional normalization (UN)) performs best for GPT-3, MCP always performs best for Instruct and Codex

### B5　主效应　·　1

跨库平均差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8)　分页文本　本轮定位

> MCP increases accuracy over CP by 8.3, 12.2, and 9.7 percentage points on average in the zero, one, and few-shot settings, respectively.

### B6　交互作用　·　1

同一策略排序反转。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　分页文本　本轮定位

> Whereas choosing answer options based on cloze prompts (with max raw probability (Raw), max raw probability after length normalization (LN), or max raw probability after unconditional normalization (UN)) performs best for GPT-3, MCP always performs best for Instruct and Codex

### C1　随机化　·　1

随机抽题和扰动。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)　分页文本　原引保留

> We randomly sample 100 instances from the dataset to reduce computational cost.

### C2　平衡　·　1

全排列保证各位置等频。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)　分页文本　原引保留

> what we term Proportion of Plurality Agreement (PPA). Given a question with n answer options, there are n! different ways these options can be associated with an ordered, fixed set of symbols. To measure PPA for a given model and question we present that question to the model with each different ordering and for each ordering record the answer assigned the highest probability by the model. PPA for that question is the proportion of orderings that chose the plurality answer among

### C3　恒定　·　1

固定格式和种子。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)　分页文本　本轮定位

> Our prompt phrasing is consistent across tasks: We prefix the raw question with Question:, list answer options with associated letters (like A. Lollipop), and finish prompts with Answer:.

### C4　匹配　·　1

同题只改大小写或空格制成配对材料。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9)　分页文本　本轮定位

> For the “Caps” corruption we randomly uppercase or lowercase each character in each answer choice. For the “Space” corruption we randomly add a space before, after, or within each word with at least three characters in each answer choice.

### E1　位置与顺序偏差　·　1

同题次序效应。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=23)　分页文本　本轮定位

> Strong shuffle ensures the index associated with the correct answer choice changes.

### E5　提示编制与评分线索的影响　·　1

固定提示构造。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)　分页文本　本轮定位

> Our prompt phrasing is consistent across tasks: We prefix the raw question with Question:, list answer options with associated letters (like A. Lollipop), and finish prompts with Answer:.

### E6　天花板与地板效应　·　1

三模型PPA近数学下限。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)　分页文本　本轮定位

> GPT-2, CodeParrot, and Instruct (Curie) all have PPA scores close to the 25% baseline.

### F2　内部效度　·　1

泄漏排查和同题表面变化。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9)　分页文本　本轮定位

> For the “Caps” corruption we randomly uppercase or lowercase each character in each answer choice. For the “Space” corruption we randomly add a space before, after, or within each word with at least three characters in each answer choice.

### F3　构念效度　·　1

高PPA能否预测另一操作下的受益，限效标证据。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=5)　分页文本　本轮定位

> It also seems like further training (on source code or with reinforcement learning based on human preferences) is essential (Codex and Instruct both outperform GPT-3 substantially even though they are fine-tuned versions of it).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=6)　分页文本　本轮定位

> Because these models have high MCSB ability they are able to effectively leverage MCP prompts to achieve higher accuracy.

### F4　外部效度　·　1

比较多个题库。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9)　分页文本　原引保留

> There are four datasets in Table 2 where CP outperforms MCP - AG News, PIQA, RiddleSense, and Winogrande.

### G1　分析单位　·　1

先各题各排序再跨题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=4)　分页文本　原引保留

> How can we compare the relative symbol binding ability of two models? One way is to measure what we term Proportion of Plurality Agreement (PPA). Given a question with n answer options, there are n! different ways these options can be associated with an ordered, fixed set of symbols. To measure PPA for a given model and question we present that question to the model with each different ordering and for each ordering record the answer assigned the highest probability by the model. PPA for that question is the proportion of orderings that chose the plurality answer among all orderings. For a dataset, PPA is averaged over all questions. Importantly, PPA measures order invariance irrespective of model ability to perform a task. If a model performs poorly on a task but answers consistently across possible orders of answer options it will still have a high PPA. For a dataset where each question has n answer choices, the baseline PPA is 1/n.

### G5　研究者自由度　·　1

归一选择与缺失。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)　分页文本　原引保留

> The results of our experiments can be found in Table 2. In the table the CP columns represent cloze prompting with the best possible strategy on the test set. That is, for each dataset and cloze prompts we calculated test accuracy based on raw accuracy, raw accuracy with length normalization, and

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=8)　分页文本　原引保留

> marked with — could not be computed - mostly due to computational restraints (see Appendix B). raw accuracy with unconditional normalization. The CP column contains the highest accuracy of any strategy. This is an unrealistically strong baseline, since no single normalization scheme is universally optimal. The results of each individual scheme on all datasets can be found in Table 5. The results in Table 2 validate our hypothesis that for a model with high MCSB ability (Codex)

### J1　模型作答与裁判评分的位置偏差　·　1

字母换位。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=23)　分页文本　本轮定位

> Strong shuffle ensures the index associated with the correct answer choice changes.

### J5　少样本示例选择与排列　·　1

随机选例。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=10)　分页文本　本轮定位

> This file also contains the single random seed we use for selection of few-shot exemplars, strong shuffling, dataset downsampling, and random corruptions.

### J6　提示敏感性　·　1

选项大小写与空格鲁棒性。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9)　分页文本　本轮定位

> For the “Caps” corruption we randomly uppercase or lowercase each character in each answer choice. For the “Space” corruption we randomly add a space before, after, or within each word with at least three characters in each answer choice.

### J10　分词效应　·　1

词内插空格及长度归一，未单独分解切分贡献。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=9)　分页文本　本轮定位

> For the “Caps” corruption we randomly uppercase or lowercase each character in each answer choice. For the “Space” corruption we randomly add a space before, after, or within each word with at least three characters in each answer choice.

### J11　测试集污染与数据泄漏　·　1

间接查污染，未拿到训练集。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=7)　分页文本　原引保留

> D). If there were training set leakage, this set would be more independent of being well-formed than it is; that is, failures by the model seem to be due more to the deck being stacked against good reasoning than to the model having failed to memorize the data. Second, shuffling symbolenumerated candidate answer ordering does not systematically harm performance (see Appendix C). Third, CP+MCP performance on public and private test sets is generally comparable. The strongest argument that MCP’s performance is not determined by training set leakage is CP’s

### J14　结构化输出与格式约束　·　1

选项字母。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=3)　分页文本　原引保留

> In MCP, on the other hand, a question and its symbol-enumerated candidate answers are all passed to an LLM as a single prompt. The prompt is structured such that the LLM must only predict a single token (such as “A”, “B”, etc.). The answer choice associated with the token assigned the highest probability by the model is chosen to be the model’s answer. The probabilities of these


## 未采纳的线索及排除依据

### J8　解码采样与随机波动　·　0

只读单词元概率，无解码超参。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_226.pdf#page=3)　分页文本　本轮定位

> The prompt is structured such that the LLM must only predict a single token

