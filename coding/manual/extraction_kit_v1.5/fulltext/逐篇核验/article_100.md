# 100　No Questions are Stupid, but some are Poorly Posed: Understanding Poorly-Posed Information-Seeking Questions

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_100.txt)　·　[历史编码 MD](../../../../../coding/results/article_100_coding.md)

**18 个物理页，30 项有证据，35 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 提取自然问答并用模型筛反馈，专家分组重建回答所针对问题及反馈后的意图。
- 建立并去重解释空间，验证解释质量、覆盖和抽取判断，聚合人和模型解释分布。
- 以独立评分对高低熵题复核，比较反馈、改写距离、人机熵和单次答题覆盖率。

**与旧记录对照**　旧MD将观察性研究的设计大多排为不适用。图8明确题间熵组和题内版本，页7有隔离评论干扰的独立验证及按题检验。正文与附录的抽取示例数未统一。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9) | 比较人类与不同模型的解释选择及覆盖。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9) | 衡量解释熵、1减JS距离和单答覆盖率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10) | 统一不使用帖正文、回答长度指令及匹配方法。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14) | 用独立无评论评分隔离发言时机与前文影响，不同帖文信息量不齐也受控。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 高低熵组分别给改写后距离和非主导反馈比例，未直接比较改写前后差值或反馈效应差。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10) | 未观测真实语用推理以检验中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 从评论匹配解释的分布熵定义题目欠定程度。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8) | 给出两端各50题及12模型水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 线程推断与独立人员解释评分验证同一欠定性，并提到替代归一化。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 自动抽取匹配以人工独立判断核对，线程熵另与人工评分熵对照。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 两批人员承担不同信息条件的标注，验证题另有互斥熵组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 逐题跨模型，原题及其回复改写均与同一主导解释对照。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 题间高低熵，题内原问与基于回复的改写。 |
| [B4 因子设计](../逐组件提取/B4.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 图8交叉题目熵组和文本版本。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 图8分组列分布，表1仅跨题算单模型覆盖，没估跨另一设计因素的边际效果。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 比较改写后与主导解释距离，未检验两组前后改变的差。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 按反馈配额取题无层内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=15) | 双阶段不同目标，无拉丁方轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 论坛观察数据不构成时间中断或外生分配。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6) | 随机抽100对验解释，另随机30题人工枚举。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 反馈分类18例均分三标签，验证题两端各50。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10) | 各模型限五句贪心，所有题均不附帖正文。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=13) | 嵌入相似度阈值建图再选极大团代表去除重复候选。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 点赞加权用于定义共识，不是调整回归中混淆项。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6) | 判断解释合理性时不告知人或模型来源，第一组也不见回复。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8) | 不追踪同一模型在答后反馈下改进。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8) | 仅给题干是输入安排，无前试残留或清空说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16) | 评分锚点说明未操纵参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 隔离可见评论以去平台信息影响，未变动刺激序列或检验位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16) | 满意回复分类与解释匹配评分不测默认同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16) | 举中点和端点向量解释熵，无评分者风格检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14) | 来源盲法存在，但未明确隐藏实验目的，标注说明含研究目标。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16) | 专家改写和解释评分均给统一指引。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9) | 极端熵分组是抽取验证样本，未发现评分边界堆积。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 独立检验解释和匹配，未检验共用管线引致预测与结果的虚假关系。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=13) | 两独立样本t检验及反馈、熵相关有显著性信息。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 只给外部评分者题和解释，剥离读前评论及发言时间影响后验证熵差，限测量环节。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 解释及抽取校验含κ=.70和.82，另高低熵外部验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14) | 跨十二模型，局限英语单社区和回溯信息。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9) | 评论按赞数加权再题内聚合，模型覆盖逐题算后平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=13) | 未建题目或回答者随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 各评分者按题算熵后对两组问题作t推断，限两端题样本。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7) | 报标注数量和两端各50题，无精度或功效设计。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14) | 题长、票数、句式过滤，按反馈抽题，设去重阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=2)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 未给注册或事前和探索分析明确边界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=15) | 反馈分类与编号列表未测选项位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8) | 统一限制五句用于减少覆盖，并未检验裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8) | 反馈来自论坛，没有用户立场干预模型回答。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8) | FLAN做支持匹配，未比较同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16) | 分类18例均分三类；证据抽取正文称三例而附录可见四例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 基于回复的重写改变信息内容，非等义提示稳定性检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10) | 统一弃用帖正文，未操纵长输入证据位置或截取深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8) | 主问答明确贪心解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16) | 五句限制未报告实际截断或生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14) | 过滤过短标题，不测分词器或子词概率偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14) | 使用截至2022的存档，未核训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9) | 新问题集比较覆盖率，无跨代饱和检验。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16) | 复核证据支持性，未另查五句或列表等指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16) | 分类标签与结束标记、编号问题列表、证据片段或NONE。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16) | 缺证据答NONE为问答弃权而非安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9) | 以真实人类问答行为对照模型解释选择与覆盖。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 有多种模型规模，未拟合随规模变化的曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9) | 关于满意度优化属解释推测，无奖励投机实验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9) | 列出两种GPT-4o日期快照和具体指令模型。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17) | 原作者反馈让专家改写，不跟踪模型连续对话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=1)　用论坛真实问答展示需求和答案错位，比较人和模型采取的解释策略。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=2)　提出语用推理后仍无主导解释的问题定义，说明论坛反馈、语言学家标注与比较流程。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=3)　以文学提问示例讲解消解条件，交代500题和真实语料来源。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)　构造问题、顶层评论、原提问者回复三元组，18例均分三标签筛反馈，抽400未满足、100满足，七专家分组。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)　四人组不看回复且从零写，三人组看回复改写，均双标；两模型零样本生成解释，以0.85余弦阈值和极大团去重。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)　随机100对盲查合理性及30题人工覆盖，FLAN抽取支持证据后另验100例，按点赞加权汇成解释分布。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　以熵表示欠定，取两端各50题外部人员只看题与解释评分，相关及t检验。另以均值正负一个标准差研究反馈。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)　图4人机分布相似度，改写与主导解释距离；12模型零样本贪心且限五句，同一抽取程序构造分布。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9)　逐题覆盖率再平均，人类44%、模型77%，与自然论坛策略比较，多轮模型仅为未来方向。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10)　研究局限为无法取回真实推理，因正文长短不一统一舍弃。随后是书目。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=11)　列语用问答、熵及模型文献，访问日并非运行日。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=12)　书目结尾含预设和问题重写文献。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=13)　图5至7列帖长、反馈分布和人机熵相关，表2去重5715至4680，表3区分开放与欠定。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14)　说明选择非主题论坛的背景控制，帖子经长度、票数、疑问句式等筛后216089条，另附反馈分类模板。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=15)　两阶段标注示例，机器生成需编号列表或NONE，提供识别重复问句指令。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=16)　抽取模板可见四组例子而正文称三例；五句作答提示及人工1至5分校准，不等于检验反应风格。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17)　图8按高低熵分列原问与回复改写的相似度，说明归一化敏感性及大模型4位量化。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=18)　列三道人机解释空间实例，涉及医生执业、家长与治疗、收银员座椅，属定性对照。

## 已采纳的英文证据

### A1　自变量　·　1

比较人类与不同模型的解释选择及覆盖。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9)　分页文本　原引保留

> We compute this metric for human an- swer threads as well to compare whether humans or models tend to address more interpretations per individual response.

### A2　因变量　·　1

衡量解释熵、1减JS距离和单答覆盖率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> Low entropy indicates a dominant interpretation that humans chose to address in an answer, while high entropy signals difficulty in deciding the original question’s resolution conditions, indicating a poorly-posed question.

### A3　控制变量　·　1

统一不使用帖正文、回答长度指令及匹配方法。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10)　分页文本　本轮定位

> We also do not use the post body of Reddit posts as additional context in our experiments. Some posts have no text in their body and some have large paragraphs. To ensure a level playing field across all questions, we opt not to use the added context in posts where it is available.

### A4　混淆变量　·　1

用独立无评论评分隔离发言时机与前文影响，不同帖文信息量不齐也受控。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10)　分页文本　本轮定位

> We also do not use the post body of Reddit posts as additional context in our experiments. Some posts have no text in their body and some have large paragraphs. To ensure a level playing field across all questions, we opt not to use the added context in posts where it is available.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> This study controls for platform-specific factors that may influence inducing an interpretation distribution from comments in a thread. 10 Annotators received only the question and SI , the interpretation space.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> For example, the point in time that an answerer responds may affect the interpretation they choose since they may read comments posted earlier.

### A7　操作性定义　·　1

从评论匹配解释的分布熵定义题目欠定程度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)　分页文本　本轮定位

> We operationalize this computationally by analyzing many answerers’ responses to each question in our dataset. We identify which interpretation(s) from SI each top-level commenter adopts on the question’s Reddit post and examine the distribution of chosen interpretations. Convergence on one or few interpretations suggests a well-posed question, while high disagreement indicates poor posedness—answerers cannot reliably recover the asker’s intended information need.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> Low entropy indicates a dominant interpretation that humans chose to address in an answer, while high entropy signals difficulty in deciding the original question’s resolution conditions, indicating a poorly-posed question.

### A8　水平数与类型　·　1

给出两端各50题及12模型水平。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> To validate that this method meaningfully approximates poorly-posedness, we select the fifty questions with the lowest entropy interpretation distributions (LOW- ENTROPY) and the fifty questions with the highest entropy (HIGH - ENTROPY). Two native English speakers score each interpretation I in SI on a 1–5 scale indicating the likelihood that I aligns with the question asker’s information need

### A9　单一操作化的风险　·　1

线程推断与独立人员解释评分验证同一欠定性，并提到替代归一化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> To validate that this method meaningfully approximates poorly-posedness, we select the fifty questions with the lowest entropy interpretation distributions (LOW- ENTROPY) and the fifty questions with the highest entropy (HIGH - ENTROPY). Two native English speakers score each interpretation I in SI on a 1–5 scale indicating the likelihood that I aligns with the question asker’s information need

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> A twosample t-test on the difference of mean entropy of annotator distributions between THREAD - LOWENTROPY and THREAD - HIGH - ENTROPY reveals that THREAD - HIGH - ENTROPY has higher mean entropy than THREAD - LOW- ENTROPY for both annotators (p &lt; 0.001).

### A10　单一方法的风险　·　1

自动抽取匹配以人工独立判断核对，线程熵另与人工评分熵对照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)　分页文本　本轮定位

> We validate this matching by sampling 100 (I, A, span) judgments and judging whether the span identified by the model indeed supported I. 87% of the judgments from flan-t5-xxl were valid as annotated by an author, with a Cohen’s Kappa of k = 0.82 with an external annotator.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)　分页文本　本轮定位

> We use an extractive QA setup to match answers with interpretations.

### B1　不同实验单位间的条件比较　·　1

两批人员承担不同信息条件的标注，验证题另有互斥熵组。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> To validate that this method meaningfully approximates poorly-posedness, we select the fifty questions with the lowest entropy interpretation distributions (LOW- ENTROPY) and the fifty questions with the highest entropy (HIGH - ENTROPY). Two native English speakers score each interpretation I in SI on a 1–5 scale indicating the likelihood that I aligns with the question asker’s information need

### B2　同一实验单位的配对与重复测量　·　1

逐题跨模型，原题及其回复改写均与同一主导解释对照。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17)　分页文本　本轮定位

> Figure 8: Distance between original question and the dominant interpretation chosen by humans on the post thread and distance between reply-informed rewrite from Stage 2 of annotations and dominant interpretation for both low entropy (top) and high entropy questions (bottom).

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9)　分页文本　本轮定位

> Investigating further, we compute the average proportion of the interpretation space SI addressed by each model’s responses across all questions in our dataset (Table 1): specifically, for each question, we divide the number of interpretations by each model adopted by &#124;SI &#124; to understand how comprehensive an average model answer is.

### B3　混合设计　·　1

题间高低熵，题内原问与基于回复的改写。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17)　分页文本　本轮定位

> Figure 8: Distance between original question and the dominant interpretation chosen by humans on the post thread and distance between reply-informed rewrite from Stage 2 of annotations and dominant interpretation for both low entropy (top) and high entropy questions (bottom).

### B4　因子设计　·　1

图8交叉题目熵组和文本版本。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=17)　分页文本　本轮定位

> Figure 8: Distance between original question and the dominant interpretation chosen by humans on the post thread and distance between reply-informed rewrite from Stage 2 of annotations and dominant interpretation for both low entropy (top) and high entropy questions (bottom).

### C1　随机化　·　1

随机抽100对验解释，另随机30题人工枚举。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)　分页文本　原引保留

> To assess the soundness of interpretations, we randomly sample 100 (Q, In ) pairs, and ask two external annotators to judge whether or not In reasonably follows from question Q.

### C2　平衡　·　1

反馈分类18例均分三标签，验证题两端各50。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)　分页文本　原引保留

> comments), and elicit judgments with Prompt C.1 on Rs using eighteen manually selected in-context examples split evenly across the three labels. The

### C3　恒定　·　1

各模型限五句贪心，所有题均不附帖正文。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=10)　分页文本　本轮定位

> We also do not use the post body of Reddit posts as additional context in our experiments. Some posts have no text in their body and some have large paragraphs. To ensure a level playing field across all questions, we opt not to use the added context in posts where it is available.

### C4　匹配　·　1

嵌入相似度阈值建图再选极大团代表去除重复候选。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)　分页文本　本轮定位

> To deduplicate generated interpretations, we embed each I using NV-Embed-7B (Lee et al., 2024) and then compute pairwise cosine similarity between all interpretations (Instruction D.2). We then construct a graph G where nodes are generated interpretations I1 ...In and edges e(Ii , Ij ) are drawn between interpretations with cosine similarity above θ = 0.85.

### C6　盲法　·　1

判断解释合理性时不告知人或模型来源，第一组也不见回复。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)　分页文本　原引保留

> The annotators were provided no other context beyond the question and interpretation, nor were they told whether the interpretation was generated by a model or human.

### E5　提示编制与评分线索的影响　·　1

专家改写和解释评分均给统一指引。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=5)　分页文本　原引保留

> Annotators were instructed to eliminate any ambiguity, underspecificity, or vagueness in the original question.

### F1　统计结论效度　·　1

两独立样本t检验及反馈、熵相关有显著性信息。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> A twosample t-test on the difference of mean entropy of annotator distributions between THREAD - LOWENTROPY and THREAD - HIGH - ENTROPY reveals that THREAD - HIGH - ENTROPY has higher mean entropy than THREAD - LOW- ENTROPY for both annotators (p &lt; 0.001).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> There is a statistically significant positive Pearson correlation (ρ = 0.44, p &lt; 0.0001) between the entropy of the thread interpretation distribution and the proportion of comments that receive asker feedback.

### F2　内部效度　·　1

只给外部评分者题和解释，剥离读前评论及发言时间影响后验证熵差，限测量环节。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> This study controls for platform-specific factors that may influence inducing an interpretation distribution from comments in a thread. 10 Annotators received only the question and SI , the interpretation space.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> For example, the point in time that an answerer responds may affect the interpretation they choose since they may read comments posted earlier.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> To validate that this method meaningfully approximates poorly-posedness, we select the fifty questions with the lowest entropy interpretation distributions (LOW- ENTROPY) and the fifty questions with the highest entropy (HIGH - ENTROPY). Two native English speakers score each interpretation I in SI on a 1–5 scale indicating the likelihood that I aligns with the question asker’s information need

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> A twosample t-test on the difference of mean entropy of annotator distributions between THREAD - LOWENTROPY and THREAD - HIGH - ENTROPY reveals that THREAD - HIGH - ENTROPY has higher mean entropy than THREAD - LOW- ENTROPY for both annotators (p &lt; 0.001).

### F3　构念效度　·　1

解释及抽取校验含κ=.70和.82，另高低熵外部验证。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=6)　分页文本　原引保留

> 7 Annotators judge 76% of interpretations as sound, with a Cohen’s Kappa of κ = 0.7.

### F4　外部效度　·　1

跨十二模型，局限英语单社区和回溯信息。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)　分页文本　本轮定位

> We include 12 instructiontuned models of various sizes and configurations, including proprietary and open source models:

### G1　分析单位　·　1

评论按赞数加权再题内聚合，模型覆盖逐题算后平均。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　原引保留

> For each question, we apply softmax to the distribution of annotator scores for all interpretations and compute its entropy (Appendix F).

### G3　材料作为随机效应　·　1

各评分者按题算熵后对两组问题作t推断，限两端题样本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> To validate that this method meaningfully approximates poorly-posedness, we select the fifty questions with the lowest entropy interpretation distributions (LOW- ENTROPY) and the fifty questions with the highest entropy (HIGH - ENTROPY). Two native English speakers score each interpretation I in SI on a 1–5 scale indicating the likelihood that I aligns with the question asker’s information need

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=7)　分页文本　本轮定位

> A twosample t-test on the difference of mean entropy of annotator distributions between THREAD - LOWENTROPY and THREAD - HIGH - ENTROPY reveals that THREAD - HIGH - ENTROPY has higher mean entropy than THREAD - LOW- ENTROPY for both annotators (p &lt; 0.001).

### G5　研究者自由度　·　1

题长、票数、句式过滤，按反馈抽题，设去重阈值。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=14)　分页文本　原引保留

> C Data Filtering Using the PushShift dump of r/NoStupidQuestions containing posts till 2022,12 we filter out all posts with (1) deleted titles, (2) titles less than four characters and (3) less than five upvotes.

### J5　少样本示例选择与排列　·　1

分类18例均分三类；证据抽取正文称三例而附录可见四例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=4)　分页文本　原引保留

> (just 7% of all comments), and elicit judgments with Prompt C.1 on Rs using eighteen manually selected in-context examples split evenly across the three labels.

### J8　解码采样与随机波动　·　1

主问答明确贪心解码。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)　分页文本　原引保留

> Models are prompted to respond in five sentences or less (Prompt D.4) in a zero-shot setup with greedy decoding, indirectly forcing them to adopt their likely interpretations instead of hedging or providing a deluge of information.

### J14　结构化输出与格式约束　·　1

分类标签与结束标记、编号问题列表、证据片段或NONE。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=15)　分页文本　本轮定位

> Output those interpretations as unambiguous questions in a numbered list. Make sure your interpretations are specific and as clear as possible, and are as diverse as possible. If the user’s information need is already clear from their question, output ’NONE’. Otherwise, output the numbered list and nothing else.

### J16　模型作为被试的范式定位　·　1

以真实人类问答行为对照模型解释选择与覆盖。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)　分页文本　原引保留

> We construct an interpretation-model answer matrix M by using the same interpretation matching method used for human comments (§5) and compute a model interpretation distribution by summing across rows in M and applying softmax. Models, like humans, produce high entropy interpretation distributions on poorly-posed questions. We plot human interpretation distribution entropy (capturing question poorly-posedness) against human-model (hi and mi , respectively) distribution similarity (Figure 4) as measured by 1 − d(hi , mi ) where d is the Jensen-Shannon distance between mi and hi . When questions were poorly posed (high human entropy), model answers

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=9)　分页文本　原引保留

> how comprehensive an average model answer is. gpt-4o-mini narrowly emerged as the model addressing the largest portion of SI for questions (Table 1). We compute this metric for human an- swer threads as well to compare whether humans or models tend to address more interpretations per individual response. On average, individual human answerers addressed 44% of the interpretation space in an answer, while models addressed 77%. In doing so, models do tend to include at least some information targeting the dominant interpretation converged on by humans, but are “recalloriented” with respect to the interpretation space, because they simply address a higher proportion of the space in an answer, in an attempt to satisfy

### J19　评估可复现性与版本依赖　·　1

列出两种GPT-4o日期快照和具体指令模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_100.pdf#page=8)　分页文本　本轮定位

> 8B and 70B llama-3-instruct (Dubey et al., 2024), 2B and 8B granite-3.0-instruct (Granite Team, 2024), phi-3.5-mini-instruct and Phi-3-medium-128k-instruct (Abdin et al., 2024), ministral-8b-instruct-2410 (Mistral AI, 2024), athene-v2-chat (NexusFlow, 2024), gpt-4o-mini-2024-07-18, and gpt-4o-2024-08-06 (OpenAI, 2024).

