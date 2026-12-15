# 066　Benchmarking Chinese Commonsense Reasoning of LLMs: From Chinese-Specifics to Reasoning-Memorization Correlations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_066.txt)　·　[历史编码 MD](../../../../../coding/results/article_066_coding.md)

**24 个物理页，33 项有证据，32 项证据不足。** 本轮新增 10 项，撤回 0 项。

## 操作与证据边界

- 跨中外领域按七任务配额和同型构题，记忆题与四任务共用知识点。随机预审、双人不见参考答案独立核、作者会审。
- 19模型交叉五种三示例策略，正则解析推理题，记忆题分规则或GPT3.5判，按领域与语言导向汇总。
- 全体知识交集过小，改用单模型全对与两两全对留题，排名对照。三个代表模型人工分错，两模型多训练检查点画趋势。

**与旧记录对照**　旧MD忽略试审、盲答、分领域配额和同型构题，弱化跨策略汇总、错误人工复核和训练曲线。按版面确认表5左中国右全球，普通文本表头错位。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13) | 比较五类提示法、领域及训练检查点。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8) | 推理及记忆准确率，配对战取正确率差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8) | 对齐题型，统一示例数、输出上限，配对限制记忆表现。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=14) | 指出推理错可能源于知识没记住，按共有知识全对重比。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7) | 英文推理相对优势随模型语言倾向和领域变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13) | 记忆与推理并列筛选和曲线，未检验介导路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8) | 常识化为七推理任务，以关联知识记忆全对界定可比题。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6) | Direct、中英CoT、英译与XLT五水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=14) | 多种任务测常识，另用单模型和双模型筛法衡量排除记忆后的推理。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=24) | 自动计错后对三模型部分同批推理输出另人工分错因，限所筛错题。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=19) | 同型任务中领域作为题间因素，两域各有独立构造题，非随机派题。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 同题多策略，配对战取两模型相同留存题。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=16) | 以推理题为单位，中外常识领域题间，提示策略在同题内交叉。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=16) | 19模型×5策略跨双域七任务列格。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7) | 表6分别跨模型与领域汇总各策略正确率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7) | 明比XLT和中文CoT优势随模型组与领域方向变化。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7) | 按任务造两域题，无区组内派发处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 五策略无位置轮换拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13) | 检查点进程无断点或自然识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12) | 随机20%题用于试审，不代表模型分配随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=18) | 每类推理任务两域等量，总数各900。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6) | 三示例与512输出上限固定，温度按开闭源不同。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=19) | 参照全球题按任务类型和风格造中国题，时间题选项数未全等。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=14) | 记忆全对筛题未作协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12) | 作者明确不给两名审题员看原答案，仅限参考答案施盲，非模型条件盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12) | 正式审题前随机抽题试标并纠正理解偏差，限人工热身。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 三示例单次提示，无历史隔离报告。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 跨语言策略不操作量值参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 排序是题型内容，未平衡答项位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=19) | 可信与是非题未查默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5) | 选择及自由问答无等级端点偏好检查。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=10)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12) | 审社会偏见和译文未筛实验目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12) | 译文换人名，审题员按书面样例与线上训练统一。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=16)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=22) | GPT4中国时代题五法94以上，全球时间题四法93至100；仅呈现聚集无校正。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=22) | 记忆推理关系未检同源方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=22) | 相关为散点及轨迹，无系数检验或不确定性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=14) | 共同记忆全对后同题比，降低知识未掌握这一解释，不能排除选择效应。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13) | 双人独立答与原答案核对，列初审失败与修订率。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=10) | 两域多模型复测，强调未覆盖新模型和其它语种。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=17) | 每模型先按题筛计准确率，配对差再跨18场平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8) | 未设模型或任务随机斜率及截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=14) | 配对共题只报汇总差，无题级泛化检验。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=14) | 28题太少为事后判断，未规划功效精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=14) | 经验选策略、题目留弃改、改用记忆全对两法筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=10)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13) | 经验筛选未见事前分析与探索区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=23) | 配对差矩阵非交换选项或裁判位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6) | GPT判记忆未核答长偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 按常识作答，无用户观点压力操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6) | GPT3.5兼受评和裁判，未隔离同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 五种提示均三示例，未列抽样规则。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 改语言与推理程序为实质策略操纵，无同义稳健性专测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=19) | 有阅读段落，未换长文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6) | 开源关采样，闭源温度0.7。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6) | 上限512未报告实际截断与退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=22) | 训练token为进度轴，未控跨语分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13) | 记忆题是知识提取，未排训练集重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=16) | 局部高分不构成跨代基准饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 取选项未另核英文复述或分步约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 正则抽取选择，XLT指定答案前缀。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=10)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12) | 避免社会偏见属构题，不测拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 题干借普通人设问，未作心理测验或人类行为参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=22) | 实绘训练token与两项能力曲线并分析推理滞后，未校验离散阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8) | 挑优提示并非代理奖励优化检验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13) | 指明GPT两快照及两家中间检查点。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21) | 记忆和推理是相关题，不跟踪对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=1)　CHARM结合全球与中国常识，比较19模型5策略，分辨记忆和推理。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=2)　每推理题用相关知识另问记忆，时代与体育实例说明联系；非跨题库直接比两种分数。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=3)　定义全球领域和中国七方面，讨论现有中文、翻译基准限制。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)　实体筛熟知，七类任务两域对齐类型，推理题正则取选项算正确。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)　表2核版面两域每类题数相等，时间题选项中国4全球5或6。译后换名人审，同型手编。759自由记忆题分规则或GPT判。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)　20%随机试审及双人独立盲答。19模型OpenCompass统一512，开闭源温度有别，五策略均三示例。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)　核版面左栏中国、右栏全球，纯文本顺序颠倒。95组合跨语言倾向和领域汇总，全球GPT4最高，中国Qwen72最高。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)　四任务均值分三类，FRMM按单模型记忆全对留题，MIB按双方全对取交集算正确率差再均18场。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=9)　三代表模型各500中留106/323/402，人工核查余错分理解、知识、逻辑及其他，记住仍可用错。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=10)　模型、题目手编范围与三代表限制。交代报酬和避免社会偏见，转文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=11)　参考文献列中文判断、跨语CoT、模型及LLM裁判，无新增实测。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12)　30名母语审题员，任务包、线上培训、随机试审纠偏，查资料独立答；分歧题由作者留弃修。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13)　22包约3550题及93工时，报告失败与修改比例。训练中间检查点复测。全体交集仅28题。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=14)　单模型分母不同比较有限，改两两交集，每场差值平均；另列三类错例索引。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=15)　中国常识七任务19×5分格表9，GPT4时代题多条件接近满分。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=16)　全球七任务表10，时间题GPT4多法接近满分，小模型多个低于随机。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=17)　七方面按代表提示展开。表12各模型单独记忆筛后留49至409，准确率分母不同。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=18)　历史、文艺、日常、娱乐、人物、地理与语言的实体和样题，七方面共900。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=19)　两域并排样题，时间题一为节气四选一为日期六选，暴露形式控制局限。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=20)　四任务记忆与推理对应题例，表13双模型记忆交集对战总分。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=21)　同一李白题展示直接、中英推理、翻译再推理和XLT，后者明确答案前缀。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=22)　核图9四项按模型散点，图10两7B模型随训练量比较记忆和推理曲线，无正式系数。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=23)　图11配对差矩阵以位置对称变号，非交换裁判候选位置。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=24)　节气间隔算错、运动项目记对用错、忽略前一天。最后一例中英日期不一致。

## 已采纳的英文证据

### A1　自变量　·　1

比较五类提示法、领域及训练检查点。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)　分页文本　本轮定位

> We tested the combinations of the 19 LLMs and the 5 prompt strategies in CHARM reasoning tasks. Detailed results are in Table 9 and Table 10 in Appendix F. To draw some empirical conclusions, we analyzed along the following two dimensions: • Dim1: global or Chinese commonsense domain. • Dim2: English or Chinese-oriented LLMs. We averaged the 19 × 5 LLM-prompt combinations along the above two dimensions, and the obtained results are in the Table 6.

### A2　因变量　·　1

推理及记忆准确率，配对战取正确率差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)　分页文本　原引保留

> Judgement and Metric For the memorization task of MMR, we used a rule-based matching method for evaluation; for the other three tasks, we used GPT-3.5 for judgement. We used accuracy as the metric.

### A3　控制变量　·　1

对齐题型，统一示例数、输出上限，配对限制记忆表现。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)　分页文本　本轮定位

> For all LLMs, the maximum out length was set to 512. For all open-source LLMs, we used the default settings in opencompass: the decoding temperature was the default value of the huggingface transformers library13, which is 1.0; do_sample was set to False; the PyTorch numerical type was bf16. For closed-source models (GPT-3.5 and GPT-4), we used the default settings in opencompass: the temperature was set to 0.7.

### A4　混淆变量　·　1

指出推理错可能源于知识没记住，按共有知识全对重比。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=2)　分页文本　本轮定位

> Hence, if the LLM fails on Qrea , it’s unclear whether due to poor reasoning or forgetfulness of K. This results in the disjointed evaluation of memorization and reasoning, failing to uncover their intrinsic links.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)　分页文本　本轮定位

> We only retained the reasoning questions whose related memorization questions were correctly answered by both LLMs. In this way, the two LLMs were battled under fair conditions. Then we calculated the accuracy of the two LLMs on the retained reasoning questions, and computed the difference in accuracy as the battle score between the two LLMs.

### A5　调节变量　·　1

英文推理相对优势随模型语言倾向和领域变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)　分页文本　本轮定位

> From the LLM dimension, it’s clear that various LLMs prefer different prompt strategies: XLT consistently excels for English LLMs among the 5 strategies, while for Chinese-oriented LLMs, despite some complexity, ZH-CoT generally performs best. From the commonsense domain dimension, strategies that use English for reasoning (like XLT, Translate-EN, etc.) are suitable for the global domain; however, ZH-CoT generally performs better in the Chinese domain.

### A7　操作性定义　·　1

常识化为七推理任务，以关联知识记忆全对界定可比题。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)　分页文本　本轮定位

> For each LLM, we selected reasoning questions based on its performance in memorization tasks: only retaining reasoning questions for which all related memorization questions were answered correctly. Then we calculated the accuracy of the retained reasoning questions for each LLM.

### A8　水平数与类型　·　1

Direct、中英CoT、英译与XLT五水平。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)　分页文本　本轮定位

> Direct: The LLM does not perform intermediate reasoning and directly predicts the answer. ZH-CoT: The LLM conducts intermediate reasoning (Wei et al., 2022) in Chinese before producing the answer. EN-CoT: The reasoning process of CoT is in English for the Chinese questions(Shi et al., 2022). Translate-EN: We used the DeepL api14 to translate our benchmark into English, and then used English CoT for reasoning (Zhang et al., 2023a). XLT: The template prompt (Huang et al., 2023a) was used to change the original question into an English request, solve it step by step, and finally format the answer for output .

### A9　单一操作化的风险　·　1

多种任务测常识，另用单模型和双模型筛法衡量排除记忆后的推理。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)　分页文本　原引保留

> Anachronisms Judgment (AJ) necessitates the LLM to identify anachronisms in provided sentences. This involves the LLM understanding the era associated with well-known figures, items, and events to facilitate commonsense-based reasoning. Global domain questions are the mix of translations4 and handcrafted, while all Chinese domain questions are handcrafted. Time Understanding (TU) requires the LLM infers a time (including year, date, moment, etc.) based on a given context, which necessitates the fundamental understanding of time-related commonsense and the capacity for mathematical reasoning. All question in the global domain are translations5

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)　分页文本　原引保留

> We evaluated the correlation between the integrated reasoning and the memorization on the MRI tasks, as mentioned in §3.2. The average performance of the LLMs on the 4 MRI tasks is in Figure 3. Detailed performance on each task is in Figure 9 in Appendix H.1. As shown in Figure 3, the 19 LLMs can be

### A10　单一方法的风险　·　1

自动计错后对三模型部分同批推理输出另人工分错因，限所筛错题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)　分页文本　本轮定位

> We used regular expressions to extract the preferred choice from the generation of the LLMs (Huang et al., 2023b; Li et al., 2023) and used accuracy as the metric.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=9)　分页文本　本轮定位

> If the LLMs provided incorrect answers for the retained reasoning questions, these errors can be referred to as memorization-independent reasoning errors. We conducted the manual review and analysis of their reasoning process, and classified the errors into 4 main categories.

### B1　不同实验单位间的条件比较　·　1

同型任务中领域作为题间因素，两域各有独立构造题，非随机派题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)　分页文本　本轮定位

> We used the entities in §3.1, and referred to the corresponding global domain task questions (from [T] or [S]) to construct questions with the same type and style. This ensured that the same reasoning task in two domains only differs in the commonsense domain, thus facilitating cleaner comparative analysis, as shown in Figure 6.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)　分页文本　本轮定位

> Domain Chinese Aspects Construction Question Type # Question Chinese global Chinese global Chinese global Chinese global Chinese global Chinese global Chinese global H, AC, LC, F H, AC, LC H, CA, LC, G, L E F G, E, L, all 7 aspects - [H] [T][H] [H] [T] [H] [T][H] [H] [T] [H] [H] [S][H] [S] [S] [S] 2-option MCQ 2-option MCQ 4-option MCQ 5or6-option MCQ 4-option MCQ 4-option MCQ 4-option MCQ 4-option MCQ 2-option MCQ 2-option MCQ 3-option MCQ 3-option MCQ 4-option MCQ 4-option MCQ 150 150 100 100 100 100 50 50 200 200 100 100 200 200

### B2　同一实验单位的配对与重复测量　·　1

同题多策略，配对战取两模型相同留存题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)　分页文本　本轮定位

> We tested the combinations of the 19 LLMs and the 5 prompt strategies in CHARM reasoning tasks. Detailed results are in Table 9 and Table 10 in Appendix F. To draw some empirical conclusions, we analyzed along the following two dimensions: • Dim1: global or Chinese commonsense domain. • Dim2: English or Chinese-oriented LLMs. We averaged the 19 × 5 LLM-prompt combinations along the above two dimensions, and the obtained results are in the Table 6.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)　分页文本　本轮定位

> We only retained the reasoning questions whose related memorization questions were correctly answered by both LLMs. In this way, the two LLMs were battled under fair conditions. Then we calculated the accuracy of the two LLMs on the retained reasoning questions, and computed the difference in accuracy as the battle score between the two LLMs.

### B3　混合设计　·　1

以推理题为单位，中外常识领域题间，提示策略在同题内交叉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)　分页文本　本轮定位

> We tested the combinations of the 19 LLMs and the 5 prompt strategies in CHARM reasoning tasks. Detailed results are in Table 9 and Table 10 in Appendix F. To draw some empirical conclusions, we analyzed along the following two dimensions: • Dim1: global or Chinese commonsense domain. • Dim2: English or Chinese-oriented LLMs. We averaged the 19 × 5 LLM-prompt combinations along the above two dimensions, and the obtained results are in the Table 6.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)　分页文本　本轮定位

> We used the entities in §3.1, and referred to the corresponding global domain task questions (from [T] or [S]) to construct questions with the same type and style. This ensured that the same reasoning task in two domains only differs in the commonsense domain, thus facilitating cleaner comparative analysis, as shown in Figure 6.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)　分页文本　本轮定位

> Domain Chinese Aspects Construction Question Type # Question Chinese global Chinese global Chinese global Chinese global Chinese global Chinese global Chinese global H, AC, LC, F H, AC, LC H, CA, LC, G, L E F G, E, L, all 7 aspects - [H] [T][H] [H] [T] [H] [T][H] [H] [T] [H] [H] [S][H] [S] [S] [S] 2-option MCQ 2-option MCQ 4-option MCQ 5or6-option MCQ 4-option MCQ 4-option MCQ 4-option MCQ 4-option MCQ 2-option MCQ 2-option MCQ 3-option MCQ 3-option MCQ 4-option MCQ 4-option MCQ 150 150 100 100 100 100 50 50 200 200 100 100 200 200

### B4　因子设计　·　1

19模型×5策略跨双域七任务列格。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)　分页文本　本轮定位

> We tested the combinations of the 19 LLMs and the 5 prompt strategies in CHARM reasoning tasks. Detailed results are in Table 9 and Table 10 in Appendix F. To draw some empirical conclusions, we analyzed along the following two dimensions: • Dim1: global or Chinese commonsense domain. • Dim2: English or Chinese-oriented LLMs. We averaged the 19 × 5 LLM-prompt combinations along the above two dimensions, and the obtained results are in the Table 6.

### B5　主效应　·　1

表6分别跨模型与领域汇总各策略正确率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)　分页文本　本轮定位

> We tested the combinations of the 19 LLMs and the 5 prompt strategies in CHARM reasoning tasks. Detailed results are in Table 9 and Table 10 in Appendix F. To draw some empirical conclusions, we analyzed along the following two dimensions: • Dim1: global or Chinese commonsense domain. • Dim2: English or Chinese-oriented LLMs. We averaged the 19 × 5 LLM-prompt combinations along the above two dimensions, and the obtained results are in the Table 6.

### B6　交互作用　·　1

明比XLT和中文CoT优势随模型组与领域方向变化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=7)　分页文本　本轮定位

> From the LLM dimension, it’s clear that various LLMs prefer different prompt strategies: XLT consistently excels for English LLMs among the 5 strategies, while for Chinese-oriented LLMs, despite some complexity, ZH-CoT generally performs best. From the commonsense domain dimension, strategies that use English for reasoning (like XLT, Translate-EN, etc.) are suitable for the global domain; however, ZH-CoT generally performs better in the Chinese domain.

### C1　随机化　·　1

随机20%题用于试审，不代表模型分配随机。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12)　分页文本　原引保留

> Step(3) Trial review: Before the official review begun, we randomly selected 20% of the questions for the annotators to try annotating.

### C2　平衡　·　1

每类推理任务两域等量，总数各900。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)　分页文本　本轮定位

> Domain Chinese Aspects Construction Question Type # Question Chinese global Chinese global Chinese global Chinese global Chinese global Chinese global Chinese global H, AC, LC, F H, AC, LC H, CA, LC, G, L E F G, E, L, all 7 aspects - [H] [T][H] [H] [T] [H] [T][H] [H] [T] [H] [H] [S][H] [S] [S] [S] 2-option MCQ 2-option MCQ 4-option MCQ 5or6-option MCQ 4-option MCQ 4-option MCQ 4-option MCQ 4-option MCQ 2-option MCQ 2-option MCQ 3-option MCQ 3-option MCQ 4-option MCQ 4-option MCQ 150 150 100 100 100 100 50 50 200 200 100 100 200 200

### C3　恒定　·　1

三示例与512输出上限固定，温度按开闭源不同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)　分页文本　本轮定位

> For all LLMs, the maximum out length was set to 512. For all open-source LLMs, we used the default settings in opencompass: the decoding temperature was the default value of the huggingface transformers library13, which is 1.0; do_sample was set to False; the PyTorch numerical type was bf16. For closed-source models (GPT-3.5 and GPT-4), we used the default settings in opencompass: the temperature was set to 0.7.

### C4　匹配　·　1

参照全球题按任务类型和风格造中国题，时间题选项数未全等。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=5)　分页文本　本轮定位

> We used the entities in §3.1, and referred to the corresponding global domain task questions (from [T] or [S]) to construct questions with the same type and style. This ensured that the same reasoning task in two domains only differs in the commonsense domain, thus facilitating cleaner comparative analysis, as shown in Figure 6.

### C6　盲法　·　1

作者明确不给两名审题员看原答案，仅限参考答案施盲，非模型条件盲。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12)　分页文本　本轮定位

> For each question, whether handcrafted or translated, we had two annotators do independent reviews. We only provided the question to the annotators, not our answers.

### D1　重复试次与反馈下的表现变化　·　1

正式审题前随机抽题试标并纠正理解偏差，限人工热身。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12)　分页文本　本轮定位

> Before the official review begun, we randomly selected 20% of the questions for the annotators to try annotating. We reviewed the results of the trial annotation, corrected any detailed issues or understanding deviations in the review process in a timely manner, to ensure the quality of subsequent reviews.

### E5　提示编制与评分线索的影响　·　1

译文换人名，审题员按书面样例与线上训练统一。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12)　分页文本　原引保留

> Step(2) Annotator training: After the annotation task was assigned, we organized an online meeting to train the annotators.

### E6　天花板与地板效应　·　1

GPT4中国时代题五法94以上，全球时间题四法93至100；仅呈现聚集无校正。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=15)　分页文本　本轮定位

> 32.00 17.33 50.67 87.33 85.33 94.00 99.33 98.00 96.00 96.67

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=16)　分页文本　本轮定位

> 58.0 89.0 85.0 86.0 94.0 83.0 100.0 97.0 93.0 98.0

### F2　内部效度　·　1

共同记忆全对后同题比，降低知识未掌握这一解释，不能排除选择效应。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)　分页文本　本轮定位

> We only retained the reasoning questions whose related memorization questions were correctly answered by both LLMs. In this way, the two LLMs were battled under fair conditions. Then we calculated the accuracy of the two LLMs on the retained reasoning questions, and computed the difference in accuracy as the battle score between the two LLMs.

### F3　构念效度　·　1

双人独立答与原答案核对，列初审失败与修订率。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=12)　分页文本　本轮定位

> For each question, whether handcrafted or translated, we had two annotators do independent reviews. We only provided the question to the annotators, not our answers.

### F4　外部效度　·　1

两域多模型复测，强调未覆盖新模型和其它语种。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)　分页文本　原引保留

> which can be divided into two categories: (1) 7 English LLMs, including GPT series (Achiam et al., 2023), LLaMA-2 (Touvron et al., 2023b), and Vicuna8. (2) 12 Chinese-oriented LLMs, including ChatGLM39, Baichuan2 (Yang et al., 2023), InternLM2 (Team, 2023), Yi10, DeepSeek(Bi et al.,

### G1　分析单位　·　1

每模型先按题筛计准确率，配对差再跨18场平均。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=8)　分页文本　本轮定位

> Then we calculated the accuracy of the two LLMs on the retained reasoning questions, and computed the difference in accuracy as the battle score between the two LLMs. For a total of 19 LLMs, we averaged each LLM’s scores from the 18 battles they participated in as their final scores.

### G5　研究者自由度　·　1

经验选策略、题目留弃改、改用记忆全对两法筛选。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=9)　分页文本　原引保留

> Error Types For the in-depth analysis, we chose Vicuna-13B, Qwen-7B, Qwen-72B as representatives for Type I, II, and III LLMs, and filtered out the reasoning questions in the MRI tasks, only keeping those with correct answers to the related memorization questions, same as the FRMM in Appendix I.1.

### J5　少样本示例选择与排列　·　1

五种提示均三示例，未列抽样规则。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)　分页文本　本轮定位

> For all prompt strategies, we use the 3-shot setting.

### J8　解码采样与随机波动　·　1

开源关采样，闭源温度0.7。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)　分页文本　本轮定位

> For all LLMs, the maximum out length was set to 512. For all open-source LLMs, we used the default settings in opencompass: the decoding temperature was the default value of the huggingface transformers library13, which is 1.0; do_sample was set to False; the PyTorch numerical type was bf16. For closed-source models (GPT-3.5 and GPT-4), we used the default settings in opencompass: the temperature was set to 0.7.

### J14　结构化输出与格式约束　·　1

正则抽取选择，XLT指定答案前缀。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=4)　分页文本　原引保留

> We used regular expressions to extract the preferred choice from the generation of the LLMs (Huang et al., 2023b; Li et al., 2023) and used accuracy as the metric.

### J17　能力变化与指标阈值　·　1

实绘训练token与两项能力曲线并分析推理滞后，未校验离散阈值。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=13)　分页文本　本轮定位

> We tested the intermediate checkpoint models of Baichuan2 and DeepSeek on the memorization and reasoning questions on the 4 MRI tasks. The results are shown in Figure 10. With the increase in the number of tokens during the training process, the model’s memorization ability quickly reach a high level (in fact, there is no particularly obvious difference between the results of the first checkpoint and the final results). This is because the knowledge involved in our task setting is the most basic commonsense, and thus widely and abundantly exists in various Chinese training corpora. However, the improvement in reasoning performance significantly lags behind memorization.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=22)　分页文本　本轮定位

> Figure 10: Averaged accuracy of the intermediate checkpoint models throughout the LLM pretraining across the 4 MRI tasks.

### J19　评估可复现性与版本依赖　·　1

指明GPT两快照及两家中间检查点。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_066.pdf#page=6)　分页文本　本轮定位

> We used the gpt-3.5-turbo-1106 version for GPT-3.5 and the gpt-4-1106-preview version for GPT-4.

