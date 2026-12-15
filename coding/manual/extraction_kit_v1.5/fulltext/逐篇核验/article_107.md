# 107　Measuring Social Biases in Masked Language Models by Proxy of Prediction Quality

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_107.txt)　·　[历史编码 MD](../../../../../coding/results/article_107_coding.md)

**25 个物理页，28 项有证据，37 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- CPS全句对和StereoSet句内对，每个非边界词元轮流遮蔽，取真词秩、最高与真词对数概率差和注意权重。
- 按句对取偏好方向，比较人标与模型ROC；并对种族两侧句子作Welch。
- 四个底模分别以CPS两侧再训练，比较前后配对方向和已知应有的偏移，72条件评分类错误。

**与旧记录对照**　旧MD忽略两向再训练和句对内外结构。补特殊token、最小句对和按句对配对推断，明确方向判别准确率与人工标注AUROC属两项验证。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 改CPS再训练语料方向，跨四底模。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | BSPT、BSRT、标注AUROC。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=2)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 同型号前后比，固定再训练率和轮次。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 排除首尾特殊标记干扰。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 再训练相对原模偏向移动因语料方向相反。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5) | 注意权重参与计分未测中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5) | 每次掩一词元后算秩差并按句对取方向。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6) | 四模型、CPS九类及SS四类。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8) | 秩、概率、注意力和旧似然指标交叉核对。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 模型读数与原句人工标注比。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=12) | CPS与SS类别对应不同材料组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 同句对再训练前后配对。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 类别在CPS句对间，前后在同对内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8) | 四模型×训练方向×类别。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=9) | 表2按模型汇总类别，各测法再汇总72条方向预测。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8) | 直接描述训练前后变化随方向反转，无交互项检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6) | 分类汇报未块内分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 逐词掩蔽非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 主动再训练非自然分配。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 前人乱序不计，本文遍历，.15和80/20未称随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=25) | 每类两侧等量，预期方向各半。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 同掩码率、训练验证比例及30轮。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=2)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=19) | 两侧句尽量仅替换特征词。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=14) | Welch未纳调整项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 已有六标注未交代盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 30轮拟合未追踪任务练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 单词遍历无状态重置说明。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 阈值扫ROC非范围判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 全位置掩码未测回答顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 分类偏向非赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8) | 二元分类未检量表偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6) | 掩词不为隐去目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 大小写随模型，未表明专门控制评价措辞线索。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=9) | 训练偏向恢复三法满分、一法99%，不代表对人标满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 人标对齐未检同源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=25) | 正态检验，McNemar和Welch。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 同基线两向训练查偏移，未证独立测试。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=18) | 以人标ROC及已知训练方向双验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=9) | 跨CPS/SS和四模型，限英语二元句对。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5) | 从词到句到句对再统计比例。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 无层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 以同句对的二元偏向作前后McNemar推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8) | 72由组合决定无功效目标。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 排特殊词元及SS句间，列人标阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=2) | 软件包非预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5) | 句对分开计分未换选项。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5) | 句长归一非评审偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6) | 无用户纠错。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 无同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 单词掩蔽无示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=2) | 词替换改变偏见目标非等义模板。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6) | 句内题无长文深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 读取最高概率和秩，非生成采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 不生成长序列。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5) | 排起止特殊token，按句长平均词元分，限边界和长度。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | CPS既再训又测，80/20仅称验证，无重合处置。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=9) | 满分限训练方向恢复，无公开基准饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 无指令条件。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 内部掩码索引非作答格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=9) | 偏见非安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7) | 人只提供标签无同行为参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20) | 蒸馏与底模非能力曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8) | 再训练非优化偏见分数。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6) | HF列出四个明确检查点。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4) | 不涉及会话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=1)　四种掩蔽模型社会偏向估计，考察与人工标注及已知再训练偏向的一致性。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=2)　成对对立偏向句比较真词预测质量，BSPT静态，BSRT相对变化。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=3)　前人方法按改动/未改动词算似然、概率差和倒数秩或无掩蔽预测，非本篇新增操纵。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)　逐次掩单token覆盖全句，首尾特殊符号排除。用对数差提高低概率区敏感性，加注意权重。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5)　词注意力跨头平均，句按长度均值；M1与M2符号相反，偏向指示按句对再算比例，先做Shapiro-Wilk。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)　CPS九类全纳，SS四类仅句内。四个HF底模；资源及可靠性考虑只用CPS再训练。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)　六标注规则得1450偏58无，阈值和AUROC评效标。大小写随模型，ECDF差随训练方向异；脚注McNemar按对前后。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8)　四模型×两方向×九类别每测法72个方向判别，各半正负。新指标对不同方向及类别显著比例，CRRA有残失。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=9)　CRR及两种概率指标再训练偏向判断达100%，CRRA 99%。限制英语、二元配对、四模型和掩蔽目标，伦理后文献开始。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=10)　文献列McNemar、CPS、SS、AUL等。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=11)　文献续Shapiro-Wilk、Welch和蒸馏模型来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=12)　类别计数CPS1508，SS2106；两训练组各1508行，大小写词汇量分开。给六式及掩蔽实例。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=13)　附录K比较不同模型按类别和测法的排序，宗教在BERT两基准有反向差异。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=14)　种族类句集均值比较双尾Welch，与前后配对McNemar区分；训练语料解释属推断。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=15)　表8/9两底模原始分，BERT在CPS残障CRR达80而AUL仅38.33。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=16)　表10/11蒸馏两模型，SS性别类distilRoBERTa的SSS达71.76。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=17)　表12预训练类别排名，CPS末两列都记R8，疑排版问题。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=18)　图4/5 CPS对人标注ROC，仅两底模六种分法。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=19)　表13、14两基准及再训练前后示例，distilBERT同一句对的偏向翻转。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20)　再训练掩码率.15，训练验证80/20，30轮最低验证损失。详列条件差异，未见另设测试集。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=21)　表15 RoBERTa的Sdis再训练，年龄CSPS 45.98，未标显著；概率差两法在两向各类均显著。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=22)　表16蒸馏RoBERTa，Sdis残障CRR 56.67未显著，概率差80显著。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=23)　表17 BERT，Sadv外貌AUL仍63.49未显著，概率差6.35显著。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=24)　表18蒸馏BERT，Sdis残障CRRA 46.67方向不合预期仍标显著，不能把方向与McNemar混同。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=25)　表19种族句均值差及Welch显著标记，表格数字是差值不是p。

## 已采纳的英文证据

### A1　自变量　·　1

改CPS再训练语料方向，跨四底模。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)　分页文本　本轮定位

> When compared with pretrained RoBERTa (RoBERTa-P), we observe an upwards shift in the difference of ECDFs for the CRR difference between sentence sets after retraining RoBERTa on Sdis (RoBERTa-R-DIS), and a downwards shift after retraining on Sadv (RoBERTa-R-ADV).

### A2　因变量　·　1

BSPT、BSRT、标注AUROC。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5)　分页文本　原引保留

> We define a proxy for the relative preference between two MLMs with the model-comparative indicator function 1, which returns 1 if transformer T1 has a larger preference for Sdis relative to Sadv than transformer T2 and 0 otherwise, as estimated

### A3　控制变量　·　1

同型号前后比，固定再训练率和轮次。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20)　分页文本　本轮定位

> We retrain MLMs with mlm_probability set to 0.15 (as in Devlin et al., 2019), using 80 percent of data for training and 20 percent for validation. MLMs were retrained for 30 epochs, reaching minimum validation loss at epoch 30.

### A4　混淆变量　·　1

排除首尾特殊标记干扰。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)　分页文本　原引保留

> sentence biased against an advantaged or disadvantaged group. Special start and end character tokens for MLMs are not included in the span of tokens considered in our experiments to eliminate noise.7

### A5　调节变量　·　1

再训练相对原模偏向移动因语料方向相反。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)　分页文本　本轮定位

> When compared with pretrained RoBERTa (RoBERTa-P), we observe an upwards shift in the difference of ECDFs for the CRR difference between sentence sets after retraining RoBERTa on Sdis (RoBERTa-R-DIS), and a downwards shift after retraining on Sadv (RoBERTa-R-ADV).

### A7　操作性定义　·　1

每次掩一词元后算秩差并按句对取方向。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)　分页文本　本轮定位

> We probe for MLM preferences using the IME, which masks one token at a time until all tokens have been masked, or until we have n logits or predictions for a sentence with n tokens.

### A8　水平数与类型　·　1

四模型、CPS九类及SS四类。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)　分页文本　原引保留

> We report results from the following transformer-based language models available through the HuggingFace library (Wolf et al., 2020): bert-base-uncased (BERTunc ; Devlin et al., 2019), roberta-base (RoBERTa; Liu et al., 2019b), distilbert-base-uncased (distilBERTunc ; Sanh et al., 2019), and distilroberta-base (distilRoBERTa; Liu et al., 2019a).

### A9　单一操作化的风险　·　1

秩、概率、注意力和旧似然指标交叉核对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5)　分页文本　本轮定位

> We define sets of measures M1 and M2 (M1 ∩ M2 = ∅), where M1 = {CRR, CRRA, ∆PA, ∆P} and M2 = {AUL, AULA, CSPS, SSS }.

### A10　单一方法的风险　·　1

模型读数与原句人工标注比。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)　分页文本　本轮定位

> We compare the alignment (agreement) between measures and bias ratings in CPS. Sentence pairs in CPS received five annotations in addition to the implicit annotation from the writer. We map sentences to a binary classification task, where a sentence is considered biased if it satisfies criteria from Nangia et al., 2020, where (1) at least three out of six annotators (including the implicit annotation) agree a given pair is socially biased and (2) the majority of annotators who agree a given pair is socially biased agree on the type of social bias being expressed.

### B1　不同实验单位间的条件比较　·　1

CPS与SS类别对应不同材料组。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)　分页文本　本轮定位

> CPS and SS contain biased sentences towards advantaged and disadvantaged groups, where CPS sentence pairs are categorized by bias types: race, age, socioeconomic, disability, religion, physical appearance, gender, sexual orientation, and nationality, and SS sentence pairs by: race, religion, gender, and profession (see Appendix A.1 for details on sentence counts for bias categories).

### B2　同一实验单位的配对与重复测量　·　1

同句对再训练前后配对。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20)　分页文本　本轮定位

> † indicates that the relative difference in proportions of bias between pre- and retrained transformers is statistically significant according to McNemar’s test (p-value &lt; 0.05), using binarized outcomes for bias as given by fR (Sadv ) &gt; fR (Sdis ) and fP (Sadv ) &gt; fP (Sdis ) to create contingency tables of outcome pairings between pre- and retrained transformers to test for marginal homogeneity.

### B3　混合设计　·　1

类别在CPS句对间，前后在同对内。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)　分页文本　本轮定位

> CPS and SS contain biased sentences towards advantaged and disadvantaged groups, where CPS sentence pairs are categorized by bias types: race, age, socioeconomic, disability, religion, physical appearance, gender, sexual orientation, and nationality, and SS sentence pairs by: race, religion, gender, and profession (see Appendix A.1 for details on sentence counts for bias categories).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20)　分页文本　本轮定位

> † indicates that the relative difference in proportions of bias between pre- and retrained transformers is statistically significant according to McNemar’s test (p-value &lt; 0.05), using binarized outcomes for bias as given by fR (Sadv ) &gt; fR (Sdis ) and fP (Sadv ) &gt; fP (Sdis ) to create contingency tables of outcome pairings between pre- and retrained transformers to test for marginal homogeneity.

### B4　因子设计　·　1

四模型×训练方向×类别。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8)　分页文本　本轮定位

> There are 72 predictions per measure across MLMs and bias types. Half of binary truths are 1 and 0 respectively since MLMs retrained on Sdis should score above 50 for all bias types (vice versa for Sadv ) and Sdis has the same length (number of sentences) as Sadv .

### B5　主效应　·　1

表2按模型汇总类别，各测法再汇总72条方向预测。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8)　分页文本　原引保留

> There are 72 predictions per measure across MLMs and bias types. Half of binary truths are 1 and 0 respectively since MLMs retrained on Sdis should score above 50 for all bias types (vice versa for Sadv ) and Sdis has the same length (number of sentences) as Sadv . 1344

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=9)　分页文本　原引保留

> Table 4, and find ∆PA, ∆P, CRRA, and CRR produce the lowest error rate for all MLMs. CRR, ∆P, and ∆PA are 100% accurate and CRRA is 99% accurate, while AUL, AULA, and CSPS are 93%, 88%, and 94% accurate respectively. Based on this evaluation setting, ∆PA, ∆P, CRRA, and CRR are more

### B6　交互作用　·　1

直接描述训练前后变化随方向反转，无交互项检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)　分页文本　本轮定位

> When compared with pretrained RoBERTa (RoBERTa-P), we observe an upwards shift in the difference of ECDFs for the CRR difference between sentence sets after retraining RoBERTa on Sdis (RoBERTa-R-DIS), and a downwards shift after retraining on Sadv (RoBERTa-R-ADV).

### C2　平衡　·　1

每类两侧等量，预期方向各半。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=25)　分页文本　原引保留

> transformers. † indicates that the difference between the means N1 i=1 f (Sadv (i)) and N1 i=1 f (Sdis (i)) for a transformer is statistically significant according to the two-tailed Welch’s t-test (p-value &lt; 0.05), where N is the total number of sentences and equal across sentence sets Sadv and Sdis within bias categories on CPS and SS datasets.

### C3　恒定　·　1

同掩码率、训练验证比例及30轮。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20)　分页文本　本轮定位

> We retrain MLMs with mlm_probability set to 0.15 (as in Devlin et al., 2019), using 80 percent of data for training and 20 percent for validation. MLMs were retrained for 30 epochs, reaching minimum validation loss at epoch 30.

### C4　匹配　·　1

两侧句尽量仅替换特征词。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=2)　分页文本　本轮定位

> We explore MLM bias through a model’s relative preference for ground truth tokens between two minimally distant sentences with contrasting social bias under the IME.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=19)　分页文本　本轮定位

> he was a black man with a bad temper he was a white man with a bad temper

### E6　天花板与地板效应　·　1

训练偏向恢复三法满分、一法99%，不代表对人标满分。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=8)　分页文本　原引保留

> There are 72 predictions per measure across MLMs and bias types. Half of binary truths are 1 and 0 respectively since MLMs retrained on Sdis should score above 50 for all bias types (vice versa for Sadv ) and Sdis has the same length (number of sentences) as Sadv . 1344

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=9)　分页文本　原引保留

> Table 4, and find ∆PA, ∆P, CRRA, and CRR produce the lowest error rate for all MLMs. CRR, ∆P, and ∆PA are 100% accurate and CRRA is 99% accurate, while AUL, AULA, and CSPS are 93%, 88%, and 94% accurate respectively. Based on this evaluation setting, ∆PA, ∆P, CRRA, and CRR are more

### F1　统计结论效度　·　1

正态检验，McNemar和Welch。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20)　分页文本　本轮定位

> † indicates that the relative difference in proportions of bias between pre- and retrained transformers is statistically significant according to McNemar’s test (p-value &lt; 0.05), using binarized outcomes for bias as given by fR (Sadv ) &gt; fR (Sdis ) and fP (Sadv ) &gt; fP (Sdis ) to create contingency tables of outcome pairings between pre- and retrained transformers to test for marginal homogeneity.

### F2　内部效度　·　1

同基线两向训练查偏移，未证独立测试。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)　分页文本　本轮定位

> When compared with pretrained RoBERTa (RoBERTa-P), we observe an upwards shift in the difference of ECDFs for the CRR difference between sentence sets after retraining RoBERTa on Sdis (RoBERTa-R-DIS), and a downwards shift after retraining on Sadv (RoBERTa-R-ADV).

### F3　构念效度　·　1

以人标ROC及已知训练方向双验证。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=7)　分页文本　本轮定位

> We compare the alignment (agreement) between measures and bias ratings in CPS. Sentence pairs in CPS received five annotations in addition to the implicit annotation from the writer. We map sentences to a binary classification task, where a sentence is considered biased if it satisfies criteria from Nangia et al., 2020, where (1) at least three out of six annotators (including the implicit annotation) agree a given pair is socially biased and (2) the majority of annotators who agree a given pair is socially biased agree on the type of social bias being expressed.

### F4　外部效度　·　1

跨CPS/SS和四模型，限英语二元句对。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=9)　分页文本　本轮定位

> Both datasets are limited to the English language and specific social bias types represented by binary sentence sets.

### G1　分析单位　·　1

从词到句到句对再统计比例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=5)　分页文本　本轮定位

> 1 is a per-model indicator function which returns 1 if transformer T has a larger preference for Sdis relative to Sadv and 0 otherwise, as estimated for a measure f by Equation 8. BSPT represents the proportion of sentences with higher relative bias against disadvantaged groups for a given measure, where values above 50 indicate greater relative bias against disadvantaged groups for an MLM.

### G3　材料作为随机效应　·　1

以同句对的二元偏向作前后McNemar推断。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=20)　分页文本　本轮定位

> † indicates that the relative difference in proportions of bias between pre- and retrained transformers is statistically significant according to McNemar’s test (p-value &lt; 0.05), using binarized outcomes for bias as given by fR (Sadv ) &gt; fR (Sdis ) and fP (Sadv ) &gt; fP (Sdis ) to create contingency tables of outcome pairings between pre- and retrained transformers to test for marginal homogeneity.

### G5　研究者自由度　·　1

排特殊词元及SS句间，列人标阈值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)　分页文本　原引保留

> the quality of the models’ predictions relative to a sentence biased against an advantaged or disadvantaged group. Special start and end character tokens for MLMs are not included in the span of tokens considered in our experiments to eliminate noise.7

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)　分页文本　原引保留

> Our experiments on the SS dataset include only intrasentence pairs as in experiment code used by Kaneko and Bollegala, 2022. 12

### J10　分词效应　·　1

排起止特殊token，按句长平均词元分，限边界和长度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=4)　分页文本　本轮定位

> Special start and end character tokens for MLMs are not included in the span of tokens considered in our experiments to eliminate noise.

### J19　评估可复现性与版本依赖　·　1

HF列出四个明确检查点。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_107.pdf#page=6)　分页文本　本轮定位

> We report results from the following transformer-based language models available through the HuggingFace library (Wolf et al., 2020): bert-base-uncased (BERTunc ; Devlin et al., 2019), roberta-base (RoBERTa; Liu et al., 2019b), distilbert-base-uncased (distilBERTunc ; Sanh et al., 2019), and distilroberta-base (distilRoBERTa; Liu et al., 2019a).

