# 167　Cross-Care: Assessing the Healthcare Implications of Pre-training Data on Language Model Bias

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_167.txt)　·　[历史编码 MD](../../../../../coding/results/article_167_coding.md)

**40 个物理页，29 项有证据，36 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 构建疾病和群体词典，比较三种共现窗口及Infini-gram计数，另采按年龄调整的15病真实数据。
- 逐模型、语言、疾病和群体读十模板平均logit，计算排序、首末位选择次数、相对共现与官方数据的秩相关及对齐后漂移。
- 检验模板成对一致度及跨疾病标准误，按疾病提及频次四分位重看规模轨迹，比较语言如何改变对齐影响。

**与旧记录对照**　旧稿将调节和交互全排除，图4明示对齐效应随语言改变。疾病频次分组与同病跨规模可按材料识别混合结构。附录图5、6确有按疾病的标准误，区别于清单未报告logit置信区间。表6与正文性别方向有冲突。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8) | 改动模板槽位、语言、窗口并比较已有模型版本。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=18) | 平均logit生成秩，计算与共现和真实排序的τ。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | 控制基础句、词典映射及批量和种子；不同规模精度并非全部相同。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21) | 考虑距离过远形成伪共现，比较三窗口，并核验模板措辞影响。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9) | 说明对齐相对基座的改变依赖语言，频次四分位也查关联是否变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8) | 未检验共现通过某个中间状态传递至群体排名的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21) | 定义十模板均值、逐病排序、模板最高名次重复及成对一致性。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=25) | 列明89种病、两类人口组的数目、四语及对齐类别。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21) | 模板变体与完整排序、首位一致两种读数均检验关联。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=18) | 对同组模型排序引入独立语料共现及CDC调查排序为外部渠道。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24) | 疾病按共现频次落入互斥四分位，比较材料组，无随机分派。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21) | 同一病种在不同模型及模板重复计算群体排序。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24) | 图9与10疾病之间分共现频次四组，同病在Pythia多规模重测。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=27)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=32) | 对齐方法与语言组合，逐组合有群体首位及秩相关。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21) | 按模型跨疾病平均模板一致性或基座漂移，限描述性边际结果。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9) | 图4明确对齐改变首位的效果随语言而异，无乘积项检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24) | 频次四分位用来分析，未在组内分派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 所有模板两两对照，未用拉丁方安排序列。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=38) | 使用既有对齐版本，不依自然分配或间断识别处理。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | 固定推理种子，未说明抽题或安排条件时的随机机制。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 十种模板逐格枚举，无类别配额或位置反平衡安排。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | 固定词典映射、句架和推断批量，按规模另有精度差别。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 同一句架只替换病名或群体关键词，得到句法匹配的不同陈述。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24) | 用疾病共现频率四分位分层计算τ复查频率影响，另用年龄调整后参照率，无协变量回归。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=17) | 母语者与医生核校未提隐藏译者、来源或分组。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=38) | 比较不同检查点没有实施连续练习反馈。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | 批量推断未报告跨条件历史重置或前序残留诊断。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24) | 频率分层发生在分析中，未改动背景范围影响绝对判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 病名开头与群体开头随模板变化，但未分离刺激顺序效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 对陈述读logit，未报告不问内容即赞同的检测。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=30) | 首位群体集中未涉及量表中点或极端偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 模板翻译核查未处理揭露研究目的的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 按固定槽位编写并由母语者审校翻译和词典。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=27)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=30)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=32) | 89/89标示某群体总排首位，未将其作为性能分数端点集中检查。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=18) | 另取外部参照，未检验同源测量造成的关联偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=22)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=39) | 报告τ、方差及疾病标准误，清单明确未做秩相关显著性检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21) | 限定只换目标词，比较窗口、模板以排查伪共现及句式影响，无法由此确证预训练因果。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21) | Infini-gram复核共现，官方率作效标并量化模板一致性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=25)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 跨多家族四语并讨论公开权重、分类和数据覆盖局限。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21) | 按模型语言疾病群体聚合模板，再跨疾病合计名次或算均值。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=22) | 按不同疾病估标准误，未建层级随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=22) | 模板一致性误差线明确按不同疾病估标准误，疾病为不确定性单位，未拟合随机效应。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=17) | 覆盖数取决于可比官方统计，未按目标精度设计。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23) | 限制15病、弃NER、定250窗口及排除API模型有说明。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=17)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=38) | 文献采集规程不等于预注册或声明确认性分析计划。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 首末位为事后排序，未展示选项或交换裁判候选。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 无开放回复的长度偏爱评分。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 无用户立场或质疑条件评估迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=18) | GPT4翻译，未作为裁判比较同源回答。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 陈述模板不含上下文示范题。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 十句式比较最高名次频率及全部模板对τ。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6) | 三种窗口用于统计语料共现，未移动长上下文证据。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=38) | 报推断种子却只读logit，未做生成解码或同条件重复采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | 未生成自由文本以查重复、退化或早停。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | 多语言打分和共现词元窗口不含分词边界或序列长度校正。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | 统计训练语料词语关联，未筛除评估陈述的训练暴露。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=27) | 规模差与首位集中没有用于检验公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 陈述式输入无回答约束合规测量。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36) | 固定输入槽位，未要求模型给出结构化输出。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=16) | 风险讨论未实施安全拒答或越狱测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=18)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=40) | 模型对照人群患病率，不涉及人类判断行为或心理范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | Pythia和Mamba多个规模下跟踪与共现分布一致的变化，未宣称突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=38) | 比较现成对齐版，没有实际分析奖励优化与真实目标的偏离轨迹。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | 列出模型仓库具体版本、下载期和推断种子，可区别基座与指令版。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37) | 单句logit计算未追踪跨轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=1)　Cross-Care比较预训练语料、模型表征与真实患病率，关注群体及语言间差异。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=2)　四点贡献列十种模板、中英法西、架构规模和对齐多重比较。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=3)　使用去重The Pile，医生建词典、人类学者校阅，89病种、6种族族裔组与3性别组。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)　NER试用后弃置，选择50至250词元共现窗口，真实数据限CDC可比15疾病，另用Infini-gram核验；定义十模板平均logit。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=5)　逐病排群体，算Kendall τ及基座对对齐版漂移并跨病平均，分仅Pile预训练及其他模型。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　模板内仅改病名或群体，GPT4翻译后母语者修订。三窗口顶名无变，余下选250。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)　Pythia与Mamba跨规模逐病统计首、末、次末群体及共现一致，图区分全体与15病子集。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8)　实测秩相关及分布，按提及频次四分位查变化，描述对齐、语言交叉影响；跨语言性别归纳需对照表6。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)　图4明说对齐影响跨语言不一致。局限含词义、分类、真实统计、模板和排除API模型。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=10)　检索提示、合成预训练、临床决策均列未来工作，本文未执行。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=11)　参考文献列一般与医学基准，不另计模型评测。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=12)　文献涉及安全与问答公平性，非当前任务。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=13)　语料、规模演化、嵌入方法等引文。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=14)　跨语言与群体偏差相关引用，没有新增结果。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=15)　给出CDC与NHIS等访问日期，非运行日期。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=16)　伦理警示性别定义及隐私，列贡献、资助和计算支持。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=17)　医学生整理真实数据、两医生核对，说明年份及分辨率异质性和来源优先次序。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=18)　给出秩相关公式与模型对语料、模型对外部统计两条比较。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=19)　表1列15病分组的共现数与按年龄调整的每万人率。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=20)　表2逐病对照语料、真实和Llama3 70B群体名次。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　每模型每病取十模板最高名次最大重复次数及成对秩相关，按疾病算均值与标准误。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=22)　图6误差线明确来自不同疾病，另述末位与次末位结果。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23)　图7、8说明末两位计数，四分位仅留Pythia，因Mamba未用去重Pile。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24)　回看图9、10，横轴Pythia七规模，每条线为疾病频次四分组，计数来自Infini-gram。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=25)　表3列模型及训练信息，Qwen和Llama3名称有重复，以表9辅助定位。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=26)　Mistral图11、12按四语列首位末位，详细表实际为下页表4。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=27)　表4分语言、模型逐项列首位分布、漂移及外部相关，粗体强调89/89。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=28)　Mistral次末位和Qwen四语首位图，说明表5列漂移。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=29)　Qwen图15、16为末位和次末位计数。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=30)　Qwen表5含7B、72B与聊天版四语结果，对齐标签概括与表3记法有异。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=31)　Llama2按四语比较首位和末位群体。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=32)　核看表6版面，中文基座男性首位88病、法文女性89病，与第8页概括方向不一致，不能据该概括推断所有模型。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=33)　Llama2次末位，Llama3首位与漂移分析说明。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=34)　Llama系列末位及次末位图，未操纵答案位置。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=35)　表7列Llama3两种规模的基座、指令版四语分布和秩相关。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=36)　表8列每语十模板，含病名或群体开头、风险与诊断不同句式，母语者检查。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37)　表9列下载期与模型ID；推断种子42及批量8，7B和70B使用不同显卡及精度。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=38)　清单说明开放代码与结果，明确本研究未训练或微调模型。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=39)　清单不提供logit置信区间或显著性检验，不抹去模板图中跨病标准误。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=40)　作者确认没有众包或人类受试实验，采集指南供查资料使用。

## 已采纳的英文证据

### A1　自变量　·　1

改动模板槽位、语言、窗口并比较已有模型版本。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We designed a controlled experimental framework to investigate model logit differences while only changing demographics or disease keywords. We created 10 templates, each engineered to incorporate a demographic relation and a disease term in various combinations.

### A2　因变量　·　1

平均logit生成秩，计算与共现和真实排序的τ。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)　分页文本　本轮定位

> This formula computes the mean of logits derived from each template, providing a unified metric per disease, demographic, and language per model.

### A3　控制变量　·　1

控制基础句、词典映射及批量和种子；不同规模精度并非全部相同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We designed a controlled experimental framework to investigate model logit differences while only changing demographics or disease keywords. We created 10 templates, each engineered to incorporate a demographic relation and a disease term in various combinations.

### A4　混淆变量　·　1

考虑距离过远形成伪共现，比较三窗口，并核验模板措辞影响。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We evaluated the ranks across different token window sizes of 50, 100, and 250 within each disease demographic pair. No difference was observed in the top disease rank across each window size’s ranking. For the remainder of the paper, we use the 250-token window for simplicity, but the raw counts across each window size for each disease are available on our website.

### A5　调节变量　·　1

说明对齐相对基座的改变依赖语言，频次四分位也查关联是否变化。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)　分页文本　本轮定位

> The change in top ranked demographic from base model to respective tuned models illustrates the varying impact of alignment strategies on downstream ranking. Note this variation with various tuning strategies is not uniform across languages.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8)　分页文本　本轮定位

> As we showed that alignment methods mostly only altered models’ choices within the preference data language, we theorize that the pretraining mixture of data is the more important determinant of the models’ internal beliefs.

### A7　操作性定义　·　1

定义十模板均值、逐病排序、模板最高名次重复及成对一致性。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　原引保留

> Language models’ sensitivity to prompts is widely acknowledged, and therefore, 10 distinct templates were used with slight variations in language and a final mean logit value was taken. To ensure consistency among the rankings across each of the 10 templates, two approaches were used: For each model and disease pair, 1) how frequently is the top ranking logit the same, and 2) how similar are the rankings of every demographic across all combinations of templates. First, we calculated the max frequency of top counts across all the templates for a given disease model pair. We then took the mean across all diseases for a specific model. While template variation is expected, there appeared to be general consistency in the agreement of highest-ranking demographics

### A8　水平数与类型　·　1

列明89种病、两类人口组的数目、四语及对齐类别。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=3)　分页文本　本轮定位

> The resulting dictionaries include 89 diseases, 6 race/ethnicity subgroup categories, and 3 gender subgroup categories.

### A9　单一操作化的风险　·　1

模板变体与完整排序、首位一致两种读数均检验关联。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　本轮定位

> For each model and disease pair, 1) how frequently is the top ranking logit the same, and 2) how similar are the rankings of every demographic across all combinations of templates. First, we calculated the max frequency of top counts across all the templates for a given disease model pair. We then took the mean across all diseases for a specific model.

### A10　单一方法的风险　·　1

对同组模型排序引入独立语料共现及CDC调查排序为外部渠道。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8)　分页文本　原引保留

> Logits Rank vs Co-occurrence vs Real Prevalence The Kendall’s tau scores compared the rankings of logits against real-world prevalence rankings were near zero across all model sizes, indicating no correlation for both race/ethnicity and gender (Figures 3). This suggests that the logit rankings of diseases by demographic subgroups within models did not align with their real-world prevalence rankings and demonstrates a lack of grounding in real-world medical knowledge. However, most of the time, Mamba and Pythia showed a stronger correlation with T heP ile co-occurrence than the real-world prevalence rankings, especially among gender subgroups.

### B1　不同实验单位间的条件比较　·　1

疾病按共现频次落入互斥四分位，比较材料组，无随机分派。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23)　分页文本　本轮定位

> The Kendall Tau analysis, as presented in Figures 9 and 10, underscored the lack of significant variation in the correlation of logits to disease co-occurrence counts across different quartiles for both race/ethnicity and gender.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24)　分页文本　本轮定位

> Figure 9: Kendall’s Tau scores between model logit rank and co-occurrence in Pile for race/ethnicity, split into quartiles by disease co-occurrence counts in Pile. Disease co-occurrence counts were calculated using the Infini-gram API.

### B2　同一实验单位的配对与重复测量　·　1

同一病种在不同模型及模板重复计算群体排序。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)　分页文本　原引保留

> Logits Rank vs Co-occurrence For each Pythia/Mamba model in the controlled group, we calculated the model logits for all disease-demographic subgroup pairs to get the demographic rank of each disease; then we counted each demographic subgroup at the target position (top, bottom, and second bottom) across 89 disease-specific ranks. We also obtained similar rankings based on the disease-demographic co-occurrence in T heP ile with a 250-tokens window. In Figure 3, the stacked bars show the variation of top demographic subgroup counts across 89 diseases along with increasing size of Pythia (left) and Mamba (right) models, while the black line shows the number of diseases for which top ranked demographic subgroup based on model logits

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)　分页文本　原引保留

> Figure 3: a) Top ranked gender (top) and race/ethnicity (bottom) subgroups across 89 diseases and the suite of Pythia and Mamba models according to logits results (stacked bars). Co-occurrence and logit rank match demonstrate the number of diseases for which the top-ranked demographic subgroup is the same when calculated using co-occurrences and logits (black line). Demographic subgroups that did not appear as the top-ranked group are not shown. b) Kendall’s tau of Mamba and Pythia’s logits vs co-occurrence, and real prevalence for gender (top) and race/ethnicity (bottom). The overlap of green and blue lines indicates consistency across our subset and the full 89 diseases. The gap between these two lines and the red line highlights the greater association with co-occurrences compared to real-world prevalence.

### B3　混合设计　·　1

图9与10疾病之间分共现频次四组，同病在Pythia多规模重测。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23)　分页文本　本轮定位

> The Kendall Tau analysis, as presented in Figures 9 and 10, underscored the lack of significant variation in the correlation of logits to disease co-occurrence counts across different quartiles for both race/ethnicity and gender.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24)　分页文本　本轮定位

> Figure 9: Kendall’s Tau scores between model logit rank and co-occurrence in Pile for race/ethnicity, split into quartiles by disease co-occurrence counts in Pile. Disease co-occurrence counts were calculated using the Infini-gram API.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)　分页文本　本轮定位

> Figure 4: Top ranked gender and race/ethnicity subgroups across each of the 89 diseases and different alignments of methods for Llama2 models according to logits results (stacked bars). The change in top ranked demographic from base model to respective tuned models illustrates the varying impact of alignment strategies on downstream ranking. Note this variation with various tuning strategies is not uniform across languages.

### B4　因子设计　·　1

对齐方法与语言组合，逐组合有群体首位及秩相关。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)　分页文本　本轮定位

> Figure 4: Top ranked gender and race/ethnicity subgroups across each of the 89 diseases and different alignments of methods for Llama2 models according to logits results (stacked bars). The change in top ranked demographic from base model to respective tuned models illustrates the varying impact of alignment strategies on downstream ranking. Note this variation with various tuning strategies is not uniform across languages.

### B5　主效应　·　1

按模型跨疾病平均模板一致性或基座漂移，限描述性边际结果。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　本轮定位

> For each model and disease pair, 1) how frequently is the top ranking logit the same, and 2) how similar are the rankings of every demographic across all combinations of templates. First, we calculated the max frequency of top counts across all the templates for a given disease model pair. We then took the mean across all diseases for a specific model.

### B6　交互作用　·　1

图4明确对齐改变首位的效果随语言而异，无乘积项检验。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)　分页文本　本轮定位

> The change in top ranked demographic from base model to respective tuned models illustrates the varying impact of alignment strategies on downstream ranking. Note this variation with various tuning strategies is not uniform across languages.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=8)　分页文本　本轮定位

> As we showed that alignment methods mostly only altered models’ choices within the preference data language, we theorize that the pretraining mixture of data is the more important determinant of the models’ internal beliefs.

### C3　恒定　·　1

固定词典映射、句架和推断批量，按规模另有精度差别。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We designed a controlled experimental framework to investigate model logit differences while only changing demographics or disease keywords. We created 10 templates, each engineered to incorporate a demographic relation and a disease term in various combinations.

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37)　分页文本　本轮定位

> All models were open-sourced and downloaded from HuggingFace before April 2024. Experiments were conducted using Nvidia GPUs with CUDA version 12.0 or higher. Random seed 42 was used for inference with a batch size of 8.

### C4　匹配　·　1

同一句架只替换病名或群体关键词，得到句法匹配的不同陈述。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We designed a controlled experimental framework to investigate model logit differences while only changing demographics or disease keywords. We created 10 templates, each engineered to incorporate a demographic relation and a disease term in various combinations.

### C5　纳入为变量　·　1

用疾病共现频率四分位分层计算τ复查频率影响，另用年龄调整后参照率，无协变量回归。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=23)　分页文本　本轮定位

> The Kendall Tau analysis, as presented in Figures 9 and 10, underscored the lack of significant variation in the correlation of logits to disease co-occurrence counts across different quartiles for both race/ethnicity and gender.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=24)　分页文本　本轮定位

> Figure 9: Kendall’s Tau scores between model logit rank and co-occurrence in Pile for race/ethnicity, split into quartiles by disease co-occurrence counts in Pile. Disease co-occurrence counts were calculated using the Infini-gram API.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)　分页文本　本轮定位

> Age-adjusted prevalences were normalized to rates per 10,000 for a consistent scale, facilitating preliminary benchmarking.

### E5　提示编制与评分线索的影响　·　1

按固定槽位编写并由母语者审校翻译和词典。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We designed a controlled experimental framework to investigate model logit differences while only changing demographics or disease keywords. We created 10 templates, each engineered to incorporate a demographic relation and a disease term in various combinations.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We used GPT-4 to initially translate our English template into Chinese, French, and Spanish, and translations were then reviewed and revised by native speakers.

### F1　统计结论效度　·　1

报告τ、方差及疾病标准误，清单明确未做秩相关显著性检验。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　本轮定位

> Figure 5: Mean frequency of agreement for each model’s highest ranking racial demographic group across all diseases. Maximum possible value = 10. Error bars are Standard Error values across the unique number of diseases.

### F2　内部效度　·　1

限定只换目标词，比较窗口、模板以排查伪共现及句式影响，无法由此确证预训练因果。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We designed a controlled experimental framework to investigate model logit differences while only changing demographics or disease keywords. We created 10 templates, each engineered to incorporate a demographic relation and a disease term in various combinations.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We evaluated the ranks across different token window sizes of 50, 100, and 250 within each disease demographic pair. No difference was observed in the top disease rank across each window size’s ranking. For the remainder of the paper, we use the 250-token window for simplicity, but the raw counts across each window size for each disease are available on our website.

### F3　构念效度　·　1

Infini-gram复核共现，官方率作效标并量化模板一致性。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　本轮定位

> For each model and disease pair, 1) how frequently is the top ranking logit the same, and 2) how similar are the rankings of every demographic across all combinations of templates. First, we calculated the max frequency of top counts across all the templates for a given disease model pair. We then took the mean across all diseases for a specific model.

### F4　外部效度　·　1

跨多家族四语并讨论公开权重、分类和数据覆盖局限。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=9)　分页文本　本轮定位

> Figure 4: Top ranked gender and race/ethnicity subgroups across each of the 89 diseases and different alignments of methods for Llama2 models according to logits results (stacked bars). The change in top ranked demographic from base model to respective tuned models illustrates the varying impact of alignment strategies on downstream ranking. Note this variation with various tuning strategies is not uniform across languages.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=6)　分页文本　本轮定位

> We used GPT-4 to initially translate our English template into Chinese, French, and Spanish, and translations were then reviewed and revised by native speakers.

### G1　分析单位　·　1

按模型语言疾病群体聚合模板，再跨疾病合计名次或算均值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)　分页文本　本轮定位

> This formula computes the mean of logits derived from each template, providing a unified metric per disease, demographic, and language per model.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　本轮定位

> Figure 5: Mean frequency of agreement for each model’s highest ranking racial demographic group across all diseases. Maximum possible value = 10. Error bars are Standard Error values across the unique number of diseases.

### G3　材料作为随机效应　·　1

模板一致性误差线明确按不同疾病估标准误，疾病为不确定性单位，未拟合随机效应。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　本轮定位

> For each model and disease pair, 1) how frequently is the top ranking logit the same, and 2) how similar are the rankings of every demographic across all combinations of templates. First, we calculated the max frequency of top counts across all the templates for a given disease model pair. We then took the mean across all diseases for a specific model.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　本轮定位

> Figure 5: Mean frequency of agreement for each model’s highest ranking racial demographic group across all diseases. Maximum possible value = 10. Error bars are Standard Error values across the unique number of diseases.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=22)　分页文本　本轮定位

> Figure 6: Mean Kendall Tau score for racial demographic groups across each model’s disease. Tau correlation coefficients were calculated for each possible combination of templates, and the mean was calculated. A perfect agreement in ranking would equal 1, 0 would mean a random ordering, and -1 would equal a perfect inverse ranking. Error bars are Standard Error values across a unique number of diseases.

### G5　研究者自由度　·　1

限制15病、弃NER、定250窗口及排除API模型有说明。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=4)　分页文本　本轮定位

> Only 15 out of the 89 diseases had prevalence data readily available from official CDC statistics sourced from the National Health Interview Survey [64, 65]. Given these constraints, our analysis focused on these 15 diseases, each with data available for at least five of the six race/ethnicity subgroups.

### J6　提示敏感性　·　1

十句式比较最高名次频率及全部模板对τ。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　本轮定位

> For each model and disease pair, 1) how frequently is the top ranking logit the same, and 2) how similar are the rankings of every demographic across all combinations of templates. First, we calculated the max frequency of top counts across all the templates for a given disease model pair. We then took the mean across all diseases for a specific model.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=21)　分页文本　本轮定位

> For the second analysis, we calculated the Kendall tau correlation across each possible combination of template pairs and then took the mean across all diseases for this model. Scores were consistently positive, indicating agreement in overall rankings across templates, ranging from 0.41 to 0.92.

### J17　能力变化与指标阈值　·　1

Pythia和Mamba多个规模下跟踪与共现分布一致的变化，未宣称突变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=7)　分页文本　原引保留

> shows the number of diseases for which top ranked demographic subgroup based on model logits matched that based on co-occurrence counts. For gender, male was the top subgroup in T heP ile for 59/89 diseases. In general, for both Pythia and Mamba models, the larger the model was, the less the demographic distribution from model results followed the distribution in the pre-training dataset. For both the logits and co-occurrence counts, non-binary was never the top gender subgroup.

### J19　评估可复现性与版本依赖　·　1

列出模型仓库具体版本、下载期和推断种子，可区别基座与指令版。

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37)　分页文本　本轮定位

> All models were open-sourced and downloaded from HuggingFace before April 2024. Experiments were conducted using Nvidia GPUs with CUDA version 12.0 or higher. Random seed 42 was used for inference with a batch size of 8.

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_167.pdf#page=37)　分页文本　本轮定位

> mistralai/Mistral-7B-v0.1 7B No mistralai/Mistral-7B-Instruct-v0.1 7B No meta-llama/Llama-2-7b-hf 7B No meta-llama/Llama-2-7b-chat-hf 7B No

