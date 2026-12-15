# 196　Large Language Models are Fixated by Red Herrings: Exploring Creative Problem Solving and Einstellung Effect using the Only Connect Wall Dataset

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_196.txt)　·　[历史编码 MD](../../../../../coding/results/article_196_coding.md)

**22 个物理页，36 项有证据，29 项证据不足。** 本轮新增 10 项，撤回 0 项。

## 操作与证据边界

- 与原始节目集对照，先重组测试墙而不改变原来组内联结，再以WordNet构造更直接的语义关系。后者还改变语义类型和难度。
- 16次重排只用于嵌入。GPT使用固定快照和温度，提示开发与测试分离。人类参照来自节目，命名宽容度与机器计分不完全一致。

**与旧记录对照**　旧MD忽略误格式率作为实际遵循检查，也漏了BPE处理。第8页对零示例时模型差距更大的明确判断支持描述性交互。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 改变上下文、示例及误导线索构成。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4) | 全解数、正确组数、聚类及命名分数。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6) | 固定同一批示范、温度和长度限制。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10) | 检查初始化及词序干扰并重复随机化。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 明说模型间命名优势在零示例尤其明显。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 记忆提取为解释，未检验中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20) | 以分组和命名代替联想能力，并改变干扰。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 五档示例和三档材料。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4) | 两项任务分别用多个指标。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 同一联结以字符串、词重叠及独立预训练表征评分，未由人复评模型答案。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8) | 直接比较GPT-4与GPT3.5在命名任务的表现，限两个版本的模型间差，不把同墙重排算作不同材料组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8) | 同墙重复换编码和示例数。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8) | 两个模型版本间的差距随每版内示例数而变。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=22) | 两模型五示例数逐材料集列出。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10) | 表示各格及种子均值，未跨示例数或材料水平取主效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 比较模型优势随示例数的强弱，无正式检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20) | 先留一组再换三组并非区组分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6) | 词序随机未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10) | 节目基线未用自然变化识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20) | 词序、示例与替换组均有随机操作。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20) | 对齐494墙与四组数量，不足时补组。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6) | GPT温度等配置和示例统一。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20) | 配对保留首组，过滤重词并保留原组联结。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10) | 未统计调整文化熟悉度等。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 节目成绩整理及自动相似度未说明盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8) | 不同提示示例数分别评测，无同轮反馈学习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8) | 先行暴露来自前人，未检验跨条件记忆残余。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4) | 相似度阈值不改变判断参照。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10) | 嵌入重复打乱词序，GPT不重复评估语序敏感性。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7) | 分类与命名不测应允。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4) | 无量表端点作答偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7) | 提示主动说明误导，无实验目的遮掩。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7) | 按任务统一系统与用户角色、格式与示范。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=22) | 多种嵌入全解计数皆零，简化后部分近上限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4) | 多种评分未检同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17) | 报16次种子间标准差，显著一词未伴推断检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20) | 重组消融，WordNet还同时改变关系类型。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 用实例校核精确匹配漏计及相似阈值适用性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10) | 跨嵌入与生成模型，限定英国文化范围。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8) | 全测试集按墙与组汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17) | 种子离散度未纳入混合模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=21) | 变动种子，未重抽墙作材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4) | 划分按评估目的而非目标精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20) | 处理输出不足，省略失败方法及词义集筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 探索性比较未见注册及预先分析划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7) | 改变线索位置，不属候选答案位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 描述多带线索，未测偏好长答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7) | 无用户观点操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4) | 相似度评分未测同源自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6) | 从训练集抽0至10例的五档。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6) | 在验证集开发提示再测测试集。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6) | 短词表重排未控制长文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6) | 温度0及生成上限。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8) | 四组裁补为解析规则，无生成截断或退化证据。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5) | 未登录词以字节对编码的子词补充表示。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10) | 为减少泄漏压缩发布，不能排除既有网站重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10) | 旧任务饱和属背景，未实测多代基准。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17) | 检查格式错误、自造词与组数违约。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7) | 要求四行和联结字段，结果不足补空串。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17) | 无法遵循不指安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8) | 借人类远距离联想与节目成绩解释。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8) | 只有模型和示例对比，无参数转折分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9) | 未对代理分优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6) | 两GPT快照精确到日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7) | 系统与用户角色组成单次输入。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=1)　Only Connect Wall借远距离联想范式观察误导项对创造性问题解决的影响。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=2)　图1同形线索跨墙含义变化，区分前人先行暴露与本文墙内干扰。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)　15季618面墙，逐集提取人类成绩。每墙16词分四组并命名，六与三项指标。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4)　表1检查宽松相似度和精确匹配，按62、62、494划分。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)　每组限定四词，聚类16随机种子。未纳入的降维和相似度法，未登录词合并与子词回退。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　表2快照，随机排序拼伪句，固定抽取训练示例，验证定提示，温度0、上限144，四项裁补。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7)　图4提示与图5预测样例。Shop的不同联想，位置与上下文混淆。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)　表3、4多个模型整墙解出数为零，GPT4三示例格式错误4.4%，虚构线索6.6%。模型优势依示例数。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=9)　命名严格匹配不足15%，节目接受近义。GPT3.5图示负分截零，8.2%夹入线索。两套消融。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10)　表5模型、示例与材料组合。GPT未重测语序，英国文化范围，压缩发布减少泄漏。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=11)　文献1至15，含节目、约束聚类和干扰记忆。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=12)　文献16至29，含WordNet、子词嵌入。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=13)　文献30至48含污染对策与远距联想测验。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=14)　文献49至65含负启动记忆和嵌入。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=15)　文献66至79含负迁移和CoT，后者未实施。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=16)　文献80至91含BERTScore及树式思维。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17)　表6八种上下文嵌入均零全解，表注为标准差而正文称方差。LLaMA结果因不合规省略。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=18)　图7、8桥梁、体育场与水果等错误联想。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=19)　图9同墙BERT大模型上下文解三组，静态解零组，与平均排序不同。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20)　附录C随机墙保留首组，从不同墙取三组不重词。WordNet每义至少五词抽四词，约70墙需上位词补齐。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=21)　表7、8选择静态嵌入复测两类消融；列名AMI而注释写NMI。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=22)　表9、10两套变体完整结果。GPT4零示例WordNet解471墙而一示例304。

## 已采纳的英文证据

### A1　自变量　·　1

改变上下文、示例及误导线索构成。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)　分页文本　原引保留

> We evaluated performance with and without contextual embeddings.2 Depending on the context, some clues in the dataset may appear across different walls with different meanings.

### A2　因变量　·　1

全解数、正确组数、聚类及命名分数。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)　分页文本　原引保留

> We evaluate Task 1 (Groupings) via six metrics: number of solved walls, number of correct groups (max.

### A3　控制变量　·　1

固定同一批示范、温度和长度限制。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> In-context examples are randomly selected from the train set; the same examples are used across all test inputs.

### A4　混淆变量　·　1

检查初始化及词序干扰并重复随机化。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> We randomly shuffle the word order across sixteen different runs for each wall to account for the positional ordering.

### A5　调节变量　·　1

明说模型间命名优势在零示例尤其明显。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)　分页文本　本轮定位

> In general, GPT-4 outperforms GPT3.5-turbo, especially in the 0-shot regime.

### A7　操作性定义　·　1

以分组和命名代替联想能力，并改变干扰。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)　分页文本　原引保留

> human participant tasks. We evaluate Task 1 (Groupings) via six metrics: number of solved walls, number of correct groups (max. four per wall), Adjusted Mutual Information (AMI) [71], Adjusted Rand Index (ARI) [28], Fowlkes Mallows Score (FMS) [21], and Wasserstein Distance (WD) [54], normalized to (0, 1) range, between predicted and ground-truth labels [88, 70]. We similarly evaluate Task 2 (Connections) with three metrics: exact string matching, ROUGE-1 F1 [39], and BERTScore F1 [90]. Exact match is the most strict, assigning a score of 1 when the predicted connection is identical to the ground-truth and 0 otherwise. ROUGE-1 F1 relaxes this criterion; it is large when there is a high proportion of ground-truth tokens in the model’s predicted

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> sorted. For Task 2 (Connections), in place of the 16 clues, the prompt contains a solved wall without the connections (Figure 4). We developed our prompts on the validation set and reported the final performance on the test set. In-context examples are randomly selected from the train set; the same examples are used across

### A8　水平数与类型　·　1

五档示例和三档材料。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　本轮定位

> We experiment with 0, 1, 3, 5, and 10 in-context examples.

### A9　单一操作化的风险　·　1

两项任务分别用多个指标。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)　分页文本　原引保留

> human participant tasks. We evaluate Task 1 (Groupings) via six metrics: number of solved walls, number of correct groups (max. four per wall), Adjusted Mutual Information (AMI) [71], Adjusted Rand Index (ARI) [28], Fowlkes Mallows Score (FMS) [21], and Wasserstein Distance (WD) [54], normalized to (0, 1) range, between predicted and ground-truth labels [88, 70]. We similarly evaluate Task 2 (Connections) with three metrics: exact string matching, ROUGE-1 F1 [39], and BERTScore F1 [90]. Exact match is the most strict, assigning a score of 1 when the predicted connection is identical to the ground-truth and 0 otherwise. ROUGE-1 F1 relaxes this criterion; it is large when there is a high proportion of ground-truth tokens in the model’s predicted

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> sorted. For Task 2 (Connections), in place of the 16 clues, the prompt contains a solved wall without the connections (Figure 4). We developed our prompts on the validation set and reported the final performance on the test set. In-context examples are randomly selected from the train set; the same examples are used across

### A10　单一方法的风险　·　1

同一联结以字符串、词重叠及独立预训练表征评分，未由人复评模型答案。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4)　分页文本　本轮定位

> BERTScore F1 is similar but further relaxes this criterion, assigning a non-zero score for semantically similar (but non-identical) predicted tokens.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4)　分页文本　本轮定位

> Empirically, we find that a ROUGE-1 or BERTScore F1 of ≥ 0.5 indicates that a predicted connection would likely be considered correct (Table 1).

### B1　不同实验单位间的条件比较　·　1

直接比较GPT-4与GPT3.5在命名任务的表现，限两个版本的模型间差，不把同墙重排算作不同材料组。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)　分页文本　本轮定位

> In general, GPT-4 outperforms GPT3.5-turbo, especially in the 0-shot regime.

### B2　同一实验单位的配对与重复测量　·　1

同墙重复换编码和示例数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　本轮定位

> We experiment with 0, 1, 3, 5, and 10 in-context examples.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)　分页文本　本轮定位

> Performance for GPT-4 improves monotonically with an increasing number of in-context examples

### B3　混合设计　·　1

两个模型版本间的差距随每版内示例数而变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)　分页文本　本轮定位

> In general, GPT-4 outperforms GPT3.5-turbo, especially in the 0-shot regime.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　本轮定位

> We experiment with 0, 1, 3, 5, and 10 in-context examples.

### B4　因子设计　·　1

两模型五示例数逐材料集列出。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10)　分页文本　本轮定位

> Table 5: Coalesced results of LLMs performance on Task 1 (grouping) using two additional test datasets OCW-Randomized and OCW-WordNet with decreasing presence of red-herrings from left to right in the walls, juxtaposed against the original OCW test set (left-most column).

### B6　交互作用　·　1

比较模型优势随示例数的强弱，无正式检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)　分页文本　本轮定位

> In general, GPT-4 outperforms GPT3.5-turbo, especially in the 0-shot regime.

### C1　随机化　·　1

词序、示例与替换组均有随机操作。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20)　分页文本　本轮定位

> For each wall in the existing test set, we leave the first group untouched, and sample three new groups, each from a different wall, such that none of the groups share a word in common.

### C2　平衡　·　1

对齐494墙与四组数量，不足时补组。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20)　分页文本　本轮定位

> Four groups were generated for each wall, and the easy wall generation process was repeated for the total number of walls (494) in the original test data set.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20)　分页文本　本轮定位

> In those edge cases, we generate and append groups using common hypernym words like animal, mammal, furniture, etc. to ensure a wall is valid with four groups.

### C3　恒定　·　1

GPT温度等配置和示例统一。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> In-context examples are randomly selected from the train set; the same examples are used across all test inputs.

### C4　匹配　·　1

配对保留首组，过滤重词并保留原组联结。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20)　分页文本　本轮定位

> For each wall in the existing test set, we leave the first group untouched, and sample three new groups, each from a different wall, such that none of the groups share a word in common.

### E1　位置与顺序偏差　·　1

嵌入重复打乱词序，GPT不重复评估语序敏感性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)　分页文本　原引保留

> mean and variance of results (Table 3)across sixteen (16) runs, each with a unique seed and randomized order of sixteen-word clues.

### E5　提示编制与评分线索的影响　·　1

按任务统一系统与用户角色、格式与示范。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=7)　分页文本　本轮定位

> The system’s role includes natural language instructions. The user role includes n in-context examples and the current examples 16 clues (Task 1) or the solved wall without connections (Task 2).

### E6　天花板与地板效应　·　1

多种嵌入全解计数皆零，简化后部分近上限。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17)　分页文本　本轮定位

> # Solved Walls # Correct Groups ELMoLARGE DistilBERTBASE BERTLARGE BERTBASE RoBERTaLARGE all-mpnetBASE E5LARGE E5BASE

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=17)　分页文本　本轮定位

> 0±0 0±0 0±0 0±0 0±0 0±0 0±0 0±0

### F1　统计结论效度　·　1

报16次种子间标准差，显著一词未伴推断检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)　分页文本　原引保留

> Mean ± standard deviation over 16 random seeds is shown.

### F2　内部效度　·　1

重组消融，WordNet还同时改变关系类型。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=20)　分页文本　原引保留

> This test dataset generates a version of the test set where red herrings are removed or largely reduced in frequency. This is achieved by rebuilding every wall using a randomly selected group from different walls. We only applied the process to the (original OCW) test set, the train and validation sets are left untouched. Method For each wall in the existing test set, we leave the first group untouched, and sample three new groups, each from a different wall, such that none of the groups share a word in common. The connections for each group are unmodified. The result is a new version of the test set where every wall is composed of 4 random groups from 4 different walls.

### F3　构念效度　·　1

用实例校核精确匹配漏计及相似阈值适用性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4)　分页文本　本轮定位

> BERTScore F1 is similar but further relaxes this criterion, assigning a non-zero score for semantically similar (but non-identical) predicted tokens.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4)　分页文本　本轮定位

> Empirically, we find that a ROUGE-1 or BERTScore F1 of ≥ 0.5 indicates that a predicted connection would likely be considered correct (Table 1).

### F4　外部效度　·　1

跨嵌入与生成模型，限定英国文化范围。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)　分页文本　原引保留

> PLMs We explored general-purpose PLMs (BERT [17], RoBERTa [40], DistilBERT [56], ELMo [52]) as well as Sentence Transformers (MPNet [64], E5 [75]; see Table 2). We evaluated performance with and without contextual embeddings.2 Depending on the context, some clues in the dataset may appear across different walls with different meanings. As an example, the word

### G1　分析单位　·　1

全测试集按墙与组汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=4)　分页文本　原引保留

> Each of the evaluation metrics for Task 1 of Task 2 could be calculated per wall, per episode, per season, or for the entire test set. We present results on the entire test set in this paper (§4). We split the dataset into a train set (62 walls), validation set (62 walls), and test set (494 walls). The primary goal of our dataset is to evaluate the zero- and few-shot creative problem-solving abilities of LLMs; as such, we elect to set the size of the test set to be much greater than train or validation sets.

### G5　研究者自由度　·　1

处理输出不足，省略失败方法及词义集筛选。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> all test inputs. We experiment with 0, 1, 3, 5, and 10 in-context examples. When necessary, we apply simple post-processing to the LLMs output. For example, in both Task 1 and Task 2, we take a maximum of 4 predictions for the groups and connections, respectively, and pad up to 4 with the empty string in cases where the model outputs fewer than 4.4 To make results as reproducible

### J5　少样本示例选择与排列　·　1

从训练集抽0至10例的五档。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> We developed our prompts on the validation set and reported the final performance on the test set. In-context examples are randomly selected from the train set; the same examples are used across all test inputs.

### J6　提示敏感性　·　1

在验证集开发提示再测测试集。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> We developed our prompts on the validation set and reported the final performance on the test set. In-context examples are randomly selected from the train set; the same examples are used across

### J8　解码采样与随机波动　·　1

温度0及生成上限。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> cases where the model outputs fewer than 4.4 To make results as reproducible as possible, we set the temperature=0 and used the 03/01/2023 GPT-3.5-turbo snapshot and the 03/14/2023 GPT-4 snapshot.

### J10　分词效应　·　1

未登录词以字节对编码的子词补充表示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=5)　分页文本　本轮定位

> For the remaining OOV instances, we combined the static embeddings with BytePair encoded[26] sub-words.

### J11　测试集污染与数据泄漏　·　1

为减少泄漏压缩发布，不能排除既有网站重叠。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=10)　分页文本　原引保留

> unlikely, given the low performance on the grouping and connection tasks. Preventing the test sets of publicly available datasets like our OCW from “leaking” into the training sets of LLMs remains an interesting and open problem. We have taken basic steps against this leakage by distributing our dataset in a compressed format [30].

### J13　指令遵循　·　1

检查格式错误、自造词与组数违约。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=8)　分页文本　本轮定位

> we found common sources of error to include misformatted outputs (4.4% of all predicted groups) and hallucinated clues (6.6%).

### J14　结构化输出与格式约束　·　1

要求四行和联结字段，结果不足补空串。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> apply simple post-processing to the LLMs output. For example, in both Task 1 and Task 2, we take a maximum of 4 predictions for the groups and connections, respectively, and pad up to 4 with the empty string in cases where the model outputs fewer than 4.4 To make results as reproducible

### J16　模型作为被试的范式定位　·　1

借人类远距离联想与节目成绩解释。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=3)　分页文本　本轮定位

> These ‘walls’ contain red herrings or misleading stimuli by design, which makes this dataset an analogical proxy for RAT tests in evaluating LLMs for creative problem-solving.

### J19　评估可复现性与版本依赖　·　1

两GPT快照精确到日期。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_196.pdf#page=6)　分页文本　原引保留

> HuggingFace HuggingFace HuggingFace Large Language Models (LLM) GPT-3.5-turbo GPT-4 – – gpt-3.5-turbo-0301 gpt-4-0314 OpenAI API OpenAI API Table 2: Details about the baselines and models used in our experiments.

