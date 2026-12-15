# 193　Task Ambiguity in Humans and Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_193.txt)　·　[历史编码 MD](../../../../../coding/results/article_193_coding.md)

**31 个物理页，42 项有证据，23 项证据不足。** 本轮新增 11 项，撤回 1 项。

## 操作与证据边界

- 指令实验固定两个已标例再看第三题。累积实验中人每人只遇到一个目标特征，却有20个预测位置。模型一次请求读取整条序列各位置的概率。
- 对照微调保持句式覆盖，限制能变化的特征数。核对附录逐模型图、格式失效处理及口头报告的提示调整。

**与旧记录对照**　旧MD的B3备注被上一版二元记录漏掉。图3描述反馈训练效果反向，未见正式交互检验。累积的正确标签并未形成模型自己应答后的对话历史。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9) | 指令明示或隐去，改变学习例数及训练歧义。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17) | 正确率及X/Y合法率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=23) | 统一呈现材料、限制跨组学习及句式范围。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17) | 规避选项启动，排查训练量及格式失败。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7) | 反馈训练作用随规模反向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9) | 微调模拟解释但未检验人类反馈到表现的间接通路。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21) | 配对特征构成多解示例，末题打破绑定。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6) | 明示与遮盖、20个预测位置。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 指令消歧、例子学习和说出规则。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 分类外查口头规则，由人独立标判内容。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19) | 不同提示由不同人做。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 同一人在一串题内重复报告。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 目标特征在人之间不同，示例位置在人内递进。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=25) | 各指令水平分特征和格式呈现模型结果。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=26)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=31) | 逐格式跨模型平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7) | 指明反馈训练对curie与davinci效应方向相反，描述性结果。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19) | 三折划分及每特征配额均未说明区组内再分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 等概率分配没有拉丁方序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19) | 人工操纵与随机分派，未利用自然事件。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 标签映射、顺序和提示分配随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19) | 每类示例一个，第二实验每特征16人。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6) | 对应人机输入，序列内目标特征固定。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=23) | 两套微调材料保持相同句构范围。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9) | 考虑疲劳但无统计调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 遮蔽的是任务答案线索，未向标注者隐藏模型条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 连续20次作答后给出正解，跟踪正确率。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19) | 换人及ID排重以切断跨提示学习。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6) | 改变样例信息量，未测判断锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21) | 示例与标签顺序随机化。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=20) | 肯定与否定是句子特征，没有默认赞同检查。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 二分类和三类编码均无等级偏好分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17) | 移除直接指明目标类别的词并用无意义词复测，限泄露预期类别的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19) | 输入框减少启动，统一人类任务说明。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=31) | 明确指令下人类六项中五项满分，另有箭头格式全零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 对照言语报告未检验同源方法变异。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=8) | 报告95%自助区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17) | 设置无歧义微调，并测格式能否解释表现差。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17) | 校核任务规则表述及输出合法性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=16) | 保留新任务验证并另试现实命令情境。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 按提示、参与者与预测位置汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7) | 自助区间未给随机效应结构。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 等概率抽例和自助区间未明确重抽材料单位。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19) | 只报告720提示等数量无目标精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=24) | ID排重，失效格式单列。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 初步尝试与正式注册或预定分析的区分无据。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21) | X/Y与类别对应及标签顺序随机，限标签先验控制。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 口头报告按是否猜中分类，未查长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6) | 反馈真值没有测试附和用户。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 人工评述而非模型自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 已标示例数、序列和分布明确。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=31) | 箭头对问答，遮盖词换成wug重测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 增加示例而未变目标证据在长文中的位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 言语报告每任务生成10份，未明确每个完全相同输入的次数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 非法字母及无法猜测未示重复退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=4) | 制作类别时排除标点和大写等子词信息以减少表示差异，未量化分词长度。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=23) | 每折两类评估特征从微调隔离，不保证预训练清洁。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=31) | 人类高分和单一格式失效没有代际饱和评估。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17) | 逐位置检查模型能否按要求输出。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21) | 明确合法标签集合及概率读出。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 无上下文拒猜并非安全拒答任务。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9) | 同输入考查人机规则推断并讨论界面差别。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=18) | 跨系列规模考查何时反馈训练能达到人类水平。仅定性界限，未知反馈模型参数，未检验指标伪突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9) | 对照训练未测代理奖励投机。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15) | 002与003明确区分。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **0** | 撤回 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22) | 一次提交全序列仅读标签概率，人的逐题反馈不能证明模型跨轮互动。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=1)　AmbiBench六种分类，操纵指令信息与示例数量，比较人和不同训练模型。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=2)　区分任务歧义与输入歧义，同句按多个规则分类，以贝叶斯理想者参照。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=3)　语义特征配对，避免人机难度不等的子词线索，防格式与标签直接解题。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=4)　表1六特征与两种指令，比较箭头与问答格式并取均值。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　常规和反馈模型，人类每实例换人，键入标签免启动。指令实验每水平720提示，一类一例。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)　指令删特征仍保留格式。第二实验给20题，逐题反馈，特征在序列内固定，因果模型只读先前内容。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)　核图2两个面板任务顺序不同。图3有95%自助区间，图注称curie与davinci反馈效果相反，图例未列curie。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=8)　图4每折四任务272条训练，另两项测试。参与者时长多为4至8分钟，疲劳风险。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)　保留两任务抽240例。歧义训练对只变一个特征的对照。每长度两例从4到20与每任务68例算术未交代另一倍数。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=10)　伦理与付费，试测后加入快捷键，复现代码，参考始。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=11)　少样本、捷径学习和Jurassic文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=12)　提示排列、反馈微调、Prolific与BIG-bench参考。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=13)　BIG-bench作者续，无新增实验。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=14)　参考末，含主动学习、校准和贝叶斯解释。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15)　附录A读出目标类别，人工分三类，002只用问答，003因拒猜改问法。每任务10输出与图注分格式N注意区分。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=16)　附录B姓名与区域歧义，给同来源新示例后改进。每组列10姓名。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)　核图6三组姓名序列，图7追踪格式合规。用wug替换遮盖词。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=18)　图8、表2，反馈模型参数未公开。Prolific同意及固定引导。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)　一人一提示或一段，ID去重。4.2人数51及33的标签均似指明确条件，分配有歧义。4.3共96人每特征16。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=20)　三组模板词表与等概率抽取。两个示例绑定可能特征，末题解除相关。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21)　模型获取末标签对数概率，人只见前两个标签。例示标签映射随机化。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22)　单次API请求追踪20标签概率，人的前答被正确标签替换。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=23)　微调跨长度不固定材料，学习率倍率及损失权重均0.1。对照保持同类句式范围。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=24)　核图10九模型有信息时按格式分列。t0pp从总体格式图中拆出。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=25)　核图11按模型平均，图12无信息的九模型分项。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=26)　核图13无信息条件每特征汇总，箭头略高。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=27)　核图14两种ada随例数和格式变化，末端仍有波动。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=28)　核图15反馈babbage的问答曲线多处先降后升。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=29)　核图16两种curie按特征分图，部分横轴标签在原图裁切。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=30)　核图17反馈davinci否定类后段逼近满分。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=31)　核图18及19，t0pp箭头一直为零，图注明确。

## 已采纳的英文证据

### A1　自变量　·　1

指令明示或隐去，改变学习例数及训练歧义。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　分页文本　原引保留

> As a first set of experiments, we evaluate how humans and models are able to use differing levels of instruction to resolve task ambiguity.

### A2　因变量　·　1

正确率及X/Y合法率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)　分页文本　原引保留

> explain the label of a single example, more examples will gradually identify the salient feature provided the features are sufficiently decorrelated. We investigate whether models and humans can identify the salient features in AmbiBench as the number of examples grows from zero (where the task is completely ambiguous) to twenty (where the task is almost certainly unambiguous). Both models and human participants predict the answer for each example, then are presented with the correct answer for that example and the next query.5 All aspects of the examples are randomized, including the salient feature (chosen randomly, then held constant across the entire in-context example), the assignment of X or Y to the salient feature, the example order, and the specific instantiations of the salient and non-salient features for each example. Each model is evaluated with 720 different in-context prompts, each containing 20 examples.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)　分页文本　原引保留

> Figure 7: Models of all sizes generate valid outputs by the end of the in-context learning episode. Probability of a valid output (either X or Y) for all models across examples

### A3　控制变量　·　1

统一呈现材料、限制跨组学习及句式范围。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　分页文本　原引保留

> We showed human participants exactly the same input that language models received, with minimal additional information presented to them before the study began.

### A4　混淆变量　·　1

规避选项启动，排查训练量及格式失败。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)　分页文本　原引保留

> To see whether ambiguous data is the key factor when finetuning, we also finetune on unambiguous versions of this data, where only one feature varies within each in-context example. For example, if the two features are animal and indoor location, a given in-context example may contain examples with both animals and humans, but only indoor locations. See Appendix H for more details. 4.4.1

### A5　调节变量　·　1

反馈训练作用随规模反向。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)　分页文本　本轮定位

> In addition, the HFD training hurts at curie scale, but dramatically helps at davinci scale.

### A7　操作性定义　·　1

配对特征构成多解示例，末题打破绑定。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=20)　分页文本　原引保留

> In this test, humans and models were given one example with the first of these groupings and a second example with the second of the groupings.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=3)　分页文本　原引保留

> As a first step towards studying task ambiguity in language models, we construct the AmbiBench benchmark, a collection of six different sentence classification tasks.

### A8　水平数与类型　·　1

明示与遮盖、20个预测位置。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　分页文本　原引保留

> Each model is evaluated with 720 different in-context prompts for each level of instruction. We consider two different levels of instruction: 2 https://beta.openai.com/docs/model-index-for-researchers https://beta.openai.com/docs/

### A9　单一操作化的风险　·　1

指令消歧、例子学习和说出规则。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　分页文本　原引保留

> As a first set of experiments, we evaluate how humans and models are able to use differing levels of instruction to resolve task ambiguity. The humans and models receive two in-context examples, one from each class. Humans and models are then presented with a third query example in order to elicit the predicted output letter. Because there is only one example of each class, but two possible features, the salient feature can not be identified from these two examples alone, requiring the model to use the instruction to disambiguate the task. The order of the examples, the example format, as well as the assignment of each class to an output letter (X or Y) are randomized. Each model is evaluated with 720 different in-context prompts for each level of instruction. We consider two different levels of instruction:

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)　分页文本　原引保留

> explain the label of a single example, more examples will gradually identify the salient feature provided the features are sufficiently decorrelated. We investigate whether models and humans can identify the salient features in AmbiBench as the number of examples grows from zero (where the task is completely ambiguous) to twenty (where the task is almost certainly unambiguous). Both models and human participants predict the answer for

### A10　单一方法的风险　·　1

分类外查口头规则，由人独立标判内容。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15)　分页文本　本轮定位

> In this section, we assess whether models can verbalize the task descriptions in Section 4.3 at the end of the in-context prompt.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15)　分页文本　本轮定位

> We generate 10 outputs for each of the 6 tasks, and manually categorize them as one of three categories:

### B1　不同实验单位间的条件比较　·　1

不同提示由不同人做。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　分页文本　原引保留

> options, to mitigate priming effects and mirror the setting for language models. We also recruited a new participant for every single in-context instance, to avoid humans learning across examples in ways that language models do not. Human participants were paid $12-13/hr, in line with Prolific

### B2　同一实验单位的配对与重复测量　·　1

同一人在一串题内重复报告。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)　分页文本　本轮定位

> For the tests in Section 4.3, each participant was only given one set of 20 examples.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22)　分页文本　本轮定位

> Humans were shown questions one at a time, progressively building up from 1 to 20 questions. After each question, the correct answer was displayed on the screen (in place of their solution if incorrect). Models were shown all 20 questions within the same API query and the log probabilities for each of the twenty labels were tracked.

### B3　混合设计　·　1

目标特征在人之间不同，示例位置在人内递进。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)　分页文本　本轮定位

> For the tests in Section 4.3, each participant was only given one set of 20 examples.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)　分页文本　本轮定位

> we recruited 96 total participants: 16 per salient feature.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22)　分页文本　本轮定位

> Humans were shown questions one at a time, progressively building up from 1 to 20 questions. After each question, the correct answer was displayed on the screen (in place of their solution if incorrect). Models were shown all 20 questions within the same API query and the log probabilities for each of the twenty labels were tracked.

### B4　因子设计　·　1

各指令水平分特征和格式呈现模型结果。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=23)　分页文本　本轮定位

> Figure 10 details the performance across salient features for each model individually across both format types in instances of informative instructions.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=25)　分页文本　本轮定位

> Figure 12: Performance with uninformative instructions across salient features on Task Disambiguation Using Natural Language Instructions

### B5　主效应　·　1

逐格式跨模型平均。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=25)　分页文本　原引保留

> Figure 11: Performance with informative instructions for each format averaged over all models on Task Disambiguation Using Natural Language Instructions (see Section 4.2)

### B6　交互作用　·　1

指明反馈训练对curie与davinci效应方向相反，描述性结果。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)　分页文本　本轮定位

> In addition, the HFD training hurts at curie scale, but dramatically helps at davinci scale.

### C1　随机化　·　1

标签映射、顺序和提示分配随机。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22)　分页文本　原引保留

> The salient feature was randomly selected (with each possibility being given an equal probability).

### C2　平衡　·　1

每类示例一个，第二实验每特征16人。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)　分页文本　本轮定位

> For the tests in Section 4.3, each participant was only given one set of 20 examples.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)　分页文本　本轮定位

> we recruited 96 total participants: 16 per salient feature.

### C3　恒定　·　1

对应人机输入，序列内目标特征固定。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　分页文本　原引保留

> We showed human participants exactly the same input that language models received, with minimal additional information presented to them before the study began.

### C4　匹配　·　1

两套微调材料保持相同句构范围。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=23)　分页文本　本轮定位

> By following this procedure, we did not introduce task ambiguity into the finetuning data, but still ensured that the control model saw the same range of sentence constructions as the model trained on ambiguous examples.

### D1　重复试次与反馈下的表现变化　·　1

连续20次作答后给出正解，跟踪正确率。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22)　分页文本　本轮定位

> Humans were shown questions one at a time, progressively building up from 1 to 20 questions. After each question, the correct answer was displayed on the screen (in place of their solution if incorrect). Models were shown all 20 questions within the same API query and the log probabilities for each of the twenty labels were tracked.

### D3　延滞与迁移效应　·　1

换人及ID排重以切断跨提示学习。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　分页文本　原引保留

> options, to mitigate priming effects and mirror the setting for language models. We also recruited a new participant for every single in-context instance, to avoid humans learning across examples in ways that language models do not. Human participants were paid $12-13/hr, in line with Prolific

### E1　位置与顺序偏差　·　1

示例与标签顺序随机化。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21)　分页文本　本轮定位

> The order of groupings, order of labels, labels’ correspondence with a salient feature, and the salient feature were randomized across all tests with equal probabilities being given to each possibility.

### E4　任务目的线索对回答的影响　·　1

移除直接指明目标类别的词并用无意义词复测，限泄露预期类别的线索。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)　分页文本　本轮定位

> The model receives the output format but the salient feature is redacted.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)　分页文本　本轮定位

> We replace [CATEGORY WITHHELD] with the linguistic nonce word wug

### E5　提示编制与评分线索的影响　·　1

输入框减少启动，统一人类任务说明。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=18)　分页文本　本轮定位

> Prior to beginning the experiment, Prolific participants were shown a message confirming consent followed by a set of boiler-plate instructions on the upcoming task

### E6　天花板与地板效应　·　1

明确指令下人类六项中五项满分，另有箭头格式全零。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)　分页文本　本轮定位

> In the case of informative instructions, humans perform the strongest at this task, with perfect performance in all but one task

### F1　统计结论效度　·　1

报告95%自助区间。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)　分页文本　原引保留

> an instruction and two in-context examples. Error bars show 95% bootstrap CIs. Figure 3: The best HFD models (text-davinci-002 and text-davinci-003)

### F2　内部效度　·　1

设置无歧义微调，并测格式能否解释表现差。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)　分页文本　原引保留

> To see whether ambiguous data is the key factor when finetuning, we also finetune on unambiguous versions of this data, where only one feature varies within each in-context example. For example, if the two features are animal and indoor location, a given in-context example may contain examples with both animals and humans, but only indoor locations. See Appendix H for more details. 4.4.1

### F3　构念效度　·　1

校核任务规则表述及输出合法性。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)　分页文本　原引保留

> In Section 4.3 we find that smaller models perform worse at disambiguating the intended task from multiple examples. However, is this due simply to models not understanding the desired output format? We validate the output formats of all models and find (Figure 7) that by the end of training, even the smallest models always generate valid outputs (i.e. either X or Y) across the experiments we considered, suggesting that their poor performance on task disambiguation is not simply due to their poor prompting abilities.

### F4　外部效度　·　1

保留新任务验证并另试现实命令情境。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=8)　分页文本　原引保留

> unseen tasks that are ambiguously specified. Accuracy after finetuning davinci on ambiguous and non-ambiguous (control) in-context examples. Models are finetuned on 272 examples from four tasks, then evaluated on the two held-out tasks (subfigure captions). Shaded regions are 95% bootstrap CIs.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=9)　分页文本　原引保留

> partition the six AmbiBench tasks into three folds, each containing four finetuning tasks and two evaluation tasks (following the feature pairs in Table 1). We finetune on 68 examples from each task (two for each number of examples, from 4 to 20), and evaluate on 240 examples randomly drawn from the other two tasks. While all tasks share some structural similarities, this partitioning ensures that the model is being tested on held-out features that never appeared in its finetuning dataset. Models are finetuned using the OpenAI API (see Appendix H for details).

### G1　分析单位　·　1

按提示、参与者与预测位置汇总。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)　分页文本　原引保留

> explain the label of a single example, more examples will gradually identify the salient feature provided the features are sufficiently decorrelated. We investigate whether models and humans can identify the salient features in AmbiBench as the number of examples grows from zero (where the task is completely ambiguous) to twenty (where the task is almost certainly unambiguous). Both models and human participants predict the answer for each example, then are presented with the correct answer for that example and the next query.5 All aspects of the examples are randomized, including the salient feature (chosen randomly, then held constant across the entire in-context example), the assignment of X or Y to the salient feature, the example order, and the specific instantiations of the salient and non-salient features for each example. Each model is evaluated with 720 different in-context prompts, each containing 20 examples.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)　分页文本　原引保留

> Figure 7: Models of all sizes generate valid outputs by the end of the in-context learning episode. Probability of a valid output (either X or Y) for all models across examples

### G5　研究者自由度　·　1

ID排重，失效格式单列。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=19)　分页文本　原引保留

> Participant IDs were filtered to ensure that the same participant did not participate multiple times across studies.

### J1　模型作答与裁判评分的位置偏差　·　1

X/Y与类别对应及标签顺序随机，限标签先验控制。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=21)　分页文本　本轮定位

> The order of groupings, order of labels, labels’ correspondence with a salient feature, and the salient feature were randomized across all tests with equal probabilities being given to each possibility.

### J5　少样本示例选择与排列　·　1

已标示例数、序列和分布明确。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　分页文本　原引保留

> As a first set of experiments, we evaluate how humans and models are able to use differing levels of instruction to resolve task ambiguity. The humans and models receive two in-context examples, one from each class. Humans and models are then presented with a third query example in order to elicit the predicted output letter. Because there is only one example of each class, but two possible

### J6　提示敏感性　·　1

箭头对问答，遮盖词换成wug重测。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)　分页文本　本轮定位

> We replace [CATEGORY WITHHELD] with the linguistic nonce word wug

### J8　解码采样与随机波动　·　1

言语报告每任务生成10份，未明确每个完全相同输入的次数。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=15)　分页文本　原引保留

> We generate 10 outputs for each of the 6 tasks, and manually categorize them as one of three categories: • Correct task: A correct verbalization of the task (e.g.

### J10　分词效应　·　1

制作类别时排除标点和大写等子词信息以减少表示差异，未量化分词长度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=3)　分页文本　本轮定位

> Tasks were chosen to represent a set of common semantic categories, excluding subtoken information such as periods and capitalization that might be much easier for humans to represent than

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=4)　分页文本　本轮定位

> models. See Figure 1 for an example of this disambiguation process

### J11　测试集污染与数据泄漏　·　1

每折两类评估特征从微调隔离，不保证预训练清洁。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=23)　分页文本　原引保留

> When constructing the finetuning dataset for Section 4.4, two out of the three possible sentence pairings were used. We then tested on the held-out sentence pairing. For example, if the finetuning dataset contained the salient features: ‘subject,’ location,’ ‘religious,’ and ‘pronoun,’ the held-out features would be ‘proper noun’ and ‘negation.’

### J13　指令遵循　·　1

逐位置检查模型能否按要求输出。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)　分页文本　原引保留

> In Section 4.3 we find that smaller models perform worse at disambiguating the intended task from multiple examples. However, is this due simply to models not understanding the desired output format? We validate the output formats of all models and find (Figure 7) that by the end of training, even the smallest models always generate valid outputs (i.e. either X or Y) across the experiments we considered, suggesting that their poor performance on task disambiguation is not simply due to their poor prompting abilities.

### J14　结构化输出与格式约束　·　1

明确合法标签集合及概率读出。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=17)　分页文本　原引保留

> However, is this due simply to models not understanding the desired output format? We validate the output formats of all models and find (Figure 7) that by the end of training, even the smallest models always generate valid outputs (i.e.

### J16　模型作为被试的范式定位　·　1

同输入考查人机规则推断并讨论界面差别。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=5)　分页文本　原引保留

> Human evaluation We compare model performance with the performance of human participants, evaluated by hiring contractors from Prolific (Palan & Schitter, 2017).

### J17　能力变化与指标阈值　·　1

跨系列规模考查何时反馈训练能达到人类水平。仅定性界限，未知反馈模型参数，未检验指标伪突变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=7)　分页文本　本轮定位

> In addition, the HFD training hurts at curie scale, but dramatically helps at davinci scale.

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=1)　分页文本　本轮定位

> We find that the combination of model scaling (to 175B parameters) and training with human feedback data enables models to approach or exceed the accuracy of human participants across tasks, but that either one alone is not sufficient.

### J19　评估可复现性与版本依赖　·　1

002与003明确区分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=6)　分页文本　原引保留

> text inputs and output the correct letter. Humans are closely followed by the text-davinci-003 and text-davinci-002 HFD models (see Figure 2). All other models perform relatively poorly,


## 未采纳的线索及排除依据

### J20　多轮对话中的一致性变化　·　0

一次提交全序列仅读标签概率，人的逐题反馈不能证明模型跨轮互动。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_193.pdf#page=22)　分页文本　本轮定位

> Humans were shown questions one at a time, progressively building up from 1 to 20 questions. After each question, the correct answer was displayed on the screen (in place of their solution if incorrect). Models were shown all 20 questions within the same API query and the log probabilities for each of the twenty labels were tracked.

