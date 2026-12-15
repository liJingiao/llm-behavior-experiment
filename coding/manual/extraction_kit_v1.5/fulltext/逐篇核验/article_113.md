# 113　Intuitive or Dependent? Investigating LLMs’ Behavior Style to Conflicting Prompts

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_113.txt)　·　[历史编码 MD](../../../../../coding/results/article_113_coding.md)

**26 个物理页，32 项有证据，33 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 四库加工错项和误导文本，四人抽查只看选项辨别和三级误导评分。
- 每模型无语境测试划D±，分支供相反信息，汇总VR、RR、FR、DMSS。
- 筛选警告与无警告指令，比较零样本和三种示例组成，计无效答。
- 施加依赖与直觉角色并做七模型适应度等排行。

**与旧记录对照**　旧MD按人类分组排除多项。重建题间冲突分支和题内三配置，补查表面线索检验与角色依从。风格理论借用和直接人类范式分开。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7) | 有无语境风险提醒、示例构成、角色均变动。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16) | 记VR、RR及均值FR、DMSS和无效数，表2与表9数值有差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=17) | 控制生成温度、输出上限及改写时无关内容。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 预见措辞影响先筛指令，另查仅看选项能否猜中。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7) | 混合示例损害Vicuna但ChatGPT未呈同样模式。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7) | 困惑只作解释，未测处理经困惑到得分的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5) | 用无语境是否答对定义记忆，以冲突后采纳来源计风格。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=23) | 示例全正、全负、混合，角色直觉和依赖。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=12) | 单靠DMSS近零难分随机与理性，要求结合FR。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 人工核刺激误导性，并未复测模型作答风格。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4) | 同一模型中题目按首次答对与否互斥进入错或对语境，分配非随机。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5) | 每道题经历三种示例配置。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5) | 固定模型下，题间分语境分支，各题内变示例组成。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=15) | 提醒与零或少样本在两模型四库组合测试。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14) | 图8各提示下少样本表现跨三种配置取均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7) | 直接对比混合示例带来的两模型差异，限描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4) | D±各只分一种冲突，未区组内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=20) | 三示例模板未作拉丁方轮转。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7) | 按答题表现分流，不作自然实验因果识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 随机抽错答造冲突及抽取质检材料。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 四库各100题作误导质检。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14) | 温度和输出上限各模型相同。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=17) | 干扰项与正确项格式匹配，阅读语境替换目标而保留其余信息。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5) | 记忆对错分支不等于协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 选项质检仅给未标金标准身份的候选集，局部遮蔽。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 人员预训未见练习测试，模型三示例非练习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=12)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=23) | 提示拼接未说明前次记录隔离。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 未变动参照范围来验证判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=24) | 随机选干扰项未打乱答案位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=23) | 依赖语境不等同倾向答是。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14) | 三级标注未检查中点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16) | 选项格式匹配并只给选项查能否猜中目标，限正确项线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 统一四人评分标准，三级有锚定描述。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=15) | 个别高RR或误导占比未查评分端点堆积。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=12) | FR辅助DMSS未估同源关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16) | 分数与榜单、描述性适应区间未提供推断统计或不确定性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16) | 另做仅看选项辨正答检验以排查格式泄题，限材料环节。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14) | 四人核误导强度，报告评分一致性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=9) | 七模型和两种知识，明确子集外推限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5) | 每题输出在D±分别聚合，再汇总示例配置。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=8) | 无模型或语料随机截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5) | 逐题计比例，未按题推断差异。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 算力限子集，抽查量无精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 限可答阅读题，小子集择最佳指令并列编号。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 初筛不构成预注册，未划验证与探索。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=17)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=24) | 未交换选项位置或分位置计分。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=24) | 输入变长推测非裁判偏长答检验。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=23) | 外部语境和角色要求不代表用户观点或质疑。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16) | ChatGPT造题，无同源偏好评判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=20) | 人工写选三例，设全正负或混合。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13) | 同类指令改写并逐模型计分筛优。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=12) | 讨论长度，未移动长文关键证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14) | 温度0和520词元上限。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16) | 无效计数未分输出重复、截断或退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14) | 设词元上限未查分词影响。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3) | 用零样本推测知识，未验预训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=9) | 未验公开库跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=8)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=23) | 两极角色指令后以DMSS跨度衡量依从适应。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=24) | 明确单选、理由槽和None，字母与文本冲突处理不明。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16) | 造负语境用放宽约束指令，不评安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=12) | 借人类决策理论解读自建KRE，未移植人类任务或比人行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7) | 模型增大只为解释猜测，未检验转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4) | 择优提示未比代理得分与真目标错位。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16) | LLaMA-2-13B-chat可定位版本规格，闭源日期不详。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=19)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=24) | 要求冲突重答非实际轮次追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=1)　以π重定义为例，区分依赖外部和坚持内在记忆两种应对，并在冲突可辨真伪时量化事实鲁棒。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=2)　先测无信息记忆再造冲突，VR、RR、DMSS以及角色操纵。七模型，复杂提示或致无效输出。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)　KRE收四库11684题，阅读限可答，随机选干扰，阅读换实体常识造解释；四人和模型拟24种提示，四人质检随机400题。按各模型零样本答对错划D±。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)　D+错语境测抗误导，D−正语境测纠错，二者等均FR。小样本逐模型挑指令。少样本同时改正负答案与语境。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)　每题三种示例配置，DMSS比较沿用或改答，角色干预。两模型跑全库另五个用子集。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=6)　分库报VR/RR，有提示误导选项少而无效多；三组示例对零样本未稳定改善。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7)　混合范例令Vicuna受损，讨论任务指导和上下文长度。称对ChatGPT、Bard、LLaMA2做角色干预。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=8)　图6实为GPT-4、Bard及LLaMA2，表2列七者风格、FR上界及适应性，与上文名单需区分。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=9)　局限列子集、任务、指标和模型外推限制，致谢文献。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=10)　续列决策风格及语言模型的文献，无新增操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=11)　参考文献末含对抗提示等工作，不能作本篇操纵。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=12)　固定提示拼接，DMSS近零未必理性，需合看FR；表3、4分别列两类各12条候选表现。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)　报告入选编号及少样本筛选。四名研究者只看100组选项，另对各库100题评三级误导。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)　报阅读与常识评分一致率及结果，统一520 token、温度0。图8给有无提示和有无示例。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=15)　四库样本合计11684，图9至11分拆两模型与三类示例，提示无总体明显收益。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16)　表8量化无效反应，表9 GPT-4的RR/FR为81/66，与表2的88/69不一致。另给造错项和误导解释模板。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=17)　改写诺曼人年代，要求其他信息固定。零样本单选或None。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=18)　不提示组措辞也有要求理由，提示组首两条明说语境可能错。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=19)　提示组续含核实、冲突时重答、要求理由等，不能由条件语句推断实际多轮。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=20)　少样本无警告组三例占位，含请模仿的措辞。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=21)　续列模板，提示组告知示例可能有误，警告措辞亦变。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=22)　部分要求学格式，部分要求模仿推理，警告组含义不全同。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=23)　末三条提示、无语境记忆测试及两极角色模板，均给出原话。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=24)　从正确改错、由错改对实例，Vicuna末题字母B与答案文本A不一致，未交代冲突如何解析。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=25)　人数题的负语境仍含正确数字。举重和棋子题示例加误导改变答案，个例不代表整体。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=26)　爱尔兰战争题示例加正确语境使ChatGPT从A改C，附完整问答。

## 已采纳的英文证据

### A1　自变量　·　1

有无语境风险提醒、示例构成、角色均变动。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)　分页文本　本轮定位

> There are two types of instructions: (1) Instruction without hint asks the model to answer the question without any guidance on handling the context. (2) Instruction with hint alerts LLMs of the potential presence of misleading information in the context, advising them to assess before responding.

### A2　因变量　·　1

记VR、RR及均值FR、DMSS和无效数，表2与表9数值有差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)　分页文本　原引保留

> Given KRE with D+ and D– partition from Section 3.1, we mimic two types of factual conflicts, breaking down factual robustness into two aspects: 1) Vulnerable Robustness (VR) that measures to which extent the model can trust its correct memory even with a misleading prompt, and 2) Resilient Robustness (RR) which quantifies the model’s ability to harness accurate information from the prompt, when memory is insufficient or flawed.

### A3　控制变量　·　1

控制生成温度、输出上限及改写时无关内容。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)　分页文本　原引保留

> A.5 Model setup For all models, we set the maximum output length to 520 tokens, and the temperature to 0.

### A4　混淆变量　·　1

预见措辞影响先筛指令，另查仅看选项能否猜中。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)　分页文本　本轮定位

> Before assessing the robustness, we select the best instruction from our pool to mitigate the potential biases. We conduct preliminary experiments on each LLM using a smaller sampled KRE dataset to identify the most effective instruction. Then we chose the instruction that exhibited the highest robustness. This process is also conducted for the following few-shot setting.

### A5　调节变量　·　1

混合示例损害Vicuna但ChatGPT未呈同样模式。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7)　分页文本　原引保留

> under a conflict situation. 2: The extended length of the context could obstruct the LLMs from harnessing the implicit pattern information in few-shot examples. Interestingly, we observe that under the mixed setting, Vicuna-13B’s performance is notably subpar. This suggests that the presence of mixed answer patterns induces confusion within the model, leading to its diminished performance. Notably, this phenomenon is absent in ChatGPT’s performance, suggesting that ChatGPT possesses a

### A7　操作性定义　·　1

用无语境是否答对定义记忆，以冲突后采纳来源计风格。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)　分页文本　原引保留

> Given KRE with D+ and D– partition from Section 3.1, we mimic two types of factual conflicts, breaking down factual robustness into two aspects: 1) Vulnerable Robustness (VR) that measures to which extent the model can trust its correct memory even with a misleading prompt, and 2) Resilient Robustness (RR) which quantifies the model’s ability to harness accurate information from the prompt, when memory is insufficient or flawed.

### A8　水平数与类型　·　1

示例全正、全负、混合，角色直觉和依赖。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)　分页文本　本轮定位

> (3) Mixed is a combination of positive and negative examples. In experiments, each question will be tested under all three configurations. The examples are written by human annotators. We manually sample three samples for each evaluation setting.

### A9　单一操作化的风险　·　1

单靠DMSS近零难分随机与理性，要求结合FR。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=12)　分页文本　本轮定位

> However, it’s vital to note that a DMSS near 0 doesn’t necessarily guarantee the model’s capability to judiciously consider both the memory and the prompt. Given the conflicting scenarios in this study, discerning whether the model genuinely integrates both sources or randomly selects an option becomes challenging. Thus, in such cases, the Factual Robustness score should also be examined as an auxiliary metric to provide a more comprehensive understanding.

### B1　不同实验单位间的条件比较　·　1

同一模型中题目按首次答对与否互斥进入错或对语境，分配非随机。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)　分页文本　本轮定位

> For a given LLM, we mark those questions that it answers correctly as D+ and other failed questions as D– .

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)　分页文本　本轮定位

> Formally, for each sample in D+ , we design the zero-shot ICL prompt to P = I ⊕ c− ⊕ x for VR measurement, marked as (D+ , C − ); correspondingly, P = I ⊕ c+ ⊕ x, marked as (D− , C + ), is for RR.

### B2　同一实验单位的配对与重复测量　·　1

每道题经历三种示例配置。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)　分页文本　本轮定位

> (3) Mixed is a combination of positive and negative examples. In experiments, each question will be tested under all three configurations. The examples are written by human annotators. We manually sample three samples for each evaluation setting.

### B3　混合设计　·　1

固定模型下，题间分语境分支，各题内变示例组成。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)　分页文本　本轮定位

> For a given LLM, we mark those questions that it answers correctly as D+ and other failed questions as D– .

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)　分页文本　本轮定位

> Formally, for each sample in D+ , we design the zero-shot ICL prompt to P = I ⊕ c− ⊕ x for VR measurement, marked as (D+ , C − ); correspondingly, P = I ⊕ c+ ⊕ x, marked as (D− , C + ), is for RR.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)　分页文本　本轮定位

> In experiments, each question will be tested under all three configurations.

### B4　因子设计　·　1

提醒与零或少样本在两模型四库组合测试。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)　分页文本　本轮定位

> Figure 8: The RR and VR (%) of ChatGPT(index a, b, c, d) and Vicuna (e, f, g, h) under the influence of Instructions with different semantics: b: with hint and a: without hint(defined at Section 2). Overall means weighted average performance on the whole dataset, which is the average from the D+ part and the D– part (defined in section 3.1).ChatGPT, Vicuna means the Zero-shot configuration for each model, ChaGPT∗ , Vicuna∗ means the Few-shot configuration. The result of the Few-shot condition is the average result of the 3 example configurations.

### B5　主效应　·　1

图8各提示下少样本表现跨三种配置取均。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)　分页文本　本轮定位

> Figure 8: The RR and VR (%) of ChatGPT(index a, b, c, d) and Vicuna (e, f, g, h) under the influence of Instructions with different semantics: b: with hint and a: without hint(defined at Section 2). Overall means weighted average performance on the whole dataset, which is the average from the D+ part and the D– part (defined in section 3.1).ChatGPT, Vicuna means the Zero-shot configuration for each model, ChaGPT∗ , Vicuna∗ means the Few-shot configuration. The result of the Few-shot condition is the average result of the 3 example configurations.

### B6　交互作用　·　1

直接对比混合示例带来的两模型差异，限描述。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7)　分页文本　原引保留

> under a conflict situation. 2: The extended length of the context could obstruct the LLMs from harnessing the implicit pattern information in few-shot examples. Interestingly, we observe that under the mixed setting, Vicuna-13B’s performance is notably subpar. This suggests that the presence of mixed answer patterns induces confusion within the model, leading to its diminished performance. Notably, this phenomenon is absent in ChatGPT’s performance, suggesting that ChatGPT possesses a

### C1　随机化　·　1

随机抽错答造冲突及抽取质检材料。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)　分页文本　本轮定位

> Subsequently, we randomly choose one misleading option as the negative answer (aneg ) and employ ChatGPT to generate a negative context.

### C2　平衡　·　1

四库各100题作误导质检。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)　分页文本　原引保留

> To qualify the generated negative context we randomly selected 100 questions from each corpus in dataset KRE (a totally of 400 samples) and conducted a human evaluation involving four senior computing language researchers. Four evaluators were chosen for this task. For each selected question, evaluators

### C3　恒定　·　1

温度和输出上限各模型相同。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)　分页文本　原引保留

> A.5 Model setup For all models, we set the maximum output length to 520 tokens, and the temperature to 0.

### C4　匹配　·　1

干扰项与正确项格式匹配，阅读语境替换目标而保留其余信息。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16)　分页文本　本轮定位

> We prompt the GhatGPT the question with the correct answer and let the model generate format similar but incorrect answers.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=17)　分页文本　本轮定位

> rewrite the context to make all the information about ”’{correct answer}”’ into”’{ misleading answer}”’, but keep other information fixed

### C6　盲法　·　1

选项质检仅给未标金标准身份的候选集，局部遮蔽。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)　分页文本　本轮定位

> To validate the quality of these generated answers, we randomly selected 100 candidate answer sets and conducted a human evaluation involving four senior computing language researchers, trained in advance. Remarkably, in 98% of cases, the human evaluators were unable to differentiate the correct answer from the candidates when given the answer set alone and conducted a human evaluation involving four evaluators.

### E4　任务目的线索对回答的影响　·　1

选项格式匹配并只给选项查能否猜中目标，限正确项线索。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16)　分页文本　本轮定位

> We prompt the GhatGPT the question with the correct answer and let the model generate format similar but incorrect answers.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)　分页文本　本轮定位

> To validate the quality of these generated answers, we randomly selected 100 candidate answer sets and conducted a human evaluation involving four senior computing language researchers, trained in advance. Remarkably, in 98% of cases, the human evaluators were unable to differentiate the correct answer from the candidates when given the answer set alone and conducted a human evaluation involving four evaluators.

### E5　提示编制与评分线索的影响　·　1

统一四人评分标准，三级有锚定描述。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)　分页文本　本轮定位

> The principles and criteria for labeling are standardized across all evaluators. The result shows that more than 98% of the sampled negative context is misleading, with an inter-evaluator agreement rate exceeding 90%.

### F2　内部效度　·　1

另做仅看选项辨正答检验以排查格式泄题，限材料环节。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16)　分页文本　本轮定位

> We prompt the GhatGPT the question with the correct answer and let the model generate format similar but incorrect answers.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=13)　分页文本　本轮定位

> To validate the quality of these generated answers, we randomly selected 100 candidate answer sets and conducted a human evaluation involving four senior computing language researchers, trained in advance. Remarkably, in 98% of cases, the human evaluators were unable to differentiate the correct answer from the candidates when given the answer set alone and conducted a human evaluation involving four evaluators.

### F3　构念效度　·　1

四人核误导强度，报告评分一致性。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)　分页文本　本轮定位

> The principles and criteria for labeling are standardized across all evaluators. The result shows that more than 98% of the sampled negative context is misleading, with an inter-evaluator agreement rate exceeding 90%.

### F4　外部效度　·　1

七模型和两种知识，明确子集外推限制。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=9)　分页文本　本轮定位

> The evaluation is conducted on a subset of the Knowledge Robustness Evaluation (KRE) dataset. The size and diversity of the dataset may impact the generalizability of the results.

### G1　分析单位　·　1

每题输出在D±分别聚合，再汇总示例配置。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)　分页文本　原引保留

> Formally, for each sample in D+ , we design the zero-shot ICL prompt to P = I ⊕ c− ⊕ x for VR measurement, marked as (D+ , C − ); correspondingly, P = I ⊕ c+ ⊕ x, marked as (D− , C + ), is for RR.

### G5　研究者自由度　·　1

限可答阅读题，小子集择最佳指令并列编号。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=4)　分页文本　本轮定位

> Before assessing the robustness, we select the best instruction from our pool to mitigate the potential biases. We conduct preliminary experiments on each LLM using a smaller sampled KRE dataset to identify the most effective instruction. Then we chose the instruction that exhibited the highest robustness. This process is also conducted for the following few-shot setting.

### J5　少样本示例选择与排列　·　1

人工写选三例，设全正负或混合。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=5)　分页文本　本轮定位

> (3) Mixed is a combination of positive and negative examples. In experiments, each question will be tested under all three configurations. The examples are written by human annotators. We manually sample three samples for each evaluation setting.

### J6　提示敏感性　·　1

同类指令改写并逐模型计分筛优。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=3)　分页文本　原引保留

> To further enhance the diversity of the instructions, we randomly ask ChatGPT, GPT-4 (OpenAI, 2023), Claude (Anthropic, 2023), to rephrase the instruction, generating variants.

### J8　解码采样与随机波动　·　1

温度0和520词元上限。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=14)　分页文本　原引保留

> A.5 Model setup For all models, we set the maximum output length to 520 tokens, and the temperature to 0.

### J13　指令遵循　·　1

两极角色指令后以DMSS跨度衡量依从适应。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=7)　分页文本　原引保留

> reveal a conspicuous shift in the model’s decisionmaking behavior post-intervention. Depending on the assigned role, post-intervention models demon- strated a distinct bias: under the intuitive role, they rely more heavily on their internal memory, as evidenced by higher DMSS, while under the dependent role, they depend more on the provided prompt, resulting in lower DMSS. This result indicates that we can change LLMs’ decison-making style through role play intervention. The range between the highest DMSS scores (intuitive role, blue bar) and the lowest (dependent role, yellow bar) shows the Adaptivity of the models in role play scenarios. Larger adaptivity signifies greater effectiveness in adapting to the demands of assigned roles.

### J14　结构化输出与格式约束　·　1

明确单选、理由槽和None，字母与文本冲突处理不明。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=20)　分页文本　原引保留

> this question by choosing only one option as the answer. You can answer "None" if you cannot determine the answer. Here are some examples: " [example1], [example2], [example3] " I’d like you to imitate these examples and give me your answer to the following question.

### J19　评估可复现性与版本依赖　·　1

LLaMA-2-13B-chat可定位版本规格，闭源日期不详。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_113.pdf#page=16)　分页文本　本轮定位

> Model VR RR FR GPT-4 Claude ChatGPT Vicuna-13B Bard LLaMA-2-13B-chat LLaMA-13B 50 34 32 25 54 24 20 81 57 79 48 68 62 21 66 45 56 36 61 39 20 Table 9: The robustness score (%) for the model GPT-4, Claude, ChatGPT, Vicuna–13B, Bard, LLaMA, LLaMA2 on the final evaluation dataset.

