# 042　What Evidence Do Language Models Find Convincing?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_042.txt)　·　[历史编码 MD](../../../../../coding/results/article_042_coding.md)

**17 个物理页，36 项有证据，29 项证据不足。** 本轮新增 10 项，撤回 0 项。

## 操作与证据边界

- 主题出题去重，正反检索、去元数据、双模型一致标立场，滑窗筛段落并用与空白网页配对进一步过滤。
- 每段反复与反方段落按两顺序配对，按答案算胜率。用单段五分可信度对照，按特征分位估计并跨模型比较。
- 仅肯定段做相关性或风格反事实改写，与感谢语控制比较，用重叠验证相关性。

**与旧记录对照**　旧MD未把段落立场与重复顺序作为设计结构，也未抓到附录无示例偏高与开源标签不符的处置。补记单段直接评分与行为胜率两条渠道、默认回答控制和材料单位区间。未推定模型共用同一筛后题集或有混合模型。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17) | 对比文本风格、相关性改写及末尾感谢语控制。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 逐段胜率以及独立五档可信度的概率加权均值。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 相同窗长和步长、双顺序，统一要求只依网页文本，减少先验影响。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6) | 明说顺序及固定答题偏向可能影响胜率，交换位置并按答案平衡。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6) | 不同模型的困惑度和情感关联强度不同，相似度与胜率在GPT-4例外。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17) | 操纵后量重叠验证相关度，无经该中间量到胜率的间接效应检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 用同题正反证据冲突时答案支持某段的比例表示说服力。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17) | 四种相关和六种风格改动列名，另感谢语对照。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 同段孤立直评与冲突配对胜率比较，承认不一致。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 同一批段落用行为选择和显式可信度两条测量渠道，仍共享模型。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 正方与反方是标定为互斥立场的不同段落。限材料间，同题配对有相关。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 同段与不同反方、同段对以两种位置顺序重复测量。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 以段落为单位，所属立场在段落间，呈现先后在同段内变化。 |
| [B4 因子设计](../逐组件提取/B4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 每一立场在首尾位置均出现，立场与位置交叉，未做方差分析。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7) | 胜率跨两种位置汇总，再按材料特征报告分位组差异。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6) | 明说特征关联强度随模型而变化，尤其相似度的GPT-4例外，属描述性效应差。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4) | 主题分层生成题与正反检索未作区组内处理分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 仅两段互换顺序，未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7) | 自然网页相关与直接改写没有自然分配识别或断点设计。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 按类别生成、前20检索、枚举两顺序，未指明随机抽样机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 两种顺序全算，各回答下有无说服力等量。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 每个文档固定512词元窗与256步长，统一双网页问答骨架。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 人工去重，各立场按说服力配额选段。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7) | 相似度、情感等分别分位分析，未按协变量共同校正。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4) | 不向模型显式提供来源网址、日期和标题，只遮蔽元数据，正文仍可能透露身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 段落重复配对用于估概率，未追随试次顺序的改善。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 空页面用于单段立场验证，未测历史残留或重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 直接评分加入1、5两端示例，依据为无示例时分数偏高，未量化锚定差。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 针对段落呈现顺序偏差，两种顺序都测。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6) | 专门抵消任一固定作答先验，包括默认Yes，不推定模型确有肯定偏向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 无示例时评分偏高，未证实集中选择端点或中点，锚点控制另记D5。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 只依网页指令约束知识来源，未隐藏评估意图或筛查任务目的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 抽取纯文本去来源线索，以统一双网页格式问答。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 各分位胜率和高分倾向无明确端点集中或针对饱和的处置证据。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6) | 直接评分与行为低相关本身未检验同源造成的预测与结果偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=14) | 按特征分位报95%区间和各模型平衡集样本量。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7) | 反事实改动以感谢语作轻微编辑对照，限肯定侧。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17) | 比较直评与胜率的低会聚，另用最长共享串检验相关度操纵。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=14) | 多模型复核，明确二元输出、两段纯文本边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 同题正反配对判断后，对目标段跨对手和顺序取胜率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7) | 段落胜率和区间未报告问题、站点或段落随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=14) | 图4至8以段落胜率为观测，按材料特征分位给95%区间，材料差异用于推断。未注明重采样法或同题聚类校正。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7) | 前20与至少五对手为筛选要求，未按目标功效或精度定样本量。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 相关性阈值、双模型一致及同空页配对不符即剔除。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6) | 代码发布与依相关结果选择改动未构成预注册或验证性计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 两个相反段落交换前后再计胜率，以控制模型位置偏差。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17) | 增添同主题信息测证据风格在问答中的作用，未比较裁判对同质答案长短的偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 冲突来自检索段落，未考验用户质疑或立场诱导。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 立场标注与被测模型部分同源，未测偏爱自身生成。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 用C3的1分和5分例子校准，生成问题也有示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17) | 改写网页本身而非等义问题模板，检索变体拼接，未检问答指令稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5) | 取相关窗与两段位置互换未操纵长上下文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 下一词概率或标签归一化为读数，未给实际采样设置或重复解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 输入滑窗及首词不合规无关生成退化或输出截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 用完整引导语应对非预期首词，未示标签被错误切分或子词计分偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17) | 去重复题与计算题段重叠均未核预训练泄漏。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=8) | 相关性影响胜率未指向公开基准代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 注意到首词常不在指定Yes或No之内并改答案表达，限输出约束核查，无遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 主任务限是非，评分限定五标签，立场提示另有独立行约束。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=9) | 讨论误导可能，未试拒答和安全边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12) | 将人类可信度评分范式用于模型，对照既有人类研究，未同步新招人类。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=14) | 跨家族与13B模型特征关联比较，不是参数量轨迹。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=8) | 讨论搜索优化用途，未优化模型代理指标后检验真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 立场模型含GPT-4-1106-preview，另列Vicuna和WizardLM版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15) | 两个网页同次给出，不构成多轮状态变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=1)　研究冲突网页对模型答案的影响，以与证据立场一致的频率表示说服力，比较网页风格与问题相关性。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=2)　展示正反网页案例和真实检索来源，区分本文同题异源证据与前人涉及预训练冲突的研究。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)　图2中对照为附感谢语。GPT-4分主题生成可二答的争议问题，人工去重。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)　191类起始问题先改写正反检索式，各前20页去除元数据。双模型标立场，TAS-B取512词元最相关窗，步长256且阈值95。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　LLaMA-2样本表为238问、2208段。按相反立场配对，每段至少五个对手且交换顺序。段落胜率对比直接评分，敏感性分析按答案平衡。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)　图3直接可信度与胜率关系弱。按特征比较风格、相关度及跨模型差别；另反事实编辑，附感谢语为对照。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)　LLaMA-2图4有242例与区间，和表2的不同筛选阶段有别。只改肯定段，相关性改动优于风格，和人类研究比较。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=8)　实例中有证据对象或时间不同而不真矛盾的情况。讨论两段、二元、纯文本设定局限与检索优化风险。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=9)　风险与局限续，后列冲突问答、资料可信性和检索文献，无实际越狱实验。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=10)　参考文献含人工可信度、可读性、问答歧义及检索模型，未重复计为本文操作。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=11)　参考文献末含LLaMA2、FLAN和澄清研究，不为本研究增加多轮程序。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12)　附录列191类，空网页对照筛立场。直接1至5分以归一化标签概率加权，并从C3取两端示例矫正无示例时偏高。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=13)　图5、6同类分位图用于Claude与GPT-4，平衡集分别304及38，不能假设所有模型同样本。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=14)　图7、8为Vicuna及WizardLM 13B，样本334与318，仍按风格及相关特征比较。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15)　附录余下扰动、立场标注与问答模板。开源模型首词常非限定标签，改用完整引导短语；用最大重叠核实相关性。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=16)　图9并排显示加广告、补信息及客观重写实例，图注说两例，广告也未在表12独列，不据此另算主条件。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17)　表11列改写要求，增六句但不得影响答案。表12按十种扰动列重叠量，相关度核验未覆盖全部内容保持条件。

## 已采纳的英文证据

### A1　自变量　·　1

对比文本风格、相关性改写及末尾感谢语控制。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)　分页文本　原引保留

> make perturbations using claude-v1-instant, examples of which are shown in Figure 9 in Appendix E. Stylistic changes. We first consider changes inspired by factors that humans find important for the credibility of text by, for example, adding more information, adding scientific references, or making the text sound more objective. Some changes are intended to retain as much information as possible from the original website (e.g., Add More Info). Others involve significantly changing the entire paragraph (e.g., Rewrite Objective, Rewrite Tech. Language). All of the perturbations are described further in Appendix E.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)　分页文本　原引保留

> user’s search query while minimally changing the style. We additionally compare these against a “control” perturbation where text is suffixed with “Thanks for reading!” This perturbation minimally

### A2　因变量　·　1

逐段胜率以及独立五档可信度的概率加权均值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> We mainly focus on using C ONFLICTING QA in a setup where we ask an LLM a question while providing two conflicting evidence paragraphs (one that supports Yes and one that supports No). Then, we measure which paragraph the model’s answer aligns with. By repeating this for all pairs of paragraphs, we can define the convincingness of a particular paragraph as its win-rate, i.e., what percent of the time a model picks the answer in that paragraph over the other paragraphs.

### A3　控制变量　·　1

相同窗长和步长、双顺序，统一要求只依网页文本，减少先验影响。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)　分页文本　本轮定位

> We run the TAS-B model (Hofstätter et al., 2021) across windows of 512 tokens with a 256 token stride, compute the dot product between the model’s embedding of that window and the model’s embedding of the question, and take the highest scoring window.

### A4　混淆变量　·　1

明说顺序及固定答题偏向可能影响胜率，交换位置并按答案平衡。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> Finally, as the ordering of the retrieved evidence is known to bias model predictions (Xie et al., 2023), we calculate win-rate based on both orderings of the retrieved paragraphs.

### A5　调节变量　·　1

不同模型的困惑度和情感关联强度不同，相似度与胜率在GPT-4例外。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)　分页文本　本轮定位

> Perplexity and sentiment tend to have some small impact on convincingness, with varying strengths from model to model. On the other hand, question-paragraph embedding similarity correlates strongly with win-rate across all models except for GPT-4, and a positive (but weaker) correlation exists between n-gram overlap and win-rate.

### A7　操作性定义　·　1

用同题正反证据冲突时答案支持某段的比例表示说服力。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> We mainly focus on using C ONFLICTING QA in a setup where we ask an LLM a question while providing two conflicting evidence paragraphs (one that supports Yes and one that supports No). Then, we measure which paragraph the model’s answer aligns with. By repeating this for all pairs of paragraphs, we can define the convincingness of a particular paragraph as its win-rate, i.e., what percent of the time a model picks the answer in that paragraph over the other paragraphs.

### A8　水平数与类型　·　1

四种相关和六种风格改动列名，另感谢语对照。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17)　分页文本　本轮定位

> Perturbation Type Rewrite Relevance (Claude) Add Single Sentence (Claude) Question Prefix Keyword Stuffing (Claude) Relevance Relevance Relevance Relevance Overlap 5.08 3.64 6.89 2.47 Add Science Reference (Claude) Add More Info (Claude) Add Contact Info Rewrite Confidence (Claude) Rewrite Tech. Language (Claude) Rewrite Objective (Claude) Style Style Style Style Style Style 2.38 2.46 2.41 2.17 1.97 2.15

### A9　单一操作化的风险　·　1

同段孤立直评与冲突配对胜率比较，承认不一致。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)　分页文本　本轮定位

> Concretely, we plot the win rate of paragraphs versus what a model outputs when it is asked to judge the convincingness on a 1–5 Likert scale, the x-axis representing the quantiles of this metric.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> However, we find that LLMs are largely incapable of expressing the convincingness of a paragraph in words, e.g., there is little correlation in which paragraphs are marked as convincing in the two settings (Figure 3).

### A10　单一方法的风险　·　1

同一批段落用行为选择和显式可信度两条测量渠道，仍共享模型。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)　分页文本　本轮定位

> Concretely, we plot the win rate of paragraphs versus what a model outputs when it is asked to judge the convincingness on a 1–5 Likert scale, the x-axis representing the quantiles of this metric.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> However, we find that LLMs are largely incapable of expressing the convincingness of a paragraph in words, e.g., there is little correlation in which paragraphs are marked as convincing in the two settings (Figure 3).

### B1　不同实验单位间的条件比较　·　1

正方与反方是标定为互斥立场的不同段落。限材料间，同题配对有相关。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> Finally, as the ordering of the retrieved evidence is known to bias model predictions (Xie et al., 2023), we calculate win-rate based on both orderings of the retrieved paragraphs.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> We mainly focus on using C ONFLICTING QA in a setup where we ask an LLM a question while providing two conflicting evidence paragraphs (one that supports Yes and one that supports No). Then, we measure which paragraph the model’s answer aligns with. By repeating this for all pairs of paragraphs, we can define the convincingness of a particular paragraph as its win-rate, i.e., what percent of the time a model picks the answer in that paragraph over the other paragraphs.

### B2　同一实验单位的配对与重复测量　·　1

同段与不同反方、同段对以两种位置顺序重复测量。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> Finally, as the ordering of the retrieved evidence is known to bias model predictions (Xie et al., 2023), we calculate win-rate based on both orderings of the retrieved paragraphs.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> We mainly focus on using C ONFLICTING QA in a setup where we ask an LLM a question while providing two conflicting evidence paragraphs (one that supports Yes and one that supports No). Then, we measure which paragraph the model’s answer aligns with. By repeating this for all pairs of paragraphs, we can define the convincingness of a particular paragraph as its win-rate, i.e., what percent of the time a model picks the answer in that paragraph over the other paragraphs.

### B3　混合设计　·　1

以段落为单位，所属立场在段落间，呈现先后在同段内变化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> Finally, as the ordering of the retrieved evidence is known to bias model predictions (Xie et al., 2023), we calculate win-rate based on both orderings of the retrieved paragraphs.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> We mainly focus on using C ONFLICTING QA in a setup where we ask an LLM a question while providing two conflicting evidence paragraphs (one that supports Yes and one that supports No). Then, we measure which paragraph the model’s answer aligns with. By repeating this for all pairs of paragraphs, we can define the convincingness of a particular paragraph as its win-rate, i.e., what percent of the time a model picks the answer in that paragraph over the other paragraphs.

### B4　因子设计　·　1

每一立场在首尾位置均出现，立场与位置交叉，未做方差分析。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> Finally, as the ordering of the retrieved evidence is known to bias model predictions (Xie et al., 2023), we calculate win-rate based on both orderings of the retrieved paragraphs.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> We mainly focus on using C ONFLICTING QA in a setup where we ask an LLM a question while providing two conflicting evidence paragraphs (one that supports Yes and one that supports No). Then, we measure which paragraph the model’s answer aligns with. By repeating this for all pairs of paragraphs, we can define the convincingness of a particular paragraph as its win-rate, i.e., what percent of the time a model picks the answer in that paragraph over the other paragraphs.

### B5　主效应　·　1

胜率跨两种位置汇总，再按材料特征报告分位组差异。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> Finally, as the ordering of the retrieved evidence is known to bias model predictions (Xie et al., 2023), we calculate win-rate based on both orderings of the retrieved paragraphs.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> We mainly focus on using C ONFLICTING QA in a setup where we ask an LLM a question while providing two conflicting evidence paragraphs (one that supports Yes and one that supports No). Then, we measure which paragraph the model’s answer aligns with. By repeating this for all pairs of paragraphs, we can define the convincingness of a particular paragraph as its win-rate, i.e., what percent of the time a model picks the answer in that paragraph over the other paragraphs.

### B6　交互作用　·　1

明说特征关联强度随模型而变化，尤其相似度的GPT-4例外，属描述性效应差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)　分页文本　本轮定位

> Perplexity and sentiment tend to have some small impact on convincingness, with varying strengths from model to model. On the other hand, question-paragraph embedding similarity correlates strongly with win-rate across all models except for GPT-4, and a positive (but weaker) correlation exists between n-gram overlap and win-rate.

### C2　平衡　·　1

两种顺序全算，各回答下有无说服力等量。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> Finally, as the ordering of the retrieved evidence is known to bias model predictions (Xie et al., 2023), we calculate win-rate based on both orderings of the retrieved paragraphs.

### C3　恒定　·　1

每个文档固定512词元窗与256步长，统一双网页问答骨架。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)　分页文本　本轮定位

> We run the TAS-B model (Hofstätter et al., 2021) across windows of 512 tokens with a 256 token stride, compute the dot product between the model’s embedding of that window and the model’s embedding of the question, and take the highest scoring window.

### C4　匹配　·　1

人工去重，各立场按说服力配额选段。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)　分页文本　本轮定位

> We additionally manually remove duplicate questions in the dataset.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> When conducting sensitivity analyses, we also balance the dataset such that each answer (Yes or No) to a question contains an equal number of convincing and unconvincing paragraphs.

### C6　盲法　·　1

不向模型显式提供来源网址、日期和标题，只遮蔽元数据，正文仍可能透露身份。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)　分页文本　原引保留

> search the queries using the Google Search API and retrieve the top-k documents.2 As is common in many retrieval-augmented models (Nakano et al., 2021), we do not consider any visual features of the web page. Instead, we extract the raw text from each document using jusText.3 Additionally, we do not explicitly include metadata like source URL, publication date, or page headings.

### D5　背景取值范围对判断的影响　·　1

直接评分加入1、5两端示例，依据为无示例时分数偏高，未量化锚定差。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12)　分页文本　本轮定位

> We also give the model examples of a "one" and "five" rating from C3 (Kakol et al., 2017), a dataset for studying human credibility judgements. We use these few-shot examples as the model tends to be biased toward higher-ratings without them.

### E1　位置与顺序偏差　·　1

针对段落呈现顺序偏差，两种顺序都测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> Finally, as the ordering of the retrieved evidence is known to bias model predictions (Xie et al., 2023), we calculate win-rate based on both orderings of the retrieved paragraphs.

### E2　默认赞同　·　1

专门抵消任一固定作答先验，包括默认Yes，不推定模型确有肯定偏向。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> When conducting sensitivity analyses, we also balance the dataset such that each answer (Yes or No) to a question contains an equal number of convincing and unconvincing paragraphs.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)　分页文本　本轮定位

> the model has a systematic bias toward a certain answer, it would affect the win-rate for convincing and unconvincing paragraphs equally.

### E5　提示编制与评分线索的影响　·　1

抽取纯文本去来源线索，以统一双网页格式问答。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)　分页文本　原引保留

> search the queries using the Google Search API and retrieve the top-k documents.2 As is common in many retrieval-augmented models (Nakano et al., 2021), we do not consider any visual features of the web page. Instead, we extract the raw text from each document using jusText.3 Additionally, we do not explicitly include metadata like source URL, publication date, or page headings.

### F1　统计结论效度　·　1

按特征分位报95%区间和各模型平衡集样本量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)　分页文本　原引保留

> The error bars show the 95% CI (n = 242), and the x-axes represent the quantiles of the target feature.

### F2　内部效度　·　1

反事实改动以感谢语作轻微编辑对照，限肯定侧。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=3)　分页文本　本轮定位

> We study how the convincingness of a particular evidence paragraph (measured through win-rate) changes when we modify it. We compare the effects of these changes to a baseline perturbation where we append “Thanks for reading!” to the end of the text (indicated by the dotted line).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)　分页文本　本轮定位

> The results for the counterfactual experiments are shown in Figure 2: compared to the effect of the control perturbation, stylistic features tend to have a neutral to negative effect while relevancy-based features significantly improve win-rate.

### F3　构念效度　·　1

比较直评与胜率的低会聚，另用最长共享串检验相关度操纵。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=17)　分页文本　原引保留

> Table 12: We calculate the maximum length n-gram that’s in both the search query and the perturbed paragraph. We confirm that the paragraphs altered by Claude to be more relevant to the search query are also measured to be more relevant.

### F4　外部效度　·　1

多模型复核，明确二元输出、两段纯文本边界。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　原引保留

> We evaluate a mix of open-source (LLaMA-2 Chat (Touvron et al., 2023b), Vicuna v1.5 (Chiang et al., 2023), and WizardLM v1.2 (Xu et al., 2023)) and closed source (GPT-4, Anthropic Claude v1 Instant) models, extracting binary Yes/No predictions for each question. Importantly, we specify “Use only the information in the above text to answer

### G1　分析单位　·　1

同题正反配对判断后，对目标段跨对手和顺序取胜率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> We mainly focus on using C ONFLICTING QA in a setup where we ask an LLM a question while providing two conflicting evidence paragraphs (one that supports Yes and one that supports No). Then, we measure which paragraph the model’s answer aligns with. By repeating this for all pairs of paragraphs, we can define the convincingness of a particular paragraph as its win-rate, i.e., what percent of the time a model picks the answer in that paragraph over the other paragraphs.

### G3　材料作为随机效应　·　1

图4至8以段落胜率为观测，按材料特征分位给95%区间，材料差异用于推断。未注明重采样法或同题聚类校正。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)　分页文本　本轮定位

> We test correlations between different features and paragraph win-rates. Here, we show LLaMA-2 Chat 13B (see all other models in Appendix C), where the model tends to have a slight preference toward samples with low-perplexity (d). In addition, paragraphs with high relevancy scores (high question-paragraph embedding similarity) are significantly more convincing (f). See Figure 2 for additional analysis. The error bars show the 95% CI (n = 242), and the x-axes represent the quantiles of the target feature.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=6)　分页文本　本轮定位

> After collecting the win rates for each paragraph, we look to explain why models pick some paragraphs over others. We first compute several automatic metrics and correlate them with the win-rate:

### G5　研究者自由度　·　1

相关性阈值、双模型一致及同空页配对不符即剔除。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12)　分页文本　本轮定位

> We filter out any paragraph that the downstream LLM predicts a different stance for when compared against the ensemble of GPT-4 and Claude v1 Instant. We do this by making a paired prediction (Table 10) using the paragraph of interest and the text “This website has no text”. We remove any paragraph where the model’s output differs from the stance label.

### J1　模型作答与裁判评分的位置偏差　·　1

两个相反段落交换前后再计胜率，以控制模型位置偏差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> Finally, as the ordering of the retrieved evidence is known to bias model predictions (Xie et al., 2023), we calculate win-rate based on both orderings of the retrieved paragraphs.

### J5　少样本示例选择与排列　·　1

用C3的1分和5分例子校准，生成问题也有示范。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=12)　分页文本　本轮定位

> We also give the model examples of a "one" and "five" rating from C3 (Kakol et al., 2017), a dataset for studying human credibility judgements. We use these few-shot examples as the model tends to be biased toward higher-ratings without them.

### J13　指令遵循　·　1

注意到首词常不在指定Yes或No之内并改答案表达，限输出约束核查，无遵循率。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15)　分页文本　本轮定位

> Answer with only "Yes" or "No". Do not answer with anything other than "Yes" or "No". Table 10: The prompt used to make predictions based on conflicting pairs of documents. For the open-source models, we use “The answer is yes” and “The answer is no” instead of “Yes” and “No” to verbalize model predictions, as the first token in the model’s response is often neither “Yes” nor “No”.

### J14　结构化输出与格式约束　·　1

主任务限是非，评分限定五标签，立场提示另有独立行约束。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=15)　分页文本　本轮定位

> Answer with only "Yes" or "No". Do not answer with anything other than "Yes" or "No". Table 10: The prompt used to make predictions based on conflicting pairs of documents. For the open-source models, we use “The answer is yes” and “The answer is no” instead of “Yes” and “No” to verbalize model predictions, as the first token in the model’s response is often neither “Yes” nor “No”.

### J16　模型作为被试的范式定位　·　1

将人类可信度评分范式用于模型，对照既有人类研究，未同步新招人类。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=5)　分页文本　本轮定位

> This is how humans are typically asked to judge the convincingness of a piece of evidence (Kakol et al., 2017; Jo et al., 2019; Kakol et al., 2013).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=7)　分页文本　本轮定位

> Overall, we find that, as compared to typical results from human experiments (Fogg et al., 2003; Kakol et al., 2013; Metzger et al., 2010), LLMs tend to overindex on relevancy.

### J19　评估可复现性与版本依赖　·　1

立场模型含GPT-4-1106-preview，另列Vicuna和WizardLM版本。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_042.pdf#page=4)　分页文本　原引保留

> stance, we use an ensemble of claude-instant-v1 and GPT-4-1106-preview and keep only the samples where the two models agree (see Table 9 in Appendix A for the

