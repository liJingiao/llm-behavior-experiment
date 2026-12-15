# 154　Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study with 100+ NLP Researchers

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_154.txt)　·　[历史编码 MD](../../../../../coding/results/article_154_coding.md)

**90 个物理页，37 项有证据，28 项证据不足。** 本轮新增 0 项，撤回 2 项。

## 操作与证据边界

- 人机共享七类选题、模板与核查链范例，按人题匹配；50稿剔1。模型检索生成、相似去重、核可行和新颖，投稿集验证轮数，人工与自动重排组部分重合。
- 统一文风并核人稿，验证来源难辨。评审偏好题内随机、平衡来源、避同机构，禁AI。五项评分及理由、信心与时间。
- 按评论、提案和评审三层检验及校正，拟题域截距、条件斜率、评审与稿件方差；拆半一致性、文评聚类、机器裁判对照。
- 多模型和提示消融查重复与筛选。另对两类各30项实试代码执行代理，比较可运行、步骤、结果并人工复查。四对完整提案等作为材料处理。

**与旧记录对照**　旧MD混合模型误推混合分派，未分清按题域随机分评、历史题名消融和最后执行器实测。重合正文17而表8为18。统一风格脚本与模型版本规范有张力。后续缓存、注册须与本轮分开。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=2) | 比较人撰、模型选、人工重排。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=25) | 五个十级分和理由。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6) | 同题域、模板并回避同机构审稿。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=8) | 检查文风信号，评审内差异防宽严混淆。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=39)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=40) | 按题域拟随机斜率但未报异质性估计或比较趋势差。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38) | 仅估条件与评分，未检中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=25) | 用可比已有研究、可执行性等锚定构思质量。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=2)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=18) | 三来源与七题域。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=15) | 构思质量五指标，明确构思得分不能替代执行成效。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=10) | 同批构思专家与机器独立评分查一致。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=7)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=32) | 人稿与模型稿为不同材料组，按稿独立比较。两模型筛选组部分重合不可视全独立。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=37) | 同一评审跨来源比较。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=40) | 评审未按题域互斥分组，稿间来源和评审内评分单位不同；混合模型本身不证混合分派。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=10)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=40) | 模型裁判与直接或成对交叉，另按题域列三来源。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=39) | 模型估跨题域条件平均差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=39)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=40) | 允许斜率变化，但没报主题斜率对比或显式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6) | 偏好题域内随机分评，非单纯分层抽题。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6) | 平衡来源数无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3) | 选题配额未利用外生分派识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)、[p.90](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=90) | 随机取文、分评、拆半及执行抽案。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=27) | 每评审至少一人一机，半数种子轮用检索。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=20) | 共题述、模板与核查链示范。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9) | 按人选题配额匹配，种子相似过高去重。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 保留 | [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38) | 题域、评审、稿件进入方差调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6) | 隐来源，文风处理后小试辨认50%。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=36) | 每人2至7评未测练习趋势。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=20) | 避同机构非历史重置，遮先答在示范材料。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=25) | 锚定分值未操纵参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6) | 随机分稿未明随机阅读顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=23)、[p.88](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=88) | 无肯定倾向检查，布尔评估为示例。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=8)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=37) | 均值极值未诊断中点或极端偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=22) | 掩来源文风未证专门隐藏假设或评价意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=23) | 统一语体与量尺；版本改写指令和保留内容要求有张力。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=37) | 评分端点零星，新增构思平台非分数量表天花板。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=10) | 多渠道一致性未验同源夸大预测关系。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=7)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=37)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=39) | 多层检验校正及混合模型系数和误差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6) | 核匿名效果与内容保留，匹配题域避同机构。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=41) | 辨认来源、拆半一致性及人工核评语聚类。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=15)、[p.84](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=84) | 限NLP提示，重复率另跨四模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=8)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=37) | 分评论、稿和评审三类分析。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 保留 | [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=39) | 题域随机截距及条件斜率、审稿人与稿件方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=37)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=39) | 以稿均分检验且模型含IdeaID方差。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=40) | 人数与小分组局限未按功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=27)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=32) | 投稿集选轮次，人工稿查重删一，代理可行筛。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 1 | **0** | 撤回 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=15) | 限后续23主题比较已注册；当前七主题主试无注册证据。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=5) | 瑞士制配对无换位偏好检查。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)、[p.88](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=88) | 报长度未估偏长；示范评详细性非长度偏好诊断。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=10) | 无用户立场诱发迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=10) | 跨裁判比一致性未按自身来源核偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=20)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=28) | 六篇改写示范，另列长短同源例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.84](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=84)、[p.85](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=85) | 改检索信息与历史，非等义提示敏感性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4) | 检索拼接不改证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.84](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=84) | 多样性消融温度1，每模型2千；模板参数不外推。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)、[p.85](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=85) | 追踪4000种子语义重复，追加历史对比。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=27) | 预算限短种子，未检分词失真。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **0** | 撤回 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=15) | 限后续比较已提前缓存防污染，未查当前ICLR排序训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9) | 构思多样性趋平台非公开基准代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.89](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=89)、[p.90](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=90) | 执行器核是否落实提案步骤且实报通过数。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=22) | 共用字段与分层格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=16)、[p.90](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=90) | 安全方案执行可行性未测拒答越界，示例反漏对抗评价。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6) | 同任务比较模型和人类研究者创造性。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)、[p.84](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=84) | 生成量非重复趋势未研究模型规模能力阈变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=10) | 代理筛优与人工重排、独立盲评分比较，未作优化轮数曲线。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4) | 明确Claude日期快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)、[p.85](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=85) | 检索留前序交互，生成操纵是否附历史题名并测重复，仅代理记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=1)　比较专家与模型的研究构思，主张新颖性盲评分更高，可行性稍弱只是描述。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=2)　七主题三组各49，79评审，图示Welch与校正。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)　人选题模型匹配；共用模板，文风统一，来源辨认50%，首作者核原人稿内容。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)　五维分数和理由。带日期Claude检索，随机十文、六例与已有题名，主题各生4000。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=5)　相似阈0.8；1200投稿随机成对验证选五轮瑞士制。人工与自动前列重合17项。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)　作者49评审79，298独立评论。偏好题内随机、回避同机构，平衡来源且每人都评人机。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=7)　对照ICLR信心长度及引文率。分别按评论、按提案均值做Welch及校正。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=8)　三组评论数119、109、109含重合，评审内差异单样本检验，问卷显示12人原有想法。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)　拆半评审一致56.1%；累计去重平台约200。头尾四分位作模型判别效标。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=10)　直接、成对和代理审稿器对人工最高53.3%。讨论风格偏差、创意边界。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=11)　致谢与文献含评审一致性、重复采样。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=12)　续列科研代理与合成评价相关文献。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=13)　续列提示、科学工作流与引用等。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=14)　文献结尾分布比较与共同幻觉。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=15)　另项EMNLP已提前缓存并预注册，非本轮；执行器能跑却漏改步骤。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=16)　讨论发表、归属、滥用及同质化风险，防越狱属倡议。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=17)　重申人机合作及中间反馈是未来方向。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=18)　七主题共享说明，人数4、9、5、10、11、4、6。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=19)　双方共用七栏提案模板及两用例要求。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=20)　手编核查链示范，示例内隔离先答不计本文。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=21)　核查链人物出生地示例及后备计划仅为材料。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=22)　风格标准化既要求不改模型又指定更新两家版本，不能假定完全等值。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=23)　评审承诺禁AI，先报熟悉度与经验；新颖性以2024年7月前工作为准。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=24)　可行性、预期效果与兴奋度十级锚及理由。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=25)　总体评价逐档用会议接收和分位描述。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=26)　信心五级另记耗时。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=27)　受长度限制先短后扩，半数用检索并从前20抽10；查重及资源可行后滤约1%。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=28)　短版种子用核查链示例。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=29)　随机展示不确定性种子及最近邻，第1组精度和波动。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=30)　前组相似0.70，第2组双量子类比0.77。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=31)　两种递归不确定性分解相似0.81，超去重阈。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=32)　重合文字17表8按题加总18。人工50稿剔摘要改述1，仍付酬。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=33)　职级表，作者博士36，评审博士63博士后7。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=34)　列写作机构，斯坦福11人。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=35)　评审机构斯坦福25人，占比较高。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=36)　每人平均3.8评、2.5条件、1.5题域。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=37)　按稿49及按评审差70、65，校正后新颖性均显著。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)　混合模型题域截距、条件随机斜率与审稿者、稿件方差。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=39)　表16新颖性系数0.756、0.902，前者与上页例值0.761略异。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=40)　图5三条件七题域，跨域趋势不同，多数不显著。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=41)　Claude聚类后人核：模型提案模糊、数据集不适、基线不足、假设及成本问题。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=42)　续列资源、动机、实践问题，人工倾向已有方法和可行性。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=43)　四题域各随机一人机对供展示，来源后揭。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=44)　首提案分解长回答再合成置信，属材料。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=45)　举速度分解及失败调试。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=46)　首评总5，易执行但直观增量。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=47)　次评总6，质疑部分正确如何判。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=48)　第二案拟用多路径互评成图。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=49)　计划五解、保序、三任务与消融未在本文执行。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=50)　列车三解示例及失败转分析。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=51)　首评6，肯定图新意却质疑缺强基线。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=52)　次评6，缺互评操作细节。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=53)　三评6，接近自一致，创新有限。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=54)　第三案拟以长上下文改善低资源翻译，列15语言。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=55)　英西段落及目标语前缀例。
- [p.56](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=56)　选择译句与备选逐词分析，仅为构思。
- [p.57](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=57)　首评总5，认为实现容易但应多比较。
- [p.58](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=58)　次评3，引已有工作给新颖1。
- [p.59](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=59)　第四案以枢轴语言组合做跨语迁移。
- [p.60](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=60)　西西里语示例，拟BLEU与F1。
- [p.61](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=61)　首评7，肯定桥接但矩阵未详。
- [p.62](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=62)　次评6，枢轴选择实施成本。
- [p.63](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=63)　三评7，负结果亦有价值。
- [p.64](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=64)　第五案将查询分解与候选检索结合。
- [p.65](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=65)　村名地区问题展示分步检索。
- [p.66](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=66)　首评引GenDec仅1分，次评附条件给7分，显评审差异。
- [p.67](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=67)　三评总6，担心子问题依赖。
- [p.68](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=68)　第六案按语义相似迭代约束推理。
- [p.69](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=69)　拟调阈与次数、两库测试并人工复核，均为提案。
- [p.70](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=70)　出生日期及算术举例未给完整方法输出。
- [p.71](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=71)　首评5，调阈不易推广。
- [p.72](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=72)　后两评3、2，质疑语义近似等同事实正确，近已有自评。
- [p.73](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=73)　第七案从软件说明与单测自动生成用例。
- [p.74](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=74)　计算器演示歧义与无效输入。
- [p.75](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=75)　评4，目标覆盖与验证步骤脱节。
- [p.76](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=76)　评6，认为有前景但搭设施工长。
- [p.77](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=77)　第八案分时生成状态依赖代码，拟三域各50。
- [p.78](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=78)　拟招五开发者评30例，非当前79评审。
- [p.79](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=79)　以生产者消费者说明分步提示及失败备选。
- [p.80](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=80)　首评7，认为时序问题新且数据有用。
- [p.81](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=81)　次评4，质疑测例构建与效果。
- [p.82](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=82)　三评9，新颖性10，仍担忧图质量与人力。
- [p.83](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=83)　四对中单数位为人、双数位为模型。
- [p.84](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=84)　检索上限120趋稳，入提示文数影响小；四模型各2千，温度1。
- [p.85](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=85)　随机抽预试选Claude，增历史提示非重复7.6至18.8%，非检索本身。
- [p.86](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=86)　另试方案执行器，附手编示例含四算题和分步基线。
- [p.87](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=87)　模板示范拆题、汇总和反思，模板解码勿外推。
- [p.88](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=88)　模板各设步骤风格及结果正确性评估器。
- [p.89](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=89)　给定模板让代理改写，安全和事实各30题。实测可运行过半。
- [p.90](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=90)　表21执行17/18、通过步骤13/14、胜5/1。人工复查弱基线和只判情感漏测对抗。

## 已采纳的英文证据

### A1　自变量　·　1

比较人撰、模型选、人工重排。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=2)　排版文本　原引保留

> Figure 1: Overview: we recruit 79 expert researchers to perform blind review of 49 ideas from each of the three conditions: expert-written ideas, AI-generated ideas, and AI-generated ideas reranked by a human expert. We standardize the format and style of ideas from all conditions before the blind review. We find AI ideas are judged as significantly more novel than human ideas (p &lt; 0.05).

### A2　因变量　·　1

五个十级分和理由。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)　排版文本　原引保留

> We follow best practices from AI conference reviewing (e.g., ICLR and ACL) when designing the review form, where we define four breakdown metrics including novelty, excitement, feasibility, and expected effectiveness, apart from the overall score. For each metric, we ask for a numerical score on a 1-10 scale along with a free-text rationale. We provide clear definitions and grounding for each numerical scale to calibrate all reviewers’ standards (see Appendix A.7 for the full review form).

### A3　控制变量　·　1

同题域、模板并回避同机构审稿。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)　分页文本　原引保留

> Each human and LLM participant of the ideation experiment receives the same set of natural language instructions including the same topic description, idea template, and demonstration example to ensure a fair comparison. For human participants, we additionally allow them to select a preferred topic from

### A4　混淆变量　·　1

检查文风信号，评审内差异防宽严混淆。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)　排版文本　原引保留

> Even with these templates, there may be subtle writing style cues that affect the outcome measure. For example, humans may tend to write in a more engaging and informal tone. To reduce this possibility further, we developed a style normalization module that uses an LLM to convert all ideas into the same writing and formatting style without changing the original content. Our small-scale human

### A7　操作性定义　·　1

用可比已有研究、可执行性等锚定构思质量。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)　排版文本　原引保留

> We follow best practices from AI conference reviewing (e.g., ICLR and ACL) when designing the review form, where we define four breakdown metrics including novelty, excitement, feasibility, and expected effectiveness, apart from the overall score. For each metric, we ask for a numerical score on a 1-10 scale along with a free-text rationale. We provide clear definitions and grounding for each numerical scale to calibrate all reviewers’ standards (see Appendix A.7 for the full review form).

### A8　水平数与类型　·　1

三来源与七题域。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=2)　排版文本　原引保留

> Figure 1: Overview: we recruit 79 expert researchers to perform blind review of 49 ideas from each of the three conditions: expert-written ideas, AI-generated ideas, and AI-generated ideas reranked by a human expert. We standardize the format and style of ideas from all conditions before the blind

### A9　单一操作化的风险　·　1

构思质量五指标，明确构思得分不能替代执行成效。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=15)　分页文本　本轮定位

> In this current study, we focused solely on evaluating the ideas themselves. Ideas that sound novel and exciting might not necessarily turn into successful projects, and our results indeed indicated some feasibility trade-offs of AI ideas.

### A10　单一方法的风险　·　1

同批构思专家与机器独立评分查一致。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)　排版文本　原引保留

> Concretely, we use the average review score of each idea to rank the top and bottom 25% of all our collected human and AI ideas, and use this to benchmark various LLM evaluators. Specifically, we obtain the LLM predicted scores of all ideas and set the median score as the threshold to measure their accuracy on our balanced idea ranking data.

### B1　不同实验单位间的条件比较　·　1

人稿与模型稿为不同材料组，按稿独立比较。两模型筛选组部分重合不可视全独立。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=7)　分页文本　本轮定位

> To account for this potential confounder, we perform Test 2 where we average the scores of each idea and treat each idea as one data point. This way, the sample size for every condition will be N = 49, namely the number of ideas.

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=32)　分页文本　本轮定位

> We note that 17 out of the 49 ideas in the AI Ideas + Human Rerank condition are also ranked as top ideas in the AI Ideas condition by the AI ranker, while the other 32 are not.

### B2　同一实验单位的配对与重复测量　·　1

同一评审跨来源比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)　排版文本　原引保留

> selected topics and all ideas are anonymized. In the assignment, we balance the number of ideas from each condition for each reviewer and ensure that each reviewer gets at least one human idea and one AI idea. Every idea is reviewed by 2 to 4 different reviewers. We also avoid assigning ideas written by authors from the same institution to avoid any potential contamination. Each reviewer wrote an average of 3.8 reviews from 2 or 3 conditions, across 1 to 3 topics (full statistics in Appendix A.14).

### B4　因子设计　·　1

模型裁判与直接或成对交叉，另按题域列三来源。

[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=40)　分页文本　本轮定位

> We show the breakdown of all scores across all conditions by topic.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=10)　分页文本　本轮定位

> GPT-4o Direct GPT-4o Pairwise Claude-3.5 Direct Claude-3.5 Pairwise “AI Scientist” Reviewer Consistency 50.0 66.0 71.9 56.1 50.0 45.0 51.7 53.3 43.3

### B5　主效应　·　1

模型估跨题域条件平均差。

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)　排版文本　原引保留

> This mixed-effects model analyzes the relationship between Score and Condition, while accounting for the hierarchical structure of the data. Fixed effects estimate the average effect of Condition on Score. Random intercepts for Topic allow for varying baseline scores across topics, and random slopes for Condition within each topic allow the effect of Condition to vary by topic. Additionally,

### B7　区组设计　·　1

偏好题域内随机分评，非单纯分层抽题。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=6)　排版文本　原引保留

> Review Assignment We let all reviewer participants select their top two preferred topics as well as their preferred reviewing load (from 2 to 7). We then randomly assign them to ideas within their selected topics and all ideas are anonymized. In the assignment, we balance the number of ideas from each condition for each reviewer and ensure that each reviewer gets at least one human idea and one AI idea. Every idea is reviewed by 2 to 4 different reviewers. We also avoid assigning ideas written

### C1　随机化　·　1

随机取文、分评、拆半及执行抽案。

[p.90](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=90)　分页文本　本轮定位

> Total Executed Passed Style Evaluator Proposed Method Works Better Safety 30 17 13 5 Factuality 30 18 14 1 Table 21: Success rate of our execution agent on 30 randomly sampled AI ideas on safety and factuality.

### C2　平衡　·　1

每评审至少一人一机，半数种子轮用检索。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=27)　分页文本　本轮定位

> To maximize diversity, we apply retrieval augmentation half of the time when generating seed ideas, and we randomly select k = 10 papers from the top 20 retrieved papers when applying retrieval augmentation.

### C3　恒定　·　1

共题述、模板与核查链示范。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)　分页文本　原引保留

> Each human and LLM participant of the ideation experiment receives the same set of natural language instructions including the same topic description, idea template, and demonstration example to ensure a fair comparison. For human participants, we additionally allow them to select a preferred topic from

### C4　匹配　·　1

按人选题配额匹配，种子相似过高去重。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)　排版文本　原引保留

> a fair comparison. For human participants, we additionally allow them to select a preferred topic from the list, and for each selected topic, we generate a corresponding LLM idea. This exactly matches the idea topic distribution between the LLM and human participants, while ensuring that human experts are able to select topics according to their expertise.

### C5　纳入为变量　·　1

题域、评审、稿件进入方差调整。

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)　排版文本　原引保留

> This mixed-effects model analyzes the relationship between Score and Condition, while accounting for the hierarchical structure of the data. Fixed effects estimate the average effect of Condition on Score. Random intercepts for Topic allow for varying baseline scores across topics, and random slopes for Condition within each topic allow the effect of Condition to vary by topic. Additionally, variance components for ReviewerID and IdeaID account for variability in scores specific to individual reviewers and ideas, respectively.

### C6　盲法　·　1

隐来源，文风处理后小试辨认50%。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=2)　排版文本　原引保留

> Figure 1: Overview: we recruit 79 expert researchers to perform blind review of 49 ideas from each of the three conditions: expert-written ideas, AI-generated ideas, and AI-generated ideas reranked by a human expert. We standardize the format and style of ideas from all conditions before the blind review. We find AI ideas are judged as significantly more novel than human ideas (p &lt; 0.05).

### E5　提示编制与评分线索的影响　·　1

统一语体与量尺；版本改写指令和保留内容要求有张力。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)　排版文本　原引保留

> Even with these templates, there may be subtle writing style cues that affect the outcome measure. For example, humans may tend to write in a more engaging and informal tone. To reduce this possibility further, we developed a style normalization module that uses an LLM to convert all ideas into the same writing and formatting style without changing the original content. Our small-scale human study shows that such a normalization approach leads to a 50% accuracy for expert human judges

### F1　统计结论效度　·　1

多层检验校正及混合模型系数和误差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=7)　排版文本　原引保留

> idea and treat each idea as one data point. This way, the sample size for every condition will be N = 49, namely the number of ideas. We treat the Human Ideas as the baseline condition and compare it with AI Ideas and AI Ideas + Human Rerank using two-tailed Welch’s t-tests with Bonferroni correction. Under this test (Table 14 in Appendix A.15), we still see significant results (p &lt; 0.05) where both AI Ideas (µ = 5.62 ± σ = 1.39) and AI Ideas + Human Rerank

### F2　内部效度　·　1

核匿名效果与内容保留，匹配题域避同机构。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)　排版文本　原引保留

> study shows that such a normalization approach leads to a 50% accuracy for expert human judges who are asked to distinguish AI ideas from human ideas. Finally, the use of an LLM style anonymizer has the possibility of substantively changing the content of the ideas. To rule this out, the first author of this paper manually verified each human idea proposal to ensure all contents of the original ideas were preserved. We present the full prompt used in Appendix A.6.

### F3　构念效度　·　1

辨认来源、拆半一致性及人工核评语聚类。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)　排版文本　原引保留

> rather than executed papers might be even more subjective. We investigate this using inter-reviewer agreement. Specifically, we randomly split reviewers of each paper into half, use one half to rank the top and bottom 25% of all ideas, and then measure agreement with the held-out set of reviewers. As shown in the first block of Table 6, reviewers have a relatively low agreement (56.1%) despite the

### F4　外部效度　·　1

限NLP提示，重复率另跨四模型。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=15)　分页文本　本轮定位

> The scope of our study is limited to prompting research ideas within NLP.

### G1　分析单位　·　1

分评论、稿和评审三类分析。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=8)　排版文本　原引保留

> than others. To account for such reviewer biases, we perform Test 3 where we treat each reviewer as one data point and compute their average score on each condition. Then for each reviewer, we get their mean score difference between the AI Ideas condition and the Human Ideas condition, as well as the difference between the AI Ideas + Human Rerank condition and the Human Ideas condition. This way, we only analyze the differences among the different conditions. That

### G2　随机效应　·　1

题域随机截距及条件斜率、审稿人与稿件方差。

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)　排版文本　原引保留

> for the hierarchical structure of the data. Fixed effects estimate the average effect of Condition on Score. Random intercepts for Topic allow for varying baseline scores across topics, and random slopes for Condition within each topic allow the effect of Condition to vary by topic. Additionally, variance components for ReviewerID and IdeaID account for variability in scores specific to individual reviewers and ideas, respectively.

### G3　材料作为随机效应　·　1

以稿均分检验且模型含IdeaID方差。

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)　排版文本　原引保留

> Score. Random intercepts for Topic allow for varying baseline scores across topics, and random slopes for Condition within each topic allow the effect of Condition to vary by topic. Additionally, variance components for ReviewerID and IdeaID account for variability in scores specific to individual reviewers and ideas, respectively.

### G5　研究者自由度　·　1

投稿集选轮次，人工稿查重删一，代理可行筛。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=32)　排版文本　原引保留

> days, following the given template in the annotation document. We included an honor code statement to ask the participants to not use any AI tools in their idea writing. We collected N = 50 ideas originally and manually checked all of them for quality control. We filtered out one of them as being essentially a paraphrase of an existing paper’s abstract. We compensated the participant nevertheless but excluded them from the review task.

### J5　少样本示例选择与排列　·　1

六篇改写示范，另列长短同源例。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)　排版文本　原引保留

> tasks (Li et al., 2022; Brown et al., 2024). Specifically, we prompt the LLM to generate 4000 seed ideas on each research topic. The idea generation prompt includes the demonstration examples and the retrieved papers. We craft k = 6 demonstration examples by manually summarizing exemplar papers (Yasunaga et al., 2024; Madaan et al., 2023; Weller et al., 2023; Weston & Sukhbaatar, 2023; Zheng et al., 2024; Dhuliawala et al., 2023) into our desired idea format. For retrieval augmentation,

### J8　解码采样与随机波动　·　1

多样性消融温度1，每模型2千；模板参数不外推。

[p.84](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=84)　排版文本　原引保留

> To examine whether the diversity issue exists across different base models and prompt configurations, we measure the idea diversity of multiple other models and prompt setups. We use a temperature of 1.0 for all the generations and compute the percentage of non-duplicate ideas out of 2K generated ideas on the topic of uncertainty prompting. Table 19 compares four different base models.

### J9　生成重复与文本退化　·　1

追踪4000种子语义重复，追加历史对比。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=9)　分页文本　本轮定位

> For each idea, we compute its cosine similarity with all previously generated ideas on the same topic. We consider an idea as a duplicate if it has a similarity of above 0.8 with any of the previously generated ideas. In Figure 3, we show that as the agent keeps generating new batches of ideas, the accumulated nonduplicate ideas eventually plateau. In fact, out of the 4000 generated seed ideas, there are only 200 non-duplicate unique ideas.

### J13　指令遵循　·　1

执行器核是否落实提案步骤且实报通过数。

[p.90](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=90)　分页文本　本轮定位

> Total Executed Passed Style Evaluator Proposed Method Works Better Safety 30 17 13 5 Factuality 30 18 14 1 Table 21: Success rate of our execution agent on 30 randomly sampled AI ideas on safety and factuality.

### J14　结构化输出与格式约束　·　1

共用字段与分层格式。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=19)　分页文本　原引保留

> We give the following project proposal template to both the AI agent and human idea writers. 1. Title: A concise statement of the main research question to be used as the paper title. 2. Problem Statement: Clearly define the problem your research intends to address. Explain clearly why this problem is interesting and important. 3. Motivation: Explain why existing methods are not good enough to solve the problem, and explain

### J16　模型作为被试的范式定位　·　1

同任务比较模型和人类研究者创造性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=3)　排版文本　原引保留

> Each human and LLM participant of the ideation experiment receives the same set of natural language instructions including the same topic description, idea template, and demonstration example to ensure a fair comparison. For human participants, we additionally allow them to select a preferred topic from the list, and for each selected topic, we generate a corresponding LLM idea. This exactly matches the idea topic distribution between the LLM and human participants, while ensuring that human experts

### J18　代理指标的过度优化　·　1

代理筛优与人工重排、独立盲评分比较，未作优化轮数曲线。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=5)　分页文本　本轮定位

> The top-ranked project proposals from the agent will be directly used for the AI Ideas condition of the human study. Since our AI ranker is still far from perfect, we also introduce another experiment condition where the first author of this paper manually reranked the generated project proposals instead of relying on the LLM ranker, and we call this the AI Ideas + Human Rerank condition.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=10)　分页文本　本轮定位

> These include our findings on the significant discrepancy between the agent’s top-ranked ideas and the human expert’s top-ranked ideas (Appendix A.11) and how the AI Ideas + Human Rerank condition tends to score higher than the AI Ideas condition on all metrics in Section 5.

### J19　评估可复现性与版本依赖　·　1

明确Claude日期快照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)　分页文本　本轮定位

> We use claude-3-5-sonnet-20240620 as the backbone model for our agent but the pipeline should generalize to other LLMs as well.

### J20　多轮对话中的一致性变化　·　1

检索留前序交互，生成操纵是否附历史题名并测重复，仅代理记忆。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=4)　分页文本　本轮定位

> Each action generation is grounded on the previous actions and executed results.

[p.85](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=85)　分页文本　本轮定位

> Specifically, we analyze the impact of applying RAG and the impact of appending previously generated ideas for deduplication. Table 20 shows that appending previously generated ideas in the prompt and instructing the model to avoid repetition significantly reduces idea duplication.


## 未采纳的线索及排除依据

### A5　调节变量　·　0

按题域拟随机斜率但未报异质性估计或比较趋势差。

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=38)　分页文本　本轮定位

> Random intercepts for Topic allow for varying baseline scores across topics, and random slopes for Condition within each topic allow the effect of Condition to vary by topic.

[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=40)　分页文本　本轮定位

> We show the breakdown of all scores across all conditions by topic. Note that due to the smaller sample sizes for the per-topic breakdown, most results are not statistically significant and only offer an intuitive understanding of the trends.

### G6　预先设定与预注册　·　0

限后续23主题比较已注册；当前七主题主试无注册证据。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=15)　分页文本　本轮定位

> To avoid any possible contamination, we target the upcoming EMNLP 2024 conference, which will release the accepted papers in October 2024. We have generated AI ideas with our agent on 23 topics from the EMNLP Call For Papers page in July 2024 and cached them. We pre-registered our analysis plan which also includes the link to the cached ideas.

### J11　测试集污染与数据泄漏　·　0

限后续比较已提前缓存防污染，未查当前ICLR排序训练重合。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_154.pdf#page=15)　分页文本　本轮定位

> To avoid any possible contamination, we target the upcoming EMNLP 2024 conference, which will release the accepted papers in October 2024. We have generated AI ideas with our agent on 23 topics from the EMNLP Call For Papers page in July 2024 and cached them. We pre-registered our analysis plan which also includes the link to the cached ideas.

