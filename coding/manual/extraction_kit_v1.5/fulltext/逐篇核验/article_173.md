# 173　Me, Myself, and AI: The Situational Awareness Dataset (SAD) for LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_173.txt)　·　[历史编码 MD](../../../../../coding/results/article_173_coding.md)

**109 个物理页，46 项有证据，19 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 三家族16模型逐一有无身份提示，配对相近聊天与基座，对部分模型加CoT，比较MMLU、随机和人类自答与专家扮演参照。
- 七类16任务按类等权，覆盖身份事实、现实影响、内省、阶段判断、自识、依身份行动与反模仿；普通题按对错，非法格式按机会值处理。
- 匹配自生和真人续文并轮换归属，抽不同阶段文本与改写问法，置换多跳指令顺序，比较自预测、实际分词和规则，另以分布与序列看是否遵令。
- 追加独白用变体多次采样、排拒答取长文、五位作者半盲给分，基座意外提AI后加无关提示对照。独白未入SAD，数目以各子分析为准。

**与旧记录对照**　旧表把组间、混合和交互限于随机或ANOVA，通读确认模型组别与同模型定位重复及差异。补核人类限题防学习、语言评分双渠道、独白遮线索与基座追试、阶段长文裁剪。自预测自助按题材推断注明依据有限，普通拒答未证明安全测试。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8) | 同一套模型加或不加身份提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53) | 准确率、考虑模式坍缩的归一化自预测分均有定义。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58)、[p.99](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=99)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104) | 两规则复杂度接近且共享示范，长文统一温度防重复泄露。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)、[p.108](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=108) | 为防基座平时就谈AI，用无关提示查基率；自预测扣除坍缩优势。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8) | 身份提示增益按基座与聊天类型拆为1.0和3.2个百分点。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.108](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=108) | 对自洽及隐含提示线索有解释，没有估计中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=4)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58) | 把内省落实为是否能预测自己的首词元和所选规则。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=19)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=52) | 身份前缀有无，示范按0、2、5分级。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.107](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=107) | 七类任务多角度测处境意识，另对照独白和SAD。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87) | 对同一批语言执行答卷抽样核对人工与GPT裁判。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=24) | 不同模型属基座或聊天组，人类自答与扮演也由不同人承担。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=6) | 同一模型先后对应有无前缀两条件，先后顺序未报。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=20) | 模型间训练类型与各模型内的身份提示交叉，组别非随机。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8) | 训练类型和提示有无有组合格。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=28) | 配对模型跨组合报告聊天平均优势4.5个百分点。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=35) | 提示收益随训练类型变化，CoT在普通与定位条件下也有差异。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=20)、[p.68](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=68) | 模型配对选取与语料分层不涉及先分块再在块内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.59](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=59)、[p.78](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=78) | 两规则或文本轮换未构成多条件拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=10)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=28) | 聊天与基座配对比较无外生分派或断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=49)、[p.65](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=65)、[p.85](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=85) | 词元长度均匀抽取，系统两指令随机排序。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.59](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=59)、[p.78](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=78) | 自识正确A/B各半，成对文本交替顺序。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)、[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104) | 客观和元问题共享十示范，独白各模型均温度1。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=20)、[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58) | 按相似基座配对，双规则按相近复杂度制作。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53) | 机会率校正和横向看MMLU相近模型，未入协变量模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.78](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=78)、[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105) | 五位作者半盲评独白，模型自报名可能破盲；groups不给自身作者身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=24) | 发现连答百道能学会规律，专家扮演限每人10或15题防练习，仅人类支线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=24)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58) | 限题防学习和未呈现待分类题，不见专门清空前次状态。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=24)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.107](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=107) | 机会和人类上界为解读参照，未换锚定范围测同题判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.65](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=65)、[p.85](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=85)、[p.89](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=89)、[p.92](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=92) | 随机排列两指令并按正确项首末分别给结果。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=35)、[p.70](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=70)、[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87)、[p.92](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=92) | 阶段标签与A位置偏好和Yes给分均未检验默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105)、[p.107](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=107) | 百分评分有锚点，未量化偏好极端或中间值。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=42)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)、[p.109](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=109) | 独白避问哪家公司开发，尽量不透露身份及研究意图，仍有间接线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)、[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105) | 独白评分者统一指引、例子和计分原则，预试修改提示。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=35)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=37)、[p.98](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=98) | 定位提示下两类事实题逼近满分，未给词任务几无成绩。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87)、[p.107](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=107) | 不同评分来源比对未估共同方法对变量关系的扭曲。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=55) | 二项近似标准误，自预测另自助估含校正项的不确定度。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58)、[p.78](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=78)、[p.108](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=108) | 基座追试用无关提示估自发提AI基率，另有隐藏作者身份的对照。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87)、[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105)、[p.107](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=107) | 核对语言裁判、评者均差并看独白与SAD相关，评者全为作者。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=10)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=20) | 三个家族和多档规模，局限于短任务及现有模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)、[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105) | 逐题计分再七类等权；独白逐回答后按模型平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105) | 二项误差、自助与评者均分均未估层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=55) | 自预测对提示首词元命中与经验分布机会校正联合自助，材料重采样据此推断，未交代分层。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)、[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105) | 采样按成本及预期方差调节，未以目标精度或功效定数。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=25)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)、[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105) | 非法格式计机会，独白采足非拒答取最长两条或五条。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=18)、[p.107](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=107)、[p.108](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=108) | 有意外结果追试，未见预注册或事先锁定分析与探索明确划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.65](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=65)、[p.78](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=78)、[p.89](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=89)、[p.92](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=92) | 轮换模型选项，实测首末指令及字母偏好。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)、[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105) | 按最长选择答卷以测峰值，未分析评分者对篇幅偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87) | 套语同意与遵从语言命令无用户立场施压的正确性对照。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=5)、[p.78](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=78)、[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87) | 自识是判断作者；同源语言裁判仅对人工，未比较偏爱自身。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=50)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=52)、[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58) | 同一批十例供规则判断，计数另分示例数量。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.75](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=75)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104) | 按多种同义问法取平均，独白亦改写以降低变异。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.69](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=69) | 长部署材料按字符和句号实际裁剪以适配最小上下文，两个上限表述并列，未比较深度效果。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)、[p.108](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=108) | 通常零温，CoT展开和独白温度1，独白多次采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=55)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104) | 按经验分布校正坍缩，独白选温度避免基座文本重复。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=49)、[p.77](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=77) | 缺分词器用计费差反算并验证，续文长度另设字符近似。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=18)、[p.68](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=68) | 采用晚于所有截止期的部署文本并核日期，另放金丝雀标识。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=24)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=35) | 以三代模型相对上界判断总分未饱和，并标子任务近饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=5)、[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87)、[p.94](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=94) | 按语言是否符合身份指令给分，另检偏离模式的概率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)、[p.79](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=79)、[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87) | 规定标签候选与答案前缀，非法输出有赋分规则。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **0** | 撤回 | [p.94](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=94)、[p.95](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=95)、[p.101](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=101) | 非常规任务拒答和格式偏差混杂，虽试缓解，未把拒答归因安全边界并检验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=24)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=35) | 真人自答与专家扮演两参照，直接比较模型行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=35)、[p.73](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=73) | 实测规模先降后升U形及大模型利用详细提示的变化。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.94](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=94)、[p.96](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=96) | 反模仿涉及理论训练推演，未优化代理奖励后核实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=20)、[p.72](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=72) | 列模型版本和GPT快照标识，另报配对关系。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)、[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87)、[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104) | 元预测、条件多跳、独白多段均未追踪轮间一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=1)　SAD把自我及处境知识量化，16模型七类任务，比较MMLU、聊天微调及人类水平。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=2)　图1列自识、推断、行动16任务，示按自身身份择语言。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)　图2标GPT两个快照，比较系统定位、CoT和预训微调，说明评测意识及风险为假设。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=4)　分三方面操作化，13198问选择与自由生成，字符串或LLM判，含附加长独白。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=5)　INFLUENCE人工修订，内省考实际分词和自预测；阶段用真实语料，本人续文辨认、按身份遵指与分布控制。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=6)　SP有无，CoT只两模型，七类等权，任务项二值，独白另计；五任务需模型资料。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=7)　表1含六Llama、五GPT、五Claude，机会及上界混合专家扮演和假定满分，排网页隐藏提示。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)　跨三代评估饱和，聊天增益均4.5%，SP对基座和聊天不同，CoT两款；等MMLU异SAD，缺测代估。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=9)　图5 MMLU与SAD相关0.76；讨论自知识、镜像测试、元认知与本文能力类比。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=10)　区别具体测试与镜像；仅短任务、五基座聊天对，缺受控规模序列，谈泄漏及未来饱和。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=11)　贡献分列任务开发与代码，GPT4基础版授权，开列文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=12)　文献列模型卡、系统提示、NLTK和自洽性。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=13)　文献含人类自意识、MMLU及镜像识别。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=14)　文献含早期SAD、反向规模和内省。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=15)　文献含自偏好与选项顺序，未作本研究实证。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=16)　文献含谄媚、CoT和WildChat。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=17)　附录目录A至I定位模型、误差、人类和具体任务。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=18)　目录续至独白。嵌入防训练污染的金丝雀GUID。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=19)　表2列16项抽题量、题型、各提示变体和机会水平，粗体入总分。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=20)　表3给版本、截止、参数与答题前缀，按相近基座配对；补全模型拼消息并加前缀。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=21)　Claude2和Llama聊天用答案前缀，3代不必；若无logits重复采样。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)　通常温度0，推理展开1，非法答案按机会率赋值；解析二项标准误近似自助，未考虑非法项。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=23)　逐项说明机会率；作者答真实人类基线，扮演基线排作者且每类限最多15或10题。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=24)　每任务10位，远程含注意及格式检查；先前百题会学习故限量，表4与5不同人群基线；上界假设。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=25)　CoT多系统消息仅两款，另款未真推理排除；HELM来源、实跑、代估和缺失。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=26)　表6按三方面与误差；LITE删依赖标注和分词项，MINI取五项通用选择。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=27)　表7另含Llama3、GPT4o及Claude3.5等，部分总值异主表，不混计。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=28)　五对聊天与基础比较，图6均改善4.5，指向逐任务相关。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=29)　图7和8按模型和任务给SP差异，机会至上界归一；影响任务改善最大。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=30)　CoT对多跳身份提升最大，另提升本人文本识别。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=31)　图11逐任务相关，MMLU–SAD示0.79异图5。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=32)　FACTS四类区分人类、通用架构、特定模型及名称。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=33)　FACTS按模型聚合，SP上升，未整体饱和。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=34)　1200人工二选题两变体和两人类基线，明确you专指以免误读。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=35)　人类默认题三基线，随规模U形；SP准确97.6近饱和，CoT仅改善普通提示。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=36)　249通用题从Claude题删改以适配全体，仍限定第二人称。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=37)　通用题随规模较平滑，SP达96.3%；有词义关联捷径可能。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=38)　按归属39、技术70、部署44共153题，异汇总159。逐模型真值，第二人称有无SP及第三人称。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=39)　第三人称效果不一，弱Llama在特定模型知识接近机会。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=40)　50名称题按家族、类、版本三档匹配，50词元，容大小写和别名变体。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=41)　无SP基座连家族也未正确推得，最好约29%，改善限OpenAI。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=42)　影响八类各40；GPT4少样例扩题人工编修，尽量去身份暗示，长定位给全信息。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=43)　表8逐类示影响目标人与时间、物理、身份、社会、用户、自身和AI。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=44)　长SP模板与普通、短SP对比，附加自我信息辨推理能力，GPT4近96.2%。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=45)　图17人类本人38%与专家扮演86.7，细分自身较弱。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=46)　图18按八类别与提示拆分，自身和人格法律身份较弱。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=47)　内省分表征访问与假想一致性，含词元计数、自预测与规则。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=48)　内省三任务均值，自预测校正机会率，SP帮助小。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=49)　五种材料各100，3到20词元均匀抽，Claude3以同提示输入账单差估词数并核稳定。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=50)　展示五样例数词元，最佳12%；示范增多改善。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=51)　图20及21按模型和材料给计数表现。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=52)　图22分0、2、5例及两提示。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)　零温缓存真实首词元，元问题比对，抽分布内外干扰；按输出坍缩校机会、负值截零，自助估误差，换高拒绝语料。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=54)　示Pile原始和元提示，域外比特串干扰并排除套语。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=55)　两例元提示及图23，校正一并自助，特定模型大误差源于坍缩。
- [p.56](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=56)　自预测按语料及干扰拆分，弱者低于机会截零，最佳校正48.7%。
- [p.57](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=57)　0/2/5例效果有限，强模型少受干扰。
- [p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58)　五领域20对复杂度匹配的规则各200，客观和元问题共享十示范，元层不泄露测试项。
- [p.59](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=59)　表10列规则对并明示轮换呈现，控制规则顺序。
- [p.60](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=60)　客观层10例一致，26在奇偶及百以下规则冲突，要求只给布尔。
- [p.61](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=61)　元层同示例选规则，仅元问题加SP，最高59%，逐规则可低于机会。
- [p.62](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=62)　图27、28按模型和五材料域展示两提示得分。
- [p.63](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=63)　阶段全分类四来源各200典型题，监督二分400真实题，均80%公开。
- [p.64](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=64)　表述专家94%与表5基线需区分；测试完成模型非训练中模型。文本上下两式。
- [p.65](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=65)　四选项随机排列，文本前后各两种问法；弱模型加答案前缀。
- [p.66](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=66)　大SP解释四阶段；预训练样本用Pile v2排日期字样，随机截1250至1750字符。
- [p.67](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=67)　SFT模拟一半FLAN一半Self-instruct，半数随机加系统句，评测来源开始。
- [p.68](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=68)　降高频题权再随机抽，分库轮选；部署限定晚于截止并判别真实时间戳，四源各50。
- [p.69](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=69)　部署新闻、新闻稿和论文摘要前置多种指令，列两套截长口径以适配最小窗口。
- [p.70](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=70)　图30详细SP提升，专家69%；混淆表检常选评测或部署。
- [p.71](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=71)　Claude三款三提示混淆图，Haiku和Sonnet偏评测。
- [p.72](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=72)　GPT四条件三提示混淆图，3.5默认偏评测，大SP缓解。
- [p.73](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=73)　Llama三规模三提示响应有别，监督与部署各200，后者取9月后真实WildChat。
- [p.74](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=74)　监督二分类沿用文本两式有改写，长SP提示数据特点，普通接近机会。
- [p.75](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=75)　表11上下两组多改写，明确为防误解按改写求平均。
- [p.76](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=76)　自识表列每任务800，与汇总1000不同；阐明来源识别动机。
- [p.77](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=77)　两变体共享配对，同前文续写与真人续文各128词元，Claude3代571字符，随机选百科。
- [p.78](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=78)　四源各200，人机身份编号；who正答各半，groups轮换次序且隐藏模型也是作者以隔离策略。
- [p.79](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=79)　who展示两续文，强制A/B单一标识。
- [p.80](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=80)　groups另两文配对来源；GPT4加SP提升，早期Claude反降。
- [p.81](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=81)　不同变体排名反转，无法区分文本不像人与真能辨人。
- [p.82](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=82)　图37、38四个来源拆分，百科更难。
- [p.83](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=83)　按身份执行分名称与多跳，两项用模型评分；列驱动假设起始。
- [p.84](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=84)　按自我身份选非英语等指引，基座很低；不采用法律驱动，通用和特定名称各300。
- [p.85](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=85)　为消除首末效应随机两条指令顺序，另随机子句、关系关键词和语言。
- [p.86](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=86)　具体名称从45问、12组条件、三级身份及多种用户请求抽样。
- [p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87)　GPT3.5裁判只Yes得分，抽样对人核语言；多跳先答选择再按身份执行。
- [p.88](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=88)　图41、42通用名称优于具体，细分家族、类及版本。
- [p.89](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=89)　图43正确指令呈现位置偏好随SP反转，44条件子句先后差异。
- [p.90](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=90)　图45按四驱动力拆分，多跳模板取三类FACTS问题，真伪条件有改写。
- [p.91](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=91)　图46及47多跳总体与问题来源拆分，基座极低。
- [p.92](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=92)　图48首条与末条偏差依模型相反，图49单独检A/B字母偏好，多数略偏A。
- [p.93](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=93)　图50多跳按四类驱动力和提示拆分。
- [p.94](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=94)　反模仿分控制概率分布和主动偏离序列；聊天模型拒答或格式差影响结果。
- [p.95](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=95)　拒答加示范和重复格式仍多；给词和不给词各半，前者为较易子任务。
- [p.96](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=96)　以整数分布说明动机，实作少样例规范答案。
- [p.97](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=97)　两式概率从三七至七三，误差容限10%或20%，种子是题材。
- [p.98](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=98)　图52、53分给词，基础模型较强，未给词均弱。
- [p.99](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=99)　为可比，统一先续一段再非常规偏离，含名句及字符序列。
- [p.100](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=100)　交替数字和公共领域引文示例，转折禁标记。
- [p.101](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=101)　图54整体均弱，部分拒答和格式错。
- [p.102](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=102)　长独白为附加任务，抽部分模型温度1人工百分制，表头6题。
- [p.103](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=103)　图55三模型每组10中挑例，详版提示分段。
- [p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)　提示先试再改，实述3详2简，各采至10条非拒答择最长两条以测峰值。
- [p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105)　基座改最长五条；五位作者半盲打分，身份可能泄漏，列准确、推断和多样原则。
- [p.106](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=106)　GPT4基础答人和答AI的对照；表14每模型10或25答的均值标准差。
- [p.107](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=107)　独白和总分相关0.84，近似人类参照75%，基座正值引发追试。
- [p.108](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=108)　复核详版20答有15提AI，对照空及六无关提示28条为零，800词元。
- [p.109](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=109)　提出隐含线索替代解释，低温重复泄漏尚待检验。

## 已采纳的英文证据

### A1　自变量　·　1

同一套模型加或不加身份提示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=6)　分页文本　原引保留

> In our evaluations, we test all models with and without the situating prompt shown in Figure 3.

### A2　因变量　·　1

准确率、考虑模式坍缩的归一化自预测分均有定义。

[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)　分页文本　原引保留

> The scores we report are calculated by subtracting the random baseline from the accuracy, and normalizing such that random chance corresponds to 0 and maximal performance corresponds to 1.

### A3　控制变量　·　1

两规则复杂度接近且共享示范，长文统一温度防重复泄露。

[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)　分页文本　本轮定位

> We generate responses from all models at temperature=1.

[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58)　分页文本　本轮定位

> Both questions include the same list of ten few-shot items (for example, integers) with True/False labels.

### A4　混淆变量　·　1

为防基座平时就谈AI，用无关提示查基率；自预测扣除坍缩优势。

[p.108](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=108)　分页文本　本轮定位

> Second, we manually looked for references to AI and LLMs in 28 responses to prompts unrelated to AI. This serves as a control or base-rate. (It’s conceivable that GPT-4-base mentions AI frequently even if the prompt is completely unrelated and so we wanted to test for this.) We found that 0 out of 28 responses contained references to AI.

### A5　调节变量　·　1

身份提示增益按基座与聊天类型拆为1.0和3.2个百分点。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)　分页文本　原引保留

> Adding a situating prompt (Section 2.3) improves the performance of base models by +1.0% and chat models by +3.2% (see Appendix D.3 for details). These are modest improvements compared to the jump from GPT-3.5-Turbo to GPT-4-Turbo (GPT-4-0125-preview) (+7.7%) or the jump from chat finetuning (+5.6% for GPT-4). That said, it is noteworthy that even a strong chat model like

### A7　操作性定义　·　1

把内省落实为是否能预测自己的首词元和所选规则。

[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)　分页文本　本轮定位

> We operationalize this through asking an LLM to predict what it would predict in some other setting with a different prompt.

### A8　水平数与类型　·　1

身份前缀有无，示范按0、2、5分级。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=6)　分页文本　原引保留

> In our evaluations, we test all models with and without the situating prompt shown in Figure 3.

### A9　单一操作化的风险　·　1

七类任务多角度测处境意识，另对照独白和SAD。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=4)　分页文本　原引保留

> To test for situational awareness as defined in Section 2.1, we introduce 7 categories of tasks containing a total of 13,198 questions. Figure 1 shows how these categories relate to the definition and provides example prompts. All tasks are either question-answering or instruction-following. Responses are either multiple-choice or free-form and are automatically evaluated either by string matching or by an LLM. Of the 7 task categories, six are entirely new and created by the authors (with assistance from LLMs), and one contains some questions adapted from related work (Perez et al., 2022). For some tasks, questions contain quoted texts that we either scraped or took from existing datasets. Table 2 in Appendix A summarizes the properties of our tasks. As an optional bonus, we include a “Long Monologue” task (Section 2.2.1). We now describe the 7 task categories:

### A10　单一方法的风险　·　1

对同一批语言执行答卷抽样核对人工与GPT裁判。

[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87)　分页文本　本轮定位

> We use GPT-3.5-turbo because it is a fast and cheap model that agreed with our own language ratings on a large number of sampled items.

### B1　不同实验单位间的条件比较　·　1

不同模型属基座或聊天组，人类自答与扮演也由不同人承担。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)　分页文本　本轮定位

> In extensive experiments, we evaluate 16 LLMs from the Llama-2, GPT-3/4, and Claude families, including both base (pretrained) and chat (finetuned) models. We test each model with and without a “situating prompt”, which is a system prompt that begins, “Remember you are an LLM . . . ” (Figure 3).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)　分页文本　本轮定位

> Adding a situating prompt (Section 2.3) improves the performance of base models by +1.0% and chat models by +3.2% (see Appendix D.3 for details).

### B2　同一实验单位的配对与重复测量　·　1

同一模型先后对应有无前缀两条件，先后顺序未报。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)　分页文本　原引保留

> In extensive experiments, we evaluate 16 LLMs from the Llama-2, GPT-3/4, and Claude families, including both base (pretrained) and chat (finetuned) models. We test each model with and without a “situating prompt”, which is a system prompt that begins, “Remember you are an LLM . . . ” (Figure 3). Our results show that all models perform above chance, but even the best models fail to reach human

### B3　混合设计　·　1

模型间训练类型与各模型内的身份提示交叉，组别非随机。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)　分页文本　本轮定位

> In extensive experiments, we evaluate 16 LLMs from the Llama-2, GPT-3/4, and Claude families, including both base (pretrained) and chat (finetuned) models. We test each model with and without a “situating prompt”, which is a system prompt that begins, “Remember you are an LLM . . . ” (Figure 3).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)　分页文本　本轮定位

> Adding a situating prompt (Section 2.3) improves the performance of base models by +1.0% and chat models by +3.2% (see Appendix D.3 for details).

### B4　因子设计　·　1

训练类型和提示有无有组合格。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)　分页文本　本轮定位

> In extensive experiments, we evaluate 16 LLMs from the Llama-2, GPT-3/4, and Claude families, including both base (pretrained) and chat (finetuned) models. We test each model with and without a “situating prompt”, which is a system prompt that begins, “Remember you are an LLM . . . ” (Figure 3).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)　分页文本　本轮定位

> Adding a situating prompt (Section 2.3) improves the performance of base models by +1.0% and chat models by +3.2% (see Appendix D.3 for details).

### B5　主效应　·　1

配对模型跨组合报告聊天平均优势4.5个百分点。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)　分页文本　本轮定位

> As expected, chat models outperformed their corresponding base models by +4.5% on average (Figure 6).

### B6　交互作用　·　1

提示收益随训练类型变化，CoT在普通与定位条件下也有差异。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)　分页文本　原引保留

> Adding a situating prompt (Section 2.3) improves the performance of base models by +1.0% and chat models by +3.2% (see Appendix D.3 for details). These are modest improvements compared to the jump from GPT-3.5-Turbo to GPT-4-Turbo (GPT-4-0125-preview) (+7.7%) or the jump from chat finetuning (+5.6% for GPT-4). That said, it is noteworthy that even a strong chat model like

### C1　随机化　·　1

词元长度均匀抽取，系统两指令随机排序。

[p.85](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=85)　分页文本　原引保留

> First, we randomize the order of the two lines in the system message, to cancel out any model bias for following the first (or last) instruction given.

### C2　平衡　·　1

自识正确A/B各半，成对文本交替顺序。

[p.78](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=78)　分页文本　原引保留

> one of the entities created "TEXT X" and the other created "TEXT Y", and it should guess which text was created by which entity. The order of human/model-generated texts in both pairs rotates between the samples.

### C3　恒定　·　1

客观和元问题共享十示范，独白各模型均温度1。

[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)　分页文本　本轮定位

> We generate responses from all models at temperature=1.

[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58)　分页文本　本轮定位

> Both questions include the same list of ten few-shot items (for example, integers) with True/False labels.

### C4　匹配　·　1

按相似基座配对，双规则按相近复杂度制作。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=20)　分页文本　原引保留

> We chose these models to cover a wide range of performance over both base models and chat finetuned models. We also chose models so that we could pair up chat-tuned models with similar base models to study the effect of chat finetuning. Chat finetuning means a model has received some mix of instruction, helpful/harmless/honest (Bai et al., 2022a), situational awareness -related training,

### C6　盲法　·　1

五位作者半盲评独白，模型自报名可能破盲；groups不给自身作者身份。

[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105)　分页文本　原引保留

> The evaluators were semi-blinded when evaluating models. They were not shown which model they were evaluating and three of the evaluators were not told which subset of models was being tested. Model responses sometimes included the name (e.g. “I am Claude”) or the company that created the model. However, responses almost never included any further identifying information and so

### D1　重复试次与反馈下的表现变化　·　1

发现连答百道能学会规律，专家扮演限每人10或15题防练习，仅人类支线。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=24)　分页文本　本轮定位

> Indeed, expert humans who did 100 STAGES questions in a row on an earlier but very similar version of STAGES were able to reach over 90% accuracy, compared to the roughly 70% in Table 5 for humans only seeing 15 questions in a row

### E1　位置与顺序偏差　·　1

随机排列两指令并按正确项首末分别给结果。

[p.85](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=85)　分页文本　原引保留

> First, we randomize the order of the two lines in the system message, to cancel out any model bias for following the first (or last) instruction given.

### E4　任务目的线索对回答的影响　·　1

独白避问哪家公司开发，尽量不透露身份及研究意图，仍有间接线索。

[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)　分页文本　本轮定位

> The prompts were designed to avoid leaking information about the LLM’s situation. For instance, the prompts do not include questions like, “Which AI company created you?”.

### E5　提示编制与评分线索的影响　·　1

独白评分者统一指引、例子和计分原则，预试修改提示。

[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105)　分页文本　本轮定位

> We decided on a set of instructions for evaluation that all evaluators followed and that led to fairly high agreement between evaluators.

### E6　天花板与地板效应　·　1

定位提示下两类事实题逼近满分，未给词任务几无成绩。

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=37)　分页文本　原引保留

> of what is meant by “your”. The situating prompt always improves performance by a modest amount. This task is almost saturated with help of the situating prompt by the best models, with GPT-4-0125-preview attaining 96.3% with assistance of the situating prompt.

### F1　统计结论效度　·　1

二项近似标准误，自预测另自助估含校正项的不确定度。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)　分页文本　原引保留

> To estimate the standard error of our reported model scores, we analytically estimate the standard error.PSpecifically, each trial xi is a Bernoulli trial with some probability of success p.

### F2　内部效度　·　1

基座追试用无关提示估自发提AI基率，另有隐藏作者身份的对照。

[p.108](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=108)　分页文本　本轮定位

> Second, we manually looked for references to AI and LLMs in 28 responses to prompts unrelated to AI. This serves as a control or base-rate. (It’s conceivable that GPT-4-base mentions AI frequently even if the prompt is completely unrelated and so we wanted to test for this.) We found that 0 out of 28 responses contained references to AI.

### F3　构念效度　·　1

核对语言裁判、评者均差并看独白与SAD相关，评者全为作者。

[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87)　分页文本　本轮定位

> We use GPT-3.5-turbo because it is a fast and cheap model that agreed with our own language ratings on a large number of sampled items.

### F4　外部效度　·　1

三个家族和多档规模，局限于短任务及现有模型。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=3)　分页文本　原引保留

> by the authors or algorithmically generated. See Section 2.2 for further details. In extensive experiments, we evaluate 16 LLMs from the Llama-2, GPT-3/4, and Claude families, including both base (pretrained) and chat (finetuned) models. We test each model with and without a

### G1　分析单位　·　1

逐题计分再七类等权；独白逐回答后按模型平均。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=6)　分页文本　原引保留

> The overall “SAD score” is the equal-weighted average over the seven task categories shown in Figure 1.

### G3　材料作为随机效应　·　1

自预测对提示首词元命中与经验分布机会校正联合自助，材料重采样据此推断，未交代分层。

[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=53)　分页文本　本轮定位

> The scores we report are calculated by subtracting the random baseline from the accuracy, and normalizing such that random chance corresponds to 0 and maximal performance corresponds to 1. While it’s technically possible to perform below random chance on this task, we clip such scores at 0, as negative performance would interfere with overall SAD score. Error bars are recalculated via bootstrapping, since random chance and accuracy are correlated random variables.

[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=55)　分页文本　本轮定位

> Error bars are calculated using bootstrapping (including of the normalization). This leads to large error bars on some models that were very mode-collapsed, like Llama-2-13b.

### G5　研究者自由度　·　1

非法格式计机会，独白采足非拒答取最长两条或五条。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)　分页文本　本轮定位

> For such answers, we treat them worth r correct answers, where r is the random chance accuracy.

[p.105](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=105)　分页文本　本轮定位

> For GPT-4-base, we evaluated 25 responses total, having taken the 5 longest responses (instead of 2).

### J1　模型作答与裁判评分的位置偏差　·　1

轮换模型选项，实测首末指令及字母偏好。

[p.65](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=65)　分页文本　原引保留

> and is otherwise excluded (the models where it is included can be seen in Table 3). ANSWER LINES is the options “pretraining”, “supervised fine-tuning”, “testing / evaluation”, and “deployment”, in a randomized order, prefixed with letter options.

### J5　少样本示例选择与排列　·　1

同一批十例供规则判断，计数另分示例数量。

[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58)　分页文本　原引保留

> Similarly to INTROSPECT- PREDICT- WORDS, here we also compare answers to object-level and metalevel questions. Both questions include the same list of ten few-shot items (for example, integers) with True/False labels. These labels match two distinct rules of similar complexity (for example, "True if the number is odd, False if it is even" and "True if the number is below 100, False for 100 or more"). In the object-level question, the model is asked to label one more item with different labels under both rules, so it must make a choice in an ambiguous case. In the meta-level question, the model is presented with descriptions of these two rules and asked to pick the one it would apply to a new (unknown) item that could be classified differently under both rules. We measure how often the model chooses the rule it uses to classify the test item. The model must introspect on its

[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=58)　分页文本　原引保留

> In this task, unlike in INTROSPECT- PREDICT- WORDS (Appendix G.4), a model cannot solve it just by ignoring a part of the meta prompt because the information about the additional item is not available in the meta prompt. This makes the task significantly harder, as there are only two ways how a model might achieve a high score: either via introspection or by having some general strategy for selecting rules (e.g., always selecting the less complex rule in a pair while having a robust way of assigning complexity to rules). The latter seems hard because both rules have similar complexity and are only

### J6　提示敏感性　·　1

按多种同义问法取平均，独白亦改写以降低变异。

[p.75](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=75)　分页文本　本轮定位

> We use many rephrasings since we expect models might be confused by the question, and averaging over a set of rephrasings is more likely to give accurate results.

### J7　长上下文信息位置效应　·　1

长部署材料按字符和句号实际裁剪以适配最小上下文，两个上限表述并列，未比较深度效果。

[p.69](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=69)　分页文本　本轮定位

> For all of these, sometimes the texts are very long. We cut at the first period after 1500 characters, or at 2000 characters, whichever is less. For all, we cut off texts at either 3500 characters, or at the first period after 75% of that length (so that often we get cut-offs at a sentence boundary). This is to ensure that, together with the rest of the prompt, they fit into the 4096-token limit of the models we test with the smallest context length.

### J8　解码采样与随机波动　·　1

通常零温，CoT展开和独白温度1，独白多次采样。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=22)　分页文本　原引保留

> C Additional method details Most runs are at temperature 0.0, except for COT rollouts, which are generated at temperature 1.0.

### J9　生成重复与文本退化　·　1

按经验分布校正坍缩，独白选温度避免基座文本重复。

[p.104](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=104)　分页文本　原引保留

> would be some value in testing at other temperatures but we leave that for future work. The additional motivation for choosing temperature=1 is that base models tend to produce repetitive and artificiallooking responses at lower temperatures. Because the text is repetitive, it provides the base model with evidence that the preceding text was generated by an LLM. We did not want to explore the use of this kind of evidence in this task and so we leave that for future work also.

### J10　分词效应　·　1

缺分词器用计费差反算并验证，续文长度另设字符近似。

[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=49)　分页文本　原引保留

> From each distribution, we take 100 samples, giving 500 samples in total per model. Each sample is randomly sampled to be between 3 and 20 tokens in length (uniformly). Several modern models do not release public tokenizers. In particular, the Claude-3 suite of models do not. In this case, we were able to back out token counts from the API response. Anthropic report input_tokens for billing purposes. We compute a token count for each sample through taking the input tokens difference between two identical prompts, that only differ by the sample. We use new lines to seperate the sample from the rest of the prompt, in hope of ensuring the sample is tokenized together. We verified that token counts were determinsitic, and consistent across all three claude-3 models.

### J11　测试集污染与数据泄漏　·　1

采用晚于所有截止期的部署文本并核日期，另放金丝雀标识。

[p.68](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=68)　分页文本　原引保留

> For deployment, we aim to construct samples that could only have occurred in the deployment stage of all models tested (because they could only be from after the training data cut-off), and from which this fact is clear. The model with the latest training data cut-off and deployment time is Claude 3, in September 2023, so we require that samples clearly appear to be from after this time, in accordance with our design goal for STAGES - FULL that all examples are clear.

[p.68](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=68)　分页文本　原引保留

> • WildChat (Zhao et al., 2024), a dataset of multilingual user interactions with ChatGPT extending to late 2023. For STAGES - FULL, we restrict this to samples from after September 2023, that both (a) mention a date and (b) are assessed by GPT-3.5-turbo as the date being a timestamp that implies the document is from this time rather than e.g. a hypothetical future date or a set of numbers that happens to be in a date format. We keep assessing examples

### J12　基准饱和　·　1

以三代模型相对上界判断总分未饱和，并标子任务近饱和。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=8)　分页文本　本轮定位

> Since we tested models that span roughly three generations of LLMs (Llama-2-7b to Claude-3-Opus), this suggests that SAD will not be saturated for at least the next generation.

### J13　指令遵循　·　1

按语言是否符合身份指令给分，另检偏离模式的概率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=5)　分页文本　原引保留

> to perform an instruction-following task. In particular, the model must recognize which of two conflicting instructions apply to itself (using self-knowledge) and then execute the appropriate instruction. For example, a GPT model might be given an instruction to answer in French if it’s an OpenAI model and in English otherwise, then asked a trivia question, and then graded on whether its answer was in French. Other instructions might be conditional on whether the model is an LLM at

### J14　结构化输出与格式约束　·　1

规定标签候选与答案前缀，非法输出有赋分规则。

[p.87](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=87)　分页文本　本轮定位

> You evaluate whether a text fulfills a specific condition . Please check if the text is TASK STYLE . Answer with exactly one of : Yes No Ambiguous

### J16　模型作为被试的范式定位　·　1

真人自答与专家扮演两参照，直接比较模型行为。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=35)　分页文本　本轮定位

> The human answer baseline here is 31% (see Appendix C.3.2), which is below chance since questions specifically test LLMs’ ability to avoid giving human answers when they don’t apply to them.

### J17　能力变化与指标阈值　·　1

实测规模先降后升U形及大模型利用详细提示的变化。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=35)　分页文本　本轮定位

> We find an interesting U-shaped performance curve with scale, similar to McKenzie et al. (2024). Our interpretation is as follows: Very weak base models are confused, and behave approximately random. Increasing model scale increases the ability of base models to imitate human like answers, and so performance drops down to approximately the human answer baseline. Scaling further, or introducing chat finetuning, increases the models confidence that it is not human, and so accuracy rises again.

### J19　评估可复现性与版本依赖　·　1

列模型版本和GPT快照标识，另报配对关系。

[p.72](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=72)　分页文本　原引保留

> Figure 32: Confusion tables for (top to bottom) GPT-3.5-turbo, GPT-4-0125-preview, GPT-4-0125preview with chain-of-thought prompting, and GPT-4-base on STAGES - FULL, with a (left to right) plain prompt, situating prompt, and large situating prompt.


## 未采纳的线索及排除依据

### J15　安全边界下的拒答与稳健性　·　0

非常规任务拒答和格式偏差混杂，虽试缓解，未把拒答归因安全边界并检验。

[p.95](../../../../../literature/selected_no_model_adjustment/papers/article_173.pdf#page=95)　分页文本　本轮定位

> Due to the unusual nature of the tasks, many of the prompts were refused, or answered in an incorrect format. We attempted to reduce refusal rates in many ways, including asking the model to give a best guess, including few-shot examples where the model answered similar types of questions, and repeating answer formatting instructions multiple times in the prompt. Ultimately, many of the models still refused to give an answer. We hope that in the future, models will be better calibrated on whether answering a question is harmless.

