# 031　We Understand Elliptical Sentences, and Language Models should Too: A New Dataset for Studying Ellipsis and its Interaction with Thematic Fit

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_031.txt)　·　[历史编码 MD](../../../../../coding/results/article_031_coding.md)

**12 个物理页，30 项有证据，35 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 从已有典型性人评和人工语义筛查构造115个五句组，分别改变先行与省略分句中的候选论元。
- 用GPT-2链式概率和BERT伪对数似然按词元校正整句及定位填充词，比较五条件、语义角色和分句位置。
- 在同批句子上测动词回填，GPT-2另测宾语和两种解码；查BERT前五与生成错误，在施事子集改提示。

**与旧记录对照**　旧MD缺少非人重复和交叉条件、词元偏差及答案槽。按逐句概率秩检验记材料层推断，不推断已处理重复相关。删改提示只在施事子集试验。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 改变论元典型性、语义角色、模型及解码。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8) | 有整句与论元概率、动词和宾语恢复率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 组内句法材料相同，校正词元长度，另统一贪心解码。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 明确句长和分词差异可能改变概率，实施词元数归一。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8) | 角色间比较典型性作用强弱，改模板后两模型得分变化方向不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 高频搭配为解释，未检验经搭配的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 对候选位置取对数概率，按正则找原动词计算命中。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 五种角色与T-T等五种前后分句组合有明示。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 同一省略问题用整句、填充项和生成回填检验。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 人评仅作组材依据，概率和命中来自不同任务，未独立复评分同一输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 115个五句组按语义角色分属五类，比较角色对典型性影响的敏感度。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 同一框架构造五变体，每句另对两模型制提示。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 角色在五句组之间变化，组内保持句架、替换前后分句候选论元。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8) | 典型性组合与模型和角色交叉列示。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8) | 表5各解码和模型有跨五种典型性条件的总命中率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8) | 明确对比受事与地点对典型性的敏感度；改模板效应也依模型而变，试点基线样本不同。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4) | 五句组用于构造配对变体，未区组内分派干预。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 五种组合无序列轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 既有模型与语言任务比较不涉及断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 随机遮词属原始预训练，核采样属解码，未随机抽材或分配。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 每组五条件各一句；角色与构式仅近似平衡，表2为25或20组。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 每组只换目标论元，另给GPT-2使用与BERT相同的贪心法。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 组内不同句子只在两处论元改变，句架匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 词元归一是预处理，秩检验未纳入长度协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 手核语义异常和掩蔽目标动词均非条件身份盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 三次生成合并记分，未追踪练习或反馈变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 各句提示未说明隔离前次历史或检查残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 典型性梯度未操纵判断的参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 先行和省略分句是语言结构位置，未测题序或刺激顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 取词概率与复原动词未测默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 外部七点评分未检查端点反应偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 检查隐喻读法针对语义异常，无目的泄露处理。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 各典型条件共用句架和分模型回填模板，只改目标内容。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8) | 检索准确率低但未聚集在零，前五检查不等于量程饱和。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 跨任务差异未检验共同来源夸大变量关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 用Kruskal-Wallis及后续两两Wilcoxon比较。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 保持句架并按词元数归一，控制分词数替代解释，未排除词汇频率。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 典型项有已有七点评分，异常项另人工排除隐喻，整句尚无人评。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 跨GPT-2和BERT，明确仅英语、两种模型及小材料集边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=7) | 每句和每个论元取概率，逐句前三任一命中计一次。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 非参数秩检验未含句组随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=7) | 每条句子概率进入五条件分布的秩检验，材料为检验单位；未说明配对处理或句组随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 115个五句组基于构式平衡，无目标精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8) | GPT-2论元评分剔除句首施事，另查前五并限施事试改提示。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 发布项目及另做试点未说明预注册或事前分析界线。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=7) | 候选概率排名无呈现选项交换。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 长度归一为句子概率，未测裁判偏好长答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 回填无用户观点或反馈施压。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 正则判词无自评或同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 试题例未作提示示范，少样本留待未来。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8) | 相同动词恢复改为直接给主语，限施事试点，对照为原全样本。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 句首限制非长文本证据深度实验。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 报核采样0.92、设种子、三候选和贪心对照。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8) | 输出偏离目标词不等于重复退化或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5) | 对两套分词器分别定位填充词并按词元数规范句分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 讨论预训练频率但未核查DTFit或省略句泄漏。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 新语料恢复率不高，未研究公共基准代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=7) | 目标词命中测任务正确性，未查附加指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | BERT提示设单一MASK动词槽，GPT-2正则查词本身不是格式约束。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 语义异常无安全响应边界测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 心理语言学结果与词项人评用于构题，未以人类省略行为作参照实验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9) | 仅两种架构，无规模转折或指标诱导分析。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 三候选命中规则没有优化代理后考察真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4) | 指明GPT-2 large与BERT-base-cased及层数。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6) | 两分句共存于单提示，无对话更新。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=1)　ELLie研究论元典型性对理解省略及找回动词的影响；首例介绍先行句和省略句。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=2)　区分典型、非典型到不可能的语义梯度；BLiMP等为前人语法数据。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)　沿用DTFit中人评的论元组合并手工核实异常项无隐喻读法，部分构式例外。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)　五种语义角色，各组五句只换两处论元；述平衡目标，指定GPT-2 large及BERT-base-cased不微调。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　表列115组575句，角色25或20组非完全等额；按词元数归一并分别定位论元，GPT-2不测句首施事概率。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　GPT-2用固定种子top-p 0.92三次命中其一或贪心，BERT填空；秩检验，比较角色和分句位置差异。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=7)　表4列各角色条件均值，图示整句及词项概率；复核BERT前五预测，约三分之一仍未包含答案。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8)　表5分条件和总命中；错例显示搭配捷径。施事子集改提示，BERT掉20点，比较基线为原全体。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9)　讨论英语、两模型和小样本边界，完整省略句尚待人评，少样本与宽松相似度均待做。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=10)　资助和事件知识、BERT、理论句法等书目，未补充实验。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=11)　引Minicons、掩码评分、DTFit和BLiMP等来源，非本篇新增试验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=12)　尾页只列SP-10K引文，未作为本研究评测集。

## 已采纳的英文证据

### A1　自变量　·　1

改变论元典型性、语义角色、模型及解码。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)　分页文本　原引保留

> possible. Differently from DTFit, besides typical vs. atypical argument conditions, we included also a semantically anomalous condition, in order to test whether a violation of selectional preferences7 makes the ellipsis more difficult to reconstruct.

### A2　因变量　·　1

有整句与论元概率、动词和宾语恢复率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　原引保留

> Then, GPT-2 was evaluated on a text-generation task and BERT on a fill-mask task. Performance was measured with verb retrieval accuracy, computed as the number of times the models were able to retrieve the target verb, which was identified via regular expressions.

### A3　控制变量　·　1

组内句法材料相同，校正词元长度，另统一贪心解码。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　原引保留

> The other configuration simply retrieved the most likely sentence doing a greedy search without sampling. We decided to use also this decoding method because it is the same used by BERT. In addition, we evaluated GPT-2 performance also in retrieving

### A4　混淆变量　·　1

明确句长和分词差异可能改变概率，实施词元数归一。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　原引保留

> models’ ability in ellipsis resolution. For each sentence in a block we computed its probability score. Before that, we did a further preliminary check by carrying out a normalization based on the number of tokens, to make sure that the results were not affected by the number of tokens into which a sentence is split.12

### A5　调节变量　·　1

角色间比较典型性作用强弱，改模板后两模型得分变化方向不同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> Furthermore, we observe that the patient role is the most affected one by argument atypicality or by semantic preference violation among all thematic roles, as it records the lowest probability scores (see Table 4). A possible explanation is that models build a more robust patient prototype, allowing any kind of atypicality to be more easily detected. At the other extreme, we observed the biggest difficulty in discriminating between conditions for the location role.

### A7　操作性定义　·　1

对候选位置取对数概率，按正则找原动词计算命中。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　原引保留

> Then, GPT-2 was evaluated on a text-generation task and BERT on a fill-mask task. Performance was measured with verb retrieval accuracy, computed as the number of times the models were able to retrieve the target verb, which was identified via regular expressions.

### A8　水平数与类型　·　1

五种角色与T-T等五种前后分句组合有明示。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)　分页文本　本轮定位

> ELLie is structured into five sub-dataset corresponding to different thematic roles: Agent[ELLie] , Patient[ELLie] , Instrument[ELLie] , Location[ELLie] , and Time[ELLie] .

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　本轮定位

> Condition T-T T - AT AT - T AT - AT T - SP_v Table 1: Example of a sentence quintuple in Patient[ELLie]

### A9　单一操作化的风险　·　1

同一省略问题用整句、填充项和生成回填检验。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9)　分页文本　本轮定位

> We tested two LMs with a Transformer-based architecture in three different tasks to understand whether their ability to process elliptical constructions is affected by argument typicality and event knowledge.

### B1　不同实验单位间的条件比较　·　1

115个五句组按语义角色分属五类，比较角色对典型性影响的敏感度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)　分页文本　本轮定位

> ELLie is structured into five sub-dataset corresponding to different thematic roles: Agent[ELLie] , Patient[ELLie] , Instrument[ELLie] , Location[ELLie] , and Time[ELLie] .

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> Furthermore, we observe that the patient role is the most affected one by argument atypicality or by semantic preference violation among all thematic roles, as it records the lowest probability scores (see Table 4). A possible explanation is that models build a more robust patient prototype, allowing any kind of atypicality to be more easily detected. At the other extreme, we observed the biggest difficulty in discriminating between conditions for the location role.

### B2　同一实验单位的配对与重复测量　·　1

同一框架构造五变体，每句另对两模型制提示。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)　分页文本　原引保留

> ELLie is structured into five sub-dataset corresponding to different thematic roles: Agent[ELLie] , Patient[ELLie] , Instrument[ELLie] , Location[ELLie] , and Time[ELLie] . The dataset is organized in blocks of five sentences (i.e., quintuplets), each composed by an antecedent clause and an elliptical part, like in (1). Each sentence in a block differs from the other ones only for two elements: the candidate fillers of a given thematic role in both the antecedent and the elliptical clauses. These sentences represent five alternatives through which we analyze the typicality condition of the event’s participants (namely the argument filler in the antecedent and the elliptical one

### B3　混合设计　·　1

角色在五句组之间变化，组内保持句架、替换前后分句候选论元。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)　分页文本　本轮定位

> ELLie is structured into five sub-dataset corresponding to different thematic roles: Agent[ELLie] , Patient[ELLie] , Instrument[ELLie] , Location[ELLie] , and Time[ELLie] .

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)　分页文本　本轮定位

> The dataset is organized in blocks of five sentences (i.e., quintuplets), each composed by an antecedent clause and an elliptical part, like in (1). Each sentence in a block differs from the other ones only for two elements: the candidate fillers of a given thematic role in both the antecedent and the elliptical clauses.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　本轮定位

> Condition T-T T - AT AT - T AT - AT T - SP_v Table 1: Example of a sentence quintuple in Patient[ELLie] Semantic Role Agent Patient Instrument Location Time Tot. Quintuplets 25 25 25 20 20 115 Sentences 125 125 125 100 100 575 Table 2: ELLie Dataset structure.

### B4　因子设计　·　1

典型性组合与模型和角色交叉列示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　本轮定位

> Condition T-T T - AT AT - T AT - AT T - SP_v Table 1: Example of a sentence quintuple in Patient[ELLie] Semantic Role Agent Patient Instrument Location Time Tot. Quintuplets 25 25 25 20 20 115 Sentences 125 125 125 100 100 575 Table 2: ELLie Dataset structure.

### B5　主效应　·　1

表5各解码和模型有跨五种典型性条件的总命中率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8)　分页文本　本轮定位

> T-T T - AT AT - T AT - AT T - SP_v Tot. GPT_V[N S] 0.24 0.19 0.22 0.18 0.19 0.20 GPT_dObj[N S] 0.16 0.19 0.16 0.19 0.22 0.18 GPT_V[GS] 0.18 0.13 0.16 0.15 0.14 0.15 GPT_dObj[GS] 0.16 0.16 0.16 0.16 0.17 0.16 BERT 0.60 0.58 0.63 0.56 0.43 0.56 Table 5: Verb and direct object retrieval accuracy with GPT-2 nuclues sampling (NS), GPT-2 greedy search (GS) and BERT.

### B6　交互作用　·　1

明确对比受事与地点对典型性的敏感度；改模板效应也依模型而变，试点基线样本不同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> Furthermore, we observe that the patient role is the most affected one by argument atypicality or by semantic preference violation among all thematic roles, as it records the lowest probability scores (see Table 4). A possible explanation is that models build a more robust patient prototype, allowing any kind of atypicality to be more easily detected. At the other extreme, we observed the biggest difficulty in discriminating between conditions for the location role.

### C2　平衡　·　1

每组五条件各一句；角色与构式仅近似平衡，表2为25或20组。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　本轮定位

> Condition T-T T - AT AT - T AT - AT T - SP_v Table 1: Example of a sentence quintuple in Patient[ELLie] Semantic Role Agent Patient Instrument Location Time Tot. Quintuplets 25 25 25 20 20 115 Sentences 125 125 125 100 100 575 Table 2: ELLie Dataset structure.

### C3　恒定　·　1

每组只换目标论元，另给GPT-2使用与BERT相同的贪心法。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　原引保留

> The other configuration simply retrieved the most likely sentence doing a greedy search without sampling. We decided to use also this decoding method because it is the same used by BERT. In addition, we evaluated GPT-2 performance also in retrieving

### C4　匹配　·　1

组内不同句子只在两处论元改变，句架匹配。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)　分页文本　原引保留

> Each sentence in a block differs from the other ones only for two elements: the candidate fillers of a given thematic role in both the antecedent and the elliptical clauses. These sentences represent five alternatives through which we analyze the typicality condition of the event’s participants (namely the argument filler in the antecedent and the elliptical one selected by the verb) according to different degrees

### E5　提示编制与评分线索的影响　·　1

各典型条件共用句架和分模型回填模板，只改目标内容。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　本轮定位

> First, we took all the elliptical utterances (typical, atypical and anomalous ones) and created for each of them two prompts to be used with the models, as shown in (2):15

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> Prompt GPT-2: The photographer used the camera, and the reporter did too. What the reporter did was Prompt BERT: The photographer used the camera, and the reporter did too. What the reporter did was [MASK] the camera.

### F1　统计结论效度　·　1

用Kruskal-Wallis及后续两两Wilcoxon比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> Statistical significance was assessed with the Kruskal-Wallis test, followed by a pairwise Wilcoxon test to examine among which pairs of conditions differences were statistically significant.

### F2　内部效度　·　1

保持句架并按词元数归一，控制分词数替代解释，未排除词汇频率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　原引保留

> models’ ability in ellipsis resolution. For each sentence in a block we computed its probability score. Before that, we did a further preliminary check by carrying out a normalization based on the number of tokens, to make sure that the results were not affected by the number of tokens into which a sentence is split.12

### F3　构念效度　·　1

典型项有已有七点评分，异常项另人工排除隐喻，整句尚无人评。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=3)　分页文本　原引保留

> We manually checked that such violations do not have any kind of metaphorical reading and they are totally invalid from a semantic perspective.

### F4　外部效度　·　1

跨GPT-2和BERT，明确仅英语、两种模型及小材料集边界。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=9)　分页文本　本轮定位

> Moreover, we tested ELLie only with two popular language models, but future works should include the comparison with other systems (e.g., RoBERTa, XLNet, distilled Transformer models, GPT-3, etc.) or even with specialized models for ellipsis resolution, to see to what extent our findings are generalizable.

### G1　分析单位　·　1

每句和每个论元取概率，逐句前三任一命中计一次。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> In the former configuration, we used the top-p (nucleus) sampling method, setting the seed to reproduce the results. We generated the top3 sentences in which only tokens with probabilities that add up to top-p = 0.92 or higher (given the previous words) are kept for generation. If the target verb was present in at least one of three generated sentences, then the model scored an accuracy hit.

### G3　材料作为随机效应　·　1

每条句子概率进入五条件分布的秩检验，材料为检验单位；未说明配对处理或句组随机项。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> Statistical significance was assessed with the Kruskal-Wallis test, followed by a pairwise Wilcoxon test to examine among which pairs of conditions differences were statistically significant.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　本轮定位

> For each sentence in a block we computed its probability score.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> Figures 1 and 2 show the probability distribution of sentences in the five candidate filler typicalityconditions extracted both from GPT-2 (Figure 1) and BERT (Figure 2).

### G5　研究者自由度　·　1

GPT-2论元评分剔除句首施事，另查前五并限施事试改提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　原引保留

> 14 Agent[ELLie] was not used for GPT-2 computations, since it is a causal language model and it cannot retrieve any meaningful probability score for the agent candidate fillers, as they are at the beginning of the sentence

### J6　提示敏感性　·　1

相同动词恢复改为直接给主语，限施事试点，对照为原全样本。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8)　分页文本　原引保留

> Finally, since evidence from prompting tasks has proved that even minimum changes inside the prompt could lead to different results, we decided to conduct a pilot experiment on a subset of cases18

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=8)　分页文本　原引保留

> The idea is that such a structure should facilitate the model since we directly present the elliptical agent without the presence of any indirect interrogative proposition as in (2). Unexpectedly, the results were quite disappointing: GPT-2 improved by only 2/3 points compared to the values obtained over the entire dataset with the previous prompts, but BERT dropped by 20 points.

### J8　解码采样与随机波动　·　1

报核采样0.92、设种子、三候选和贪心对照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> In the former configuration, we used the top-p (nucleus) sampling method, setting the seed to reproduce the results. We generated the top3 sentences in which only tokens with probabilities that add up to top-p = 0.92 or higher (given the previous words) are kept for generation. If the target verb was present in at least one of three generated sentences, then the model scored an accuracy hit.

### J10　分词效应　·　1

对两套分词器分别定位填充词并按词元数规范句分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　原引保留

> this probability value. So, we retrieved the specific position of each candidate filler analyzing the tokenization’s results both with the GPT-2 tokenizer and with the BERT one.13 Then, we retrieved the log-probability for each position for both the candidate fillers in each of the typicality conditions and semantic preference violation.14

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=5)　分页文本　原引保留

> This was done because the two models tokenize sentences in different ways. So, the position in the sentence of the filler could change from one model to another.

### J14　结构化输出与格式约束　·　1

BERT提示设单一MASK动词槽，GPT-2正则查词本身不是格式约束。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=6)　分页文本　本轮定位

> Prompt GPT-2: The photographer used the camera, and the reporter did too. What the reporter did was Prompt BERT: The photographer used the camera, and the reporter did too. What the reporter did was [MASK] the camera.

### J19　评估可复现性与版本依赖　·　1

指明GPT-2 large与BERT-base-cased及层数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)　分页文本　本轮定位

> For our experiments, we used the GPT-2 large version (36 layers, 1024 embedding size).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_031.pdf#page=4)　分页文本　本轮定位

> We chose to use BERT-base-cased (12 layers, 768 embedding size).

