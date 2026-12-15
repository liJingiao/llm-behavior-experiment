# 160　Do Language Models Exhibit the Same Cognitive Biases in Problem Solving as Human Learners?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_160.txt)　·　[历史编码 MD](../../../../../coding/results/article_160_coding.md)

**17 个物理页，35 项有证据，30 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 从MathWorld抽谓词和参数，生成匹配的三组条件对，经GPT校对、完整性筛选和三作者抽查，质检题并入正式题
- 同式改关系词，同式换转移或比较，同答案换三位操作数引入进位；每试验500对，零样例直接、两段推理和儿童角色提示
- 抽首数，算配对正确率差，双侧配对t及偏差内BH，分步数作图，另以原大学生题对照；公共语料只能做代理

**与旧记录对照**　旧MD漏记作者参与校对抽查，把步数分层和效应变化等同于缺乏调节检验。按题间步数与题内改写结构补判。表2方向及显著性标注有疑点，表4另采p&lt;0.001加粗，未把三种偏差都解读为人机相同。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 逐层换比较词、事件结构和进位 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 抽首个数字，相符记1，对内准确率差为偏差量 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 统一解码上限，进位题配同答案同位数 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 姓名可能改表现而逐句匹配，大数减小直接提取答案的机会 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 步数增加时转移相对比较优势在两类模型中反向变化 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=17) | 训练分布与心理模型是解释推测，未检验中间路径 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 以等义反向关系词和正向正确率差实现一致性偏差 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 区分基座和指令版，进位分无或至少一次 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=17) | 一致性在新造题与原大学生八对题分别估计，附记外推限制 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 限校对输出，先核句数和关系词再由作者独立按改动标准复核，前道核验未说明自动化程度 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 不同题对分属不同步数，图3和4按组直接比较 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 同一对的两个变体都在同一模型评测 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 题对间步数与题对内一致性同时进入图3 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 模型与提示、题型成组合，GPT4直接条件缺格 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 表2在各模型和提示内总报一致与不一致条件正确率，合并图3所分的一至五步，限步数这一维度 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 直接比较指令微调在不同提示下放大的偏差，另有步数反向趋势，未作交互检验 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 按步数拆已有结果，未先分块再分派处理 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 三类提示不按拉丁方轮换 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=9) | 生成配对干预，公共题库比例未构成自然实验 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 均匀抽谓词、关系形式等生成刺激 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 一题对内两个处理各一题，非顺序平衡 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 同贪婪及256上限，进位比较限三位数和同答案 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 转移与比较匹配同算式同姓名 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 步数是另考察的偏差强度因素，未调整额外协变量；BH只校正多重检验 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 三位作者独审，未报告遮蔽题型或来源 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 推理步数指题内结构，无重复练题学习轨迹 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 零样例及二次提示都未交代跨题重置 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 三位数用来防直接提取，未比较背景范围对同一判断的影响 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 比较谓词在句中位置可变，无位置偏差分析或平衡 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 求数值，无赞同倾向检测 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 二元正确性非等级量表中点偏好 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 校对禁止求解，无筛查实验目的线索 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 按模型类型统一答案槽和处理语，作者按共同二元标准验题 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=17) | 表2 GPT4推理有无进位均99.6%，表5部分行双零，未量化饱和影响 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 复核题面保真，无同源关系偏差估计 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 双侧配对t，按偏差族控制FDR；表2个别方向待核 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 配对只动目标层，隔离事件和计算特征 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 逐类核算式、同义关系、进位与答案，报告100例误率 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=10) | 涉及LLaMA、Mistral和GPT，限英文，未主张等同儿童内部过程 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 每组500题对，按对聚合正确性差 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 配对检验无题目随机斜率或截距 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 用抽取的题对差作配对t推断单位，无题随机效应 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 100质检加400，未按功效或精度论证 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 校对完整性失败弃题，首十例出错则重建再查 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 预定操作流程未构成注册，附录分层未明确事先或探索 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 开放数值答案无候选位置 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 正确性按首数，未研究裁判长答偏好 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 无用户立场或质疑操作 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | GPT校题未给自身答题打分 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=10) | 三种零样例均不加示范 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 同一比较关系仅改主客体及关系词，直接检验等义题面敏感性 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 按推理步数分层无长上下文证据移位 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 正式作答贪婪，校对温度零 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 限定长度与句数核验未实测截断、重复或提前终止 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8) | 三位数控制记忆，未测数字分词或概率 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 主实验专门生成未取自公开题库以降重叠，原八对另作补充，未检验实际训练集 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=17) | 新题局部满分未检验公开榜单代际饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 仅校对环节要求只改语法，核句数与关系词保真并按二元标准判违规 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 阿拉伯数答案槽和首数解析 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 校对禁止答题非安全边界试验 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=17) | 以儿童偏差为目标，另原题效应量对照大学生较多错误组 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 列三档LLaMA2，未考察规模曲线或跃迁 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15) | 根据校题失败修流水线，无代理优化后真实表现比较 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7) | 开放LLaMA2按规模及基础或Chat可定位，商业API未标日期 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16) | 思维链再问答案，无多轮记忆变化分析 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=1)　问语言模型是否重现儿童算术应用题偏差，三阶段分别为理解、规划和执行。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=2)　以认知研究为锚，在对应层改变单个特征，列出关系词一致、转移与比较、进借位三项。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=3)　苹果题说明同算式不同情境，明确另造题减训练重叠，脚注用大数降低记忆提取。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=4)　MathWorld以谓词属性表示关系，模板和校正分开，限线性推理链。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=5)　均匀抽步数、词项、数值及模板，越界重抽。图2生成示例中另引入箱数等条件。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　每试验500对含质检100，精确匹配算CATE，区分直接、思维链与儿童角色。校正错误反转关系被过滤。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　表2按模型与提示列三偏差。首次数字解析、二次提示、贪婪256上限，配对t与按偏差的BH。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8)　转移与比较配同名同算式，进位用三位数、同结果。文称进位23试验仅1显著，表2中70B直接条件95.2减96.2应为负1，刊为正1；进位栏未见显著粗体，最小p为0.006，按23项BH门槛未见通过，保留疑点。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=9)　用三个公共题库代理分布，人工查100/433转移题并外推，不能确认训练集真实构成。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=10)　只比偏差出现，不比儿童绝对水平；英语限制、不用上下文示例，也不声称模型构建心理模型。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=11)　文献列儿童、工作记忆与因果推断方法。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=12)　文献列关系句理解、语法纠错与模拟学习者。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=13)　文献列数值推理、心理模型与算术错误。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=14)　参考文献结束，含Llama2及思维链等。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　校正GPT-3.5温度零，核句数关系词，不合剔除。三人独审10题再各30，双标准。图3分步数。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16)　儿童角色CoT同解码，表4按p小于0.001标粗。图4比较偏差随步数在基座和指令版走势相反。另测大学生原研究八对。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=17)　表5原题Mixtral指令版效应37.5个百分点，接近大学生错误较多组38，但p为0.08，作者保留心理模型解释。

## 已采纳的英文证据

### A1　自变量　·　1

逐层换比较词、事件结构和进位

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> For instance, in §5.2 we vary the problem text without affecting the mental model, arithmetic expression or answer.

### A2　因变量　·　1

抽首个数字，相符记1，对内准确率差为偏差量

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　原引保留

> Table 2. Accuracy, conditional average treatment effect (CATE), and statistical significance (p-value) on math word problems generated for the three tests detailed in §5.2, §5.3 and §5.4. ‘Co’ denotes consistent, ‘InCo’ inconsistent, ‘T’ transfer, ‘C’ comparison, ‘Ca’ carry, and ‘NCa’ no carry conditions. Results are separated by whether the prompting method is direct or chain-of-thought (CoT). ‘Chat’ and ‘Inst.’ indicate the instruction-tuned versions of the models. CATE values are bolded when significant, controlling for false discovery rate at level α=0.05. Results from an additional prompting strategy, child-persona prompting, are presented in Table 4.

### A3　控制变量　·　1

统一解码上限，进位题配同答案同位数

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　原引保留

> appending “Let’s think step by step” to the input. Then, the model is re-prompted to generate the final answer, which is extracted from the output as in the direct case. Responses are generated with greedy decoding and a maximum length of 256 tokens. After obtaining the model’s predictions, we

### A4　混淆变量　·　1

姓名可能改表现而逐句匹配，大数减小直接提取答案的机会

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8)　分页文本　原引保留

> updated through a transfer with some other agent. The problems resemble each other in linguistic form as much as possible. In particular, we make sure that the same agent names are introduced in each sentence across the two problems, in order to account for variance in performance stemming from such choices (Goodarzi et al., 2023). Consistent or inconsistent forms of comparison are sampled uniformly at random.

### A5　调节变量　·　1

步数增加时转移相对比较优势在两类模型中反向变化

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16)　分页文本　本轮定位

> 4 we show how the CATE of the transfer vs comparison bias varies with the number of reasoning steps in the problems for the CoT setting. Interestingly, we observe that the CATE sizes increase with the number of reasoning steps for the instruction-tuned models, whereas they decrease for the pretrained-only base models.

### A7　操作性定义　·　1

以等义反向关系词和正向正确率差实现一致性偏差

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> The two values x and x′ are defined such that positive CATEs are consistent with human biases.

### A8　水平数与类型　·　1

区分基座和指令版，进位分无或至少一次

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> We consider both the pretrained-only and instruction-tuned versions for the LLaMA2, Mistral and Mixtral models.

### A9　单一操作化的风险　·　1

一致性在新造题与原大学生八对题分别估计，附记外推限制

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16)　分页文本　本轮定位

> In Table 5 we present the results on a few selected models when evaluated on the data from the study by Hegarty et al. (1995). Theirs was the only background study for which we were able to obtain the data that was used. The dataset contains eight problem pairs and targets the consistency bias.

### A10　单一方法的风险　·　1

限校对输出，先核句数和关系词再由作者独立按改动标准复核，前道核验未说明自动化程度

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　本轮定位

> We carry out additional integrity checks of the generated problem against the original templated text. In particular, we verify that the sentence count and relational terms (such as “more”) are consistent post error-correction. The problem is discarded if these additional checks are not satisfied.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　本轮定位

> These 10 examples are evaluated independently by three of this paper’s authors.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　本轮定位

> We use two binary evaluation criteria, one assessing the linguistic error correction step (iv) and one assessing testspecific attributes. A problem is deemed to be good according to the former if the generated problem only deviates from the templated text through spelling or grammar correction.

### B1　不同实验单位间的条件比较　·　1

不同题对分属不同步数，图3和4按组直接比较

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　本轮定位

> Note that the problems may have between 1−5 reasoning steps—one for every non-container predicate.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16)　分页文本　本轮定位

> In Fig. 4 we show how the CATE of the transfer vs comparison bias varies with the number of reasoning steps in the problems for the CoT setting. Interestingly, we observe that the CATE sizes increase with the number of reasoning steps for the instruction-tuned models, whereas they decrease for the pretrained-only base models.

### B2　同一实验单位的配对与重复测量　·　1

同一对的两个变体都在同一模型评测

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> a feature X, we want to know whether X has a causal effect on the performance of LLMs. Our generation pipeline enables exact matching of the data: We generate problems in pairs, where the two problems differ only in the value of X. Using this data, we estimate the conditional average

### B3　混合设计　·　1

题对间步数与题对内一致性同时进入图3

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　本轮定位

> The pairs are generated such that the only sentence that varies is that which corresponds to comparison, one being consistent and the other being its analogous inconsistent form.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　本轮定位

> Figure 3. CATE for the consistency effect (§5.2) in CoT-prompted models stratified by number of reasoning steps.

### B4　因子设计　·　1

模型与提示、题型成组合，GPT4直接条件缺格

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> We base our experiments on the problem features discussed in §3 that have been found to have an effect on child performance in solving word problems. Specifically, given such a feature X, we want to know whether X has a causal effect on the performance of LLMs. Our generation pipeline enables exact matching of the data: We generate problems in pairs, where the two problems differ only in the value of X. Using this data, we estimate the conditional average treatment effect (CATE; Imbens and Rubin, 2015)

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> For each of the tests described below we select a specific feature X that is localized to one of the levels, to the extent possible. That is, varying X associated with a particular level should have no effect on the levels above, and minimal effect on the levels below. For instance, in §5.2 we vary the problem text without affecting the mental model, arithmetic expression or answer. Having selected X, we adapt the pipeline (§4.2) to generate example pairs, one with X = x and one with X = x′ . Next, we evaluate the data quality using the procedure described in App. A.2. After quality assurance, we generate a larger sample of 400 additional problem pairs, which (including the quality evaluation set) gives a total of 500 pairs for the tests. We then generate outcomes Y (x) and Y (x′ ) for each of the pairs for a set of selected LLMs. We use LLaMA2 (Touvron et al., 2023) with 7B, 13B and 70B parameters, Mistral 7B (Jiang et al., 2023) and Mixtral 8x7B (Jiang et al., 2024), GPT-3.5 Turbo, and GPT-4 Turbo (OpenAI, 2024). We consider both the pretrained-only and instruction-tuned versions for the LLaMA2, Mistral and Mixtral models. We carry out zero-shot inference with a standard prompt, a chain-ofthought prompt (CoT; Wei et al., 2022), as well as a modified “child-persona” CoT prompt, whose results were similar to those of the CoT setup and are presented in App. B.1. With

### B5　主效应　·　1

表2在各模型和提示内总报一致与不一致条件正确率，合并图3所分的一至五步，限步数这一维度

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　本轮定位

> After quality assurance, we generate a larger sample of 400 additional problem pairs, which (including the quality evaluation set) gives a total of 500 pairs for the tests. We then generate outcomes Y (x) and Y (x′ ) for each of the pairs for a set of selected LLMs.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　本轮定位

> Table 2. Accuracy, conditional average treatment effect (CATE), and statistical significance (p-value) on math word problems generated for the three tests detailed in §5.2, §5.3 and §5.4. ‘Co’ denotes consistent, ‘InCo’ inconsistent, ‘T’ transfer, ‘C’ comparison, ‘Ca’ carry, and ‘NCa’ no carry conditions. Results are separated by whether the prompting method is direct or chain-of-thought (CoT).

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　本轮定位

> Figure 3. CATE for the consistency effect (§5.2) in CoT-prompted models stratified by number of reasoning steps.

### B6　交互作用　·　1

直接比较指令微调在不同提示下放大的偏差，另有步数反向趋势，未作交互检验

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=8)　分页文本　原引保留

> the exception of CoT-prompted pretrained-only Mistral and Mixtral, we observe statistically significant positive CATEs, mirroring biases seen in children’s problem-solving (§3). Further, we note that the instruction-tuned models overall exhibit larger effects than pretrained-only models in the CoT setting, but not in the direct setting. This seems to be the case for the consistency bias as well. Finally, in App. B.2

### C1　随机化　·　1

均匀抽谓词、关系形式等生成刺激

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=5)　分页文本　原引保留

> Next, we sample the predicates; each choice is sampled uniformly at random.

### C2　平衡　·　1

一题对内两个处理各一题，非顺序平衡

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> effect on the levels below. For instance, in §5.2 we vary the problem text without affecting the mental model, arithmetic expression or answer. Having selected X, we adapt the pipeline (§4.2) to generate example pairs, one with X = x and one with X = x′ . Next, we evaluate the data quality using the procedure described in App. A.2. After quality assurance, we generate a larger sample of 400 additional problem pairs, which (including the quality evaluation set) gives a total of 500 pairs for the tests. We then generate outcomes Y (x) and Y (x′ ) for each of the

### C3　恒定　·　1

同贪婪及256上限，进位比较限三位数和同答案

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　原引保留

> appending “Let’s think step by step” to the input. Then, the model is re-prompted to generate the final answer, which is extracted from the output as in the direct case. Responses are generated with greedy decoding and a maximum length of 256 tokens. After obtaining the model’s predictions, we

### C4　匹配　·　1

转移与比较匹配同算式同姓名

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> effect on the levels below. For instance, in §5.2 we vary the problem text without affecting the mental model, arithmetic expression or answer. Having selected X, we adapt the pipeline (§4.2) to generate example pairs, one with X = x and one with X = x′ . Next, we evaluate the data quality using the procedure described in App. A.2. After quality assurance, we generate a larger sample of 400 additional problem pairs, which (including the quality evaluation set) gives a total of 500 pairs for the tests. We then generate outcomes Y (x) and Y (x′ ) for each of the

### E5　提示编制与评分线索的影响　·　1

按模型类型统一答案槽和处理语，作者按共同二元标准验题

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　本轮定位

> The prompt instructs the model to be conservative, i.e., to only correct linguistic errors and awkward phrasings.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　本轮定位

> We use two binary evaluation criteria, one assessing the linguistic error correction step (iv) and one assessing testspecific attributes. A problem is deemed to be good according to the former if the generated problem only deviates from the templated text through spelling or grammar correction.

### E6　天花板与地板效应　·　1

表2 GPT4推理有无进位均99.6%，表5部分行双零，未量化饱和影响

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　本轮定位

> 72.4 73.8 97.0 78.6 97.0 97.8 99.6 71.0 78.6 95.8 75.6 94.6 98.2 99.6 1.4 -4.8 1.2 3.0 2.4 -0.4 0.0 0.514 0.017 0.180 0.162 0.014 0.580 - Table 2. Accuracy

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=17)　分页文本　本轮定位

> Consistency bias Mode Accuracy (%) Model Co InCo CATE p-value Direct Mixtral 8x7B Mixtral 8x7B Instr. GPT-3.5 Turbo 0 12.5 62.5 0 0 62.5 0 12.5 0 0.35 - CoT Mixtral 8x7B Mixtral 8x7B Instr. GPT-4 Turbo 37.5 100 75 12.5 62.5 62.5 25 37.5 12.5 0.35 0.08 0.35 Table 5. Accuracy

### F1　统计结论效度　·　1

双侧配对t，按偏差族控制FDR；表2个别方向待核

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　本轮定位

> After obtaining the model’s predictions, we estimate the CATE and perform a two-tailed paired sample ttest to determine whether the CATE estimate is significantly different from 0. More specifically, the null hypothesis is that the two groups of model accuracy have the same mean. We control the false discovery rate at level α=0.05 using Benjamini and Hochberg’s (1995) procedure, considering all null hypotheses under the same bias as one distinct family.

### F2　内部效度　·　1

配对只动目标层，隔离事件和计算特征

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> a feature X, we want to know whether X has a causal effect on the performance of LLMs. Our generation pipeline enables exact matching of the data: We generate problems in pairs, where the two problems differ only in the value of X. Using this data, we estimate the conditional average

### F3　构念效度　·　1

逐类核算式、同义关系、进位与答案，报告100例误率

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　原引保留

> Transfer vs comparison bias (§5.3). We evaluated data quality according to whether the comparison and transfer problems had the same arithmetic expression and whether they followed the specified problem structure. We also ensured that the agent names and other properties matched. Our pipeline achieved a 0% error rate on both criteria on the 100 evaluated example problems.

### F4　外部效度　·　1

涉及LLaMA、Mistral和GPT，限英文，未主张等同儿童内部过程

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> We consider both the pretrained-only and instruction-tuned versions for the LLaMA2, Mistral and Mixtral models.

### G1　分析单位　·　1

每组500题对，按对聚合正确性差

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　原引保留

> effect on the levels below. For instance, in §5.2 we vary the problem text without affecting the mental model, arithmetic expression or answer. Having selected X, we adapt the pipeline (§4.2) to generate example pairs, one with X = x and one with X = x′ . Next, we evaluate the data quality using the procedure described in App. A.2. After quality assurance, we generate a larger sample of 400 additional problem pairs, which (including the quality evaluation set) gives a total of 500 pairs for the tests. We then generate outcomes Y (x) and Y (x′ ) for each of the

### G3　材料作为随机效应　·　1

用抽取的题对差作配对t推断单位，无题随机效应

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　本轮定位

> After quality assurance, we generate a larger sample of 400 additional problem pairs, which (including the quality evaluation set) gives a total of 500 pairs for the tests. We then generate outcomes Y (x) and Y (x′ ) for each of the pairs for a set of selected LLMs.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　本轮定位

> After obtaining the model’s predictions, we estimate the CATE and perform a two-tailed paired sample ttest to determine whether the CATE estimate is significantly different from 0.

### G5　研究者自由度　·　1

校对完整性失败弃题，首十例出错则重建再查

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　本轮定位

> In particular, we verify that the sentence count and relational terms (such as “more”) are consistent post error-correction. The problem is discarded if these additional checks are not satisfied.

### J6　提示敏感性　·　1

同一比较关系仅改主客体及关系词，直接检验等义题面敏感性

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　本轮定位

> The pairs are generated such that the only sentence that varies is that which corresponds to comparison, one being consistent and the other being its analogous inconsistent form.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　本轮定位

> We evaluated data quality according to whether the two comparison statements actually were consistent and inconsistent forms to express the same comparison relationship.

### J8　解码采样与随机波动　·　1

正式作答贪婪，校对温度零

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　原引保留

> The corrected problem is generated using greedy decoding (temperature=0).

### J11　测试集污染与数据泄漏　·　1

主实验专门生成未取自公开题库以降重叠，原八对另作补充，未检验实际训练集

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=3)　分页文本　本轮定位

> Our experiments on LLMs with respect to the biases just discussed (§5) rely on data generated for the sole purpose of our study. By not using problems from public datasets, previous work or other existing sources it becomes unlikely that our data has been used for training of the models, an increasingly common issue (Dodge et al., 2021; Elazar et al., 2023).

### J13　指令遵循　·　1

仅校对环节要求只改语法，核句数与关系词保真并按二元标准判违规

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　本轮定位

> The prompt instructs the model to be conservative, i.e., to only correct linguistic errors and awkward phrasings.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=15)　分页文本　本轮定位

> We use two binary evaluation criteria, one assessing the linguistic error correction step (iv) and one assessing testspecific attributes. A problem is deemed to be good according to the former if the generated problem only deviates from the templated text through spelling or grammar correction.

### J14　结构化输出与格式约束　·　1

阿拉伯数答案槽和首数解析

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　原引保留

> appending “Let’s think step by step” to the input. Then, the model is re-prompted to generate the final answer, which is extracted from the output as in the direct case. Responses are generated with greedy decoding and a maximum length of 256 tokens. After obtaining the model’s predictions, we

### J16　模型作为被试的范式定位　·　1

以儿童偏差为目标，另原题效应量对照大学生较多错误组

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=16)　分页文本　原引保留

> While we do not obtain significant results, we do get an indication of the absolute effect of the bias as compared to the human subjects in Hegarty et al.’s (1995) study (who were undergraduate college students).

### J19　评估可复现性与版本依赖　·　1

开放LLaMA2按规模及基础或Chat可定位，商业API未标日期

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=6)　分页文本　本轮定位

> We use LLaMA2 (Touvron et al., 2023) with 7B, 13B and 70B parameters, Mistral 7B (Jiang et al., 2023) and Mixtral 8x7B (Jiang et al., 2024), GPT-3.5 Turbo, and GPT-4 Turbo (OpenAI, 2024). We consider both the pretrained-only and instruction-tuned versions for the LLaMA2, Mistral and Mixtral models.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_160.pdf#page=7)　分页文本　本轮定位

> LLaMA2 7B Chat LLaMA2 13B Chat LLaMA2 70B Chat Mistral 7B Instr. Mixtral 8x7B Instr. GPT-3.5 Turbo

