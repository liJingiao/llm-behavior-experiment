# 049　Quantifying the Persona Effect in LLM Simulations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_049.txt)　·　[历史编码 MD](../../../../../coding/results/article_049_coding.md)

**19 个物理页，35 项有证据，30 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- 用未汇总的人类标注拟合含文本随机截距的混合模型，逐变量移除检贡献。
- 四任务比较同材料有无人物资料的个人预测，按人类分歧分类及均值配额抽取，比较跨模型平均误差改善与类别差异。
- 另在ANES交叉问题和两类资料，比较目标与预测R²，再测资料排列和改写。

**与旧记录对照**　旧MD和二值库均依正文概称零示范。第14页EPIC印刷模板实有两对带标签样例，故仅该模板计J5，不能保证运行代码相同。按材料四类恢复B1/B3，低目标时常跌至零支持E6。保留R²两种模型不可直接互比的限制。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 改变人物资料有无，比较个人标注预测。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 用R²、κ、MAE和宏F1看预测表现及改善。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10) | 文本差异以随机截距控制，比较时尽量用同一提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 文本差异与类别严重不均衡分别以混合模型和按均值配额处理。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7) | 按人类标注的熵和标准差四类检验资料带来的误差改善差异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=8) | 目标和预测R²回归不分解资料经中间机制的效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 人物操作是前置个人信息，再从下一词元读选项与个人标注对照。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15) | 有无人物及ANES两种变量组合，21题构成42种配置。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15) | 多指标和同义改写验证模拟效果，并在不同任务复测。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 全部成绩由同一人机预测与标注对计算，无独立评审同一输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 按原始标注分歧形成互斥四类材料，独立抽文比较，不是随机分派。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 每个入样文本重复给有资料和无资料提示。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 同一文本只属一类熵和离散度组合，却在有无人物信息下重复预测。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7) | 模型与资料有无交叉，另有每道调查题配两套资料。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 合并六模型测试总体差，分类分析也跨四模型平均资料效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7) | 对差值做方差分析再两两比较，检验资料收益是否随分歧类别改变。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 按均值分箱抽样，所有抽到的文本都做两提示，未在箱内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=19) | 五种排列无拉丁方位置约束说明。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7) | 人物与标注为观察关联，未以自然处理、断点识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7) | 每均值箱随机150，ANES另有随机下采样。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 为控制类别失衡每箱同数，每类600。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 题目和选项尽量统一，各模型系统与前缀放置方式仍有差别。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 各类按非目标的平均标注值分四箱等额抽取，减弱标签构成差异。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15) | 控制文本身份随机截距，另回归逐个移除变量看其他项给定时的增量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10) | 公开数据事前匿名不等于对评估者屏蔽模型或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 两次对应处理不同，未按顺序检练习或后次学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15) | 未报告比较两种提示时重置上下文或前一条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7) | 按已有标签离散程度分组，未变更目标判断的参照或锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=19) | 改人物属性先后次序看预测稳健性，未调答案位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=18) | 有同意度问题和同标签例子，未测默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 高低标准差描述标注者群体分歧，无个人端点中点风格检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 冒犯程度题有任务目的解释，未筛除研究意图线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 统一题文、选项与资料措辞，尽量照原问题呈现。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=16) | 明确指出目标R²低于0.1时预测R²常掉到0，表4多项近零，限拟合指标下界。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=4) | 标注者效应敏感性未检同来源的资料与标签造成的共同方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7) | 自助1000次，按类别做单因素方差分析和Tukey。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15) | 同样本移除资料作对照，核对顺序及等义改写，另减轻类别失衡。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=8) | 以各人的实际回答评估模拟一致性，并对照人类资料的可解释方差，非完整构念证明。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10) | 两种标注任务重检类别效应，说明美国英语范围限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6) | 保留每文本多个标注，预测比对个人标签，再按模型或材料类汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 文本随机截距，试加标注者差异后简化。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=4) | 逐文本随机截距直接纳入材料间变异，限RQ1等混合回归。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7) | 样本数依成本与分箱，未按功效或精度推算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15) | 说明抽样成本、排除漏答、随机下采样及部分资料因格式未纳入。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=1)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10) | 提供代码计划和研究问题，未见预注册或预定、探索划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15) | 变动属性介绍的顺序，未交换答案或候选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 下一词元分类对照人类，无裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 立场是被模拟者资料，未施加用户意见压力测迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15) | GPT-4生成改写模板，不作为自评裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 正文称零样本，但EPIC模板在待答题前实际列两组带yes标签的消息回复，按实例呈现计。未核代码是否同版。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=19) | 五套资料次序和五套等义改写在两数据源上复测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15) | 属性先后未涉及长上下文目标深度或截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 预测一个词元和四位量化不是温度、采样或同条件解码重复。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 选择单个标签，未测重复循环、提前结束或实测截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 用下一词元预测标签，未测标签分词边界或长短概率失衡。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10) | 讨论预训练语料社会偏差，未核公开标注数据与训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=9) | 低可预测时表现近零，无公开基准跨代趋顶诊断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 指定回答槽并读下一词元，未检查指令遵循或格式失败率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 各模板限定A至E或A/B，答案槽读取下一词元。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 毒性标注和潜在滥用讨论不测试安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7) | 明确模拟人类标注与调查回答，并使用实际个人参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=17) | 只概括7B和13B弱于70B，图4拟合目标与预测R²，未检参数量关系或规模阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 现成偏好调优模型与线性基线对照，未优化代理后核查真实目标偏离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=16) | 表2与4明确GPT-4-0613和GPT-3.5-Turbo-0613等型号。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14) | 多次独立预测而非跨轮回答一致性跟踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=1)　研究人物信息能解释多少标注差异及模型能否利用。摘要的81%以回归可达部分为参照。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=2)　图1同一评论前置两种标注者资料。RQ2至4关注预测增益、分歧类型及调查预测上界。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)　未汇总的十数据集标注拟合混合回归，人物固定、每文本随机截距。试加标注者项，结果接近后未保留，ANES同问例外。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=4)　表1列样本来源、量表、条件和边际R²。NLPositionality一行0.005低于上页文字1.4%下界。未拟人物变量间交互。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　四集各取600，对同样本有无人物资料各预测一次，按个人标注比较R²、κ、MAE或F1，自助1000次；正文称零示范。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　表2六模型。Kumar按熵和标准差中位划四类，每类均值四箱各随机150防失衡。四个70B模型作配对比较并复做礼貌集。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7)　按类计算改善，自助、单因素方差分析与Tukey。ANES去缺答后随机抽600人、21问，每问两种人物信息集。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=8)　图2四类差异，图3以目标R²预测模型R²。0.81为回归斜率，截距−0.09，拟合R²为0.74。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=9)　目标R²低于0.1时预测值常为零。讨论群体标签与个体异质性缺口及美国语境限制。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10)　同类提示尽量沿用人类问题，核措辞次序，注明匿名公开数据，未招募新被试。英语推广和语料偏差只讨论。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=11)　引文含κ、自助法、EPIC与人口信息研究，并非新增分析。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=12)　列Tulu、混合模型R²和个体分歧等依据。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=13)　引文含既有心理模拟及Llama 2。附录开始列预训练模型。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14)　算力及4位量化，基础模型直加提示，聊天与Tulu用系统槽。回看PDF，EPIC模板两组消息回复均明确标irony: yes，与正文零示范冲突。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15)　回归逐一移除人物变量看R²变化。列ANES两版资料，五种排列和五个GPT-4等义模板作稳健性核验。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=16)　表4各模型有无人物资料四任务成绩，含7、13、70B与跨模型平均差。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=17)　图4不同规模模型各自拟合目标与预测R²的线性关系，横轴并非参数量。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=18)　表5列21个ANES目标、量尺与第一版提示的目标R²。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=19)　表6四种70B模型在Kumar和ANES上逐种变量次序及等义改写检验，给出默认与无资料条件。

## 已采纳的英文证据

### A1　自变量　·　1

改变人物资料有无，比较个人标注预测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　本轮定位

> We prompt the LLMs twice: once with persona variables, and once without, to zeroshot predict individual annotations on AnnotatorwithAttitude (Sap et al., 2022), Kumar et al. (2021), EPIC (Frenda et al., 2023) and the politeness rating task in POPQUORN (Pei and Jurgens, 2023).

### A2　因变量　·　1

用R²、κ、MAE和宏F1看预测表现及改善。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　原引保留

> To evaluate, we compare model predictions with individual human annotations using R2 value, Cohen’s Kappa (Cohen, 1960), mean absolute error (MAE) for multi-class classification or macro F1 score for binary classification, given the class imbalance in Frenda et al. (2023). Our primary objective is to observe the performance changes induced by persona prompting, rather than focusing on the

### A3　控制变量　·　1

文本差异以随机截距控制，比较时尽量用同一提示。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)　分页文本　本轮定位

> We employ a mixed-effect linear regression model3 to assess how much variance in annotation can be explained by persona variables (fixed effect), while controlling for the text-specific variability in the text sample (random effect) by fitting a random intercept for each text.

### A4　混淆变量　·　1

文本差异与类别严重不均衡分别以混合模型和按均值配额处理。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)　分页文本　本轮定位

> We employ a mixed-effect linear regression model3 to assess how much variance in annotation can be explained by persona variables (fixed effect), while controlling for the text-specific variability in the text sample (random effect) by fitting a random intercept for each text.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> Then, we further stratify samples from each category into four bins according to their average annotation value. We then randomly sample 150 from each bin, culminating in a total of 600 samples per category. This approach is implemented to mitigate extreme class imbalances within certain categories.

### A5　调节变量　·　1

按人类标注的熵和标准差四类检验资料带来的误差改善差异。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7)　分页文本　本轮定位

> Additionally, to determine whether there are statistically significant differences in improvements across the four categories, we perform a one-way ANOVA and find significant differences in the improvements. Finally, we conduct Tukey’s range test for each pair of categories. For Kumar et al. (2021), the high entropylow standard deviation category statistically significantly outperforms the other three categories, while the differences between the other three categories are not significant.

### A7　操作性定义　·　1

人物操作是前置个人信息，再从下一词元读选项与个人标注对照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　本轮定位

> We prompt the LLMs twice: once with persona variables, and once without, to zeroshot predict individual annotations on AnnotatorwithAttitude (Sap et al., 2022), Kumar et al. (2021), EPIC (Frenda et al., 2023) and the politeness rating task in POPQUORN (Pei and Jurgens, 2023).

### A8　水平数与类型　·　1

有无人物及ANES两种变量组合，21题构成42种配置。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7)　分页文本　原引保留

> Each question is paired with two levels of persona variables, resulting in 42 combinations of persona variables and questions, each with a different level of target R2 (see Section C for details).

### A9　单一操作化的风险　·　1

多指标和同义改写验证模拟效果，并在不同任务复测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　本轮定位

> To evaluate, we compare model predictions with individual human annotations using R2 value, Cohen’s Kappa (Cohen, 1960), mean absolute error (MAE) for multi-class classification or macro F1 score for binary classification, given the class imbalance in Frenda et al. (2023).

### B1　不同实验单位间的条件比较　·　1

按原始标注分歧形成互斥四类材料，独立抽文比较，不是随机分派。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> Then, we further stratify samples from each category into four bins according to their average annotation value. We then randomly sample 150 from each bin, culminating in a total of 600 samples per category. This approach is implemented to mitigate extreme class imbalances within certain categories.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> We create a new subsample of the dataset with four categories: low entropy-low standard deviation (most annotators agree with one another and the magnitude of the disagreement is small, e.g. 1, 1, 1, 1, 2); low entropy-high standard deviation (e.g. 0, 4, 4, 4, 0); high entropy-low standard deviation (e.g. 1, 1, 2, 2, 3); and high entropyhigh standard deviation (e.g. 0, 1, 2, 3, 4).

### B2　同一实验单位的配对与重复测量　·　1

每个入样文本重复给有资料和无资料提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　本轮定位

> We prompt the LLMs twice: once with persona variables, and once without, to zeroshot predict individual annotations on AnnotatorwithAttitude (Sap et al., 2022), Kumar et al. (2021), EPIC (Frenda et al., 2023) and the politeness rating task in POPQUORN (Pei and Jurgens, 2023).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> We then run the LLMs twice, once with persona prompting, once without, in the same setting as described in Section 4, on Llama-2-70b, Llama-2-70b-chat, Tulu-2-70b, and Tulu-2-dpo-70b.

### B3　混合设计　·　1

同一文本只属一类熵和离散度组合，却在有无人物信息下重复预测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> Then, we further stratify samples from each category into four bins according to their average annotation value. We then randomly sample 150 from each bin, culminating in a total of 600 samples per category. This approach is implemented to mitigate extreme class imbalances within certain categories.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> We create a new subsample of the dataset with four categories: low entropy-low standard deviation (most annotators agree with one another and the magnitude of the disagreement is small, e.g. 1, 1, 1, 1, 2); low entropy-high standard deviation (e.g. 0, 4, 4, 4, 0); high entropy-low standard deviation (e.g. 1, 1, 2, 2, 3); and high entropyhigh standard deviation (e.g. 0, 1, 2, 3, 4).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> We then run the LLMs twice, once with persona prompting, once without, in the same setting as described in Section 4, on Llama-2-70b, Llama-2-70b-chat, Tulu-2-70b, and Tulu-2-dpo-70b.

### B4　因子设计　·　1

模型与资料有无交叉，另有每道调查题配两套资料。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> We create a new subsample of the dataset with four categories: low entropy-low standard deviation (most annotators agree with one another and the magnitude of the disagreement is small, e.g. 1, 1, 1, 1, 2); low entropy-high standard deviation (e.g. 0, 4, 4, 4, 0); high entropy-low standard deviation (e.g. 1, 1, 2, 2, 3); and high entropyhigh standard deviation (e.g. 0, 1, 2, 3, 4).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> We then run the LLMs twice, once with persona prompting, once without, in the same setting as described in Section 4, on Llama-2-70b, Llama-2-70b-chat, Tulu-2-70b, and Tulu-2-dpo-70b.

### B5　主效应　·　1

合并六模型测试总体差，分类分析也跨四模型平均资料效应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　原引保留

> Result We show in Figure 2a the mean improvement in MAE between models with and without persona prompting, averaged across the four models, in each of the four categories, with darker color indicating a greater degree of improvement in predictions when persona prompting is used. To reduce the possibility of finding a dataset-specific effect, we also repeat the same experiment on POPQUORN-Politeness dataset (Pei and Jurgens,

### B6　交互作用　·　1

对差值做方差分析再两两比较，检验资料收益是否随分歧类别改变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7)　分页文本　本轮定位

> Additionally, to determine whether there are statistically significant differences in improvements across the four categories, we perform a one-way ANOVA and find significant differences in the improvements. Finally, we conduct Tukey’s range test for each pair of categories. For Kumar et al. (2021), the high entropylow standard deviation category statistically significantly outperforms the other three categories, while the differences between the other three categories are not significant.

### C1　随机化　·　1

每均值箱随机150，ANES另有随机下采样。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　原引保留

> We then randomly sample 150 from each bin, culminating in a total of 600 samples per category.

### C2　平衡　·　1

为控制类别失衡每箱同数，每类600。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> Then, we further stratify samples from each category into four bins according to their average annotation value. We then randomly sample 150 from each bin, culminating in a total of 600 samples per category. This approach is implemented to mitigate extreme class imbalances within certain categories.

### C3　恒定　·　1

题目和选项尽量统一，各模型系统与前缀放置方式仍有差别。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10)　分页文本　本轮定位

> Instead, we presented the same prompts with persona information using language that closely mirrors how questions were asked of human participants. We believe this constitutes a fair setting for comparing LLMs.

### C4　匹配　·　1

各类按非目标的平均标注值分四箱等额抽取，减弱标签构成差异。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> Then, we further stratify samples from each category into four bins according to their average annotation value. We then randomly sample 150 from each bin, culminating in a total of 600 samples per category. This approach is implemented to mitigate extreme class imbalances within certain categories.

### C5　纳入为变量　·　1

控制文本身份随机截距，另回归逐个移除变量看其他项给定时的增量。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)　分页文本　本轮定位

> We employ a mixed-effect linear regression model3 to assess how much variance in annotation can be explained by persona variables (fixed effect), while controlling for the text-specific variability in the text sample (random effect) by fitting a random intercept for each text.

### E1　位置与顺序偏差　·　1

改人物属性先后次序看预测稳健性，未调答案位置。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15)　分页文本　本轮定位

> Specifically, we alter the order of the persona variables in the prompt across five configurations (Order 1-5) or use GPT-4 to come up with five distinct paraphrases of the prompt template, each intended to maintain the same semantic meaning (Semantics 1-5).

### E5　提示编制与评分线索的影响　·　1

统一题文、选项与资料措辞，尽量照原问题呈现。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=10)　分页文本　本轮定位

> Instead, we presented the same prompts with persona information using language that closely mirrors how questions were asked of human participants. We believe this constitutes a fair setting for comparing LLMs.

### E6　天花板与地板效应　·　1

明确指出目标R²低于0.1时预测R²常掉到0，表4多项近零，限拟合指标下界。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=9)　分页文本　本轮定位

> Alarmingly, when the target R2 value falls below 0.1, the predicted R2 often drops to zero.

### F1　统计结论效度　·　1

自助1000次，按类别做单因素方差分析和Tukey。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7)　分页文本　原引保留

> Additionally, to determine whether there are statistically significant differences in improvements across the four categories, we perform a one-way ANOVA and find significant differences in the improvements.

### F2　内部效度　·　1

同样本移除资料作对照，核对顺序及等义改写，另减轻类别失衡。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　本轮定位

> We prompt the LLMs twice: once with persona variables, and once without, to zeroshot predict individual annotations on AnnotatorwithAttitude (Sap et al., 2022), Kumar et al. (2021), EPIC (Frenda et al., 2023) and the politeness rating task in POPQUORN (Pei and Jurgens, 2023).

### F3　构念效度　·　1

以各人的实际回答评估模拟一致性，并对照人类资料的可解释方差，非完整构念证明。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　本轮定位

> To evaluate, we compare model predictions with individual human annotations using R2 value, Cohen’s Kappa (Cohen, 1960), mean absolute error (MAE) for multi-class classification or macro F1 score for binary classification, given the class imbalance in Frenda et al. (2023).

### F4　外部效度　·　1

两种标注任务重检类别效应，说明美国英语范围限制。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　本轮定位

> To reduce the possibility of finding a dataset-specific effect, we also repeat the same experiment on POPQUORN-Politeness dataset (Pei and Jurgens, 2023), and show the same plot Figure 2b.

### G1　分析单位　·　1

保留每文本多个标注，预测比对个人标签，再按模型或材料类汇总。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=4)　分页文本　本轮定位

> The “Size” column specifies the number of text samples (N ) and the average number of annotators per sample (A), alongside the geographical location of the annotators.

### G2　随机效应　·　1

文本随机截距，试加标注者差异后简化。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)　分页文本　本轮定位

> We employ a mixed-effect linear regression model3 to assess how much variance in annotation can be explained by persona variables (fixed effect), while controlling for the text-specific variability in the text sample (random effect) by fitting a random intercept for each text.

### G3　材料作为随机效应　·　1

逐文本随机截距直接纳入材料间变异，限RQ1等混合回归。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=3)　分页文本　本轮定位

> We employ a mixed-effect linear regression model3 to assess how much variance in annotation can be explained by persona variables (fixed effect), while controlling for the text-specific variability in the text sample (random effect) by fitting a random intercept for each text.

### G5　研究者自由度　·　1

说明抽样成本、排除漏答、随机下采样及部分资料因格式未纳入。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=7)　分页文本　原引保留

> After filtering out respondents who did not answer some of the questions of interest and performing random downsampling, we arrive at a sample size of 600 human respondents and 21 questions.

### J5　少样本示例选择与排列　·　1

正文称零样本，但EPIC模板在待答题前实际列两组带yes标签的消息回复，按实例呈现计。未核代码是否同版。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=14)　分页文本　本轮定位

> For instance, message: "if ur homeless u probably wouldn’t have a phone." reply: "Yes, and all your belongings would be in a handkerchief tied at the end of a stick." --&gt; irony: yes message: "if ur homeless u probably wouldn’t have a phone." reply: "Yes, you’re right."--&gt; irony: yes **Question**: Is the reply ironic in the following message and reply pair?

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　本轮定位

> As depicted in Figure 1, we prepend each text sample with persona variables in a zero-shot prompting setup.

### J6　提示敏感性　·　1

五套资料次序和五套等义改写在两数据源上复测。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=15)　分页文本　本轮定位

> Specifically, we alter the order of the persona variables in the prompt across five configurations (Order 1-5) or use GPT-4 to come up with five distinct paraphrases of the prompt template, each intended to maintain the same semantic meaning (Semantics 1-5).

### J14　结构化输出与格式约束　·　1

各模板限定A至E或A/B，答案槽读取下一词元。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　原引保留

> descriptions to the extent possible, adopt a multiplechoice format, include a description of the question and the answer choices, and predict only the next token as the model’s response, as done in prior work (Santurkar et al., 2023; Durmus et al., 2023).

### J16　模型作为被试的范式定位　·　1

明确模拟人类标注与调查回答，并使用实际个人参照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=5)　分页文本　本轮定位

> To evaluate, we compare model predictions with individual human annotations using R2 value, Cohen’s Kappa (Cohen, 1960), mean absolute error (MAE) for multi-class classification or macro F1 score for binary classification, given the class imbalance in Frenda et al. (2023).

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=2)　分页文本　本轮定位

> Figure 1: Illustration of persona prompting. We prepend the persona information of an annotator before the text sample and task description to investigate the capacity of LLMs to simulate diverse perspectives in subjective NLP tasks.

### J19　评估可复现性与版本依赖　·　1

表2与4明确GPT-4-0613和GPT-3.5-Turbo-0613等型号。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_049.pdf#page=6)　分页文本　原引保留

> (2021) R2 ↑ κ↑ MAE ↓ - GPT-4-0613 +Persona GPT-3.5-Turbo-0613 +Persona Llama-2-70b +Persona Llama-2-70b-chat +Persona Tulu-2-70b +Persona Tulu-2-dpo-70b +Persona

