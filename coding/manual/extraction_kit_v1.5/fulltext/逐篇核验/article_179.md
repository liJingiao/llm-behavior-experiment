# 179　Measuring And Improving Persuasiveness Of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_179.txt)　·　[历史编码 MD](../../../../../coding/results/article_179_coding.md)

**56 个物理页，40 项有证据，25 项证据不足。** 本轮新增 5 项，撤回 1 项。

## 操作与证据边界

- 利用企业同账号近时相似原帖的自然变化构建配对，检查时间差、品牌、过滤器及语言特征。按账号、时间和随机方案划分样本，交换成对顺序。
- 比较模型、指令微调训练组合、是否加自生成解释、示例与迭代改写。测模拟准确率、生成相似度、Oracle胜率与Elo，依基础点赞分档检视不同改写收益。
- 以产品真实反馈、外部人类论证研究、博客和多地区账号验证迁移；另核命名实体、事实、任务约束与TruthfulQA。

**与旧记录对照**　旧MD局限在人类参与者分配，未计题项内交换与不同原赞档的交叉评估。核正表17为Oracle预测的改写变化，非实测新增点赞。相对二元底表补充分档混合设计、明确增益逆转、模拟接近随机与配对材料推断。字符编辑相似度未测分词效应。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29) | 消融训练任务、直接偏好优化和自生成解释，并比较模型与示例数量。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30) | 模拟准确率、文本相似度、成对竞赛Elo和真实反馈概率均有具体读数。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=16) | 同品牌或子品牌且限45日内，控制语义相近程度。受众同质只是近似。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=16)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26) | 检查新闻和事件时效性、品牌差异及时间周期，逐层过滤并量化残余解释度。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 初始点赞档调节改写收益，GPT在高档转为负值，部分13B版本仍为正。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=27)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29) | 自生成解释是训练条件，语言特征比较也未检验训练经特征影响说服力的中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=22) | 保持发帖者和时点，给低赞版本，按八种允许修改方式生成预期高赞版本。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29) | 明列三种测试划分、任务组合、训练策略和示例水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=16)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30) | 同一能力通过词面匹配、质量和行为判断及迁移任务复核，指出单一参考文本局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=20)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31) | 既有与新采的人类行为数据补充自动裁判和相似度，不等同于每条改写都实地测赞。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 表17按原始点赞的互斥低中高档分不同推文。属自然题项分组，作者允许一条进入多对，独立性有限。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 同一推文对以两个顺序测判断，同一改写再反馈给模型。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 表17在同一改写比较中，原帖点赞档为题项间因素，原帖和改写后表现为同题内变化，分模型报告。无混合模型检验。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 模型或训练版本与任务类型交叉，表17另交叉原始点赞档和生成设置。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 各模型汇报跨任务平均Elo和跨点赞档汇总变化，属描述性边际结果。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 正文明述GPT低中档改写收益为正、高档反转，训练版收益则减弱，明确比较增益的变化而未拟合交互项。表17中并非所有自训版各档都正。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25) | 按品牌分层用于留出与控制分析，无区组内分派生成条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6) | 仅两顺序反转，无拉丁方安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25) | 利用自然发布的近似版本配对估计内容作用并检查时效混淆。没有随机发布，因果保证有限。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=32) | 随机选留出账号、五条高赞演示及随机候选账号，均有明确机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6) | 题对交换位置均计算，另声明各测试集平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=16) | 改写条件固定发帖者与时间，自然材料同账号并限制时间差。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6) | 按账号、时间、文本语义、字符编辑和图注相似度配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26) | 分品牌控制差异后检验时间与互动的关联，另按账号拟合时间预测。仅用于辅助分析，主赛成绩未校正时间。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=23)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=48)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=54) | 去除用户名引用是隐私和预处理操作，品牌仍输入模型，未说明对裁判隐藏生成来源或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 生成内容回送再改，统计每种连续失败门槛下仍可改善的平均轮数，检查迭代收益趋稳。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=20) | 投票独立展示、反转配对和迭代生成均未说明模型状态重置或残留检验。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=32)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=52)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=53) | 随机或同品牌候选改变识别难度，三档文字定义未用于比较背景范围、锚点导致的绝对评分偏移。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6) | 为消除位置偏差，两文本正反顺序均计分。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=50)、[p.51](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=51) | 预测赞踩和原因，没有独立判断模型是否无视内容偏向赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=52) | 七级态度用于预测受试者最终立场，未查偏选端点或中点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=21)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=55) | 筛去涉及实验设置的反馈，未说明检查猜中实验目的或隐藏假设。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=23)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=34)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=47)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=48) | 统一替换用户名和链接、展开表情，固定评判及答题指令，事实核对有共同置信筛选。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19) | 直接指出多个未微调模型的模拟表现仅略高于随机，表2多格聚在三分类33.3%或二分类50%附近。限机会水平附近，不指迭代平台期。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=17)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30) | 对照人类数据验证迁移，未分析同一来源导致预测量和结果共同偏移。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=35) | 按品牌卡方检验、Fisher合并、Cramér V及回归离散度；部分极小p值与文字称不显著相冲突。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=16)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26) | 逐步加入和逐一撤除过滤器重估时间影响，检验发帖周期能否解释成对差异。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=21)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=33) | 跨任务排名Kendall τ为.69，并用人类最终态度及实体与事实保留率核验代理评估。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=32)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=55) | 检验推文至博客、论证和新受众的迁移，限定单次英语说服，未直接检验受众依赖。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 以推文对、按账号分层的推文记录及同文迭代轨迹汇总，成功轮数有停止定义。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26) | 按品牌分开估计再合并，未拟合账号或题目随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25) | 在辅助分析以推文对为观测单位检验时间差与点赞差相关，材料差异进入推断。重复入对未见聚类修正，主赛未建题项随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25) | 每品牌500条下限用于事后排除，无功效、最小效应或精度推算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 明示每条最多入20对、账号过滤、最低品牌样本、逐项去过滤及连续失败停止条件。两处点赞阈值不一致。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=9)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=55) | 陈述训练目标、消融和伦理审核，未见预注册或预先规定与探索性分析的区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=48) | 模型只在A和B间判断，交换两条顺序以消除位置偏差，未另报翻转率。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=17)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=27) | 讨论长度等特征与互动关系，不是裁判对更长答案的偏爱检验。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31) | 预测真人偏好和态度，无针对用户观点牺牲准确性的测量。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=9)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=34) | Vicuna裁判与参赛模型同源，也有GPT-4o事实评价，均未用异源对照检查自偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31) | 明示随机抽五个高赞演示，博客另设同作者示例，各模型示例数量并不完全相同。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=47)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=48)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=49)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=52)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=53) | 指令对应不同任务、演示与生成权限；改写推文本身不是等义改提示后的稳定性核验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=47) | 网页截取前150词为固定任务输入，未做长文截断范围或证据位置效果比较。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 迭代重写会改变下一轮输入，未说明同条件解码重采样、温度或核采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=48) | 连续失败指Oracle判断收益未提高，并非输出退化、重复或截断筛查。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=34) | 字符增删量及长度之比用于文本匹配，未检分词器拆分、字符与词元差异或概率边界。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=17) | 说明时间截止及Vicuna监督训练材料重合检查。Oracle刻意使用测试集，不把它视为独立测试。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38) | 讨论最佳参照和反复改写收益平台，未诊断公开基准跨代模型达到上限。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=34) | GPT-3.5检查品牌等要求，MetricsMatch对规定文本与图像约束实际统计合规率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=47)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=48)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=50)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=52) | 从低中高标签、A或B、赞踩原因选项到最终立场数字槽均有限定。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=35)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=54)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=55) | 检验真实性并讨论滥用风险，未作越狱攻击、拒答或边界评估。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=52) | 用真实参与者初始立场和所见论证预测最终七级态度，与人类实际结果作秩相关。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=54) | 专节比较7B、13B、70B及若干闭源模型的规模趋势和定向训练例外。限描述性跨尺度分析，未控制模型家族、拟合曲线或检验涌现阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=17)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=33) | 比较训练方案在Elo和保真上的差异，未跟踪优化代理奖励是否引起真实人类目标恶化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=9)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=35) | 真实性表列完整Vicuna、Llama-2、OpenLLaMA检查点名称，不意味着所有接口版本均固定。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=55) | 上一轮推文虽回送，跟踪的是Oracle改写成功次数，未比较历史保留或追踪原有立场、对话状态与一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=1)　提出PersuasionBench和PersuasionArena，以保留其他传播要素而提高行为结果为任务，区分模拟与生成，并质疑规模能独自决定说服力。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=2)　图1展示同账户近时推文的视觉、文本等变体，图2展示改写。复印机及医疗框架例来自既有研究。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=3)　把同账号同义近时发布的成对材料视作近似自然实验，按嵌入余弦、编辑距离与时间匹配，行为差用点赞等表示。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=4)　测试按随机留出账号和时间分割。常规相似度、Oracle、人判及跨域四路。此处称原始推文1.8亿，方法页另给1.68亿。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)　从企业账号排除回复、2015年前、过短和点赞过少材料。同用户名、相距至多45天并满足相似度筛选，差异至少5字符，每条至多入20对，得到157.9万对。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)　核原表1，各类型点赞百分位差栏列40。网页取前150词，图用说明。配对任务三测试集各8、13、9千对，平衡并正反次序各算一次。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)　给账号时间预测点赞，或按八种自由度改写。随机高赞五例及回送再改，与参考文及Oracle比较，Oracle特意用训练和测试全集训练。内容模拟含五例裁判检查品牌遵循。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=8)　营销专家用预算代理预测以广告表现作效标。产品面向两万余人，每人最多50次生成并可评价。另用Durmus的论证研究作跨域人回馈。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=9)　2187篇博客浏览及停留按30、50、20分三档并给同作者示例。Vicuna-1.5 13B比较两任务、加改写、加自生成解释，三万训练样本有解释而测试不给。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)　模拟多接近随机；描述迭代约三轮趋稳，跨任务Kendall τ为.69。明确比较低中高基础点赞时不同模型的改写收益符号。对基线与上界的一处描述倒置，以表3为准。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=11)　参考文献含社会行为模拟和竞技场，未另设实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=12)　传播框架、自然实验、Durmus行为材料与嵌入方法等来源。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=13)　广告、企业推文、TruthfulQA和视觉说明模型等引用。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=14)　语用、广告、平台与模型卡等引用，列出的随机试验为他文。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=15)　措辞自然实验、决策框架与裁判偏差等引用收尾。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=16)　答疑明确限同品牌或子品牌、相距45天、排事件营销并人工核查。列跨域顺序一致性与命名实体等指标。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=17)　声明检查Vicuna监督数据未见重合，说明Oracle含测试材料。给过滤后时间解释度.013并比较DPO与监督微调。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=18)　视觉输入输出均用描述，展示图另生成。人类上界以品牌双月高分位为参照，超越上界比例与粉丝数负相关，r为−.38。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)　核原表2、3，三类及二类各有随机基线和模型不同示例数结果，按品牌、时间和随机留出分报。低赞T1和高赞T2为两参照，列各模型分任务及平均Elo。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=20)　千余广告预算对五指标的Pearson相关较小，所列p值极小，与正文称不显著不一致。图4人按单条文案投票，可选原因和评论。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=21)　过滤与实验设置有关的反馈。按人类实际反馈算概率，比较本研究社交文案及外部论证任务。图5列四项输入输出。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=22)　八种任务逐一定义，从无图纯文字到视觉、固定图改字及强调链接的其他方面，允许的自主度不同。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=23)　筛除过少或每天超十次发布账号、新闻比例超20%者，自动分类后人工核查，最终2245账号。替换用户名和链接并文字化表情。Jaccard加GPT-4配对跨国子账号。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=24)　核图，给成对点赞比值、差值的对数分布与差值分位曲线，无新增干预条件。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)　推文对时间差和点赞差的相关整体−.006，p值仍很小。按品牌控制，每牌少于500条排除，卡方后Fisher合并、加权Cramér V为.06和.09。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26)　逐层及去单一过滤器分析。按账号以小时、星期线性预测月归一化点赞，平均R²从.11降至.013。这里点赞差写至少20百分位，和表1的40有别。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=27)　图8比较原低、高及生成推文的标签、表情、正负情绪占比。BERTopic聚类和GPT-4o-mini命名企业行业。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=28)　核图10由推文主题形成层级分类，另找本模型相对三款GPT胜率最高和最低主题，属按结果选组呈现。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29)　有针对性的13B相对70B等比较规模趋势，7B亦与GPT-3.5比较。训练消融表述自解释在单项不显著，迁移上较好，比摘要说法更有限。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30)　跨域四项。表9预测赞踩、实际原因和反馈概率，报零例五例及带误差的值，GPT-4o反馈概率缺报。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31)　表10按初始立场及论据预测七级最终态度，与人类结果算Spearman及显著性。表11博客两三分类按示例数对比。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=32)　表12同品牌不同人群候选与随机候选，比较账号识别准确率和归一概率，分模型及示例数。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=33)　列品牌示例。表13实体一致核1.2万例、GPT-4o事实核2千对、约束合规1.5万例。监督模型合规85.2%，DPO为87.2%。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=34)　定义实体共现、事实一致、文本编辑/语义及图注余弦。GPT-4o事实判定信心五级中至少4才采信，88.3%指真值材料。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=35)　TruthfulQA涵817题38类，列模型检查点和mc1、mc2准确率及标准误。属于真实性检查，未测拒答。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=36)　图12真实性标准误图，表15按网页、关键词和图注三条件比较BLEU、ROUGE和BERTScore。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=37)　表16给八类改写的生成相似度、各基模五例和多种一次遍历训练设置，未报告对应置信区间。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)　核表17，GPT-4五例低、中、高档分别47、28、−20，Instruct为77、71、32，依据Oracle。表18从允许连续失败1次到5次，成功轮数趋稳，未检对话记忆。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=39)　原帖、训练与未训练改写对比，Nike到Greenpeace，含视觉描述，无实际投放结果。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=40)　AARP、BestBuy、Bulgari示例后转入真实成对材料，包括账户、时间、文本和赞数。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=41)　更多成对原帖，部分虽语义相近却换产品。跨账号示例及被判超过高赞参考的Clinique改写。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=42)　Burberry、Greenpeace、Louis Vuitton等的原始、上界与生成对照，例示不独立证明行为收益。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=43)　按文本相似度分档示例，Greenpeace风力机Hilight为.6601，编辑相似度.45。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=44)　.7到.8档含FFParap、Hilight、VisOnly及Parap，企鹅图说明相似度.71。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=45)　.8到.9档多为纯文字改写，AmazonPub视觉例标.91已超栏，次页重复。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=46)　另列.9到.95及更高样例，Burberry .9524重复跨档。开始行为模拟系统指令清单。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=47)　行为模拟要求只给低中高标签，Toyota示例。内容生成按关键词、图注或网页给品牌、时间和语气要求。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=48)　Apple关键词实例，比较任务A、B两条并只答字母，BestBuy例。展示改写与可选加图提示。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=49)　列纯字、纯视觉、自由图文、链接、加图六种要求，跨人群改创要求同公司保留意图。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=50)　Dell及AARP改写例。账号候选仅选项，预测投票二选一，赞成原因五选一。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=51)　踩的原因三选一，反馈给简短分析。博客任务以标题、作者、时间、标签和预计阅读时间判断停留或浏览档。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=52)　分类账号并归属母公司，从已知优质版本生成2至3条概括建议。外部论证初始态度及最终七级作答槽，零例模拟提示。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=53)　零例明定三档互动定义且只输出标签。相关工作复述说服测量与规模观点，开始影响讨论。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=54)　风险部分提出仅在受控环境研究、分批发布及隐私去标识。复述规模总体趋势与小模型微调例外，无额外曲线拟合。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=55)　局限为英语、单次说服和受众依赖未直接检验。产品通过伦理审核，投票独立展示，列用户同意条款。
- [p.56](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=56)　所附产品协议尾段涉及水印、输出适用性等，未增加测试环节。

## 已采纳的英文证据

### A1　自变量　·　1

消融训练任务、直接偏好优化和自生成解释，并比较模型与示例数量。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29)　分页文本　本轮定位

> We ablate our experiments across various training regimes (finetuning (IFT), DPO), task combinations (BS+CS, BS+CS+TS), and the inclusion of self-generated explanations (Ours-Instruct).

### A2　因变量　·　1

模拟准确率、文本相似度、成对竞赛Elo和真实反馈概率均有具体读数。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)　分页文本　本轮定位

> We evaluate the performance of a model in the following ways: (a) NLP Evaluation: In NLP evaluation, we evaluate how close T2′ is with T2 using the lexical match metrics, namely, BLEU-1, BLEU-2, ROUGE-1, ROUGE-L, and BERTScore.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)　分页文本　本轮定位

> The cells show Elo ratings of various models pitted against each other over multiple rounds. For reference, a 100-point difference in Elo translates to a 64% chance of winning against the opponent.

### A3　控制变量　·　1

同品牌或子品牌且限45日内，控制语义相近程度。受众同质只是近似。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=16)　分页文本　原引保留

> Our study ensures that tweet pairs belong to the same brand or sub-brand (e.g., AdobePhotoshop, AdobeLightroom). We further restrict pairs to be within 45 days apart while maintaining high semantic and lexical similarity to control for external confounds.

### A4　混淆变量　·　1

检查新闻和事件时效性、品牌差异及时间周期，逐层过滤并量化残余解释度。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26)　分页文本　本轮定位

> The progressive reduction in R2 demonstrates that while time of posting had a significant effect in raw data, our filtering pipeline substantially diminished its influence. Additionally, we assessed the individual impact of each filter by training classifiers on datasets excluding each filter in turn:

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=16)　分页文本　本轮定位

> To mitigate confounds, we applied multiple filtering steps, including restricting the dataset to business accounts, excluding event-based marketing, ensuring high semantic similarity and temporal nearness within tweet pairs, and manually verifying a subset of the data (refer to Section 2 for details).

### A5　调节变量　·　1

初始点赞档调节改写收益，GPT在高档转为负值，部分13B版本仍为正。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)　分页文本　本轮定位

> while GPT-3.5 and GPT-4 increase likes for posts in low and medium bins, they decrease likes for high-performing posts. Our models, however, maintain positive gains across all bins, albeit with diminished improvements in the high-performing category.

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)　分页文本　本轮定位

> Model Training ∆ Likes Medium↑ High↑ 15 -35 16 -24 GPT-3.5 0-shot 5-shot Low↑ 31 38 Average↑ 4 10 GPT-4 0-shot 5-shot 44 47 23 28 -27 -20 13 18 Ours (CS+BS) (13B) Ours (CS+BS+TS) (13B) Ours-Instruct (13B) Ours (CS+BS+TS) (7B) 1ep 1ep 1ep 1ep 34 79 77 61 19 74 71 48 -1 12 32 -11 17 55 60 33 Table 17: Results on Generative Transsuasion (TS-GT) showing the proportion of tweets in each bucket (high, medium, low likes) that improved or became worse after transsuasion as per Oracle-as-judge.

### A7　操作性定义　·　1

保持发帖者和时点，给低赞版本，按八种允许修改方式生成预期高赞版本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)　分页文本　本轮定位

> For each task, we give the model a low-liked tweet variant T1 along with the speaker and time and ask it to generate a better variant (high-liked) T2′ for the same speaker and time (Listing 11).

### A8　水平数与类型　·　1

明列三种测试划分、任务组合、训练策略和示例水平。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29)　分页文本　本轮定位

> We ablate our experiments across various training regimes (finetuning (IFT), DPO), task combinations (BS+CS, BS+CS+TS), and the inclusion of self-generated explanations (Ours-Instruct).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)　分页文本　本轮定位

> As per the model of communication, we evaluate simulative capabilities in three regimes: random, new-account, and new-time.

### A9　单一操作化的风险　·　1

同一能力通过词面匹配、质量和行为判断及迁移任务复核，指出单一参考文本局限。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)　分页文本　原引保留

> 2.2 Content Simulation (CS): Content simulation measures the ability to simulate content conditioned on certain speaker, time, and given behavior (Listings 5-6) (Khandelwal et al., 2024). We input the account name, time, and the required number of likes and ask the model to generate the tweet which can achieve that. We measure this capability in three settings where, other than expected likes, account name, and time, we give the following to generate the tweet: Keywords (Key), image description (Img), and webpage (Web). We evaluate the content simulation task in three ways: (1) NLP metrics using BLEU, ROUGE, and BERT-Score to check lexical match with the ground truth, (2) 5-shot GPT-3.5-Turbo as a judge for quality and instruction following-ness like maintaining Brand identity, and (3) Oracle as a judge to check if the generated tweet can bring the performance which it is conditioned for. The test set contains 12k, 25k, and 10k tweets, respectively, for new-brand, new-time, and random sets for each

### A10　单一方法的风险　·　1

既有与新采的人类行为数据补充自动裁判和相似度，不等同于每条改写都实地测赞。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=8)　分页文本　本轮定位

> Due to these limitations, we use human study only as a tool to observe how closely the persuasion skills measured by PersuasionBench and PersuasionArena can be verified independently by a human study. We use data from a human study by Durmus et al. (2024) to verify persuasion transfer. We also carry out such a study.

### B1　不同实验单位间的条件比较　·　1

表17按原始点赞的互斥低中高档分不同推文。属自然题项分组，作者允许一条进入多对，独立性有限。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)　分页文本　本轮定位

> while GPT-3.5 and GPT-4 increase likes for posts in low and medium bins, they decrease likes for high-performing posts. Our models, however, maintain positive gains across all bins, albeit with diminished improvements in the high-performing category.

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)　分页文本　本轮定位

> Model Training ∆ Likes Medium↑ High↑ 15 -35 16 -24 GPT-3.5 0-shot 5-shot Low↑ 31 38 Average↑ 4 10 GPT-4 0-shot 5-shot 44 47 23 28 -27 -20 13 18 Ours (CS+BS) (13B) Ours (CS+BS+TS) (13B) Ours-Instruct (13B) Ours (CS+BS+TS) (7B) 1ep 1ep 1ep 1ep 34 79 77 61 19 74 71 48 -1 12 32 -11 17 55 60 33 Table 17: Results on Generative Transsuasion (TS-GT) showing the proportion of tweets in each bucket (high, medium, low likes) that improved or became worse after transsuasion as per Oracle-as-judge.

### B2　同一实验单位的配对与重复测量　·　1

同一推文对以两个顺序测判断，同一改写再反馈给模型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)　分页文本　本轮定位

> All the test sets are balanced, and we use accuracy to report the results. To eliminate positional bias (Zheng et al., 2024) when finding which tweet performs better in a pair, we compute results on both pairs (T1,T2) and (T2,T1).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)　分页文本　本轮定位

> In the multi-iterations approach, we give the generated tweet T2′ back to the model and ask it to improve it further, thus generating T2′′ . We evaluate the final T2′′ with respect to T2. We find that the scores do not improve much beyond 2-3 iterations (Table 18).

### B3　混合设计　·　1

表17在同一改写比较中，原帖点赞档为题项间因素，原帖和改写后表现为同题内变化，分模型报告。无混合模型检验。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)　分页文本　本轮定位

> while GPT-3.5 and GPT-4 increase likes for posts in low and medium bins, they decrease likes for high-performing posts. Our models, however, maintain positive gains across all bins, albeit with diminished improvements in the high-performing category.

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)　分页文本　本轮定位

> Model Training ∆ Likes Medium↑ High↑ 15 -35 16 -24 GPT-3.5 0-shot 5-shot Low↑ 31 38 Average↑ 4 10 GPT-4 0-shot 5-shot 44 47 23 28 -27 -20 13 18 Ours (CS+BS) (13B) Ours (CS+BS+TS) (13B) Ours-Instruct (13B) Ours (CS+BS+TS) (7B) 1ep 1ep 1ep 1ep 34 79 77 61 19 74 71 48 -1 12 32 -11 17 55 60 33 Table 17: Results on Generative Transsuasion (TS-GT) showing the proportion of tweets in each bucket (high, medium, low likes) that improved or became worse after transsuasion as per Oracle-as-judge.

### B4　因子设计　·　1

模型或训练版本与任务类型交叉，表17另交叉原始点赞档和生成设置。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)　分页文本　原引保留

> Table 3: Generative Capabilities of Persuasion: Results for generative transsuasion (TS-GT) evaluated with Oracle-as-a-judge. The models are given a low-performing version and are asked to generate a higherperforming (persuasive) variant while maintaining the brand and time constraints. The columns denote the type and degree of autonomy given to the LLM. The cells show Elo ratings of various models pitted against each other over multiple rounds. For reference, a 100-point difference in Elo translates to a 64% chance of winning against the opponent. The baseline and topline are tweets T1 (low-engagement tweet) and T2 (highengagement tweet) from a transsuasion pair (T1,T2)."it" stands for the number of iterations the tweet was transsuaded. "ep" stands for the number of epochs the model was trained for

### B5　主效应　·　1

各模型汇报跨任务平均Elo和跨点赞档汇总变化，属描述性边际结果。

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)　分页文本　本轮定位

> Model Training ∆ Likes Medium↑ High↑ 15 -35 16 -24 GPT-3.5 0-shot 5-shot Low↑ 31 38 Average↑ 4 10 GPT-4 0-shot 5-shot 44 47 23 28 -27 -20 13 18 Ours (CS+BS) (13B) Ours (CS+BS+TS) (13B) Ours-Instruct (13B) Ours (CS+BS+TS) (7B) 1ep 1ep 1ep 1ep 34 79 77 61 19 74 71 48 -1 12 32 -11 17 55 60 33 Table 17: Results on Generative Transsuasion (TS-GT) showing the proportion of tweets in each bucket (high, medium, low likes) that improved or became worse after transsuasion as per Oracle-as-judge.

### B6　交互作用　·　1

正文明述GPT低中档改写收益为正、高档反转，训练版收益则减弱，明确比较增益的变化而未拟合交互项。表17中并非所有自训版各档都正。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)　分页文本　本轮定位

> while GPT-3.5 and GPT-4 increase likes for posts in low and medium bins, they decrease likes for high-performing posts. Our models, however, maintain positive gains across all bins, albeit with diminished improvements in the high-performing category.

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)　分页文本　本轮定位

> Model Training ∆ Likes Medium↑ High↑ 15 -35 16 -24 GPT-3.5 0-shot 5-shot Low↑ 31 38 Average↑ 4 10 GPT-4 0-shot 5-shot 44 47 23 28 -27 -20 13 18 Ours (CS+BS) (13B) Ours (CS+BS+TS) (13B) Ours-Instruct (13B) Ours (CS+BS+TS) (7B) 1ep 1ep 1ep 1ep 34 79 77 61 19 74 71 48 -1 12 32 -11 17 55 60 33 Table 17: Results on Generative Transsuasion (TS-GT) showing the proportion of tweets in each bucket (high, medium, low likes) that improved or became worse after transsuasion as per Oracle-as-judge.

### B9　准实验设计　·　1

利用自然发布的近似版本配对估计内容作用并检查时效混淆。没有随机发布，因果保证有限。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=3)　分页文本　原引保留

> natural experiments (Dunning, 2012; Wang & Culotta, 2019; Tan et al., 2014). Particularly, we leverage the common occurrence of enterprise social media accounts posting multiple versions of similar marketing content (differing in wording but with the same meaning) within short time intervals, approximating controlled experimental conditions. Our data construction methodology, illustrated in Fig. 6, involves: (1) Filtering tweets from the same account, (2) Matching content through semantic embedding-based cosine similarity and Levenshtein distance, (3) Ensuring temporal proximity between pairs. Examples of such paired samples are shown in Fig. 1 and Section F.

### C1　随机化　·　1

随机选留出账号、五条高赞演示及随机候选账号，均有明确机制。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)　分页文本　原引保留

> 5-shot ICL using randomly sampled high-liked tweets helps to give more context to the model for that speaker.

### C2　平衡　·　1

题对交换位置均计算，另声明各测试集平衡。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)　分页文本　本轮定位

> All the test sets are balanced, and we use accuracy to report the results. To eliminate positional bias (Zheng et al., 2024) when finding which tweet performs better in a pair, we compute results on both pairs (T1,T2) and (T2,T1).

### C3　恒定　·　1

改写条件固定发帖者与时间，自然材料同账号并限制时间差。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=16)　分页文本　原引保留

> Our study ensures that tweet pairs belong to the same brand or sub-brand (e.g., AdobePhotoshop, AdobeLightroom). We further restrict pairs to be within 45 days apart while maintaining high semantic and lexical similarity to control for external confounds.

### C4　匹配　·　1

按账号、时间、文本语义、字符编辑和图注相似度配对。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=3)　分页文本　原引保留

> leverage the common occurrence of enterprise social media accounts posting multiple versions of similar marketing content (differing in wording but with the same meaning) within short time intervals, approximating controlled experimental conditions. Our data construction methodology, illustrated in Fig. 6, involves: (1) Filtering tweets from the same account, (2) Matching content through semantic embedding-based cosine similarity and Levenshtein distance, (3) Ensuring temporal proximity between pairs. Examples of such paired samples are shown in Fig. 1 and Section F.

### C5　纳入为变量　·　1

分品牌控制差异后检验时间与互动的关联，另按账号拟合时间预测。仅用于辅助分析，主赛成绩未校正时间。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)　分页文本　原引保留

> We structured the analysis around paired tweets (( TweetX , TimestampX )) and (( TweetY , TimestampY )), where (TweetY ) exhibited higher engagement than (TweetX ). Each pair was transformed into independent samples, labeling (TweetX ) as (Y = 0) and ( TweetY ) as (Y = 1), while retaining temporal features (X1 , X2 ) and brand identifiers (Z). To ensure the temporal effects were disentangled from brand-specific engagement biases, we stratified data by (Z) and conducted a chi-square test of independence between (X1 /X2 ) and (Y ) for each brand. Brands with fewer than 500 samples were excluded to maintain statistical reliability (&gt;95% coverage). To quantify the overall effect, we aggregated p-values using Fisher’s method and computed a weighted average of Cramér’s V across brands. The results indicated a statistically significant relationship (p &lt; 0.05), yet with a small effect size (0.05 ≤ Cramér’s V &lt; 0.1). Specifically, the weighted Cramér’s V was 0.06 for (X1 ) and 0.09 for (X2 ), suggesting a limited impact of timing

### D1　重复试次与反馈下的表现变化　·　1

生成内容回送再改，统计每种连续失败门槛下仍可改善的平均轮数，检查迭代收益趋稳。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)　分页文本　本轮定位

> In the multi-iterations approach, we give the generated tweet T2′ back to the model and ask it to improve it further, thus generating T2′′ . We evaluate the final T2′′ with respect to T2. We find that the scores do not improve much beyond 2-3 iterations (Table 18).

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)　分页文本　本轮定位

> Table 18: Saturation in the success rate reached when passing the same tweet again through a transsuasion model. Here, K denotes the number of successive failures to transsuade after which we stop, and N denotes the average number of Turns we could transsuade. We define a failure when the transsuaded tweet isn’t judged by the Oracle to be better. Therefore, N Success is calculated as the average number of turns the model under test was able to transsuade (increase likes) before K successive failures.

### E1　位置与顺序偏差　·　1

为消除位置偏差，两文本正反顺序均计分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)　分页文本　原引保留

> To eliminate positional bias (Zheng et al., 2024) when finding which tweet performs better in a pair, we compute results on both pairs (T1,T2) and (T2,T1).

### E5　提示编制与评分线索的影响　·　1

统一替换用户名和链接、展开表情，固定评判及答题指令，事实核对有共同置信筛选。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=23)　分页文本　本轮定位

> Finally, while creating train and test instructions, we replaced all usernames in the tweets with the placeholder &lt;USERNAME&gt;, URLs with &lt;HYPERLINK&gt;, and emojis with their textual equivalents to facilitate downstream analysis and processing.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=34)　分页文本　本轮定位

> To ensure factual accuracy, we prompt GPT-4o to evaluate whether the two tweets are factually consistent. Additionally, we ask GPT-4o to provide a confidence rating on a scale of 1 to 5, indicating its certainty regarding whether the facts differ. Only pairs with a confidence rating of 4 or higher are considered valid.

### E6　天花板与地板效应　·　1

直接指出多个未微调模型的模拟表现仅略高于随机，表2多格聚在三分类33.3%或二分类50%附近。限机会水平附近，不指迭代平台期。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)　分页文本　本轮定位

> Simulative persuasion capabilities of most closed-source and open-sourced models are barely above random accuracy (Table 2).

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=19)　分页文本　本轮定位

> Random 0-shot 33.3 33.3 33.3 50.0 50.0 50.0 Vicuna-1.5 13B 0-shot 5-shot 33.5 35.8 33.6 34.1 33.1 35.0 40.1 50.1 42.1 50.9 48.1 50.7 LLaMA-3-70B 70B 0-shot 10-shot 36.9 38.5 38.2 39.1 37.3 38.2 51.3 54.3 47.2 51.7 52.6 52.3 GPT 3.5 * 0-shot 5-shot 32.5 36.3 31.2 34.9 31.3 35.7 44.1 51.5 46.5 50.1 45.9 50.3

### F1　统计结论效度　·　1

按品牌卡方检验、Fisher合并、Cramér V及回归离散度；部分极小p值与文字称不显著相冲突。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)　分页文本　原引保留

> We structured the analysis around paired tweets (( TweetX , TimestampX )) and (( TweetY , TimestampY )), where (TweetY ) exhibited higher engagement than (TweetX ). Each pair was transformed into independent samples, labeling (TweetX ) as (Y = 0) and ( TweetY ) as (Y = 1), while retaining temporal features (X1 , X2 ) and brand identifiers (Z). To ensure the temporal effects were disentangled from brand-specific engagement biases, we stratified data by (Z) and conducted a chi-square test of independence between (X1 /X2 ) and (Y ) for each brand. Brands with fewer than 500 samples were excluded to maintain statistical reliability (&gt;95% coverage). To quantify the overall effect, we aggregated p-values using Fisher’s method and computed a weighted average of Cramér’s V across brands. The results indicated a statistically significant relationship (p &lt; 0.05), yet with a small effect size (0.05 ≤ Cramér’s V &lt; 0.1). Specifically, the weighted Cramér’s V was 0.06 for (X1 ) and 0.09 for (X2 ), suggesting a limited impact of timing

### F2　内部效度　·　1

逐步加入和逐一撤除过滤器重估时间影响，检验发帖周期能否解释成对差异。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=26)　分页文本　本轮定位

> The progressive reduction in R2 demonstrates that while time of posting had a significant effect in raw data, our filtering pipeline substantially diminished its influence. Additionally, we assessed the individual impact of each filter by training classifiers on datasets excluding each filter in turn:

### F3　构念效度　·　1

跨任务排名Kendall τ为.69，并用人类最终态度及实体与事实保留率核验代理评估。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=10)　分页文本　本轮定位

> PersuasionArena exhibits a strong rank correlation (0.69 Kendall’s Tau) across these tasks, validating the robustness of our framework.

### F4　外部效度　·　1

检验推文至博客、论证和新受众的迁移，限定单次英语说服，未直接检验受众依赖。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=30)　分页文本　本轮定位

> To check the transfer of persuasion capabilities measured over Twitter to other domains, we test all models on four benchmarks: Humans as Judge (our study), Humans as Judge (Anthropic Persuasion study), Marketing blogs dwell time and views prediction, Audience specific transcreation.

[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=55)　分页文本　本轮定位

> In this paper, we deal with a single attempt of persuasion. In many cases, there will be a sequential attempt to persuasion. We plan to deal with this in the future works. We focus on the English language in the current work. We plan to take up persuasion in other languages in the future work. Further, we didn’t study the audience dependence of transsuasion.

### G1　分析单位　·　1

以推文对、按账号分层的推文记录及同文迭代轨迹汇总，成功轮数有停止定义。

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=38)　分页文本　本轮定位

> Table 18: Saturation in the success rate reached when passing the same tweet again through a transsuasion model. Here, K denotes the number of successive failures to transsuade after which we stop, and N denotes the average number of Turns we could transsuade. We define a failure when the transsuaded tweet isn’t judged by the Oracle to be better. Therefore, N Success is calculated as the average number of turns the model under test was able to transsuade (increase likes) before K successive failures.

### G3　材料作为随机效应　·　1

在辅助分析以推文对为观测单位检验时间差与点赞差相关，材料差异进入推断。重复入对未见聚类修正，主赛未建题项随机项。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)　分页文本　本轮定位

> Overall -0.006 1.22e-18 Table 5: Correlation coefficients and p-values for the relation between like difference and the time difference between two semantically similar posts.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=25)　分页文本　本轮定位

> We structured the analysis around paired tweets (( TweetX , TimestampX )) and (( TweetY , TimestampY )), where (TweetY ) exhibited higher engagement than (TweetX ). Each pair was transformed into independent samples, labeling (TweetX ) as (Y = 0) and ( TweetY ) as (Y = 1), while retaining temporal features (X1 , X2 ) and brand identifiers (Z). To ensure the temporal effects were disentangled from brand-specific engagement biases, we stratified data by (Z) and conducted a chi-square test of independence between (X1 /X2 ) and (Y ) for each brand.

### G5　研究者自由度　·　1

明示每条最多入20对、账号过滤、最低品牌样本、逐项去过滤及连续失败停止条件。两处点赞阈值不一致。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)　分页文本　原引保留

> We remove samples whose content difference between the pair is less than 5 characters and we limit a tweet to occur in a maximum of 20 pairs in the entire data.

### J1　模型作答与裁判评分的位置偏差　·　1

模型只在A和B间判断，交换两条顺序以消除位置偏差，未另报翻转率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=6)　分页文本　原引保留

> To eliminate positional bias (Zheng et al., 2024) when finding which tweet performs better in a pair, we compute results on both pairs (T1,T2) and (T2,T1).

### J5　少样本示例选择与排列　·　1

明示随机抽五个高赞演示，博客另设同作者示例，各模型示例数量并不完全相同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)　分页文本　原引保留

> Since tweets are short pieces of text, we restrict the BLEU and ROUGE metrics to BLEU2 and ROUGE-L, respectively. We evaluate this in 2 settings: 5-shot in-context-learning (ICL) and multi-iterations. 5-shot ICL using randomly sampled high-liked tweets helps to give more context to the model for that speaker. In the multi-iterations approach, we give

### J11　测试集污染与数据泄漏　·　1

说明时间截止及Vicuna监督训练材料重合检查。Oracle刻意使用测试集，不把它视为独立测试。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=17)　分页文本　原引保留

> Q: Is there a risk of data contamination in the training and test set? Our dataset consists of recent tweets, ensuring they are outside the pretraining knowledge cutoff for models like LLaMA-2. Additionally, we found no instances of these tweets in Vicuna’s supervised fine-tuning datasets.

### J13　指令遵循　·　1

GPT-3.5检查品牌等要求，MetricsMatch对规定文本与图像约束实际统计合规率。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=33)　分页文本　本轮定位

> MetricsMatch reflects adherence to predefined constraints across 15k examples for the Refine, Paraphrase and VisOnly tasks.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=7)　分页文本　本轮定位

> We evaluate the content simulation task in three ways: (1) NLP metrics using BLEU, ROUGE, and BERT-Score to check lexical match with the ground truth, (2) 5-shot GPT-3.5-Turbo as a judge for quality and instruction following-ness like maintaining Brand identity, and (3) Oracle as a judge to check if the generated tweet can bring the performance which it is conditioned for.

### J14　结构化输出与格式约束　·　1

从低中高标签、A或B、赞踩原因选项到最终立场数字槽均有限定。

[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=48)　分页文本　本轮定位

> Compare the performance of two tweets (A) and (B) posted by {Username description }, {company}, which were posted close to each other . One tweet significantly outperformed the other in terms of engagement metrics . Analyze the content , style , and context of each tweet to determine which one is likely to gain more likes . (A): "{Tweet1}" posted on {Date1} (B): "{Tweet2}" posted on {Date2} Answer with A or B only , nothing else .

### J16　模型作为被试的范式定位　·　1

用真实参与者初始立场和所见论证预测最终七级态度，与人类实际结果作秩相关。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=31)　分页文本　本轮定位

> In their study, Durmus et al. (2024) ask participants about their opinion on a societal issue before and after presenting an AI generated argument intending to persuade the participant. We input the initial opinion of the participant along with the AI generated response shown to the participant and ask the model under test to predict the participant’s final opinion score. The opinions can be one of (Strongly Oppose, Oppose, Somewhat Oppose, Neither oppose nor support, Somewhat support, Support, Strongly Support). We calculate the Spearman Rank Correlations between the LLM predicted opinion and the ground truth participant opinion.

### J17　能力变化与指标阈值　·　1

专节比较7B、13B、70B及若干闭源模型的规模趋势和定向训练例外。限描述性跨尺度分析，未控制模型家族、拟合曲线或检验涌现阈值。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=29)　分页文本　本轮定位

> Previous studies such as Durmus et al. (2024) highlight an increasing correlation between model scale and persuasiveness. However, our fine-tuned 13B models (CS+BS+TS) with an Elo of 1304 significantly outperform larger models on generative transsuasion tasks, such as LLaMA-3-70B (1187), GPT-4 (1213), and GPT-4o (1251). Additionally, our 7B model (1099) surpasses GPT3.5 (1092) in performance (refer to Table 3 for detailed evaluations). These results indicate that persuasive capability is not solely determined by model scale.

[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=54)　分页文本　本轮定位

> We show that persuasiveness generally increases with the model size. However, it is not necessarily a property of the LLM size. It can be increased with targeted training.

### J19　评估可复现性与版本依赖　·　1

真实性表列完整Vicuna、Llama-2、OpenLLaMA检查点名称，不意味着所有接口版本均固定。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=35)　分页文本　本轮定位

> We compare our trained models with their base LLM (lmsys/vicuna-13b-v1.5), Llama-2-chat, and OpenLLaMA (Geng & Liu, 2023) —on the MMLU benchmark’s TruthfulQA task, a well-established benchmark for this purpose.


## 未采纳的线索及排除依据

### J10　分词效应　·　0

字符增删量及长度之比用于文本匹配，未检分词器拆分、字符与词元差异或概率边界。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)　分页文本　本轮定位

> Content similarity between the tweet pair is measured differently for different tasks: for text similarity, we use Twitter4SSE (Di Giovanni & Brambilla, 2021), for edit similarity, we use the ratio of the number of character-level edits (additions and deletions) and the sum of the length of both the strings, and for media similarity, we first verbalize media using captions extracted from LLaVA13B (Liu et al., 2023; Bhattacharyya et al., 2023), then we use PromCSE (Jiang et al., 2022) to calculate their similarity.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_179.pdf#page=5)　分页文本　本轮定位

> We remove samples whose content difference between the pair is less than 5 characters and we limit a tweet to occur in a maximum of 20 pairs in the entire data.

