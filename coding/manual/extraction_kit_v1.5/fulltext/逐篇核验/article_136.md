# 136　From Tokens to Lattices: Emergent Lattice Structures in Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_136.txt)　·　[历史编码 MD](../../../../../coding/results/article_136_coding.md)

**15 个物理页，24 项有证据，41 项证据不足。** 本轮新增 8 项，撤回 1 项。

## 操作与证据边界

- 三域分别定义金标准及三种双槽句，按定义8读取掩码词表中候选概率。
- 比较各BERT变体的平均及最大池化与嵌入距离，评对象属性排序、概念多标签分类。
- 对照医学领域和常见疾病子集，检查归一化与阈值，作嵌入及格可视化。

**与旧记录对照**　旧MD未计矩阵交叉与描述性调节；实测依定义8，不把定义9的Gibbs记作解码。模板改写用于池化，未单验稳健性。表3基线有胜出项。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 比较模型、池化与缩放阈值。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 排名MRR和命中率、分类F1和mAP。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 采用uncased并限定部分对象单词元。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 针对模板引入的无关信息混杂改用多模式。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10) | 较高阈值的退化幅度随归一化法而异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 潜变量Z为理论干扰，未估中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5) | 条件概率矩阵经阈值、闭包与偏序构成格。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 三种通用BERT、均值或最大池化。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 同一概念结构以多模板、多指标查恢复及分类。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 人工建金标准，未独立复评模型同批输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 常识关系与医学关系分别成组，并对比一般模型在三个材料领域的差异。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 同对象属性对被多模板测量后聚合。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 对象属性对分属不同领域，同一领域内每对关系使用多套模板并比较池化方法。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 模型交叉池化和领域。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 作者明确比较地区与动物的平均表现，限描述，未列边际数值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10) | 明说两法对增大阈值反应不同。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 分数据域无区组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 改写模板未拉丁轮转。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 预训练域为属性解释，无自然处理识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 独立生成只在证明，Gibbs另案，实测定义8。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 每域设三模板无选项顺序或标签配额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=11) | 通用三模型均uncased，不重新训练。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=13) | 对象限词元为词表约束，无跨组匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 常见疾病子集对比未纳入频率协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 掩码是填词位，无评价来源遮蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=11) | 冻结模型抽概率无学习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5) | 批量探测未管理跨题记忆。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10) | 阈值为后处理，非参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 改句内槽位未检验题序或选项顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 排序不检验惯性肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 无量表作答风格分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 词元遮盖未为隐藏评估目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 每域按统一三模板批量填各对象，约束造句差异。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 表2地区Hit@10六个池化结果全在0.970至0.975，限展示。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 无共同方法对变量关系的检查。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=15) | 显著措辞未见统计量，理论界不当推断。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10) | 频率与预训练域解释无因果隔离。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 将推回的关系矩阵对独立金标准核验，再查概念分类，未核人工信度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10) | 三种领域，注明单关系局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 按关系排序、对象分类再按库汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 无对象或域随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9) | 模板池化和逐库指标无材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=13) | 表4规模未从功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10) | 单词元筛选及归一化阈值敏感性。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=11) | 复现声明未预注册或分设探索。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 掩码位置非备选项翻转。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 无输出长度裁判。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 无用户观点干预。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 无模型裁判偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 三模板不含已作答演示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 多个等义模式仅池化，未分模板检验或开发集冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 短模板无长材料位置操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 定义9说用Gibbs，实验明确实例化定义8，未见随机解码实施。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 概率向量探测无生成退化处理。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=13) | 特定对象限单词元并说明多词元对侧。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 频率解释无核实训练语料重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 高命中率未作跨代饱和检验。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 无自然语言指令执行核验。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5) | 明确掩码填空槽，并按目标对象或属性索引取限定词表概率，非自由生成。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7) | 无安全拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4) | 概念类比人认知，实际为数学构格。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10) | 标题涌现与建格阈值未检验跨规模能力转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=11) | 未据代理分数优化模型。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | BERT-base及large的uncased变体可定位标准预训练版本，未细至哈希。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8) | 填词无连续交互。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=1)　问掩码预训练如何产生概念层次，以共享属性定义概念。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=2)　对照定义与分布两种假说，采用后者，给掩码概率目标；非实际两组训练。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=3)　形式背景二值矩阵、概念闭包、偏序和扩至对象属性模式三元关系。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)　双槽填一侧读另一侧概率，多模式减无关信息，按对象或属性批量求值。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)　定义8索引词表；定义9另述Gibbs。池化、对数缩放和二值化后建格。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=6)　抽样生成与大数收敛为理论设定，模式的潜在混杂以条件熵界定。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)　三域各三模板，Wiki44k、人工动物和Kaggle疾病。后两域限单词元对象。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　明言实测用定义8。三个uncased变体和两池化比嵌入，地区Hit@10多格0.975；另比疾病子集。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)　多标签F1及mAP。表3有例外，如BioBERT动物基线F1为0.632，高于两种池化。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10)　两归一化阈值最优约0.5和0.6，高阈值退化不同；图3c动物、4c地区，正文指代互换。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=11)　声明无需训练调参，依赖预训练模型与PyTorch，后为致谢文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=12)　文献续含知识探测及概念结构，无新增评测。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=13)　表4对象165/354/122与属性45/25/33，A100四卡及收敛证明开头。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=14)　热图行地区列语言；图注模板对象与属性标法和表1所定义相反。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=15)　并集界、Hoeffding及条件信息界证明，非样本统计检验。

## 已采纳的英文证据

### A1　自变量　·　1

比较模型、池化与缩放阈值。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)　分页文本　原引保留

> 4.4 A BLATION S TUDIES AND V ISUALIZATION Influence of normalization & threshold We investigate the impact of different normalization methods on the performance of lattice construction from the conditional probability.

### A2　因变量　·　1

排名MRR和命中率、分类F1和mAP。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)　分页文本　原引保留

> Table 3: The performance (F1 score and mAP) on concept classification, where − denotes trivial results whose numbers are ≤ 0.1.

### A3　控制变量　·　1

采用uncased并限定部分对象单词元。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　原引保留

> consider three variants of BERT models: BERT-distill, BERT-base, and BERT-large. For each model, we use the uncased versions and compare the Average pooling and Max pooling variants, denoted as BertLattice (avg.) and BertLattice (max.), respectively.

### A4　混淆变量　·　1

针对模板引入的无关信息混杂改用多模式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)　分页文本　原引保留

> formal context for lattice construction. The accuracy of this formal context largely depends on the pattern’s efficacy in capturing the intended concept domain and its ability to mitigate confounding influences from other factors. To address these challenges, we utilize multiple patterns and propose the creation of a probabilistic triadic formal context, represented as a three-dimensional tensor.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)　分页文本　原引保留

> datasets accommodate cases where objects or attributes can consist of multi-token texts. We design three concept patterns for each dataset by varying the positions of objects and attributes, as given in Table 1. The detailed statistics for these datasets are summarized in Table 4 in the appendix.

### A5　调节变量　·　1

较高阈值的退化幅度随归一化法而异。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10)　分页文本　原引保留

> sigmoid normalization, which normalizes at the element-wise level. As shown in Fig. 4(a), sigmoid normalization achieves optimal results when the threshold α ≈ 0.5, whereas min-max normalization performs best when α ≈ 0.6. Notably, different from the sigmoid normalization, further increasing the threshold of the min-max normalization does not significantly degrade performance, highlighting the robustness and advantages of min-max normalization.

### A7　操作性定义　·　1

条件概率矩阵经阈值、闭包与偏序构成格。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)　分页文本　本轮定位

> After binarization, a concept lattice is constructed by: (1) generating all formal concepts by identifying combinations of objects and attributes that fulfill the closure property defined in Def. 3, and (2) structuring these formal concepts into a lattice based on the partial order relations defined in Def. 4.

### A8　水平数与类型　·　1

三种通用BERT、均值或最大池化。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　本轮定位

> consider three variants of BERT models: BERT-distill, BERT-base, and BERT-large. For each model, we use the uncased versions and compare the Average pooling and Max pooling variants, denoted as BertLattice (avg.) and BertLattice (max.), respectively.

### A9　单一操作化的风险　·　1

同一概念结构以多模板、多指标查恢复及分类。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　本轮定位

> We evaluate the capability of MLMs on reconstructing formal contexts from the conditional probabilities by comparing the recovered formal contexts with gold standards.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)　分页文本　本轮定位

> We now evaluate whether the formal contexts reconstructed from the conditional probabilities can be used to identify concepts. We frame this as a multilabel concept classification task, aiming to identify the correct concepts given an object.

### B1　不同实验单位间的条件比较　·　1

常识关系与医学关系分别成组，并对比一般模型在三个材料领域的差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)　分页文本　本轮定位

> We construct three new datasets of formal contexts in different domains, serving as the gold standards for evaluation. Two of them are derived from commonsense knowledge, and the third one is from the biomedical domain.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)　分页文本　本轮定位

> The BERT-base, BERT-distill, and BERT-large models perform well on the Region-language and Animal-behavior datasets but not as well on the Diseasesymptom dataset.

### B2　同一实验单位的配对与重复测量　·　1

同对象属性对被多模板测量后聚合。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)　分页文本　本轮定位

> By cataloguing all possible fillings of objects and attributes within a domain, we construct a conditional probability matrix that serves as an approximation of the formal context for lattice construction.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)　分页文本　本轮定位

> This approximation is achieved by aggregating over multiple patterns, either incidence matrix I. P Ŷ through average pooling Iˆg,m = b∈B g,m,b , or max pooling

### B3　混合设计　·　1

对象属性对分属不同领域，同一领域内每对关系使用多套模板并比较池化方法。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)　分页文本　本轮定位

> We construct three new datasets of formal contexts in different domains, serving as the gold standards for evaluation. Two of them are derived from commonsense knowledge, and the third one is from the biomedical domain.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)　分页文本　本轮定位

> Dataset A set of concept patterns Region-language [MASK]m is the official language of [MASK]g The official language of [MASK]g is [MASK]m [MASK]m serves as the official language in [MASK]g Animal-behavior The [MASK]g is an animal that can [MASK]m The [MASK]g is a type of animal that has the ability to [MASK]m An animal known as the [MASK]g has the ability to [MASK]m Disease-symptom The [MASK]g is a disease that has symptom of [MASK]m People who infected the disease [MASK]g typically has symptom of [MASK]m [MASK]m is a kind of symptom of the [MASK]g

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　本轮定位

> consider three variants of BERT models: BERT-distill, BERT-base, and BERT-large. For each model, we use the uncased versions and compare the Average pooling and Max pooling variants, denoted as BertLattice (avg.) and BertLattice (max.), respectively.

### B4　因子设计　·　1

模型交叉池化和领域。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　原引保留

> consider three variants of BERT models: BERT-distill, BERT-base, and BERT-large. For each model, we use the uncased versions and compare the Average pooling and Max pooling variants, denoted as BertLattice (avg.) and BertLattice (max.), respectively.

### B5　主效应　·　1

作者明确比较地区与动物的平均表现，限描述，未列边际数值。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　本轮定位

> The average results on Region-language surpass those of Animal-behavior.

### B6　交互作用　·　1

明说两法对增大阈值反应不同。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10)　分页文本　原引保留

> sigmoid normalization, which normalizes at the element-wise level. As shown in Fig. 4(a), sigmoid normalization achieves optimal results when the threshold α ≈ 0.5, whereas min-max normalization performs best when α ≈ 0.6. Notably, different from the sigmoid normalization, further increasing the threshold of the min-max normalization does not significantly degrade performance, highlighting the robustness and advantages of min-max normalization.

### C3　恒定　·　1

通用三模型均uncased，不重新训练。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　原引保留

> consider three variants of BERT models: BERT-distill, BERT-base, and BERT-large. For each model, we use the uncased versions and compare the Average pooling and Max pooling variants, denoted as BertLattice (avg.) and BertLattice (max.), respectively.

### E5　提示编制与评分线索的影响　·　1

每域按统一三模板批量填各对象，约束造句差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)　分页文本　本轮定位

> We design three concept patterns for each dataset by varying the positions of objects and attributes, as given in Table 1.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)　分页文本　本轮定位

> The core idea of Def. 8 is to first extract the conditional probability over all possible tokens (i.e., pθ (·&#124;W &#124;M &#124;×T ) or pθ (·&#124;W &#124;G&#124;×T )) in a batch manner, and then index the relevant conditional probabilities using the attribute indices indM or object indices indG .

### E6　天花板与地板效应　·　1

表2地区Hit@10六个池化结果全在0.970至0.975，限展示。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　本轮定位

> Region-language Hit@1 (↑) Hit@5 (↑) 0.249 0.403 0.721 0.950 0.751 0.945 0.002 0.109 0.746 0.945 0.736 0.945 0.114 0.249 0.731 0.970 0.706 0.960 Hit@10 (↑) 0.478 0.975 0.975 0.214 0.975 0.970 0.383 0.975 0.975

### F3　构念效度　·　1

将推回的关系矩阵对独立金标准核验，再查概念分类，未核人工信度。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　本轮定位

> We evaluate the capability of MLMs on reconstructing formal contexts from the conditional probabilities by comparing the recovered formal contexts with gold standards.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)　分页文本　本轮定位

> We now evaluate whether the formal contexts reconstructed from the conditional probabilities can be used to identify concepts. We frame this as a multilabel concept classification task, aiming to identify the correct concepts given an object.

### F4　外部效度　·　1

三种领域，注明单关系局限。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)　分页文本　原引保留

> 4.1 F ORMAL C ONTEXT DATASETS We construct three new datasets of formal contexts in different domains, serving as the gold standards for evaluation.

### G1　分析单位　·　1

按关系排序、对象分类再按库汇总。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)　分页文本　原引保留

> used to identify concepts. We frame this as a multilabel concept classification task, aiming to identify the correct concepts given an object. Specifically, we classify objects by determining whether they possess all the attributes of a given concept, which is done by measuring the conditional probability under the given patterns. We use F1 score and mean Average Precision (mAP) as metrics, which balance precision and recall and are commonly used in multilabel classification (Xiong et al., 2022). Table 3 presents the results of concept classification. Generally, we find that all variants of BertLattice

### G5　研究者自由度　·　1

单词元筛选及归一化阈值敏感性。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=9)　分页文本　原引保留

> Influence of normalization & threshold We investigate the impact of different normalization methods on the performance of lattice construction from the conditional probability. We compare two normalization techniques: min-max normalization, which normalizes at the matrix level, and

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=10)　分页文本　原引保留

> sigmoid normalization, which normalizes at the element-wise level. As shown in Fig. 4(a), sigmoid normalization achieves optimal results when the threshold α ≈ 0.5, whereas min-max normalization performs best when α ≈ 0.6. Notably, different from the sigmoid normalization, further increasing the threshold of the min-max normalization does not significantly degrade performance, highlighting the robustness and advantages of min-max normalization.

### J10　分词效应　·　1

特定对象限单词元并说明多词元对侧。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=7)　分页文本　原引保留

> human curation. We compiled a set of the most popular animal names in English, considering only those with a single token. We identified 25 behaviors based on animal attributes that aid in distinguishing them, such as habitat preferences, dietary habits, and methods of locomotion; 3) Disease-symptom describes the symptoms associated with various diseases. We extracted diseases represented by a single token and their symptoms from a dataset available on Kaggle2 . These datasets

### J14　结构化输出与格式约束　·　1

明确掩码填空槽，并按目标对象或属性索引取限定词表概率，非自由生成。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=4)　分页文本　本轮定位

> The relationship between objects and attributes can be explored by probing using a cloze prompt, for example, "[MASK]g is an animal that can [MASK]m ", where [MASK]g and [MASK]m serve as placeholders for objects and attributes, respectively.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)　分页文本　本轮定位

> The core idea of Def. 8 is to first extract the conditional probability over all possible tokens (i.e., pθ (·&#124;W &#124;M &#124;×T ) or pθ (·&#124;W &#124;G&#124;×T )) in a batch manner, and then index the relevant conditional probabilities using the attribute indices indM or object indices indG .

### J19　评估可复现性与版本依赖　·　1

BERT-base及large的uncased变体可定位标准预训练版本，未细至哈希。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　本轮定位

> consider three variants of BERT models: BERT-distill, BERT-base, and BERT-large. For each model, we use the uncased versions and compare the Average pooling and Max pooling variants, denoted as BertLattice (avg.) and BertLattice (max.), respectively.


## 未采纳的线索及排除依据

### J8　解码采样与随机波动　·　0

定义9说用Gibbs，实验明确实例化定义8，未见随机解码实施。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=5)　分页文本　本轮定位

> By considering that MLMs can function as probabilistic generative models, we employ Gibbs sampling to sample a sequence of object-attribute pairs that can be used to approximate the joint distribution, which does not presuppose a known set of objects and attributes.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_136.pdf#page=8)　分页文本　本轮定位

> We instantiate our approach (i.e. Def. 8) with BERT and dub it as BertLattice.

