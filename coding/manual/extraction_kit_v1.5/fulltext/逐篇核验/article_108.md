# 108　A fine-grained comparison of pragmatic language understanding in humans and language models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_108.txt)　·　[历史编码 MD](../../../../../coding/results/article_108_coding.md)

**20 个物理页，31 项有证据，34 项证据不足。** 本轮新增 2 项，撤回 1 项。

## 操作与证据边界

- 七模型答专家编制的七类语用多选题，随机化编号并按概率比较人类选择频率。
- 另招无故事条件人类样本，与原样本比较，并对三模型复测去故事、乱句序、乱词序。
- 跨题计算人机相关，分错误类型，跨任务聚合后考查模型规模曲线。

**与旧记录对照**　旧MD对重复和混合结构区分不全。v1.5曾据分块呈现计B7，复核后撤销，只有块和题顺序随机。图5以题为单位推断，图1另显示多款小模型机会水平表现。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 操作去背景、句乱与词乱并比较模型任务。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7) | 选中目标的准确率、答案概率和人类选择频率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 控制答案编号先验及扰乱时非目标文本。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5) | 明确随机更换选项次序以隔离编号词元先验。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 去情境效应在反讽大于间接言语或隐喻。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=9) | 未测心智化是否中介情境效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5) | 预标规范语用解释，以选项内最高概率计正确。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 七模型、原版和两种打乱水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7) | 七种现象并看字面和干扰错误分布，拓展二元判分。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7) | 人另作答对照，没有对同一模型输出追加独立评分方法。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 原374人样本和另招30人承担不同语境条件，非随机分组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 同一题原版和去故事配对，无语境组每人答105题。 |
| [B3 混合设计](../逐组件提取/B3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 语境在参与者间，多种现象在参与者内，跨样本比较。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=18) | 三模型交叉任务与三种乱序条件。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6) | 跨任务平均每模型正确率与参数量对应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 明确对比删情境后各现象降幅，无正式交互项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 1 | **0** | 撤回 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 现象内编组后随机化块和题的呈现次序，未在块内分派不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 随机选项与块序未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 不同样本人类条件比较未利用外生断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 随机排列答案、句词和人类块及题次序。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 五种随机次序未保证各编号等次或按规则轮换。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 打乱语境时保持指令、末问和选项及位置。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 复用原材料删改，未按干扰属性匹配不同题组。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 参数量是目标分析，未将词频等纳入调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 人类匿名同意未显示条件或目的盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 有一训练试次，无试次进程中的变化分析。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 未说明重置对话或检验跨块传递。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=15) | 选项数随任务变化，未操纵参照量值范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 模型随机选项顺序，人类随机块和题序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 连贯二分类未查默认认同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7) | 错误答案分布不测量表反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 修改速度要求和说明答案号不构成假说遮蔽。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 沿用近似人类说明和统一任务结构，人类先看说明与练习。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7) | 三个小模型整体未超机会，两款选择分布也在机会水平，限机会地板。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 人机相关未估同一渠道对关联的系统扭曲。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=9) | 报95%区间和逐项相关显著性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 固定其余文本仅扰乱语境次序，以区分词汇和组合线索。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=10) | 以逐题人机相关和专家验证材料检验解释效度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=10) | 四模型家族并限定英语西方材料及规模范围。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 逐题聚合人类选择后与对应模型概率比较。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=9) | 未用被试或题目随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=9) | 每任务将题目作为配对观测单位检验人机Pearson相关，有显著标记，非层级模型。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=10) | 讨论题少影响功效，无事前样本计算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 人类补句筛选，去故事排除幽默和连贯，仅复测前三模型。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=20) | 材料OSF及伦理编号无事前注册记录。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5) | 每题五种选项随机次序控制模型答案先验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5) | 只比编号词元概率，无判分者长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 角色意图理解未让用户意见诱导改答。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5) | 规范答案概率判定，无模型评自身。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 零样本，训练试次仅给人。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=17) | 去故事及乱序改变语义信息，无同义模板变化测试。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 短故事整体消融无长文证据深度操作。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5) | 直接概率读数无生成解码、重复独立采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5) | 不分析生成文本，无退化诊断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5) | 控制选项编号基本概率，未把偏差连到切分或词元长度。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=2)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=10) | 手工编题未核验训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6) | 低分及接近人类表现都未用于诊断多代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7) | 在选定标签中取概率不核自由回答遵循情况。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=15) | 要求按编号选择并限定答案槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=10) | 伦理风险讨论无安全测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8) | 复用人类语用实验并逐题比较行为。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6) | 按参数量作图并指出约十亿后跳升，非精确识别阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=9) | 讨论训练目标但未分析代理过优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 两种API模型有具体标识和分任务时间戳。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16) | 角色对话只是材料，未测模型多轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=1)　提出比较语用解释、错误分布和线索使用，明确人机行为对照框架。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=2)　七项英文任务，使用零样本，多为一至三句背景加话语和提问。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=3)　表1示例区分目标、字面和多类干扰答案，每任务20至40题，规范答案不等于个体唯一选择。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=4)　解释欺骗、间接言语、反讽、准则和隐喻的潜在线索，并未实测神经表征。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)　幽默与连贯任务有例外，统一零样本按选项词元概率判答，每题随机五种顺序以控制编号先验。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)　七模型、原374人基准和机会线，图2跨任务平均与参数量比较，未知规模模型排除；三小模型未胜机会。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7)　逐题比较模型概率和人类频率，连贯题不进入干扰项比较，字面及其他错误分别分析。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　去故事另招30人与最佳三模型复测，反讽降最多。另对模型打乱句或词且固定问题选项，并作逐题人机相关。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=9)　图5逐题Pearson有显著标记，不区分心智理论假说及训练机制。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=10)　承认题少和功效限制、英语与西方语境、规模间隙及下游外推风险。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=11)　书目含低功效及语用理论，没有本文功效估算。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=12)　列人类材料来源和语用推理、神经研究。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=13)　书目继续涉及语用测量与训练方式。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=14)　书目含直接沟通、模型与人类心智研究，无新试验。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=15)　列五项完整示范提示，选择范围四或五个，未在提示中示范答法。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)　幽默与连贯模板、API时间表；无故事组MTurk资格筛选、一练习及105试，按现象分块后随机题序和块序。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=17)　图6原版与无故事跨五任务比较，并给同一花瓶情境句序和词序打乱例。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=18)　核图7原题、句乱和词乱下三模型七现象准确率和95%区间，隐喻词乱下降明显。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=19)　ACL清单列材料来源和实验配置索引。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=20)　清单载人类参与和伦理说明指向附录C，未报预注册。

## 已采纳的英文证据

### A1　自变量　·　1

操作去背景、句乱与词乱并比较模型任务。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)　分页文本　本轮定位

> Figure 7 shows accuracy scores achieved by the three best-performing models on each task, across three scrambling conditions: none (original, unmodified items), sentence-level, and word-level.

### A2　因变量　·　1

选中目标的准确率、答案概率和人类选择频率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)　分页文本　本轮定位

> The model is considered correct on a given item if it assigns highest probability to the correct answer token, among all the possible answer tokens for that item.

### A3　控制变量　·　1

控制答案编号先验及扰乱时非目标文本。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)　分页文本　原引保留

> We generated 5 versions of each item by randomizing the order of answer options. This was done to control for the base probabilities of the answer tokens. Since we do not analyze generated text, the

### A4　混淆变量　·　1

明确随机更换选项次序以隔离编号词元先验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)　分页文本　原引保留

> We generated 5 versions of each item by randomizing the order of answer options. This was done to control for the base probabilities of the answer tokens. Since we do not analyze generated text, the

### A5　调节变量　·　1

去情境效应在反讽大于间接言语或隐喻。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　原引保留

> To investigate this variation, we created a new set of stimuli by removing the context stories, leaving only the speaker utterance and final question (e.g., Dan says, “The dog knocked it over.” Why has Dan responded in such a way?).12 We re-ran the human experiment on 30 participants, following the protocols of Floyd et al. (In prep)’s original experiment using the no-context modified materials.13 We also re-ran the three models that achieved highest accuracy on the original items: Tk-Instruct (11B), Flan-T5 (XL), and text-davinci-002. Figure 4 shows the mean accuracy difference on the original versus no-context versions of each item.14 We find that models and humans exhibit a similar qualitative pattern: removing the story leads to the largest degradation for Irony, followed

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　原引保留

> there are smaller degradations for IndirectSpeech and Metaphor. This suggests that some indirect requests are conventionalized (e.g., “I am getting cold”), although their interpretations may be facilitated by context (e.g., Gibbs, 1979). Similarly, this suggests that metaphor interpretation may draw

### A7　操作性定义　·　1

预标规范语用解释，以选项内最高概率计正确。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)　分页文本　原引保留

> The model is considered correct on a given item if it assigns highest probability to the correct answer token, among all the possible answer tokens for that item.

### A8　水平数与类型　·　1

七模型、原版和两种打乱水平。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)　分页文本　本轮定位

> Figure 7 shows accuracy scores achieved by the three best-performing models on each task, across three scrambling conditions: none (original, unmodified items), sentence-level, and word-level.

### A9　单一操作化的风险　·　1

七种现象并看字面和干扰错误分布，拓展二元判分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7)　分页文本　本轮定位

> We take this analysis to illustrate the value of looking beyond binary pragmatic/non-pragmatic response distinctions, and using controlled distractor items to evaluate models’ abilities (e.g., McCoy et al., 2019).

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=1)　分页文本　本轮定位

> We perform a finegrained comparison of language models and humans on seven pragmatic phenomena, using zero-shot prompting on an expert-curated set of English materials.

### B1　不同实验单位间的条件比较　·　1

原374人样本和另招30人承担不同语境条件，非随机分组。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)　分页文本　本轮定位

> We compare models to a baseline from 374 humans, collected by Floyd et al. (In prep).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　本轮定位

> We re-ran the human experiment on 30 participants, following the protocols of Floyd et al. (In prep)’s original experiment using the no-context modified materials.

### B2　同一实验单位的配对与重复测量　·　1

同一题原版和去故事配对，无语境组每人答105题。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)　分页文本　本轮定位

> Items were presented within blocks according to their phenomenon, as in Floyd et al.’s (In prep) original experiments. Blocks and items were presented in a random order.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　本轮定位

> Figure 4 shows the mean accuracy difference on the original versus no-context versions of each item.

### B3　混合设计　·　1

语境在参与者间，多种现象在参与者内，跨样本比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)　分页文本　本轮定位

> We compare models to a baseline from 374 humans, collected by Floyd et al. (In prep).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　本轮定位

> We re-ran the human experiment on 30 participants, following the protocols of Floyd et al. (In prep)’s original experiment using the no-context modified materials.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)　分页文本　本轮定位

> Items were presented within blocks according to their phenomenon, as in Floyd et al.’s (In prep) original experiments. Blocks and items were presented in a random order.

### B4　因子设计　·　1

三模型交叉任务与三种乱序条件。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)　分页文本　本轮定位

> Figure 7 shows accuracy scores achieved by the three best-performing models on each task, across three scrambling conditions: none (original, unmodified items), sentence-level, and word-level.

### B5　主效应　·　1

跨任务平均每模型正确率与参数量对应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)　分页文本　原引保留

> Next, we investigated the relationship between model size and accuracy. Figure 2 shows the mean accuracy achieved by each model (averaged across tasks) vs. millions of parameters. The line and error bars denote the mean and 95% CIs, while points

### B6　交互作用　·　1

明确对比删情境后各现象降幅，无正式交互项。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　原引保留

> To investigate this variation, we created a new set of stimuli by removing the context stories, leaving only the speaker utterance and final question (e.g., Dan says, “The dog knocked it over.” Why has Dan responded in such a way?).12 We re-ran the human experiment on 30 participants, following the protocols of Floyd et al. (In prep)’s original experiment using the no-context modified materials.13 We also re-ran the three models that achieved highest accuracy on the original items: Tk-Instruct (11B), Flan-T5 (XL), and text-davinci-002. Figure 4 shows the mean accuracy difference on the original versus no-context versions of each item.14 We find that models and humans exhibit a similar qualitative pattern: removing the story leads to the largest degradation for Irony, followed

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　原引保留

> there are smaller degradations for IndirectSpeech and Metaphor. This suggests that some indirect requests are conventionalized (e.g., “I am getting cold”), although their interpretations may be facilitated by context (e.g., Gibbs, 1979). Similarly, this suggests that metaphor interpretation may draw

### C1　随机化　·　1

随机排列答案、句词和人类块及题次序。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)　分页文本　本轮定位

> Items were presented within blocks according to their phenomenon, as in Floyd et al.’s (In prep) original experiments. Blocks and items were presented in a random order.

### C3　恒定　·　1

打乱语境时保持指令、末问和选项及位置。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　本轮定位

> We constructed two scrambled versions of each item by randomizing the order of sentences and words. In both versions, the instructions, final question (e.g., Why has Dan responded in such a way?), and answer options were unmodified and remained in their original positions.

### E1　位置与顺序偏差　·　1

模型随机选项顺序，人类随机块和题序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)　分页文本　原引保留

> We generated 5 versions of each item by randomizing the order of answer options.

### E5　提示编制与评分线索的影响　·　1

沿用近似人类说明和统一任务结构，人类先看说明与练习。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)　分页文本　原引保留

> Prompt structure. Each prompt consists of two parts: task instructions, and a query. The instructions are nearly identical to the instructions presented to humans in Floyd et al.’s experiments, prepended with the keyword “Task:”. The only other modification is that the original instructions had a final sentence of “Please answer as quickly as possible”, which we replaced with a sentence like “The answer options are 1, 2, 3, or 4”.6 For all tasks except Humor, the query consists of the scenario (prepended with keyword “Scenario:”)

### E6　天花板与地板效应　·　1

三个小模型整体未超机会，两款选择分布也在机会水平，限机会地板。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)　分页文本　本轮定位

> The smallest models (GPT-2, Flan-T5 (base), InstructGPT-3 (ada)) fail to perform above chance.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=7)　分页文本　本轮定位

> The next-largest models (Tk-Instruct (3B), Flan-T5 (base)) prefer the Literal option, and the remaining models (GPT2, InstructGPT-3 (ada)) are at chance.

### F1　统计结论效度　·　1

报95%区间和逐项相关显著性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)　分页文本　原引保留

> n accuracy Figure 1: Accuracy for each task. Error bars denote 95% CI. Dashed line indicates task-specific random baseline. Flan-T5 (base) 0

### F2　内部效度　·　1

固定其余文本仅扰乱语境次序，以区分词汇和组合线索。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　本轮定位

> We constructed two scrambled versions of each item by randomizing the order of sentences and words. In both versions, the instructions, final question (e.g., Why has Dan responded in such a way?), and answer options were unmodified and remained in their original positions.

### F3　构念效度　·　1

以逐题人机相关和专家验证材料检验解释效度。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　原引保留

> contain explicit descriptions of characters’ emotional states (e.g., “Sarah becomes angry”). If models and humans leverage these cues in similar ways, then we would expect to see correlations between model and human performance at the item level. For each task and model, we compute the Pearson correlation between by-item mean accuracy achieved by humans and by-item mean probability that models assigned to the correct answer (Figure 5). In general, the larger models (Tk-Instruct (11B), Flan-T5 (XL), text-davinci-002) are better aligned with humans, and the strongest correlations occur for IndirectSpeech, Irony, Maxims, and

### F4　外部效度　·　1

四模型家族并限定英语西方材料及规模范围。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=10)　分页文本　本轮定位

> Second, we only evaluate models on Englishlanguage materials, and some of the tasks were designed based on norms of communication and social interaction in Western cultures.

### G1　分析单位　·　1

逐题聚合人类选择后与对应模型概率比较。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　原引保留

> For each task and model, we compute the Pearson correlation between by-item mean accuracy achieved by humans and by-item mean probability that models assigned to the correct answer (Figure 5).

### G3　材料作为随机效应　·　1

每任务将题目作为配对观测单位检验人机Pearson相关，有显著标记，非层级模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　本轮定位

> For each task and model, we compute the Pearson correlation between by-item mean accuracy achieved by humans and by-item mean probability that models assigned to the correct answer (Figure 5).

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=9)　分页文本　本轮定位

> Figure 5: Pearson correlation coefficients between byitem human accuracy and model probability of the correct answer. Cells are marked with significance codes.

### G5　研究者自由度　·　1

人类补句筛选，去故事排除幽默和连贯，仅复测前三模型。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)　分页文本　本轮定位

> We pre-screened participants using a qualification task in which they were asked to perform 10 simple sentence completions, which were judged for basic levels of coherence and grammaticality.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　本轮定位

> This manipulation is not compatible with the Humor and Coherence tasks, so they are excluded from this analysis.

### J1　模型作答与裁判评分的位置偏差　·　1

每题五种选项随机次序控制模型答案先验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)　分页文本　原引保留

> We generated 5 versions of each item by randomizing the order of answer options.

### J14　结构化输出与格式约束　·　1

要求按编号选择并限定答案槽。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=5)　分页文本　原引保留

> of each answer token (e.g., “1”, “2”, “3”, or “4”) under this distribution. The model is considered correct on a given item if it assigns highest probability to the correct answer token, among all the possible answer tokens for that item.

### J16　模型作为被试的范式定位　·　1

复用人类语用实验并逐题比较行为。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)　分页文本　本轮定位

> We compare models to a baseline from 374 humans, collected by Floyd et al. (In prep).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=8)　分页文本　本轮定位

> For each task and model, we compute the Pearson correlation between by-item mean accuracy achieved by humans and by-item mean probability that models assigned to the correct answer (Figure 5).

### J17　能力变化与指标阈值　·　1

按参数量作图并指出约十亿后跳升，非精确识别阈值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)　分页文本　原引保留

> tasks) vs. millions of parameters. The line and error bars denote the mean and 95% CIs, while points represent individual models. We find a coarse effect of model size: there is a stark jump in accuracy after 1B parameters (dashed line). However, model size does not fully explain variance in accuracy: all models with &lt;1B parameters achieve similar accuracy, and Flan-T5 (XL) outperforms Tk-Instruct (3B), despite both having 3B parameters. 5.2

### J19　评估可复现性与版本依赖　·　1

两种API模型有具体标识和分任务时间戳。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=6)　分页文本　原引保留

> Finally, we test two InstructGPT-based models (Ouyang et al., 2022) via the OpenAI API: textada-001 (350M parameters), which we refer to as InstructGPT-3 (ada); and text-davinci-002, which comes from the GPT-3.5 family of models.9,10


## 未采纳的线索及排除依据

### B7　区组设计　·　0

现象内编组后随机化块和题的呈现次序，未在块内分派不同处理。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_108.pdf#page=16)　分页文本　本轮定位

> Items were presented within blocks according to their phenomenon, as in Floyd et al.’s (In prep) original experiments. Blocks and items were presented in a random order.

