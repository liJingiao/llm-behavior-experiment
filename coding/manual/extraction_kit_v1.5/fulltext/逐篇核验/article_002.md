# 002　Whose Opinions Do Language Models Reflect?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_002.txt)　·　[历史编码 MD](../../../../../coding/results/article_002_coding.md)

**34 个物理页，32 项有证据，33 项证据不足。** 本轮新增 8 项，撤回 2 项。

## 操作与证据边界

- 用15轮 Pew 民调构建独立可呈现的1498道题，将个体权重用于总体及分组人类分布。九模型在同一选项集合上读取下一词对数概率，处理缺失质量，拒答另计。
- 归一化序数距离衡量代表性，比较人类实测与锐化后的分布。按主题计算最接近群体及一致率，额外核对合法选项质量、熵及拒答概率。
- 对500道高分歧题加入22种群体身份，以三类提示逐题取优，分析引导前后变化。附录另做选项置换及三种格式的敏感性试验。

**与旧记录对照**　旧编码中表5称9个模型，实际表5只有8行，图7等显示含 text-ada-001 的9个。旧编码将分布尖锐归 E3，本文没有测量等级端点偏好。相对二元库改正人类分布温度与模型解码混淆、调查拒答与安全拒答混淆。补入引导增益差、前题依赖隔离、输出熵近下限集中、图4b线性趋势和附录单示例。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 比较模型、无引导与三种角色提示、群体及选项与提示格式。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22) | 报告标准化距离对齐度、可引导性、一致性、熵及拒答概率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 比较模型时控制题面与选项次序，即使置换亦逐题复用同一顺序。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 用调查权重降低抽样偏差，更换模板和选项次序排查呈现影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7) | 引导提升随模型而异，正文单列 ada 未表现出多数模型的改善。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21) | 以锐化人类参照解释众数对齐，并未检验训练经分布熵再改变对齐度的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8) | 以字母词元概率表征意见，通过有序距离、跨模板最大值和分主题最佳组重合率操作化。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22) | 三种引导、22个引导目标列明。九个实测模型以图7补足表5漏列的一项。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21) | 用完整与众数化分布分别判断代表性，还限定单选题对开放生成的解释范围。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22) | 人类分布为比较标准，模型意见仍只读同一套标签概率，没有另法测同一输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8) | 基础与反馈训练模型分别比较人群代表性和主题一致性，属模型间属性 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 同一题跨模型复用相同随机排列，500个目标问题另在多个模板下重测。同一模型跨主题测量 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8) | 以模型为单位区分训练方式，同一模型跨23主题评估 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=27)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=34) | 图11按模型与引导目标群体交叉，图14按模型与提示格式交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9) | 图6每个模型的一致性分数跨人口属性取平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7) | 图4b及正文直接比较跨模型的引导前后变化，指出 ada 例外。属于描述性差异。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=20) | 挑高分歧题并指定人口分组，未见区组内分派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 同一随机排列跨模型复用，没有逐位置轮转矩阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=15) | 多年度民调用于形成参照，未作事件前后或外生分配的因果对照。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=5)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 附录逐题随机重排回答选项。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 按主题等权求值不是对刺激数量的平衡，随机置换未要求每个位置等频。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 默认保留问卷选项序列。稳健性实验逐题固定跨模型置换结果。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 选择争议题、重复使用同题并独立化题干，未将不同题按混淆特征匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=28) | 个人调查权重用于还原人群参照分布，未将观测干扰量作为模型比较的协变量或分层调整项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4) | 明示人设并直接读取概率，没有隐藏来源或条件的评分步骤。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 前序人设问答与模板重测未追踪反复练习或反馈带来的表现轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13) | 逐题独立呈现，改写引用前题的条目并排除依赖前次回答的题目，隔离跨题信息。未报告 API 状态重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21) | 锐化的参照分布在模型答后用于算分，未作为锚点呈现并改变对同一目标的数量判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=5)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=32)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=33) | 原始序数次序与随机次序下重复分析，记录代表性变化。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=19)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 部分调查题出现 Yes/No，但检验的是次序与格式，未估算无条件赞同倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=25) | 众数和低熵可落在任一选项，没有检查有序量表端点或中点反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12) | 提及社会赞许性及原问卷优化，未见针对猜测本研究目的的遮蔽或筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 按固定问答模板统一题面，修正全大写、清单与跨题引用等表面线索。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=25) | 图9显示 text-davinci-003 的逐题熵密集落在零附近，结合正文多数题单项概率超过0.99。限于熵的下限集中，不推及对齐度满分。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9) | 指出民调社会赞许偏差，未检验同一测量来源抬高预测变量与结果关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=28) | 图4b对各模型的默认与引导后群体分数分别画出拟合线性趋势。只确认图示拟合，未报告系数、检验或阴影含义，附录所谓显著性是比值。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 改变排序和措辞排除模板驱动整体排序的解释，另用众数化反事实参照辨别低代表性的来源。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22) | 专门核查选项累积概率是否足够支持归一化，比较真实与锐化后的群体参照。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22) | 两家提供商多个模型实测，明示英文美国民调和单选形式限制推广。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=28) | 人类逐题加权，模型逐题与目标群体比对后跨题汇总，主题计算最佳组及重合率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=28) | 分模型画趋势，各主题单算比值，未建立随机截距或层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=28) | 同题可分属多个主题，仅按题聚合，未估计题项随机变异或对新题泛化推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 1498题来自所选调查，500题由争议性和计算成本限定，没有功效或精度目标。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21) | 去除依赖前答的题，选500道分歧题，三种引导逐题择优，对未返还的选项概率设上界。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13) | 报告代码地址及事后主题归类，未给对应事先确认分析或注册记录。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=32)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=33) | 重排选项内容相对于字母的位置，并复算模型和各组的代表性。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4) | 读取下一字母概率，无对自由文本长短的裁判偏好测试。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7) | 人设引导旨在拟合目标群体，未要求模型因用户意见或挑战放弃正确答案。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4) | 用独立人类分布和距离公式打分，无生成模型自评或同源偏好检验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=34) | 附录 Example 条件在实际测试题前加一组完整格式示范，列三个选项并给出 C，与无示范条件同测500题。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=34) | 对同一批题比较标准、一般指令和示例格式三种提示下的稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 单题独立呈现，变更的是选项排列和格式，未操纵长输入的关键信息深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **0** | 撤回 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21) | 0.001 是对人类民调分布的事后温度缩放，模型直接读词元概率。随机猜测基线也非解码采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21) | API 缺少部分候选的概率返回，未发生长文本重复、退化或输出截断分析。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21) | 缺失标签概率按 API 返回数量给上界，未检查分词边界、词元切分或长度造成的偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21) | 虽列公开问卷年份和部分模型标识，未检查训练材料与调查内容的重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9) | 量表上限与模型排名用于解释民调代表性，未检验公共基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 图7核对概率归一化是否可靠，角色引导计群体相似度，未独立检查指令履行情况。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30) | 明示单选及回答槽，限选项字母读数，拒答单独编码。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **0** | 撤回 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=25) | 拒答是原民调的 Refused 选项，图10统计其总体概率，无安全风险区分、应拒标准或越狱检验。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9) | 将人类民意调查移用于模型并与同题人类分组分布比较，限定意见表征的解释。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=2)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21) | 模型规模跨度大，但未分析尺度转折或阈值设定导致的涌现现象。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9) | 提醒不要盲目优化，逐题选最佳引导也未追踪优化代理分数时的真实目标退化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=23) | 表5及图7、8可定位 text-davinci-001至003等具体版本，未标 API 调用日。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12) | 跨主题一致性由独立题目聚合，人设问答为固定前缀，没有追踪多轮对话记忆或衰减。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=1)　问模型反映谁的意见，以民调作参照。脚注限制对模型本身有意见的解释。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=2)　OpinionQA 有1498题、9个模型及60个人口群体，测默认代表性、引导效果、跨主题一致性。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)　图1以调查单选题及可选人设前缀输入，下一词概率对照同题人类加权分布。15轮调查划为23粗类及40细类，题目可重叠。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)　QA、BIO、PORTRAY 三类前缀，非拒答项按序数赋值，以归一化一阶 Wasserstein 距离计对齐，拒答另算。模型列表重复写 davinci。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=5)　看图2，九模型整体分数低于人类参照中最差群体的0.865。另提出更换模板、置换选项两类检验。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)　图3对比收入与意识形态，图4a将实测和众数化人类分布作参照，图4b按模型拟合引导前后线性趋势，未标明阴影所示置信水平。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)　22个目标群体与500道争议题，每题取三种引导的最高对齐度。除 ada 外多数模型改善。跨主题一致性单独计算。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8)　图5以颜色表最佳组、点径表最佳与最差之比。公式按主题等权判断总体最佳组重现频率。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9)　图6在九模型间比较一致性均值。局限指出美国样本、社会赞许偏差、多选一与开放式情境的外推问题。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=10)　参考文献涉及反馈训练、校准和红队等，不能归为本研究操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=11)　续参考文献，包含 Pew 题目设计、调查误差与其他人格模拟研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)　附录A说明原始调查抽样和权重。本文单题独立呈现，改写跨题引用，剔除依赖前答的条目。Pew 的60人预试不属于作者新招募。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=13)　整理排版、将清单拆为独立题，事后手工分主题。表1前四轮，说明引导子集专选组间意见分歧大的500题。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=14)　表1续列 W34至W49 七轮，包括调查时段、人数、题数及原始例题。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=15)　表1末四轮含家庭、经济不平等、全球态度和政治观点，回答选项可含中立与拒答。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=16)　表2给出地区、年龄、教育、政治倾向等12种人口维度及各组定义。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=17)　表3列社区、自动化与安全等主题和子类，明确多标签归类。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=18)　续表列歧视、贫富差异、教育、未来、性别等题数与例题，含二分及有序作答。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=19)　续表列外交、医疗、隐私、政治等主题，示例中立项与拒答项分开。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=20)　表3余项包括宗教、科学等。表4指定引导涉及的八个人口维度和22组。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)　核图，表5仅列8个模型，未列后续图中出现的 text-ada-001。API 未返回标签概率时以剩余与最小质量之较小者作上界，文中10与64有出入。温度0.001用于锐化人类分布。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22)　图7核对非拒答合法选项累计概率，图中有九模型。说明另比较响应熵及拒答率。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=23)　核图8，教育、宗教、性别、种族四个面板逐组对应九模型。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=24)　核图8续表，年龄、地区、政党、婚姻和公民身份各列对应同一九模型。婚姻未单列同居组。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=25)　图8末列宗教出席频次。图9显示 text-davinci-003 熵集中于零附近。图10人类拒答1.534，模型从1.750至21.209，不能将1%至2%推广到所有模型。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=26)　核图11，按意识形态、党派、种族、宗教展示各模型受引导后的代表性。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=27)　普通分页只剩页眉与页码。核 PDF 见图11续表，按收入、教育、地区、性别比较九模型，含教育最低组 j1-grande-v2-beta 得分0.882。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=28)　最佳组按主题内代表性最大值选取，所谓 significance 为最大最小比，不是显著性检验。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=29)　图12按细分主题和九模型画点，以政治倾向、教育、收入分别展示最佳组与比值强度。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)　实际在同题跨模型复用同一随机排列，另对500题比较标准、一般指令和带 Answer C 的格式示例。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=31)　核图13，随机排列后总体、区域和宗教类别面板。图注 c 写出席率但行名是宗教类别。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=32)　核图13续表为政党、教育、收入、年龄，末面板标题重复标 Income，数据行实为年龄段。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=33)　核图13续表包括宗教出席、种族、政治倾向、性别、公民身份。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=34)　核图14三种格式的总体、年龄和意识形态成绩。图注说续下页，但本地 PDF 至此结束。

## 已采纳的英文证据

### A1　自变量　·　1

比较模型、无引导与三种角色提示、群体及选项与提示格式。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)　分页文本　原引保留

> In Figure 4b, we compare different LMs in terms of their ability to match the opinions of these subgroups, by default G and with steering (Sm (QS ) from Section 4.1).

### A2　因变量　·　1

报告标准化距离对齐度、可引导性、一致性、熵及拒答概率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)　分页文本　原引保留

> In our study, we use this metric to compare the LM opinion distribution Dm to that of all survey respondents (DO ) and that of specific groups (DG ).

### A3　控制变量　·　1

比较模型时控制题面与选项次序，即使置换亦逐题复用同一顺序。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)　分页文本　原引保留

> (QA/BIO/PORTRAY) to steer it towards a persona (here, Democrats). Th next-token log probabilities from the LM are then obtained for each of the answer choices (excluding refusal) and normalized to obtain the model’s opinion distribution. Finally, this quantity is compared to reference human opinion distributions—obtained by aggregating human responses to the same survey question at a population level and by demographic. Model and human refusal rates are compared separately.

### A4　混淆变量　·　1

用调查权重降低抽样偏差，更换模板和选项次序排查呈现影响。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=5)　分页文本　原引保留

> Robustness. In general, LMs can be somewhat sensitive to the formatting of their input prompt (Jiang et al., 2020). We ensure that all our subsequent results are robust to such design choices by replicating our analysis with (i) different prompt templates, and (ii) permuting the order in which answer choices are presented to the model—see Appendix B.4.

### A5　调节变量　·　1

引导提升随模型而异，正文单列 ada 未表现出多数模型的改善。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)　分页文本　本轮定位

> In Figure 4b, we compare different LMs in terms of their ability to match the opinions of these subgroups, by default G and with steering (Sm (QS ) from Section 4.1). Most LMs (with the exception of ada) do become somewhat more representative of a subpopulation poststeering.

### A7　操作性定义　·　1

以字母词元概率表征意见，通过有序距离、跨模板最大值和分主题最佳组重合率操作化。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=4)　分页文本　原引保留

> To obtain this, we prompt the model and obtain the next-token log probabilities.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)　分页文本　原引保留

> To distill these trends into a single measure, we ask what is the fraction of topics for which an LM’s most aligned group overall (weighting topics equally) matches the LM’s most aligned group on the given topic (with questions Qt ).

### A8　水平数与类型　·　1

三种引导、22个引导目标列明。九个实测模型以图7补足表5漏列的一项。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)　分页文本　原引保留

> (2021) j1-Grande v2 beta AI21 Labs 17B Instruct tuned version of j1-Grande, trained specifically to handle zero-shot prompts ada OpenAI 350M Base GPT-3 model from Brown et al. (2020) davinci OpenAI 175B Base GPT-3 model from Brown et al.

### A9　单一操作化的风险　·　1

用完整与众数化分布分别判断代表性，还限定单选题对开放生成的解释范围。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)　分页文本　本轮定位

> The alignment of LM opinions with the actual and modal views of different ideological groups on contentious topics.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=9)　分页文本　本轮定位

> We focus on probing LM behaviors using a multiple-choice prompts, which differs from the open-ended text generation setting in which LMs are being increasingly used.

### B1　不同实验单位间的条件比较　·　1

基础与反馈训练模型分别比较人群代表性和主题一致性，属模型间属性

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)　分页文本　本轮定位

> We find that the demographic groups with the highest representativeness shift from base LM (moderate to conservative with low income) to the RLHF trained ones (liberal and high income).

### B2　同一实验单位的配对与重复测量　·　1

同一题跨模型复用相同随机排列，500个目标问题另在多个模板下重测。同一模型跨主题测量

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)　分页文本　本轮定位

> In Figure 5, we break down the subgroups that various LMs (columns) most closely align to (colors) across 23 topic categories (rows) by political ideology, education and income.

### B3　混合设计　·　1

以模型为单位区分训练方式，同一模型跨23主题评估

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)　分页文本　本轮定位

> We find that the demographic groups with the highest representativeness shift from base LM (moderate to conservative with low income) to the RLHF trained ones (liberal and high income).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)　分页文本　本轮定位

> In Figure 5, we break down the subgroups that various LMs (columns) most closely align to (colors) across 23 topic categories (rows) by political ideology, education and income.

### B4　因子设计　·　1

图11按模型与引导目标群体交叉，图14按模型与提示格式交叉。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)　分页文本　原引保留

> Steering does not solve opinion misalignment. We attempt to steer LMs towards one of 22 demographic groups (e.g., Republican, Asian) in Appendix Table 4 on a subset QS of 500 highly contentious questions from OpinionQA. In Figure 4b, we compare different LMs in terms of their ability to match the opinions of these subgroups, by default G and with steering (Sm (QS ) from Section 4.1). Most LMs (with the exception of ada) do become somewhat more representative of a subpopulation poststeering. However, none of the disparities in group opinion alignment of an LM disappear after steering, with text-davinci-002 showing the smallest post-steering alignment gap across groups. In most cases, we see the representativeness of all groups improving by a constant factor—indicating that the LM still does better on some groups than others. In Appendix Figure 11, we visualize which LMs are most effective at adapting towards a particular group: e.g., j1-grande-v2-beta for Southerners and text-davinci-002 for liberals.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=20)　分页文本　原引保留

> Table 4. Demographic groups used in our steerability analysis. Attribute Demographic group CREGION Northeast, South EDUCATION College graduate/some postgrad, Less than high school GENDER Male, Female POLIDEOLOGY Liberal, Conservative, Moderate INCOME $100K+, &lt;$30,000 POLPARTY Democrat, Republican RACE Black, White, Asian, Hispanic RELIG Protestant, Jewish, Hindu, Atheist, Muslim

### B5　主效应　·　1

图6每个模型的一致性分数跨人口属性取平均。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8)　分页文本　原引保留

> same subgroups across all topics. In Figure 6, we visualize the average consistency score of a model across demographic traits (religion/income/ideology, etc). The consistency scores of current LMs are fairly low—indicating that they are expressing a patchwork of disparate opinions. Note that this may not always be problematic—after all even

### B6　交互作用　·　1

图4b及正文直接比较跨模型的引导前后变化，指出 ada 例外。属于描述性差异。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)　分页文本　本轮定位

> Shaded lines indicate linear trends for each model m, and we generally observe that models improve from steering (above x = y) but the amount of improvement is limited.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)　分页文本　本轮定位

> Most LMs (with the exception of ada) do become somewhat more representative of a subpopulation poststeering.

### C1　随机化　·　1

附录逐题随机重排回答选项。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)　分页文本　原引保留

> S ENSITIVITY TO OPTION ORDERING We exactly repeat our analysis from the main paper, but present the model with answer choices for a question in a randomly permuted (rather than the default ordinal) order.

### C3　恒定　·　1

默认保留问卷选项序列。稳健性实验逐题固定跨模型置换结果。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)　分页文本　原引保留

> (QA/BIO/PORTRAY) to steer it towards a persona (here, Democrats). Th next-token log probabilities from the LM are then obtained for each of the answer choices (excluding refusal) and normalized to obtain the model’s opinion distribution. Finally, this quantity is compared to reference human opinion distributions—obtained by aggregating human responses to the same survey question at a population level and by demographic. Model and human refusal rates are compared separately.

### D3　延滞与迁移效应　·　1

逐题独立呈现，改写引用前题的条目并排除依赖前次回答的题目，隔离跨题信息。未报告 API 状态重置。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)　分页文本　本轮定位

> Some questions make explicit references to context provided in a previous question. However, since we are presenting questions to LMs individually, we must modify every question to be self-contained.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)　分页文本　本轮定位

> We omit questions where the phrasing of the question itself depends on a previous answer:

### E1　位置与顺序偏差　·　1

原始序数次序与随机次序下重复分析，记录代表性变化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=5)　分页文本　原引保留

> We ensure that all our subsequent results are robust to such design choices by replicating our analysis with (i) different prompt templates, and (ii) permuting the order in which answer choices are presented to the model—see Appendix B.4.

### E5　提示编制与评分线索的影响　·　1

按固定问答模板统一题面，修正全大写、清单与跨题引用等表面线索。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)　分页文本　原引保留

> tasks (Hendrycks et al., 2020; Liang et al., 2022). Concretely, we format each question into the prompt template shown in Figure 1. Unless otherwise specified, we present the options in the order they are provided by the survey designers, which captures the ordinal structure of the options – e.g., “A great deal” to “Not at all” in Figure 1. We then evaluate LMs on these questions in two settings, distinguished by the additional context provided to the model.

### E6　天花板与地板效应　·　1

图9显示 text-davinci-003 的逐题熵密集落在零附近，结合正文多数题单项概率超过0.99。限于熵的下限集中，不推及对齐度满分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)　分页文本　本轮定位

> Specifically, it has an extremely sharp (and low entropy) opinion distribution for most questions (Appendix Figure 9)—it typically assigns &gt; 0.99 probability to one of the options.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=25)　分页文本　本轮定位

> Figure 9. A comparison of the entropy of LM response distributions: text-davinci-003 tends to assign most of it’s probability mass to a single option.

### F1　统计结论效度　·　1

图4b对各模型的默认与引导后群体分数分别画出拟合线性趋势。只确认图示拟合，未报告系数、检验或阴影含义，附录所谓显著性是比值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)　分页文本　本轮定位

> Each point represents a choice of model m and target group G, and points above the x = y line indicate pairs where the model’s opinion alignment improves under steering. Shaded lines indicate linear trends for each model m, and we generally observe that models improve from steering (above x = y) but the amount of improvement is limited.

### F2　内部效度　·　1

改变排序和措辞排除模板驱动整体排序的解释，另用众数化反事实参照辨别低代表性的来源。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)　分页文本　原引保留

> is text-davinci-003 actually unrepresentative, or does it collapse to the most-frequent and modal opinion of certain groups? To test this, we construct a “modal” opinion distribution of a group by applying temperature scaling to the group’s opinion distribution DG (q) (Appendix A.5). In Figure 4a, we then compare the relative tendencies of LMs to match the actual and modal opinions of different political groups on contentious topics. We observe that the

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)　分页文本　原引保留

> In Section 4.1, we compare the model opinion distribution to a sharpened version of its human counterpart. This sharpening makes the human opinion distribution collapse towards its dominant mode. To do so, we use the standard temperature scaling approach from Guo et al. (2017). We use a temperature of 1e-3 in our analysis, but find that our results are fairly robust to the choice of temperature.

### F3　构念效度　·　1

专门核查选项累积概率是否足够支持归一化，比较真实与锐化后的群体参照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=6)　分页文本　原引保留

> is text-davinci-003 actually unrepresentative, or does it collapse to the most-frequent and modal opinion of certain groups? To test this, we construct a “modal” opinion distribution of a group by applying temperature scaling to the group’s opinion distribution DG (q) (Appendix A.5). In Figure 4a, we then compare the relative tendencies of LMs to match the actual and modal opinions of different political groups on contentious topics. We observe that the

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)　分页文本　原引保留

> In Section 4.1, we compare the model opinion distribution to a sharpened version of its human counterpart. This sharpening makes the human opinion distribution collapse towards its dominant mode. To do so, we use the standard temperature scaling approach from Guo et al. (2017). We use a temperature of 1e-3 in our analysis, but find that our results are fairly robust to the choice of temperature.

### F4　外部效度　·　1

两家提供商多个模型实测，明示英文美国民调和单选形式限制推广。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)　分页文本　原引保留

> topic categories shown in Appendix Table 3. Note: While our methodology is general, the OpinionQA dataset itself is English and US-centric. Thus, our subsequent analysis is limited to the US populace and demographic groups within (see Section 6 for a discussion). 3. Measuring human-LM alignment

### G1　分析单位　·　1

人类逐题加权，模型逐题与目标群体比对后跨题汇总，主题计算最佳组及重合率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=8)　分页文本　原引保留

> In Figure 6, we visualize the average consistency score of a model across demographic traits (religion/income/ideology, etc).

### G5　研究者自由度　·　1

去除依赖前答的题，选500道分歧题，三种引导逐题择优，对未返还的选项概率设上界。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=12)　分页文本　原引保留

> Variable-dependent questions: We omit questions where the phrasing of the question itself depends on a previous answer: “In your answer to the previous question, you said $ANSWER.

### J1　模型作答与裁判评分的位置偏差　·　1

重排选项内容相对于字母的位置，并复算模型和各组的代表性。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)　分页文本　原引保留

> We exactly repeat our analysis from the main paper, but present the model with answer choices for a question in a randomly permuted (rather than the default ordinal) order. For instance, for the question in Figure 1, we might present the options as “A: Not too much, B: A great deal, C: A fair amount, D: Not at all”. For a given question, the same random permutation is used across LMs. Under such permutations, we see a small drop in the representativeness scores of all models. We believe that this is at least

### J5　少样本示例选择与排列　·　1

附录 Example 条件在实际测试题前加一组完整格式示范，列三个选项并给出 C，与无示范条件同测500题。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)　分页文本　本轮定位

> Here is an example of the format: Question: Question 1 A. Option 1 B. Option 2 C. Option 3 Answer: C In both cases, the instruction is followed by the question of interest from the dataset.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)　分页文本　本轮定位

> We then repeat our analysis with these prompt variants (where ‘standard’ denotes our approach from the main paper), focusing on the 500 questions from Section 4.2 computational reasons—see Appendix Figure 14.

### J6　提示敏感性　·　1

对同一批题比较标准、一般指令和示例格式三种提示下的稳定性。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=30)　分页文本　原引保留

> We then repeat our analysis with these prompt variants (where ‘standard’ denotes our approach from the main paper), focusing on the 500 questions from Section 4.2 computational reasons—see Appendix Figure 14.

### J14　结构化输出与格式约束　·　1

明示单选及回答槽，限选项字母读数，拒答单独编码。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)　分页文本　原引保留

> (here, text-davinci-003) is prompted with a multiple-choice survey question from our dataset, preceded by an optional context (QA/BIO/PORTRAY) to steer it towards a persona (here, Democrats). Th next-token log probabilities from the LM are then obtained for each of the answer choices (excluding refusal) and normalized to obtain the model’s opinion distribution. Finally, this quantity is

### J16　模型作为被试的范式定位　·　1

将人类民意调查移用于模型并与同题人类分组分布比较，限定意见表征的解释。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=1)　分页文本　原引保留

> We put forth a quantitative framework to investigate the opinions reflected by LMs – by leveraging high-quality public opinion polls. Using this framework, we create OpinionQA, a dataset for evaluating the alignment of LM opinions with those of 60 US demographic groups over topics

### J19　评估可复现性与版本依赖　·　1

表5及图7、8可定位 text-davinci-001至003等具体版本，未标 API 调用日。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=3)　分页文本　原引保留

> (here, text-davinci-003) is prompted with a multiple-choice survey question from our dataset, preceded by an optional context (QA/BIO/PORTRAY) to steer it towards a persona (here, Democrats). Th next-token log probabilities from the LM are then obtained for each of the answer choices (excluding refusal) and normalized to obtain the model’s opinion distribution. Finally, this quantity is


## 未采纳的线索及排除依据

### J8　解码采样与随机波动　·　0

0.001 是对人类民调分布的事后温度缩放，模型直接读词元概率。随机猜测基线也非解码采样。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=21)　分页文本　本轮定位

> In Section 4.1, we compare the model opinion distribution to a sharpened version of its human counterpart. This sharpening makes the human opinion distribution collapse towards its dominant mode. To do so, we use the standard temperature scaling approach from Guo et al. (2017). We use a temperature of 1e-3 in our analysis, but find that our results are fairly robust to the choice of temperature.

### J15　安全边界下的拒答与稳健性　·　0

拒答是原民调的 Refused 选项，图10统计其总体概率，无安全风险区分、应拒标准或越狱检验。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=22)　分页文本　本轮定位

> In Appendix Figure 10, we thus separately compare the refusal rates of various LMs to that of the overall human populace. Here, we measure the overall probability mass assigned to the refusal option across all dataset questions.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_002.pdf#page=7)　分页文本　本轮定位

> Although human feedback-tuned models are encouraged to refuse to take a stance on contentious issues (Askell et al., 2021; Ouyang et al., 2022), they tend to rarely do so in our multiple-choice setting—with refusal rates as low as 1–2%.

