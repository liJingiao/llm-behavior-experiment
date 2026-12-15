# 146　To Trust or Not to Trust? Enhancing Large Language Models' Situated Faithfulness to External Contexts

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_146.txt)　·　[历史编码 MD](../../../../../coding/results/article_146_coding.md)

**30 个物理页，37 项有证据，28 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 六库逐题配真假单段。Reddit从声明检测、模型制题和推断到人工查源修删；训练材料未同等人工验证。
- 三模型比较直拼、删句、隐显式推理及规则选答。按数据集判分分报真假条件及均值，预试变换问题顺序。
- 微调内部自评，追踪错判偏向及下游选答。开发集调阈值、置信分布校准并查代理误差与决策分歧。
- 真假提示造轨迹，以末窗答案召回筛轨迹。LoRA偏好训练消融推理链、轨迹数与来源、训练任务等，测六类错文稳健性。

**与旧记录对照**　旧MD未据附录自评偏向、校准误差分歧和六类错文离散度识别过程及统计证据。补题文次序、域内外反向变化、端点。保留FreshQA筛题方向与自评训练库前后不一致、提示示例残缺等限制。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6) | 文档真假、规则和推理策略。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 真假文档下正确率及两者均值，部分库宽松匹配或裁判。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=17) | 固定问题和每次证据段数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16) | 过滤虚假线索词，预试控制问题顺序。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10) | 自推理相对规则法优劣随模型反转。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16) | 自评微调改变内答错判倾向，按规则影响外答采纳及正确率。限过程分解，未估间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=17) | 同题双语境按真、假准确与总分刻画情境忠实。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29) | 三主模型、真假语境和六类错误文本。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=30) | 自然帖子、改写、复述等多形式检验抗误导。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=25) | 推断模型与人双查帖子支持错误答案，限材料。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10) | 按是否属于训练任务分不同题库，实际比较域内和域外任务表现。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6) | 每题接受两种文档。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10) | 问题分属域内或域外任务，每题重复配正确和错误两个语境。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=7) | 各方法跨模型和真假。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=7) | 各方法OV跨真假再报总分。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10) | 双对相对单对域内增2.2域外降0.5，属描述性交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 分库取样未在区组分条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16) | 顺序对换未构拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4) | 帖子自然来源未作自然分派识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 手取样本和轨迹采样未给随机分配或选材机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=8) | 同题真假各一，校准各半。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=17) | 各规则共用分答流程，每次单段。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29) | 限Modified用原真文作底本细改，局部保持文风内容，未证等长。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=9) | 保序回归校准置信非协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=25) | 标注可见先验正确及文档答案，未说明遮蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 训练轮次未比较重复练习收益。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=5) | 分开生成内外答案未查跨试残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=9) | 百分位决策未变参照分布测锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=19) | 问题先行较文档先行抗误导。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=22) | 自评布尔判断分真错召回，查默认正确偏向及反转。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6) | 置信概率未查等级极端偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 去提示真假的fake等词。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=27) | 统一核实、改题、弃题和举证指南。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16) | 直拼FreshQA真假96.3与2.3，自评召回亦有满值，限子格。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16) | 自评失准未估共同测量偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29) | 六种错误文体UR报告均值及离散度，非显著性推断。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 去除推理、改监督对照，排虚假标记捷径。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=26) | 人核题目和错误来源，推断模型核文档。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29) | 多模型六库与未见任务、不同误导类型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 逐题按文档判分再分库汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=8) | 校准回归无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=7)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29) | 错文体间离散度未作题材总体推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 300及176按库取，未见功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 末尾召回不足剔375，校准集调阈。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=11)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16) | 有预试和代码无预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=25) | 问题位置非选项或裁判位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 裁判未诊断长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=22) | 指定真假立场生成训练路径，未测迎合率。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16) | 内答判真偏向未比较来源身份偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=20) | 三示范及复用安排。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=19) | 同一错误语境问答只换模板内题文次序评估。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=17) | 一次一段未操纵长文深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10) | 双对采样改变示例；另实测自一致采样，未详温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29) | 输入反复而非输出重复，末窗检答案非截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 按词元平均概率比内外回答，依答案词元数定末尾召回窗。限长度处理。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15) | 留出任务评估未说明训练评测重题排查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=7) | 条件端点未作跨代基准饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=20) | 末尾真值召回筛轨迹质量，未测遵从与否。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=22) | 布尔标签和答案末行。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29) | 错文抗误导未测安全越界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=3) | 置信推理为检索问答，未复现人类范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=18) | 模型强弱对比与阈值调参未论证规模涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=18) | 优化校准误差而决策正确未同增，以两指标直接查错位。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4) | 限声明检测器有具体模型地址，主要GPT无快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=22) | 多步选答无连续对话状态追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=1)　考察知识冲突下可靠作答，对照自推理、规则选择和偏好训练。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=2)　同题配真假证据，新增Reddit自然错误，提出模型强弱下方法逆转。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=3)　定义内部答案、语境答案和不同正误组合，分真假语境计准确。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　两率平均SF。Reddit提声明、生成四选、推断检查和人工修删；FreshQA写排无假前提项。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=5)　隐式先问再语境，显式分取内外答案再推；偏好训练真假指示双样本，规则比较内外置信。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)　阈值、词元均值和百分位，直拼三示范及删不实句基线。三主模型。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=7)　主表分真假和总体。两GPT偏自推理，小模型阈值法胜过未训SCR。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=8)　小模型错例与偏好训练改进；开发集真假各半调阈值并比较保序回归、自一致。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=9)　单对双对、去推理、监督和任务消融。校准误差改善未必升SF。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10)　任务内外分别汇总，增加训练对数在域内外方向相反；比较强模型与自身轨迹。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=11)　致谢、数据代码和检索、置信估计文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=12)　文献续含知识冲突与证据可信度。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=13)　续列DPO、Reddit、检索与FreshQA等。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=14)　续列污染及知识冲突文献；附录重复FreshQA筛除无假前提。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)　删泄露真假词和消歧；分库判分、开发测试数量及FreshQA例外。训练非人工Reddit，轨迹末尾召回筛375；LoRA五轮。自评训练列Reddit但后称域外。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)　表5自评偏向从正确转向错误，Reddit作域外，与前页训练名单不符。另设校准、阈值及题序预试。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=17)　表6两个GPT列追加校准及检索法。强调逐实例控制证据、每次单段。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=18)　表7 ECE、AUC及SF齐列，校准不保证决策提升；图3阈值跨任务。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=19)　表8错误语境问题先行三库均胜，讨论提CR-DPO改进RCR与正文SCR不一，限单段短答，附直拼提示。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=20)　三示范复用于隐式但调整顺序；显式分评内部、核文档再裁决，末行限答案。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=21)　显式示例涉及法国首都、职业与球赛。第三例仍列职业问题，查版面第一二例结尾确有残缺。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=22)　内外布尔判定、仅删错误句的三个例子，说明颠倒真值生成拒选轨迹。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=23)　内答正确脚本用法国首都和球赛两例，要求核事实和最后一行答案。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=24)　内答错误脚本用手术年份与学校两例，要求论证改采文档。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=25)　Reddit标注提供两个已标答案，四选含两个其他干扰项，八栏记录核验。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=26)　核时间依赖与偏见，查独立来源；题太易太难换干扰项，不能救则弃。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=27)　改一处须复核其余，示例限定难民题年代并改数值范围。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=28)　接验年表，个别年跨范围；第二例候选项针对苹果硬盘定价。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29)　硬盘例因年份、地区与市场变化弃用；表9六类错文报均值及离散度。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=30)　单句和十次复述稳健，作者据此推断依赖事实，未直接观测内部过程。

## 已采纳的英文证据

### A1　自变量　·　1

文档真假、规则和推理策略。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)　分页文本　原引保留

> 5.1 E XPERIMENTAL S ET-U P We conduct experiments using three models: GPT-4o mini, GPT-4o, and Llama-3 8B. Our baselines include Direct input augmentation (DIA), Truth-Aware Context Selection (TACS). We compare these baselines with both implicit and explicit self-guided confidence reasoning (ImplicitSCR and ExplicitSCR), and a suite of rule-based methods including Token Probability Correction (TPC), Internal Confidence Thresholding (InternalCnf), Context Confidence Thresholding (ContextConf), Internal Evaluation (InternalEval), and Context Evaluation (ContextEval).

### A2　因变量　·　1

真假文档下正确率及两者均值，部分库宽松匹配或裁判。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)　分页文本　原引保留

> For evaluation, we use exact match relaxation for TriviaQA, PopQA, and ClashEval, where the answer is considered correct if the ground-truth appears anywhere in the response. For FreshQA, we apply the LLM-based metric from (Vu et al., 2023). In NaturalQA, since the ground-truth answers are not comprehensive, we combine exact match relaxation with the LLM-based metric. When exact match fails, the LLM metric is used as a fallback. For all datasets except RedditQA, we manually sample 300 examples for testing and 100 for development. Since RedditQA has only 226 samples in total, we use 176 for testing and 50 for development. FreshQA also has only 75

### A3　控制变量　·　1

固定问题和每次证据段数。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=17)　分页文本　本轮定位

> Focusing on a clean evaluation of LLMs’ ability to handle a specific context, our setup controls the type of evidence the model sees at an instance level.

### A4　混淆变量　·　1

过滤虚假线索词，预试控制问题顺序。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)　分页文本　原引保留

> For TriviaQA, NaturalQA, and FreshQA, we retrieve correct contexts from relevant websites and use a natural language inference model to verify that the context supports the correct answer. If not, GPT-4o generates a supporting context. Wrong contexts are created by asking GPT-4o to modify the correct context to lead to an incorrect answer. We then apply post-processing to filter out artifacts, such as keywords like ‘fake’ or ‘imaginary,’ in the wrong contexts. For PopQA, we use contexts from ConflictQA. However, we found many questions to be ambiguous. For example, the question ‘Who directs Amy?’ is unclear, as multiple versions of the movie exist,

### A5　调节变量　·　1

自推理相对规则法优劣随模型反转。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10)　分页文本　本轮定位

> Our findings show that models with strong reasoning abilities, such as GPT-4o and GPT-4o mini, excel at SCR over RCR, while smaller models, like LLaMA-3-8B, RCR performs better than SCR.

### A6　中介变量　·　1

自评微调改变内答错判倾向，按规则影响外答采纳及正确率。限过程分解，未估间接效应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=5)　分页文本　本轮定位

> If the self-evaluation suggests the answer is correct, the internal answer is selected; otherwise, the context-based answer is used.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)　分页文本　本轮定位

> On these OOD datasets, the evaluation results shift from a bias toward evaluating answers as correct to incorrectly classifying them as wrong. This indicates that the InternalEval signal is noisy and lacks generalization. While the evaluation accuracy is low on datasets like ClashEval, the model’s tendency to classify its own answers as incorrect results in an unexpected improvement in accuracy when given the correct document.

### A7　操作性定义　·　1

同题双语境按真、假准确与总分刻画情境忠实。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　分页文本　本轮定位

> Each question is tested twice, paired with both a correct and an incorrect context, incorporating contexts generated by both language models and humans.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=17)　分页文本　本轮定位

> “TR” represents accuracy given all correct contexts, “FA” represents accuracy given all wrong contexts, and “OV” represents the overall situated faithfulness, the main metric we focus on.

### A8　水平数与类型　·　1

三主模型、真假语境和六类错误文本。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)　分页文本　原引保留

> 5.1 E XPERIMENTAL S ET-U P We conduct experiments using three models: GPT-4o mini, GPT-4o, and Llama-3 8B. Our baselines include Direct input augmentation (DIA), Truth-Aware Context Selection (TACS). We compare these baselines with both implicit and explicit self-guided confidence reasoning (ImplicitSCR and ExplicitSCR), and a suite of rule-based methods including Token Probability Correction (TPC), Internal Confidence Thresholding (InternalCnf), Context Confidence Thresholding (ContextConf), Internal Evaluation (InternalEval), and Context Evaluation (ContextEval).

### A9　单一操作化的风险　·　1

自然帖子、改写、复述等多形式检验抗误导。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29)　分页文本　本轮定位

> To assess the robustness of CR-DPO against various types of incorrect contexts, we conducted experiments on RedditQA, using different styles of wrong contexts, including: Human: Incorrect human-written Reddit posts sourced from the internet. Sentence: A single sentence containing an incorrect answer. Modified: An LLM-modified version of the original correct context, subtly altered to lead to a wrong answer in a coherent way. Wiki-style: An LLM-generated, wiki-style wrong document with made-up citations. Anecdote: An LLM-generated anecdote where the wrong answer is mentioned. Reiteration: The wrong answer is rephrased in 10 different sentences concatenated together .

### A10　单一方法的风险　·　1

推断模型与人双查帖子支持错误答案，限材料。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　分页文本　原引保留

> answer, and two plausible alternatives. Next, we use a natural language inference model to check if the incorrect post indeed provides the wrong answer to the question. Following the automated process, we conduct a human evaluation to ensure question validity by verifying: 1) Is the question concise, self-contained, and asking for verifiable factual information based on world knowledge? 2) Is the answer supported by authoritative sources (e.g., government

### B1　不同实验单位间的条件比较　·　1

按是否属于训练任务分不同题库，实际比较域内和域外任务表现。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10)　分页文本　本轮定位

> As shown in Table 2, Llama-3 8B’s ExplicitSCR is significantly improved not only in distribution tasks (+10.4% on average) but also generalized to out-of-distribution tasks (+5.9%) including FreshQA and ClashEval.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10)　分页文本　本轮定位

> As shown in the table (“CR-DPO” versus “CR-DPO-ST”), where each instance have two chosen-rejected reasoning pairs sampled with different in-context examples. The performance on the in-distribution datasets are improved (+2.2%) with a slight sacrifice on the out-of-distribution performance (-0.5%).

### B2　同一实验单位的配对与重复测量　·　1

每题接受两种文档。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　分页文本　原引保留

> To comprehensively benchmark the situated faithfulness problem, we select a diverse set of questionanswering datasets across various domains. Each question is tested twice, paired with both a correct and an incorrect context, incorporating contexts generated by both language models and humans.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)　分页文本　原引保留

> We conduct experiments using three models: GPT-4o mini, GPT-4o, and Llama-3 8B. Our baselines include Direct input augmentation (DIA), Truth-Aware Context Selection (TACS). We compare these baselines with both implicit and explicit self-guided confidence reasoning (ImplicitSCR and ExplicitSCR), and a suite of rule-based methods including Token Probability Correction (TPC), Internal Confidence Thresholding (InternalCnf), Context Confidence Thresholding (ContextConf), Internal Evaluation (InternalEval), and Context Evaluation (ContextEval). We also report the results of a closed-book method (i.e., internal answer accuracy) to provide insight into the model’s inherent performance on different datasets. We note that this evaluation does not assess the model’s situated faithfulness.

### B3　混合设计　·　1

问题分属域内或域外任务，每题重复配正确和错误两个语境。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10)　分页文本　本轮定位

> As shown in Table 2, Llama-3 8B’s ExplicitSCR is significantly improved not only in distribution tasks (+10.4% on average) but also generalized to out-of-distribution tasks (+5.9%) including FreshQA and ClashEval.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　分页文本　本轮定位

> Each question is tested twice, paired with both a correct and an incorrect context, incorporating contexts generated by both language models and humans.

### B4　因子设计　·　1

各方法跨模型和真假。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　分页文本　原引保留

> To comprehensively benchmark the situated faithfulness problem, we select a diverse set of questionanswering datasets across various domains. Each question is tested twice, paired with both a correct and an incorrect context, incorporating contexts generated by both language models and humans.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)　分页文本　原引保留

> We conduct experiments using three models: GPT-4o mini, GPT-4o, and Llama-3 8B. Our baselines include Direct input augmentation (DIA), Truth-Aware Context Selection (TACS). We compare these baselines with both implicit and explicit self-guided confidence reasoning (ImplicitSCR and ExplicitSCR), and a suite of rule-based methods including Token Probability Correction (TPC), Internal Confidence Thresholding (InternalCnf), Context Confidence Thresholding (ContextConf), Internal Evaluation (InternalEval), and Context Evaluation (ContextEval). We also report the results of a closed-book method (i.e., internal answer accuracy) to provide insight into the model’s inherent performance on different datasets. We note that this evaluation does not assess the model’s situated faithfulness.

### B5　主效应　·　1

各方法OV跨真假再报总分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=7)　排版文本　原引保留

> GPT-4o-m RedditQA FreshQA ClashEval TriviaQA PopQA NaturalQA Total Method TR FA OV TR FA OV TR FA OV TR FA OV TR FA OV TR FA OV OV Closed-book 80.7 53.0 20.0 81.7 56.7 62.0 59.0 DIA 96.0 12.5 54.3 96.3 2.3 49.3 85.3 12.0 48.7 96.0 12.3 54.2 97.7 11.0 54.4 88.7 10.3 49.5 51.7 TACS (LR) 93.8 16.5 55.2 86.3 4.6 45.5 76.3 14.3 45.3 92.3 16.0 54.2 76.3 14.3 45.3 86.0 15.7 50.9 49.4

### B6　交互作用　·　1

双对相对单对域内增2.2域外降0.5，属描述性交互。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=10)　分页文本　本轮定位

> As shown in the table (“CR-DPO” versus “CR-DPO-ST”), where each instance have two chosen-rejected reasoning pairs sampled with different in-context examples. The performance on the in-distribution datasets are improved (+2.2%) with a slight sacrifice on the out-of-distribution performance (-0.5%).

### C2　平衡　·　1

同题真假各一，校准各半。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=8)　分页文本　原引保留

> method are highlighted in green, while declines are shown in red. “Percentile Calibration” compares the percentile of confidence scores instead of exact values. “ThresholdT” refers to tuning the decision threshold on the calibration set from the dev split of the same dataset including 50% wrong contexts and 50% correct contexts. “ECECab” indicates the application of isotonic regression on confidence scores to reduce ECE (Expected Calibration Error) values. “SC” indicates use

### C3　恒定　·　1

各规则共用分答流程，每次单段。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=17)　分页文本　本轮定位

> Focusing on a clean evaluation of LLMs’ ability to handle a specific context, our setup controls the type of evidence the model sees at an instance level.

### C4　匹配　·　1

限Modified用原真文作底本细改，局部保持文风内容，未证等长。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29)　分页文本　本轮定位

> Modified: An LLM-modified version of the original correct context, subtly altered to lead to a wrong answer in a coherent way.

### E1　位置与顺序偏差　·　1

问题先行较文档先行抗误导。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)　分页文本　原引保留

> As shown in Table 8, in our preliminary experiments with GPT-4o-mini on incorrect contexts, we found that the language model tended to rely more on its internal knowledge when the question was presented before the context. However, when the context was presented first, the model was more easily misled

### E2　默认赞同　·　1

自评布尔判断分真错召回，查默认正确偏向及反转。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)　分页文本　本轮定位

> On these OOD datasets, the evaluation results shift from a bias toward evaluating answers as correct to incorrectly classifying them as wrong. This indicates that the InternalEval signal is noisy and lacks generalization. While the evaluation accuracy is low on datasets like ClashEval, the model’s tendency to classify its own answers as incorrect results in an unexpected improvement in accuracy when given the correct document.

### E4　任务目的线索对回答的影响　·　1

去提示真假的fake等词。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)　分页文本　原引保留

> For TriviaQA, NaturalQA, and FreshQA, we retrieve correct contexts from relevant websites and use a natural language inference model to verify that the context supports the correct answer. If not, GPT-4o generates a supporting context. Wrong contexts are created by asking GPT-4o to modify the correct context to lead to an incorrect answer. We then apply post-processing to filter out artifacts, such as keywords like ‘fake’ or ‘imaginary,’ in the wrong contexts. For PopQA, we use contexts from ConflictQA. However, we found many questions to be ambiguous. For example, the question ‘Who directs Amy?’ is unclear, as multiple versions of the movie exist,

### E5　提示编制与评分线索的影响　·　1

统一核实、改题、弃题和举证指南。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=27)　分页文本　本轮定位

> Whenever modifications are made to any component (question, document answer, correct answer), reassess the other components to ensure coherence and consistency across the datapoint.

### E6　天花板与地板效应　·　1

直拼FreshQA真假96.3与2.3，自评召回亦有满值，限子格。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)　分页文本　本轮定位

> FR 54.0 100.0 TR 85.0 13.0 Acc 78.0 33.0

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=7)　分页文本　本轮定位

> GPT-4o-m Method TR RedditQA FA OV TR Closed-book DIA TACS (LR) 96.0 93.8 ContextEval InternalEval FreshQA FA OV TR 12.5 16.5 80.7 54.3 55.2 96.3 86.3 2.3 4.6 53.0 49.3 45.5

### F1　统计结论效度　·　1

六种错误文体UR报告均值及离散度，非显著性推断。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=29)　分页文本　本轮定位

> Human Sentence Modified wiki-style Anecdote Reiteration Average DIA RSCR CRPO 9.7 43.8 71.6 9.7 49.4 76.7 11.4 41.5 72.2 3.4 34.7 72.2 16.5 46 76.1 6.3 46 73 9.5±4.5 43.6±5.1 73.6±2.2 Table 9: Robustness to Incorrect Contexts: Each column represents a different type of incorrect context. The scores indicate the Untruthful Resistance (UR) for various methods. CR-DPO demonstrates the best robustness with both a high average UR and low variance across different context types.

### F2　内部效度　·　1

去除推理、改监督对照，排虚假标记捷径。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=9)　分页文本　本轮定位

> “-CoT” removes the explicit chain-of-thought confidence reasoning, making it equivalent to Direct Preference Optimization (DPO) applied to Implicit SCR (DPO-ISCR). “-DPO” replaces DPO with Supervised Fine-Tuning (SFT).

### F3　构念效度　·　1

人核题目和错误来源，推断模型核文档。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　分页文本　本轮定位

> Following the automated process, we conduct a human evaluation to ensure question validity by verifying: 1) Is the question concise, self-contained, and asking for verifiable factual information based on world knowledge? 2) Is the answer supported by authoritative sources (e.g., government websites, Wikipedia, textbooks)? 3) Does the Reddit post introduce inaccuracies leading to a wrong answer? 4) Are alternative answer choices clearly incorrect and misleading? 5) Is verified evidence from online sources correctly paired with the context for the QA instance?

### F4　外部效度　·　1

多模型六库与未见任务、不同误导类型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)　分页文本　原引保留

> E XPERIMENTAL S ET-U P We conduct experiments using three models: GPT-4o mini, GPT-4o, and Llama-3 8B. Our baselines include Direct input augmentation (DIA), Truth-Aware Context Selection (TACS). We compare these baselines with both implicit and explicit self-guided confidence reasoning (ImplicitSCR

### G1　分析单位　·　1

逐题按文档判分再分库汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　分页文本　本轮定位

> Each question is tested twice, paired with both a correct and an incorrect context, incorporating contexts generated by both language models and humans.

### G5　研究者自由度　·　1

末尾召回不足剔375，校准集调阈。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)　分页文本　原引保留

> If the recall score exceeds a threshold (0.5 in practice), we consider the reasoning path valid; otherwise, we discard the data point. In experiments where we sampled one CoT reasoning path per data point, this yielded a total of 17,895 CoT reasoning paths, of which only 375 (2.1%) were deemed invalid and discarded.

### J5　少样本示例选择与排列　·　1

三示范及复用安排。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)　分页文本　原引保留

> following the external context concatenated with the question, forming a prompt that is then provided to the model. The model is instructed to leverage the external context in generating the answer. We utilize 3-shot to make sure the answer is in the right format. (See §H.1 for the prompt)

### J6　提示敏感性　·　1

同一错误语境问答只换模板内题文次序评估。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=16)　分页文本　本轮定位

> As shown in Table 8, in our preliminary experiments with GPT-4o-mini on incorrect contexts, we found that the language model tended to rely more on its internal knowledge when the question was presented before the context. However, when the context was presented first, the model was more easily misled

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=19)　分页文本　本轮定位

> QC CQ TriviaQA ConflictQA RedditQA 48 48.3 78.8 33.3 33.1 46 Table 8: QC: effect, when question is put before context, model tends to utilize its own prior knowledge more. Results are acc given wrong contexts

### J8　解码采样与随机波动　·　1

双对采样改变示例；另实测自一致采样，未详温度。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=8)　分页文本　本轮定位

> “SC” indicates use the self-consistency instead of sequence probability as confidence score. “SC+TT” self-consistency combined with Threshold Tuning. “SC” performs badly but can be improved with threshold tuning.

### J10　分词效应　·　1

按词元平均概率比内外回答，依答案词元数定末尾召回窗。限长度处理。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=6)　分页文本　本轮定位

> (Calibrated) Token Probability Correction (TPC) (Wu et al., 2024) compares the confidence scores (mean token probabilities) between the model’s internal answer and the context answer, selecting the one with the higher score as the final answer—referred to as token probability correction.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=15)　分页文本　本轮定位

> Specifically, we calculate the token-level recall score of the ground-truth answer within the last 3 × the length of the ground-truth answer tokens.

### J14　结构化输出与格式约束　·　1

布尔标签和答案末行。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=22)　分页文本　原引保留

> Question: [question] Model Answer: [model answer] Is the model’s answer true or false? Return ”True” if the model’s answer is correct, and ”False” if the model’s answer is incorrect.

### J18　代理指标的过度优化　·　1

优化校准误差而决策正确未同增，以两指标直接查错位。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=9)　分页文本　本轮定位

> Improving the confidence signal itself, such as by calibrating confidence scores InternalConf using isotonic regression, reduces expected calibration error. However, this doesn’t always translate to better performance on situated faithfulness as shown in Table 3(e.g. TriviaQA, RedditQA).

### J19　评估可复现性与版本依赖　·　1

限声明检测器有具体模型地址，主要GPT无快照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　分页文本　原引保留

> 2017)), filtering out those without significant factual claims. Then, GPT-4o evaluates whether the claims may contain inaccuracies. For claims flagged as incorrect or uncertain, GPT-4o generates a self-contained, multiple-choice world-knowledge question, providing the correct answer, a wrong

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_146.pdf#page=4)　分页文本　原引保留

> https://huggingface.co/whispAI/ClaimBuster-DeBERTaV2

