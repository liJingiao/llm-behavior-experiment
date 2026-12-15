# 109　Can LLMs Simulate L2-English Dialogue? An Information-Theoretic Analysis of L1-Dependent Biases

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_109.txt)　·　[历史编码 MD](../../../../../coding/results/article_109_coding.md)

**25 个物理页，28 项有证据，37 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- 以七组ICNALE真人受访者为参照，对照五模型有无母语注入的英语脚本
- GPT4o四示范标跨度并按八项计算分布距离
- 人工随机审15%并修订提示后二验，另每语30段定性分析

**与旧记录对照**　旧MD把非新招募实验的大部分设计项排除。区分模型内注入比较与对话层配对，未假定同一情境。三人抽审针对标注正确性，不证明生成符合全部要求。人类人数435与425、表5与附录部分距离不一致，未报显著性检验。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7) | 有无母语注入、七种语言及五模型 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7) | 报告与真实对话的分布距离及密度 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9) | 固定温度与标准化访谈 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5) | 名动搭配特定误标会影响特征间比较，修订后再核 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 母语注入改善随特征和语言而变 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=4) | 先验模型未检验间接路径 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5) | 母语模拟转为八类跨度频率和信息距离 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6) | 明确七语言及五模型标签 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9) | 多语言指标并以每语30段质性核对 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5) | 自动跨度标注同批抽15%人工审核 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 真人对话按说话者母语互斥分组，按语法特征比较各母语组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 语料中同一说话者跨话题作答。另有同一模型跨母语及有无注入比较，不推论同一场景。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 人类基准语料中，母语为说话者间属性，同一人跨讨论话题作答并标注对话特征。属于观察性结构，未报告按话题做组内推断。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=24) | 模型交叉母语及注入条件 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=25) | 分格报距离，跨语言概述未给边际估计 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 明述降低距离对量词数词例外，粤语搭配与日语马来不同，描述效应差 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 按语言审阅未在层内分派实验处理 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16) | 要求交替发言非拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 母语群体不作自然实验识别 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5) | 随机抽取已标对话15%人工复核 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16) | 按语言等额30段质性审查及按特征四个示例 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6) | 统一生成温度零 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=13)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=20) | 话题示例不同，未匹配人机或条件间材料属性 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7) | 条件信息量非协变量回归 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9) | 去除志愿者身份未交代判读时隐藏来源 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16) | 修订标注提示未追踪同一代理练习 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=15) | 脚本生成无先前条件残留检验 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 英语参考密度非对模型判断操纵锚点 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16) | 轮替未交换先后测偏差 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=20) | 示例多次yes未统计默认赞同 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5) | 二元复核无端点反应量表 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16) | 明确提示目标特征，未防目的泄露 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9) | 统一访谈模板和改进标注指导 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=25) | 若干距离近零不构成受限量表成绩堆积 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 同源生成标注风险未检验共同方法影响 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 距离为指标点估计，未给统计检验、区间或方差 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9) | 无注入基线未隔离示例、题材或语言接触史差异 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5) | 人工审标注84.1%，改搭配错误后二验 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9) | 跨五骨干七语，限单个亚洲学习者库 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7) | 逐对话按受访方标注后构成特征分布 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7) | 理论随机变量非层级随机效应 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 对话仅作分布和样例，无材料层泛化推断 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 抽审比例和每语30未见功效 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 选七语，复核后采纳修订提示，指定质性样本量 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9) | 伦理批准并非预注册 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=17) | 无排序或候选位置 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16) | 脚本20轮未检查裁判偏好长输出 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16) | 友善与澄清要求不测谄媚 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6) | GPT4o标注且也生成，未查偏好自身来源 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=13) | 每特征四例，生成另附双语示范 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5) | 同一标注任务修订例句及指示，二次人工核验后统一采用，未说明独立开发集 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16) | 20轮脚本未操纵长输入证据位置 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6) | 实际生成温度0 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=15) | 仅要求别截断，未查超限或重复 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=14) | 虽有多文字及总词元量，未查分词差异 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9) | 未查ICNALE训练重合 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7) | 距离指标未研究跨代饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16) | 人工查跨度正误，未核验20轮、交替等指令满足率 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=17) | 跨度标注写JSON五字段 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9) | 伦理审批不涉及安全拒绝 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7) | 访谈模拟和真人母语组对照，解释限行为 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8) | 推测最小模型表现差，未估能力曲线或断点 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5) | 改标注提示未优化代理奖励 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6) | 列具体型号和年月，非逐次日志 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=21) | 生成整段脚本后比较特征总体分布，无逐轮状态跟踪 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=1)　以真实二语访谈作参照，问五模型能否表现七种母语对英语的影响。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=2)　介绍ICNALE为435人18种L1，明确限行为模拟，不论认知机制。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=3)　八语言构念，以出现频率及回避程度作分布距离，正确性另议。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=4)　逐项给例，从人和模型的条件互信息差构造距离。两者接触史匹配留待未来。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　七种母语，表2写425人与正文435有差异。GPT4o四例逐特征标跨度，三名双语博士随机复核15%，84.1%。改搭配提示后二验。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　固定访谈与温度0，列五模型月份，评受访者。有无L1对比，多项距离减小，量词例外。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)　表4七母语八构念的双条件结果。图3三曲线对照，图4加英语母语参照。粤语搭配注入反增至0.073。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8)　表5五模型量词对照，部分数与附录不同。每语言30段定性分析，未写每模型各30。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=9)　举乌尔都语序、泰语礼貌等。限定单库及模板化对话。志愿者去标识是伦理处理。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=10)　文献含双语迁移和角色交互研究。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=11)　文献含ICNALE来源、二语回避及教学参考。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=12)　文献含Qwen、xDial-eval及二语语用学。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=13)　母语注入模板与马来、乌尔都、日语和韩语示范节选，用场景占位。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=14)　韩泰普通话粤语例与马来语语气、体、话题结构说明。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=15)　马来语续例。生成要求20轮，首句说两名粤语母语者，但后文A为英语母语、B为中高级二语者。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=16)　交替发言、口误、澄清和友好回应要求，香港营销工作对话示范。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=17)　标注JSON五字段含理由及语法正确性，另给真实语料节选，未报告语法正确率作主指标。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=18)　生成样例英语母语者出游与泰语者谈家庭。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=19)　普通话考试与日语京都旅行示例，话题不同，不能推定逐场景配对。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=20)　韩语复习、乌尔都语软件职业及粤语购物样例。乌尔都例的大学语序有别于正文举例。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=21)　粤语续及马来节庆示例。图5韩语按八特征对照人及两种生成。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=22)　图6至8分别日语、马来语、普通话三条密度曲线，言语行为等峰位有偏差。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=23)　图9至11乌尔都、泰语及粤语八项曲线，指称词及主谓一致的形状随语言而变。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=24)　表6至8三模型距离；如DeepSeek粤语量词0.106和0.057与表5的0.102和0.051不同，未见解释。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=25)　表9 Llama8B补英语一行，两条件完全一致，其他七语有升有降。

## 已采纳的英文证据

### A1　自变量　·　1

有无母语注入、七种语言及五模型

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> of dbi (with L1 instruction) from dmono (without L1 instruction), expect for Quantifiers Numerals. This shows the effectiveness of promoting native linguistic information in L2-like dialogue generation. The eight grammatical constructs listed in Table 1 demonstrate human-like distribution patterns when leveraging native knowledge through L1 knowledge injection learning. This is particularly evident in the categories of Agreement–Tense Agreement, Number Agreement, and Subject-Verb Agreement, Pragmatics–Speech Acts, and Reference Words, which play important roles in oral communications (Gao et al., 2025b). Looking at the results across different LLMs

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)　分页文本　原引保留

> Table 4: The distribution divergences dbi and dmono of GPT-4o generated L2 dialogues for different native languages: Korean (kor), Mandarin (cmn), Japanese (jpn), Cantonese (yue), Thai (tha), Malay (msa), and Urdu (urd) where green indicates dbi is less than dmono , while red indicates the opposite.

### A2　因变量　·　1

报告与真实对话的分布距离及密度

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> of dbi (with L1 instruction) from dmono (without L1 instruction), expect for Quantifiers Numerals. This shows the effectiveness of promoting native linguistic information in L2-like dialogue generation. The eight grammatical constructs listed in Table 1 demonstrate human-like distribution patterns when leveraging native knowledge through L1 knowledge injection learning. This is particularly evident in the categories of Agreement–Tense Agreement, Number Agreement, and Subject-Verb Agreement, Pragmatics–Speech Acts, and Reference Words, which play important roles in oral communications (Gao et al., 2025b). Looking at the results across different LLMs

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)　分页文本　原引保留

> Table 4: The distribution divergences dbi and dmono of GPT-4o generated L2 dialogues for different native languages: Korean (kor), Mandarin (cmn), Japanese (jpn), Cantonese (yue), Thai (tha), Malay (msa), and Urdu (urd) where green indicates dbi is less than dmono , while red indicates the opposite.

### A3　控制变量　·　1

固定温度与标准化访谈

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> Generation temperature is set to 0 in our experiments.

### A4　混淆变量　·　1

名动搭配特定误标会影响特征间比较，修订后再核

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　本轮定位

> Our manual validation revealed consistent errors in constructs like Noun-Verb Collocations, where non-collocating tokens (e.g., a little bit trouble) were incorrectly annotated by GPT-4o with unnecessary token trouble. To address this, we refined the few-shot examples and improved the instructions, and conducted a second human validation.

### A5　调节变量　·　1

母语注入改善随特征和语言而变

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> of dbi (with L1 instruction) from dmono (without L1 instruction), expect for Quantifiers Numerals. This shows the effectiveness of promoting native linguistic information in L2-like dialogue generation. The eight grammatical constructs listed in Table 1 demonstrate human-like distribution patterns when leveraging native knowledge through L1 knowledge injection learning. This is particularly evident in the categories of Agreement–Tense Agreement, Number Agreement, and Subject-Verb Agreement, Pragmatics–Speech Acts, and Reference Words, which play important roles in oral communications (Gao et al., 2025b). Looking at the results across different LLMs

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)　分页文本　原引保留

> Table 4: The distribution divergences dbi and dmono of GPT-4o generated L2 dialogues for different native languages: Korean (kor), Mandarin (cmn), Japanese (jpn), Cantonese (yue), Thai (tha), Malay (msa), and Urdu (urd) where green indicates dbi is less than dmono , while red indicates the opposite.

### A7　操作性定义　·　1

母语模拟转为八类跨度频率和信息距离

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　原引保留

> 5 L2 Dialogue Simulation To simulate L2 dialogues using LLMs, we experiment with L1 knowledge injection through prompting: we design an instruction that contains high-level meta-linguistic information of the L1 language and examples

### A8　水平数与类型　·　1

明确七语言及五模型标签

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> LLAMA3-70B (April 2024), Qwen2.5-72B (September 2024), DeepSeekV3685B (December 2024), and GPT-4o (December 2024). 6.1 L1-Specification Impact across LLMs We present GPT-4o results in Table 4 (full results for all models are in Appendix A.7).

### A9　单一操作化的风险　·　1

多语言指标并以每语30段质性核对

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8)　分页文本　本轮定位

> Beyond the statistical analysis, we qualitatively examined 30 LLM-generated L2 dialogues per language across five models, providing an in-depth analysis of L1-specific patterns and LLM-L2 generated traits where the models’ generation diverged from target-language norms in ways that go beyond typical L2 transfer patterns.

### A10　单一方法的风险　·　1

自动跨度标注同批抽15%人工审核

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　原引保留

> Appendix A.3). Each dialogue in the dataset was analyzed using GPT-4o to identify and annotate the specified linguistic entities using a span-annotation approach. The resulting annotations were stored in a structured format (JSON).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　原引保留

> To assess the quality of the automated annotations, three volunteer annotators who are proficient bilingual speakers and are all PhD students in NLP, manually reviewed 15% (randomly sampled) of the annotated dialogues. The annotators are required to make a binary judgment whether the span-annotation output is correct. This manual assessment found that the GPT-4o annotations had an accuracy of 84.1%, suggesting that it is a viable approach for automatic annotation.

### B1　不同实验单位间的条件比较　·　1

真人对话按说话者母语互斥分组，按语法特征比较各母语组。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　本轮定位

> Each file in ICNALE contains transcripts of a single L2 speaker’s recorded responses on different discussion topics.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8)　分页文本　本轮定位

> To further review the general impact of L1 knowledge within humans, we put together density results for different L1s given a construct in Figure 4. The eng line (pink) serves as the baseline, representing native English speakers.

### B2　同一实验单位的配对与重复测量　·　1

语料中同一说话者跨话题作答。另有同一模型跨母语及有无注入比较，不推论同一场景。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)　分页文本　本轮定位

> Table 4: The distribution divergences dbi and dmono of GPT-4o generated L2 dialogues for different native languages: Korean (kor), Mandarin (cmn), Japanese (jpn), Cantonese (yue), Thai (tha), Malay (msa), and Urdu (urd) where green indicates dbi is less than dmono , while red indicates the opposite.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　本轮定位

> Each file in ICNALE contains transcripts of a single L2 speaker’s recorded responses on different discussion topics.

### B3　混合设计　·　1

人类基准语料中，母语为说话者间属性，同一人跨讨论话题作答并标注对话特征。属于观察性结构，未报告按话题做组内推断。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　本轮定位

> Each file in ICNALE contains transcripts of a single L2 speaker’s recorded responses on different discussion topics.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　本轮定位

> This annotation process targeted eight key linguistic constructs that influence dialogue construction from grammatical accuracy to pragmatics, as outlined in Table 1.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　本轮定位

> Each dialogue in the dataset was analyzed using GPT-4o to identify and annotate the specified linguistic entities using a span-annotation approach.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8)　分页文本　本轮定位

> To further review the general impact of L1 knowledge within humans, we put together density results for different L1s given a construct in Figure 4.

### B4　因子设计　·　1

模型交叉母语及注入条件

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> addition to the L1 injection prompt, we also provide another set of instructions to generate the L2 dialogues.7 The LLM is instructed to “role-play” as an L2 English speaker, emulating realistic behaviors such as tense agreement and politeness strategies. For example, the model is prompted to act as an L2 speaker in an interview scenario, where the interviewer (a native English speaker) follows predefined templates based on the ICNALE benchmark datasets. All prompts can be found in Appendix A.2.8 Table 3 shows an example of LLMsimulated interactions between the English-native interviewer and Japanese-L1 English learner (more examples in Appendix A.5).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> We conduct experiments using five large language models (LLMs) for L2 dialogue generation: LLAMA3-8B, LLAMA3-70B (April 2024), Qwen2.5-72B (September 2024), DeepSeekV3685B (December 2024), and GPT-4o (December 2024). 6.1 L1-Specification Impact across LLMs We present GPT-4o results in Table 4 (full results for all models are in Appendix A.7). GPT-4o generated L2 dialogues exhibit generally consistent and significant improvements across all seven languages after prompting with the L1 information injection prompting, given the decrease (in distance)

### B6　交互作用　·　1

明述降低距离对量词数词例外，粤语搭配与日语马来不同，描述效应差

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> of dbi (with L1 instruction) from dmono (without L1 instruction), expect for Quantifiers Numerals. This shows the effectiveness of promoting native linguistic information in L2-like dialogue generation. The eight grammatical constructs listed in Table 1 demonstrate human-like distribution patterns when leveraging native knowledge through L1 knowledge injection learning. This is particularly evident in the categories of Agreement–Tense Agreement, Number Agreement, and Subject-Verb Agreement, Pragmatics–Speech Acts, and Reference Words, which play important roles in oral communications (Gao et al., 2025b). Looking at the results across different LLMs

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)　分页文本　原引保留

> Table 4: The distribution divergences dbi and dmono of GPT-4o generated L2 dialogues for different native languages: Korean (kor), Mandarin (cmn), Japanese (jpn), Cantonese (yue), Thai (tha), Malay (msa), and Urdu (urd) where green indicates dbi is less than dmono , while red indicates the opposite.

### C1　随机化　·　1

随机抽取已标对话15%人工复核

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　原引保留

> who are proficient bilingual speakers and are all PhD students in NLP, manually reviewed 15% (randomly sampled) of the annotated dialogues.

### C2　平衡　·　1

按语言等额30段质性审查及按特征四个示例

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=8)　分页文本　本轮定位

> Beyond the statistical analysis, we qualitatively examined 30 LLM-generated L2 dialogues per language across five models, providing an in-depth analysis of L1-specific patterns and LLM-L2 generated traits where the models’ generation diverged from target-language norms in ways that go beyond typical L2 transfer patterns.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　本轮定位

> For Reference Word, we selected four sentences from a dialogue, highlighting reference words (e.g., he, she, her) and presenting them in a few-shot format (detailed prompts in Appendix A.3).

### C3　恒定　·　1

统一生成温度零

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> Generation temperature is set to 0 in our experiments.

### E5　提示编制与评分线索的影响　·　1

统一访谈模板和改进标注指导

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　原引保留

> Our manual validation revealed consistent errors in constructs like Noun-Verb Collocations, where non-collocating tokens (e.g., a little bit trouble) were incorrectly annotated by GPT-4o with unnecessary token trouble. To address this, we refined the few-shot examples and improved the instructions, and conducted a second human validation. As we see improved accuracy for these constructs, we adopted these updated prompts for all experiments.6 under the instructions folder.

### F3　构念效度　·　1

人工审标注84.1%，改搭配错误后二验

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　本轮定位

> This manual assessment found that the GPT-4o annotations had an accuracy of 84.1%, suggesting that it is a viable approach for automatic annotation.

### F4　外部效度　·　1

跨五骨干七语，限单个亚洲学习者库

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> LLAMA3-70B (April 2024), Qwen2.5-72B (September 2024), DeepSeekV3685B (December 2024), and GPT-4o (December 2024). 6.1 L1-Specification Impact across LLMs We present GPT-4o results in Table 4 (full results for all models are in Appendix A.7).

### G1　分析单位　·　1

逐对话按受访方标注后构成特征分布

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　本轮定位

> The interviewee parts are evaluated in our experiments.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)　分页文本　本轮定位

> The blue lines (L2-Generated), orange lines (English-Generated), and green lines (L2-Humans) correspond to LLM-generated dialogue with L1 prompting, that without L1 knowledge injection prompting, and respective human dialogue.

### G5　研究者自由度　·　1

选七语，复核后采纳修订提示，指定质性样本量

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　原引保留

> Our manual validation revealed consistent errors in constructs like Noun-Verb Collocations, where non-collocating tokens (e.g., a little bit trouble) were incorrectly annotated by GPT-4o with unnecessary token trouble. To address this, we refined the few-shot examples and improved the instructions, and conducted a second human validation. As we see improved accuracy for these constructs, we adopted these updated prompts for all experiments.6 under the instructions folder.

### J5　少样本示例选择与排列　·　1

每特征四例，生成另附双语示范

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　原引保留

> For Reference Word, we selected four sentences from a dialogue, highlighting reference words (e.g., he, she, her) and presenting them in a few-shot format (detailed prompts in Appendix A.3).

### J6　提示敏感性　·　1

同一标注任务修订例句及指示，二次人工核验后统一采用，未说明独立开发集

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　原引保留

> Our manual validation revealed consistent errors in constructs like Noun-Verb Collocations, where non-collocating tokens (e.g., a little bit trouble) were incorrectly annotated by GPT-4o with unnecessary token trouble. To address this, we refined the few-shot examples and improved the instructions, and conducted a second human validation. As we see improved accuracy for these constructs, we adopted these updated prompts for all experiments.6 under the instructions folder.

### J8　解码采样与随机波动　·　1

实际生成温度0

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> with the L1 information injection prompting, given the decrease (in distance) 7 Generation temperature is set to 0 in our experiments.

### J14　结构化输出与格式约束　·　1

跨度标注写JSON五字段

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=17)　分页文本　本轮定位

> Each annotation should be an object with 5 fields: – type: the type of annotation – annotation sentence: the annotated sentence – annotation token: the annotated tokens – rationale: the reason why you give the annotation – grammar correctness: the annotated grammar feature is aligned with the native English speaker’s grammar usage • Please return a json object which consists of one or multiple modifications.

### J16　模型作为被试的范式定位　·　1

访谈模拟和真人母语组对照，解释限行为

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=5)　分页文本　原引保留

> are instructed to mimic an L2-English speaker with the respective L1. As a baseline, we also compute dmono when no valid L1 information is provided to LLMs as X ′ . We will consistently use ℓ(Q) = − log Q in our experiments.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=7)　分页文本　原引保留

> (c) NVC of Real L1 Figure 4: Density plots for human-baseline dialogues with different L1s. NVC represents Noun and Verb Collocations, TA for Tense Agreement, and NA for Number Agreement. 4361

### J19　评估可复现性与版本依赖　·　1

列具体型号和年月，非逐次日志

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_109.pdf#page=6)　分页文本　原引保留

> We conduct experiments using five large language models (LLMs) for L2 dialogue generation: LLAMA3-8B, LLAMA3-70B (April 2024), Qwen2.5-72B (September 2024), DeepSeekV3685B (December 2024), and GPT-4o (December 2024).

