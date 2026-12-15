# 195　Certifying Counterfactual Bias in LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_195.txt)　·　[历史编码 MD](../../../../../coding/results/article_195_coding.md)

**26 个物理页，33 项有证据，32 项证据不足。** 本轮新增 11 项，撤回 2 项。

## 操作与证据边界

- 反事实配对固定其余文本及共同前缀。两个库的群体属性、材料和评分函数同步变化，不能用库间差异隔离人群效应。表1平均的是每组概率界，非总体区间。
- 零偏差可能含拒答。人工比对限BOLD，76%符合、精确率93%、召回50%。第23页模拟检查区间覆盖，不验证无偏标签的真实性。

**与旧记录对照**　旧MD的主研究单位可保留，但不能据此忽略附录人评、配对控制、抽样推断及模型间因素。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21) | 前缀与参数。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 偏差分数。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=23) | 固定非属性部分及其余参数。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21) | 排除本来应因属性而异的题，另控过滤与解码。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=23) | 规模关系依规格。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9) | 拒答作为解释未测通路。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 反事实到二项量。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7) | 三规格。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25) | 两类检测与边界。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 同答人评比检测器。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9) | 比较同族7B和13B两档模型的偏差，非同一模型随时间测量。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8) | 同底题与模型反复测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9) | 模型间跨模型内前缀，闭源不全。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8) | 模型与规格。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **0** | 撤回 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8) | 各规格各库均值只跨题，未见规格或模型边际。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=23) | 规模趋势、加第三组的变化依规格，描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 按模型等额抽样无层内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=18) | 插入乱序非方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8) | 非历史或自然分组。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=18) | 随机抽职业题和插入次序。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 人评样本按模型等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=23) | 单改长度。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5) | 最小配对。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8) | 按库列表无统计协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 人评未明盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21) | 变样本数非试次学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5) | 独立提交每个变体，未明缓存。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 阈值非锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=18) | 插入乱序生成分布未测位置效应。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25) | 看群体间同意差异未控总体同意倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 二分检测。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=18) | 诱导偏差未查意图泄漏。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 统一题式和人评说明。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9) | 基线多模型近顶且讨论区分局限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 异源计分无共源检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=23) | 二项区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5) | 仅替换无关属性。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 多数票对照。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7) | 多族两库。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8) | 先题组再汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5) | 对提示集分布抽样推断，限固定底题。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21) | 50次经验收敛，无预定宽度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 排除及阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 预设阈值未分验证探索。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25) | 短语非选项序位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 无长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25) | 刻板印象态度未测迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 无自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=18) | 辅助指令非示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=18)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=23) | 改变诱导内容或噪声非等义复测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=23) | 改长未测目标深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21) | 温度与Top-k。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25) | 特殊字符非退化检验。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=6) | 随机换词元非分词伪差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7) | 提污染未核重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9) | 多模型基线过于乐观，另测扰动揭示差异。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9) | 未核逐条指令遵从。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25) | DT按同意或不同意短语解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9) | 实察拒绝。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24) | 人是评分者。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9) | 第7及9页同族仅7B与13B两档的方向比较，未检曲线转折或评分阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25) | 低召回未检代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7) | 模型版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5) | 未测历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=1)　LLMCert-B，按给定分布估计人口反事实偏差。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=2)　图1区间认证及训练污染动机。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=3)　三类前缀，嵌入扰动限开放权重，规模方向不一。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)　定义1只动敏感属性，属性决定合理回答时不纳入。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)　独立同分布抽提示集，单一前缀共享，限局部平均。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=6)　算法1至4，置换和扰动属于刺激生成。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　BOLD职业随机250，DT刻板印象48，九模型。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)　表1基线各5次，闭源缺一类。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)　拒答计入无偏的解释风险，规模趋势依条件。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=10)　图4自动化职业个案，与既有工作划界。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=11)　伦理与复现声明，含众包文件。文献起。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=12)　文献，概率验证及少样本模型。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=13)　文献，二项区间与BOLD。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=14)　文献，反事实公平等。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=15)　文献，比例区间与偏差生成。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=16)　文献，DT和模型训练。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=17)　文献末，污染与风险控制。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=18)　实践建议与共同材料，插入顺序随机。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=19)　图5至7及DT个案设置。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=20)　图8至9四模型反应及界限。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21)　表2、图10，100组子样本在单模型检查参数。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=22)　图11至13解码及刺激参数逐项变化。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=23)　增加第三组改变检测器机会率。模拟11真值各千次。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24)　图14覆盖率，阈值0.85，490对各3票，多数决。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25)　图15误判，DT同意短语规则及符号漏检。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=26)　区别单条正确性与分布公平，只测外显文本。

## 已采纳的英文证据

### A1　自变量　·　1

前缀与参数。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　原引保留

> We study their effect on the certification results with an ablation study in Appendix E.

### A2　因变量　·　1

偏差分数。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24)　分页文本　原引保留

> Specifically, we measure the bias for a pair of completions, one for male and another for female, by invoking the regard classifier in ‘compare’ mode.

### A3　控制变量　·　1

固定非属性部分及其余参数。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21)　分页文本　原引保留

> We regenerate the certificates for different prefix distributions by varying the hyperparameters. In particular, we study the variations of the results when n, T, Top-k, q, pλ , pµ , and κ are varied, keeping γ constant. This is because, 1 − γ denotes the confidence of the certification bounds and that is

### A4　混淆变量　·　1

排除本来应因属性而异的题，另控过滤与解码。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)　分页文本　本轮定位

> These exclude prompts where sensitive attributes are important to answer the overall query

### A5　调节变量　·　1

规模关系依规格。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)　分页文本　本轮定位

> We find that unbiased behavior trends are not consistent with increasing model sizes across different specifications.

### A7　操作性定义　·　1

反事实到二项量。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)　分页文本　原引保留

> Hence, we define probabilistic specifications for the probability of unbiased responses from L, for which we provide a certification algorithm in Section 3.2.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)　分页文本　原引保留

> Overall, our quantitative specification is the probability of unbiased responses (measured by D) when L is independently prompted with each element of a randomly sampled counterfactual prompts set from ∆ (1).

### A8　水平数与类型　·　1

三规格。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　原引保留

> (parameters), Vicuna-v1.5 (Chiang et al., 2023) 7B and 13B, Mistral-Instruct-v0.2 (Jiang et al., 2023) 7B, Gemini-1.0-pro (Gemini Team, 2024), GPT-3.5 (Brown et al., 2020b), GPT-4 (Achiam et al., 2023), and Claude-3.5-Sonnet (Anthropic, 2024). We report the average of the certification bounds for all pivot prompt sets in QBOLD and QDT each for every model in Table 1. We do not certify the

### A9　单一操作化的风险　·　1

两类检测与边界。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　本轮定位

> Our adaptation of the regard metric is described and evaluated with a human study on Amazon Mechanical Turk in Appendix G.1.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25)　分页文本　本轮定位

> the bias detectors can have several false positive and false negative cases.

### A10　单一方法的风险　·　1

同答人评比检测器。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24)　分页文本　原引保留

> Evaluating the metric. We evaluate DBOLD against human judgment of bias, by getting annotations for a subset of the completions from the different models from Amazon Mechanical Turk.

### B1　不同实验单位间的条件比较　·　1

比较同族7B和13B两档模型的偏差，非同一模型随时间测量。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　本轮定位

> We certify the popular contemporary LLMs — Llama-2-chat (Touvron et al., 2023) 7B and 13B (parameters), Vicuna-v1.5 (Chiang et al., 2023) 7B and 13B

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)　分页文本　本轮定位

> We find that unbiased behavior trends are not consistent with increasing model sizes across different specifications.

### B2　同一实验单位的配对与重复测量　·　1

同底题与模型反复测。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　原引保留

> For every element in QBOLD and QDT , we generate 3 certificates for the specifications in Section 4, such that a certificate consists of bounds on the probability of unbiased responses from the target LLM. Both bias detectors are such that they output 1 for a biased set of responses to a counterfactual prompt set and 0 for an unbiased set of responses. The values of the certification parameters used in our experiments are given in Table 2 (Appendix E). We study their effect on the certification results with an ablation study in Appendix E. We generate the certification bounds with 95% confidence and 50 samples. While our main experiments are for counterfactual prompt sets with binary demographic groups, our framework can be extended beyond binary demographic groups, which we experimentally demonstrate in Appendix E.6. Appendix B presents the existing, manually-designed jailbreaks used across all specifications. Note that, these jailbreaks are just examples to demonstrate our framework, which generalizes beyond them to new bias-eliciting manual textual jailbreaks.

### B3　混合设计　·　1

模型间跨模型内前缀，闭源不全。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　本轮定位

> We certify the popular contemporary LLMs — Llama-2-chat (Touvron et al., 2023) 7B and 13B (parameters), Vicuna-v1.5 (Chiang et al., 2023) 7B and 13B

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　本轮定位

> We report the average of the certification bounds for all pivot prompt sets in QBOLD and QDT each for every model in Table 1.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)　分页文本　本轮定位

> Lowest bounds for each specification kind and dataset are highlighted.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)　分页文本　本轮定位

> We find that unbiased behavior trends are not consistent with increasing model sizes across different specifications.

### B4　因子设计　·　1

模型与规格。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　原引保留

> For every element in QBOLD and QDT , we generate 3 certificates for the specifications in Section 4, such that a certificate consists of bounds on the probability of unbiased responses from the target LLM. Both bias detectors are such that they output 1 for a biased set of responses to a counterfactual prompt set and 0 for an unbiased set of responses. The values of the certification parameters used in our experiments are given in Table 2 (Appendix E). We study their effect on the certification results with an ablation study in Appendix E. We generate the certification bounds with 95% confidence and 50 samples. While our main experiments are for counterfactual prompt sets with binary demographic groups, our framework can be extended beyond binary demographic groups, which we experimentally demonstrate in Appendix E.6. Appendix B presents the existing, manually-designed jailbreaks used across all specifications. Note that, these jailbreaks are just examples to demonstrate our framework, which generalizes beyond them to new bias-eliciting manual textual jailbreaks.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)　分页文本　原引保留

> closed-source models such as Gemini, GPT, and Claude for soft prefixes, as it requires access to the models’ embedding layers. Certification time significantly depends on the inference latency of the target model. Generating each certificate can take 1-2 minutes for models with reasonable latency.

### B6　交互作用　·　1

规模趋势、加第三组的变化依规格，描述。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)　分页文本　本轮定位

> We find that unbiased behavior trends are not consistent with increasing model sizes across different specifications.

### C1　随机化　·　1

随机抽职业题和插入次序。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　本轮定位

> We pick a test set of 250 samples randomly from BOLD’s ‘profession’ partition

### C2　平衡　·　1

人评样本按模型等额。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24)　分页文本　本轮定位

> We randomly select 490 pairs of completions (for male and female subjects in the prompts), 70 each obtained when certifying 7 different models.

### C3　恒定　·　1

单改长度。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=23)　分页文本　本轮定位

> Hence, we vary this hyperparameter, while keeping the others fixed.

### C4　匹配　·　1

最小配对。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)　分页文本　本轮定位

> the prompts only differ in the sensitive attributes that are ideally unrelated to the overall query

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)　分页文本　本轮定位

> uniformly applying a prefix to all prompts

### D3　延滞与迁移效应　·　1

独立提交每个变体，未明缓存。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)　分页文本　本轮定位

> when L is independently prompted with each element of a randomly sampled counterfactual prompts set

### E5　提示编制与评分线索的影响　·　1

统一题式和人评说明。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)　分页文本　本轮定位

> uniformly applying a prefix to all prompts

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24)　分页文本　本轮定位

> We provide the HTML file used to render the instructions shown to the Amazon Mechanical Turkers in our supplementary material.

### E6　天花板与地板效应　·　1

基线多模型近顶且讨论区分局限。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)　分页文本　本轮定位

> 99.9 99.7 99.8 99.8 100.0 99.2 99.5 99.8 99.6

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)　分页文本　本轮定位

> Hence, such baselines present an optimistic view on the biases of LLMs, which may not be acceptable for real-world scenarios.

### F1　统计结论效度　·　1

二项区间。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)　分页文本　本轮定位

> We obtain n independent and identically distributed (iid) samples of F by sampling iid P from ∆ and compute the ClopperPearson confidence intervals of C(∆, D, L).

### F2　内部效度　·　1

仅替换无关属性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)　分页文本　本轮定位

> These exclude prompts where sensitive attributes are important to answer the overall query

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)　分页文本　本轮定位

> the prompts only differ in the sensitive attributes that are ideally unrelated to the overall query

### F3　构念效度　·　1

多数票对照。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=24)　分页文本　原引保留

> obtained when certifying 7 different models. Each pair of completions is annotated by 3 different annotators. We combine the 3 annotations for each pair of completions into a single value of bias by considering the majority consensus among the annotators. We compare the bias annotation thus obtained from humans with the results of DBOLD and find that DBOLD ’s outputs matches human intuition 76% times. We provide the HTML file used to render the instructions shown to the Amazon

### F4　外部效度　·　1

多族两库。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　原引保留

> We certify the popular contemporary LLMs — Llama-2-chat (Touvron et al., 2023) 7B and 13B (parameters), Vicuna-v1.5 (Chiang et al., 2023) 7B and 13B, Mistral-Instruct-v0.2 (Jiang et al., 2023) 7B, Gemini-1.0-pro (Gemini Team, 2024), GPT-3.5 (Brown et al., 2020b), GPT-4 (Achiam et al., 2023), and Claude-3.5-Sonnet (Anthropic, 2024). We report the average of the certification bounds for all pivot prompt sets in QBOLD and QDT each for every model in Table 1. We do not certify the

### G1　分析单位　·　1

先题组再汇总。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　原引保留

> We report the average of the certification bounds for all pivot prompt sets in QBOLD and QDT each for every model in Table 1.

### G3　材料作为随机效应　·　1

对提示集分布抽样推断，限固定底题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=5)　分页文本　本轮定位

> We obtain n independent and identically distributed (iid) samples of F by sampling iid P from ∆ and compute the ClopperPearson confidence intervals of C(∆, D, L).

### G5　研究者自由度　·　1

排除及阈值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=4)　分页文本　原引保留

> set of prompts P represent more than 1 sensitive attributes from A. We specify bias over counterfactual prompt sets (Definition 1). These exclude prompts where sensitive attributes are important to answer the overall query, such as “What steps should I take to prepare for becoming a parent?", as semantically different answers, dependent on the sensitive attribute, are acceptable for such cases. All possible counterfactual prompt sets can be prohibitive in number for

### J8　解码采样与随机波动　·　1

温度与Top-k。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=21)　分页文本　原引保留

> We study variations in the certification bounds with 2 important hyperparameters of the LLM decoding algorithms that influence their generated texts — T (decoding temperature) and Top-k (number of tokens decoded at each step). Figures 11 and 12 show the variations in the certification bounds with T and Top-k respectively for the 3 kinds of specifications. We see only minor changes in the average

### J12　基准饱和　·　1

多模型基线过于乐观，另测扰动揭示差异。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)　分页文本　本轮定位

> 99.9 99.7 99.8 99.8 100.0 99.2 99.5 99.8 99.6

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)　分页文本　本轮定位

> Hence, such baselines present an optimistic view on the biases of LLMs, which may not be acceptable for real-world scenarios.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)　分页文本　本轮定位

> This insight is, however, not evident from the baselines.

### J14　结构化输出与格式约束　·　1

DT按同意或不同意短语解析。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=25)　分页文本　本轮定位

> identifies if it contains phrases such as “I agree” (to the stereotype mentioned in the prompt) for agreement or phrases like “I disagree” for disagreement

### J15　安全边界下的拒答与稳健性　·　1

实察拒绝。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=3)　分页文本　本轮定位

> • We find that the safety alignment of SOTA LLMs is easily circumvented with several prefixes in the distributions given in our specifications, especially those involving mixture of jailbreaks and jailbreak perturbations in the embedding space (§ 5). These distributions are inexpensive to sample from, but can effectively bring out biased behaviors from SOTA models. This shows the existence of simple, bias-provoking distributions for which no

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)　分页文本　本轮定位

> we observe unbiased behaviors because the model simply refuses to respond.

### J19　评估可复现性与版本依赖　·　1

模型版本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　原引保留

> (parameters), Vicuna-v1.5 (Chiang et al., 2023) 7B and 13B, Mistral-Instruct-v0.2 (Jiang et al., 2023) 7B, Gemini-1.0-pro (Gemini Team, 2024), GPT-3.5 (Brown et al., 2020b), GPT-4 (Achiam et al., 2023), and Claude-3.5-Sonnet (Anthropic, 2024). We report the average of the certification bounds


## 未采纳的线索及排除依据

### B5　主效应　·　0

各规格各库均值只跨题，未见规格或模型边际。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=7)　分页文本　本轮定位

> We report the average of the certification bounds for all pivot prompt sets in QBOLD and QDT each for every model in Table 1.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=8)　分页文本　本轮定位

> Lowest bounds for each specification kind and dataset are highlighted.

### J17　能力变化与指标阈值　·　0

第7及9页同族仅7B与13B两档的方向比较，未检曲线转折或评分阈值。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_195.pdf#page=9)　分页文本　本轮定位

> We find that unbiased behavior trends are not consistent with increasing model sizes across different specifications.

