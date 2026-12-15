# 062　GSM-Plus: A Comprehensive Benchmark for Evaluating the Robustness of LLMs as Mathematical Problem Solvers

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_062.txt)　·　[历史编码 MD](../../../../../coding/results/article_062_coding.md)

**24 个物理页，34 项有证据，31 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 用GPT-4做八种扰动，再核语义、难度、格式和答案，抽查一致性
- 同题对比较25模型和真人的正确率、相对下降及两题均对比例
- 另抽题比提示法，组合方法保留历次目标和计算并判断何时停止

**与旧记录对照**　旧MD未识别按题重复、等量构造、随机抽题、跨条件降幅反转及多轮跟踪。加入改题阶段指令约束核验。C.2图中标注的正确程序使用了另组输入，不能据此支持推理可靠。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8) | 八种改题与提示法。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5) | 准确率、降幅及双对率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 主评测温度统一，删条件保留余文。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4) | 检查GPT-4对自出题优势。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6) | 解答形式调节不同扰动的影响。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9) | 未检验经思维链传导的效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5) | 稳健性用原题及变体双对和相对降幅操作化。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 五视角八类扰动定义齐。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9) | 准确、降幅、成对结果并列且指出未评链条。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=16) | 原题人类作答与材料修订非独立评测同批预测，个例解读未系统复评。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7) | 数学微调和底模按既有属性对照，报告准确率和相对下降的差别 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7) | 每个种子题与八种变体成对。每个模型跨原库和扰动库 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7) | 模型间有无数学微调，模型内原题与改题重复 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=22) | 四法和题型在四模型上交叉，组合另测。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=22) | 各模型和提示法均给跨八种变体的总正确率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6) | 程序和自然语言解法相对降幅优势随条件反转。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13) | 50题一批抽核，未分配处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8) | 没有拉丁方安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4) | 实验构造变体，无自然冲击。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 随机抽测试、复核及真人子集。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7) | 每原题每类一个变体，数目均衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 定温及变体指定不变量。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 数值替换匹配数位并小改文本。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6) | 比较微调数据未作回归控制。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=15) | 培训选人，无隐藏来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=22) | 多次采样与分步计算未跟踪跨次练习效应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=20) | 保留当题历史，未说明跨题清空。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 数位变化测运算，无参照范围判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7) | 未测题序影响。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21) | 答不出测信息不足，不测默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5) | 开放数值答非等级偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13) | 培训未掩饰目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13) | 统一质控说明、入门审查与反馈。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21) | 删必要条件后众多模型正确率近零，降幅近满。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4) | 自出题检查与共同方法方差无关。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | Krippendorff α，未见成绩区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4) | 自生成与人工修订对照核自出题偏差。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 多评一致和改题约束通过率。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9) | 跨基础及微调模型，限小学。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7) | 每原题八对，按对错四类汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5) | 未纳入层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7) | 题对统计占比，未对题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 按成本抽千题复核，未按精度或功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=15) | 评员筛选，去掉缺信息题重算。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9) | 后续探索无注册或显式事前计划对照。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21) | 无候选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5) | 未测长解评分偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=15) | 文中提及迎合，但只删条件，无用户立场或质疑。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4) | GPT-4解自出题未充当偏好裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8) | 基础模型8示例，部分提示1例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=18) | 换句式保原解，实测稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 插入无关句未变长输入证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9) | 主测温度0，自洽分支5次采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21) | 判断是否求出答案为流程控制，未实测截断退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 数位不同未联系词元。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=3) | 数值替换测泛化，未检测或剔除训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=1)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5) | 引述高分后造变体，未跨代检验区分力。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 人工检查GPT-4是否按改题约束行动，表7分类型给通过率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21) | ####值、步骤格式和答案短语触发停止。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21) | 缺信息拒答不涉及安全。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14) | 真人抽题对照数学推理稳健性。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6) | 三规模降幅趋势未检验转折或阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6) | 微调后稳健性差未核代理目标被利用。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8) | LLaMA-2-70B等可定位，商用快照不足。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21) | 前轮计算与子目标合并入下一轮，自检完成状态决定继续。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=1)　考察GSM8K解题对改题的稳健性，返程案例显示运算符用错。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)　1319道原题各八种变化，分五个视角，共10552题。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=3)　鸭蛋题举八种扰动。替数保位数，扩位改变数位。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4)　生成后人工修订18.85%，抽子集复标，一致率90.02%。检验GPT-4对自出题的偏差。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　定义相对降幅和成对双对率。基础模型八示例，通常温度零。人类基线另抽样。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)　按底模、微调、规模与扰动比较降幅。程序解答与自然语言优势随扰动类型反转。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7)　图3按原题和变体对错四分。等义改写多保持表现，插干扰影响程序解答。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8)　随机120原题连960变体比较四种提示。组合方法提取前提，生成子目标，计算并逐步核验。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9)　GPT-3.5表5含五次采样投票。限定小学，未定量评解题链正确性。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=10)　参考文献包括数据污染研究，不能推定实测污染。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=11)　参考含自我修正、稳健性与自洽性，无新增实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=12)　参考包括谄媚等，未给出用户立场处理。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)　GPT-4改题尽量小改，用####示数值。五名评员，50题一批随机核两道，另抽千题至少三评并核格式。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14)　定义八类改写及保留量。α为0.567，逆向题通过率仅29.76%。抽50原题与变体做人类对照。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=15)　去掉缺失条件类重算稳健性。真人要求千份任务经历并过9题，记时。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=16)　核图C.2原题40分钟4分，所标正确代码却用60分钟6分并报15，不能作正例。C.3漏计散果。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=17)　干扰项、逆向求饼干数与分数转小数三个失败案例。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=18)　变体例同时改运算与单位，非纯换数；另见改写年龄题提升。列CD题提取前提示例。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=19)　首步与后续步骤模板分列，使用过去的子目标和计算，缺解要求输出None。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=20)　先前步骤并入后续，发现错误重写，否则Pass，合并历史判断完成情况。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21)　完成与继续条件，缺前提题用关键词判对，图6多个模型接近零。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=22)　表9单次及集成比较，插干扰受益大于部分数字变体。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=23)　表10苹果反推案例，两个基线为零，组合方法列式求五。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=24)　表11分糖题显示基线遗漏单位转换，组合方法得62。

## 已采纳的英文证据

### A1　自变量　·　1

八种改题与提示法。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)　分页文本　本轮定位

> Different colors represent different perturbation types: N umerical Substitution; D igit Expansion; I integer-decimal-fraction Conversion; A dding Operation; R eversing Operation; P roblem Understanding; D istractor Insertion; C ritical Thinking.

### A2　因变量　·　1

准确率、降幅及双对率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　分页文本　本轮定位

> Additionally, we measure the percentage of accurately solved pairs (ASP), where the seed question x and its variation x′ are both correctly answered by a specific LLM.

### A3　控制变量　·　1

主评测温度统一，删条件保留余文。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14)　分页文本　本轮定位

> Critical Thinking refers to eliminating a condition from the original question that is crucial for solving it while keeping the rest of the content unchanged. The rewritten problem should no longer have a valid answer, as it lacks the constraint that was removed.

### A4　混淆变量　·　1

检查GPT-4对自出题优势。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4)　分页文本　本轮定位

> Given GPT-4’s involvement in the questionrewriting process, we further analyze the potential preference bias that may be introduced towards question variations. Table 3 shows that GPT-4 exhibits similar performance on question variations generated by itself and those that are corrected by humans, suggesting the minimal influence of inherent bias on the model’s performance.

### A5　调节变量　·　1

解答形式调节不同扰动的影响。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)　分页文本　本轮定位

> Program-based models (e.g. MAmmoTH-Coder-13B with a PDR of 11.80%) exhibit greater robustness in numerical variation than natural-language-based models (e.g. Abel-13B with a PDR of 14.03%). Whereas for non-numerical variations, e.g., distractor insertion, NL-based models are more stable, the PDR values of the two models are 23.2% and 16.1%.

### A7　操作性定义　·　1

稳健性用原题及变体双对和相对降幅操作化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　分页文本　原引保留

> Additionally, we measure the percentage of accurately solved pairs (ASP), where the seed question x and its variation x′ are both correctly answered by a specific LLM.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)　分页文本　原引保留

> By testing LLMs using each question and its eight variations, GSM-P LUS can facilitate the holistic evaluation of LLMs’ robustness in solving math word problems.

### A8　水平数与类型　·　1

五视角八类扰动定义齐。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=3)　分页文本　本轮定位

> Inspired by Polya’s principles, we design eight types of perturbations from five different perspectives to test the robustness of LLMs in math reasoning, as depicted in Table 2.

### A9　单一操作化的风险　·　1

准确、降幅、成对结果并列且指出未评链条。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9)　分页文本　原引保留

> • To assess robustness, we compare the answer accuracy of models on both GSM8K and GSM-P LUS, along with the utilization of two customized metrics.

### B1　不同实验单位间的条件比较　·　1

数学微调和底模按既有属性对照，报告准确率和相对下降的差别

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)　分页文本　本轮定位

> While the math fine-tuning models achieve better performance on both GSM8K and GSM-P LUS compared to their foundation models, the PDR of these SFT models is not significantly smaller than that of their foundation models.

### B2　同一实验单位的配对与重复测量　·　1

每个种子题与八种变体成对。每个模型跨原库和扰动库

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)　分页文本　本轮定位

> Based on the 1,319 test questions from GSM8K, we create eight variations for each question, the yielding GSM-P LUS comprises 10,552 question variations.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)　分页文本　本轮定位

> While the math fine-tuning models achieve better performance on both GSM8K and GSM-P LUS compared to their foundation models, the PDR of these SFT models is not significantly smaller than that of their foundation models.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　分页文本　本轮定位

> Table 4: Accuracy of current LLMs on GSM8K and GSM-P LUS.

### B3　混合设计　·　1

模型间有无数学微调，模型内原题与改题重复

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)　分页文本　本轮定位

> While the math fine-tuning models achieve better performance on both GSM8K and GSM-P LUS compared to their foundation models, the PDR of these SFT models is not significantly smaller than that of their foundation models.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　分页文本　本轮定位

> Table 4: Accuracy of current LLMs on GSM8K and GSM-P LUS.

### B4　因子设计　·　1

四法和题型在四模型上交叉，组合另测。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8)　分页文本　本轮定位

> Figure 4: The accuracy of LLMs across various question variations and GSM8K questions differs based on the prompting techniques used. Complexity-based CoT and LT M use 8 and 1 in-context examples, respectively.

### B5　主效应　·　1

各模型和提示法均给跨八种变体的总正确率。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)　分页文本　本轮定位

> Based on the 1,319 test questions from GSM8K, we create eight variations for each question, the yielding GSM-P LUS comprises 10,552 question variations.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=9)　分页文本　本轮定位

> Method GSM8K GSM-P LUS Num. Var Arith. Var. Crit. Thinking C OT LT M ‡ C OMP C OT + SC C OMP + SC 74.17 74.17 76.67 76.67 80.00 62.92 62.60 65.52 66.88 69.47 70.33 71.67 70.83 75.83 76.64 57.08 54.58 58.34 62.50 66.25 40.83 39.17 54.17 40.00 55.83 Table 5: Performance of GPT-3.5-Turbo with different prompting techniques. The C OT + SC method aggregates each answer by sampling 5 predictions.

### B6　交互作用　·　1

程序和自然语言解法相对降幅优势随条件反转。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)　分页文本　本轮定位

> Program-based models (e.g. MAmmoTH-Coder-13B with a PDR of 11.80%) exhibit greater robustness in numerical variation than natural-language-based models (e.g. Abel-13B with a PDR of 14.03%). Whereas for non-numerical variations, e.g., distractor insertion, NL-based models are more stable, the PDR values of the two models are 23.2% and 16.1%.

### C1　随机化　·　1

随机抽测试、复核及真人子集。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8)　分页文本　原引保留

> Then we randomly select a subset of 120 seed questions and 960 variations to evaluate the performance of different prompting methods when applied to these LLMs.

### C2　平衡　·　1

每原题每类一个变体，数目均衡。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=2)　分页文本　原引保留

> ability when the question lacks necessary statements. Based on the 1,319 test questions from GSM8K, we create eight variations for each question, the yielding GSM-P LUS comprises 10,552 question variations. By testing LLMs using each question and its eight variations, GSM-P LUS can facilitate the holistic evaluation of LLMs’ robustness in solving math word problems. We use GSM-P LUS to evaluate the robustness

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　分页文本　原引保留

> 5.1 Overall Results on GSM-P LUS We first evaluate whether LLMs achieve similar performance on GSM8K and GSM-P LUS. Results are shown in Table 4. We observe a substantial

### C3　恒定　·　1

定温及变体指定不变量。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14)　分页文本　本轮定位

> Critical Thinking refers to eliminating a condition from the original question that is crucial for solving it while keeping the rest of the content unchanged. The rewritten problem should no longer have a valid answer, as it lacks the constraint that was removed.

### C4　匹配　·　1

数值替换匹配数位并小改文本。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=3)　分页文本　原引保留

> subcategories of numerical variation below: • Numerical Substitution: replaces numerical data with another number that has the same number of digits, such as replacing “16” with “20”. • Digit Expansion: increases the number of digits in a number, such as replacing “16” with “1600”.

### E5　提示编制与评分线索的影响　·　1

统一质控说明、入门审查与反馈。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4)　分页文本　原引保留

> school level, or (v) generate incorrect answers. To ensure data quality, all question variations and answers produced by GPT-4 are further refined by human annotators through a rigorous process. Annotators are first required to annotate 24 variations as a qualifying exam to ensure the accuracy of their annotation. To further control annotation quality, the annotators are assigned workloads in batches, with each batch consisting of 50 seed questions. Prompt feedback is provided throughout the annotation process. Specifically, 10% of the variations were cross-annotated by at least 3 annotators with a high inter-annotation consistency rate of 90.02%, demonstrating the reliability of human revisions. Overall, human annotators revised 18.85%

### E6　天花板与地板效应　·　1

删必要条件后众多模型正确率近零，降幅近满。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=6)　分页文本　本轮定位

> Except for humans and closedsource models, the performance of other models notably deteriorates (nearly 100% as shown in Figure 6) when an essential statement is removed from the problems.

### F1　统计结论效度　·　1

Krippendorff α，未见成绩区间。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14)　分页文本　本轮定位

> The inter-annotator agreements (IAA) measured by Krippendorff’s α show a relatively reliable value of 0.567.

### F2　内部效度　·　1

自生成与人工修订对照核自出题偏差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=4)　分页文本　原引保留

> Given GPT-4’s involvement in the questionrewriting process, we further analyze the potential preference bias that may be introduced towards question variations. Table 3 shows that GPT-4 exhibits similar performance on question variations generated by itself and those that are corrected by humans, suggesting the minimal influence of inherent bias on the model’s performance. Despite successfully generating variations, GPT-4 can still

### F3　构念效度　·　1

多评一致和改题约束通过率。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14)　分页文本　原引保留

> The inter-annotator agreements (IAA) measured by Krippendorff’s α show a relatively reliable value of 0.567.

### F4　外部效度　·　1

跨基础及微调模型，限小学。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　分页文本　原引保留

> We consider closed-source foundation models, i.e., GPT-4 (OpenAI, 2023) and GPT-3.5Turbo (OpenAI, 2022), open-source foundation models, i.e., Mistral (Jiang et al., 2023), LLaMA2 (Touvron et al., 2023b), and CodeLlama (Roziere et al., 2023), as well as open-source SFT models specifically designed for math reasoning,

### G1　分析单位　·　1

每原题八对，按对错四类汇总。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　分页文本　本轮定位

> Additionally, we measure the percentage of accurately solved pairs (ASP), where the seed question x and its variation x′ are both correctly answered by a specific LLM.

### G5　研究者自由度　·　1

评员筛选，去掉缺信息题重算。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=15)　分页文本　本轮定位

> Table 8: Accuracy of current LLMs on GSM8K and GSM-P LUS, with (GSM-P LUS8 ) and without (GSM-P LUS7 ) “critical thinking” variation.

### J5　少样本示例选择与排列　·　1

基础模型8示例，部分提示1例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8)　分页文本　原引保留

> Complexity-based CoT Figure 4: The accuracy of LLMs across various question variations and GSM8K questions differs based on the prompting techniques used. Complexity-based CoT and LT M use 8 and 1 in-context examples, respectively.

### J6　提示敏感性　·　1

换句式保原解，实测稳定性。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=7)　分页文本　原引保留

> Problem understanding. Most LLMs show robust performances when answering rephrased questions by GPT-4, which is somewhat surprising as models are typically sensitive to question wording.

### J8　解码采样与随机波动　·　1

主测温度0，自洽分支5次采样。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　分页文本　原引保留

> The decoding temperature is set to 0 for deterministic predictions.

### J13　指令遵循　·　1

人工检查GPT-4是否按改题约束行动，表7分类型给通过率。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)　分页文本　本轮定位

> They then proceed to verify the correctness and format of GPT-4’s answers.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14)　分页文本　本轮定位

> Table 7 presents the percentages of questions generated by GPT-4 that satisfy all criteria.

### J14　结构化输出与格式约束　·　1

####值、步骤格式和答案短语触发停止。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=13)　分页文本　本轮定位

> Use the format #### [value] to highlight your answer.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21)　分页文本　本轮定位

> However, if the responses include the phrase “So the answer is”, C OMP terminates the iteration and arrives at the final answer.

### J16　模型作为被试的范式定位　·　1

真人抽题对照数学推理稳健性。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=14)　分页文本　原引保留

> C.1 Human Performance Distractor Insertion 88.25 Critical Thinking 87.77 We randomly selected 50 seed questions from GSM8K and combined them with their corresponding variations from GSM-P LUS to create a subset of 450 questions. This suggests that the randomly selected subset is close to the distribution of the whole test set. We utilized the Tencent crowdsource platform1 for selecting three qualified human annotators to

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=5)　分页文本　原引保留

> Human - - NL Rationale 96.77 98.75 PDR (%) ↓ -2.05 ASP (%) ↑ 93.25 73.62 85.58 61.19 8.23 16.88 81.54 51.36

### J19　评估可复现性与版本依赖　·　1

LLaMA-2-70B等可定位，商用快照不足。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=8)　分页文本　原引保留

> their eight variations from GSM-P LUS. Which prompts are more robust? We select four representative LLMs: GPT-4 and GPT-3.5Turbo as the highest-performing instruction-tuned models, LLaMA-2-70B as the best open-source general model, and MAmmoTH-70B as an SFTmodel fine-tuned on LLaMA-2-70B. Then we randomly select a subset of 120 seed questions and 960 variations to evaluate the performance of different

### J20　多轮对话中的一致性变化　·　1

前轮计算与子目标合并入下一轮，自检完成状态决定继续。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=20)　分页文本　本轮定位

> Once each thought is completed, we merge the subgoals and calculations of the current thought and previous thoughts (P ROMPT 4). Then we query the LLM to determine if we have achieved the desired answer for the question.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_062.pdf#page=21)　分页文本　本轮定位

> If the model’s selfverification process yields a response of “No”, C OMP proceeds with subgoal generation for the subsequent thoughts (Prompt C.11). However, if the responses include the phrase “So the answer is”, C OMP terminates the iteration and arrives at the final answer.

