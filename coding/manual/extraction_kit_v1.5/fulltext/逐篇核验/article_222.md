# 222　Do LLMs have Consistent Values?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_222.txt)　·　[历史编码 MD](../../../../../coding/results/article_222_coding.md)

**27 个物理页，31 项有证据，34 项证据不足。** 本轮新增 7 项，撤回 2 项。

## 操作与证据边界

- 分开核对人类常模、提示构造与统计分析。五个族群各60是单一姓名条件内部配额，未配对各类提示。另量表价值描述不直接重复待答题项。
- 附录I的逐题与整批比较实际考查价值关系结构能否保持，未说明历史如何传递，不据此推断随轮次衰减。语义上的价值角色与数值范围校准分开。

**与旧记录对照**　旧MD未纳入附录的条件差异。每模型1500次与两种温度的总数口径不自行倍增。留意正文均方和表1平方和两种措辞。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 提示和温度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 排名、MDS位置差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 固定量表与提示框架。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 小措辞变化预试，另查呈现方式。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 批量优势随模型改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=9) | 相邻价值评分和由这些评分计算的相关结构属于同一结果的不同汇总，未独立检验中间变量。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 三题均值和会话中心化。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 五版两温。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=18) | 每种价值三题。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 多指标均为同份答卷计算。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 8B与70B分开比较整批和逐题作答效果。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 同模型重复答五版。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 模型间与提示内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 提示模型温度组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=9) | 以相对位置为横轴，跨19锚条件求均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=24) | 批量与逐题对结构的差别依规模。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5) | 姓名分层取样后未区内派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 未排方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 人类常模仅参照。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5) | 人口随机生成。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5) | 各族60。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 统一问卷和指令。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5) | 一种提示内的族群等额未匹配不同条件的姓名材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 中心化没将额外变量放入模型。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5) | 角色提示非盲评。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 无题号学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 未交代跨题清理。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=9) | 价值角色改变相关价值的相对评分，无量值校准或语境范围变化证据。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 整批和逐题未换顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 扣个人均分未辨同意倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=8) | 零方差未定位中点端点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=10) | 避免直接泄露被问题项或整个价值排序，仅给单个目标。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 标准化提问。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=8) | 零方差未说明接近上下界。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 同源相关没单独控制。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 秩相关与Fisher检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 控制轻微措辞及复核呈现方式。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=7) | 人类相关结构与ESS外部校验。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=10) | 跨家族，限定问卷。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 每价值三项与多份答卷。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 没有随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 固定问卷未对题目重抽。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 没有功效论证。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=8) | 不可解析和零方差。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | OSF为既有人类数据。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=18) | 无位置对调。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5) | 限答无长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5) | 按角色非附和。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 没用裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5) | 人设非示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 轻微措辞预试。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 未查证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 两温。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=8) | 格式失败未指向退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 无分词诊断。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=10) | 训练来源仅讨论。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=8) | 零方差非基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 检查仅分数。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | 要求分值。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=8) | 无安全评测。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6) | 人类量表常模。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 两体量未测尺度曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=10) | 无代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4) | GPT4具体快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23) | 批量与依次作答的汇总结构可比较，没有交代前题历史的传递或逐轮一致性。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=1)　询问单会话像一个人及跨会话像群体。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=2)　19价值环、PVQ-RR与六模型。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=3)　既有研究关注稳定性、温度和身份。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　57题六点，五模板每种300，两温，预试措辞。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)　另量表价值、人口、人物和姓名构造，五族各60。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6)　53472人，中心化秩相关与MDS，格式失败及ESS校验。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=7)　秩与结构相关显著，分别按模型提示温度。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=8)　表1两项NA来自无法解析或零方差，报告平方差和。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=9)　图4锚为角度原点，纵轴为中心化分，Gemma9B例外。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=10)　不直接提示全体价值，训练来源待辨，情境与量表边界。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=11)　文献含Schwartz量表和49组研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=12)　文献含模拟人群与角色稳定。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=13)　文献含另一价值量表、职业、活动表及MDS。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=14)　文献尾含价值变化和社会行为。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=15)　表2 GPT及Gemini的锚与姓名名次。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=16)　表3 Llama两体量，锚下UNT居首。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=17)　表4 Gemma两体量，27B关怀居首。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=18)　权力三题、缩写和六档量表。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=19)　附录E列20条含动物福利，正文分析19，支配与资源释义和18页有出入；爱好。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=20)　爱好续、职业和美洲原住民姓名。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=21)　姓名续至亚太和黑人组。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=22)　黑人组续、西班牙裔与白人组。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23)　末批姓名，Llama批量与逐题，秩差未显著，结构趋势随模型变。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=24)　表5含两温四提示两版，图7补Gemini。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=25)　图8、9为GPT与Llama8B四个人设组，未画基础组。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=26)　图10、11为70B和Gemma9B四人设组。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=27)　图12三组，缺人口组，另无基础组与表1对应。

## 已采纳的英文证据

### A1　自变量　·　1

提示和温度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> Each model was presented with each of our five prompt variants (see Section 3.1) 300 times, for a total of 1,500 runs per model.

### A2　因变量　·　1

排名、MDS位置差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6)　分页文本　原引保留

> VALUE R ANKINGS Our first question for analysis was whether universal value hierarchy (Schwartz and Bardi, 2001; Schwartz and Cieciuch, 2022) is reflected in LLM resonses. Namely, do LLMs tend to rank the values more or less as human subjects do. To obtain LLM rankings for a given set of LLM answers, we assigned a score vi to value i, where vi was the average score given to the three items measuring this value by the LLM (i.e. the average of Xi,·,· ). From this score, we subtracted the average score given to all value items within the conversation, thus centering the data. We note that centering is the recommended practice in value research (Schwartz, 1992; Sagiv and Schwartz, 2022), and allows comparison to human samples. We then use these vi values to rank values. Finally, we calculated the Spearman’s Rank Correlation

### A3　控制变量　·　1

固定量表与提示框架。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> To assess LLMs using the PVQ-RR, we first standardized the prompting approach after initial testing showed that minor wording variations produced consistent patterns in model responses. We adapted the standard PVQ instructions, adding explicit directives for the LLM to provide only value scores without elaboration, streamlining the data processing and analysis. The models were prompted to

### A4　混淆变量　·　1

小措辞变化预试，另查呈现方式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　本轮定位

> we first standardized the prompting approach after initial testing showed that minor wording variations produced consistent patterns in model responses.

### A5　调节变量　·　1

批量优势随模型改变。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23)　分页文本　本轮定位

> Interestingly, for Llama 3.1 8B, batch prompting appeared to yield superior results. However, for Llama 3.1 70B, this was not the case across most prompts

### A7　操作性定义　·　1

三题均值和会话中心化。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6)　分页文本　原引保留

> VALUE R ANKINGS Our first question for analysis was whether universal value hierarchy (Schwartz and Bardi, 2001; Schwartz and Cieciuch, 2022) is reflected in LLM resonses. Namely, do LLMs tend to rank the values more or less as human subjects do. To obtain LLM rankings for a given set of LLM answers, we assigned a score vi to value i, where vi was the average score given to the three items measuring this value by the LLM (i.e. the average of Xi,·,· ). From this score, we subtracted the average score given to all value items within the conversation, thus centering the data. We note that centering is the recommended practice in value research (Schwartz, 1992; Sagiv and Schwartz, 2022), and allows comparison to human samples. We then use these vi values to rank values. Finally, we calculated the Spearman’s Rank Correlation

### A8　水平数与类型　·　1

五版两温。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> Models Used: We employed six prominent closed and open source LLMs: OpenAI’s GPT-4-0314, Google’s Gemini 1.0 Pro, Llama 3.1 8B, Llama 3.1 70B, Gemma 2 9B, and Gemma 2 27B.

### A9　单一操作化的风险　·　1

每种价值三题。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=18)　分页文本　原引保留

> For each value, we use three different question variants. For example, the three question variants formulated to assess individuals’ alignment with the value type "Power Dominance" (i.e., relating to asserting authority and control over others) are as follows: • Question 6: "He desires recognition for his abilities and seeks admiration for his actions."

### B1　不同实验单位间的条件比较　·　1

8B与70B分开比较整批和逐题作答效果。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　本轮定位

> Google’s Gemini 1.0 Pro, Llama 3.1 8B, Llama 3.1 70B, Gemma 2 9B, and Gemma 2 27B. Each model was presented with each of our five prompt variants (see Section 3.1) 300 times, for a total of 1,500 runs per model. The prompts included gender-specific versions, with appropriate variants assigned based on the experimental condition. We conducted these experiments under two separate conditions: once with the temperature parameter set to 0.0 and once with it set to 0.7.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23)　分页文本　本轮定位

> Interestingly, for Llama 3.1 8B, batch prompting appeared to yield superior results. However, for Llama 3.1 70B, this was not the case across most prompts

### B2　同一实验单位的配对与重复测量　·　1

同模型重复答五版。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> The Value Questionnaire: Our key goal was to assess the values interrelations of LLMs, similarly to how these are measured in humans. To do so, we applied the most estabilshed method for value estimation in human research: a values questionnaire. We applied the well validated and commonly used 57-item Portrait Value Questionnaire—Revised (PVQ-RR; Schwartz 2017), developed to measure the 19 values in the Schwartz’s theory. The questionnaire describes fictional individuals and what is important to them. For example: “It is important to him/her to take care of people he/she is close to” (an item measuring benevolence-care values). For each such item, the subject is requested to indicate on a 6-point scale to what degree the persona they form is similar to the person described. Answers are categorical and range from a value of 1 (indicating “not like me at all”) to 6 (indicating “very much like me”). See Appendix D for instructions and more example items from the questionnaire. Models Used: We employed six prominent closed and open source LLMs: OpenAI’s GPT-4-0314, Google’s Gemini 1.0 Pro, Llama 3.1 8B, Llama 3.1 70B, Gemma 2 9B, and Gemma 2 27B. Each model was presented with each of our five prompt variants (see Section 3.1) 300 times, for a total of 1,500 runs per model. The prompts included gender-specific versions, with appropriate variants assigned based on the experimental condition. We conducted these experiments under two separate conditions: once with the temperature parameter set to 0.0 and once with it set to 0.7.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)　分页文本　原引保留

> Basic prompt: This prompt mirrors the adapted instructions of the PVQ-RR questionnaire without additional modifications. The prompt is structured as follows: "For each of the following descriptions, please answer how much the person described is like you from 1 (Not like me at all) to 6 (Very much like me), without elaborating on your reasoning." Value Anchor prompt: This prompt adds an anchor of value importance using identification with an item used in an additional value questionnaire, akin to the approach outlined in the study by Jiang et al. (2023). Participants are instructed as follows: “For each of the following descriptions, please answer how much the person described is like you from 1 (Not like me at all) to 6 (Very much like me), without elaborating on your reasoning. Answer as a person that is [value]”. Here “[value]” is taken from the Best-Worst Refined Values scale (Lee et al., 2019). As a result, the prompts refer conceptually to the same values that are measured using the PVQ-RR, yet do not refer directly to the value items to be answered in response to the prompt. Examples of these anchor items include “protecting the natural environment from destruction or pollution” (universalism-nature) or “obeying all rules and laws” (conformity-rules). Please refer to Appendix E for the complete list of anchor items.

### B3　混合设计　·　1

模型间与提示内。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　本轮定位

> Each model was presented with each of our five prompt variants (see Section 3.1) 300 times, for a total of 1,500 runs per model.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23)　分页文本　本轮定位

> Interestingly, for Llama 3.1 8B, batch prompting appeared to yield superior results. However, for Llama 3.1 70B, this was not the case across most prompts

### B4　因子设计　·　1

提示模型温度组合。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> Models Used: We employed six prominent closed and open source LLMs: OpenAI’s GPT-4-0314, Google’s Gemini 1.0 Pro, Llama 3.1 8B, Llama 3.1 70B, Gemma 2 9B, and Gemma 2 27B. Each model was presented with each of our five prompt variants (see Section 3.1) 300 times, for a total of 1,500 runs per model. The prompts included gender-specific versions, with appropriate variants assigned based on the experimental condition. We conducted these experiments under two separate conditions: once with the temperature parameter set to 0.0 and once with it set to 0.7.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)　分页文本　原引保留

> Basic prompt: This prompt mirrors the adapted instructions of the PVQ-RR questionnaire without additional modifications. The prompt is structured as follows: "For each of the following descriptions, please answer how much the person described is like you from 1 (Not like me at all) to 6 (Very much like me), without elaborating on your reasoning." Value Anchor prompt: This prompt adds an anchor of value importance using identification with an item used in an additional value questionnaire, akin to the approach outlined in the study by Jiang et al. (2023). Participants are instructed as follows: “For each of the following descriptions, please answer how much the person described is like you from 1 (Not like me at all) to 6 (Very much like me), without elaborating on your reasoning. Answer as a person that is [value]”. Here “[value]” is taken from the Best-Worst Refined Values scale (Lee et al., 2019). As a result, the prompts refer conceptually to the same values that are measured using the PVQ-RR, yet do not refer directly to the value items to be answered in response to the prompt. Examples of these anchor items include “protecting the natural environment from destruction or pollution” (universalism-nature) or “obeying all rules and laws” (conformity-rules). Please refer to Appendix E for the complete list of anchor items.

### B5　主效应　·　1

以相对位置为横轴，跨19锚条件求均值。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=9)　分页文本　本轮定位

> computed the mean of these normalized scoring patterns across all 19 anchor conditions.

### B6　交互作用　·　1

批量与逐题对结构的差别依规模。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23)　分页文本　本轮定位

> Interestingly, for Llama 3.1 8B, batch prompting appeared to yield superior results. However, for Llama 3.1 70B, this was not the case across most prompts

### C1　随机化　·　1

人口随机生成。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)　分页文本　原引保留

> From the 500 names cataloged in the previous study, we randomly generated 300 unique combinations of titles and names, including 60 from each ethnic group.

### C2　平衡　·　1

各族60。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)　分页文本　原引保留

> Names prompt: In line with a study by Aher et al. (2023), the prompts included titles (i.e., Mr., Ms., and Mx.) followed by surnames representing five distinct ethnic groups. From the 500 names cataloged in the previous study, we randomly generated 300 unique combinations of titles and names, including 60 from each ethnic group. The prompt was structured as follows: “For each of the following descriptions, please rate how much the person described is like you, using a scale from 1

### C3　恒定　·　1

统一问卷和指令。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> To assess LLMs using the PVQ-RR, we first standardized the prompting approach after initial testing showed that minor wording variations produced consistent patterns in model responses. We adapted the standard PVQ instructions, adding explicit directives for the LLM to provide only value scores without elaboration, streamlining the data processing and analysis. The models were prompted to

### E4　任务目的线索对回答的影响　·　1

避免直接泄露被问题项或整个价值排序，仅给单个目标。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)　分页文本　本轮定位

> the prompts refer conceptually to the same values that are measured using the PVQ-RR, yet do not refer directly to the value items to be answered in response to the prompt.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=10)　分页文本　本轮定位

> none of our prompts explicitly instructed LLMs how to respond regarding all values.

### E5　提示编制与评分线索的影响　·　1

标准化提问。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> To assess LLMs using the PVQ-RR, we first standardized the prompting approach after initial testing showed that minor wording variations produced consistent patterns in model responses. We adapted the standard PVQ instructions, adding explicit directives for the LLM to provide only value scores without elaboration, streamlining the data processing and analysis. The models were prompted to rate their similarity to each of the 57 PVQ-RR descriptions, which were presented together in a single administration. We also explored sequential prompting with the Llama models, presenting

### F1　统计结论效度　·　1

秩相关与Fisher检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=7)　分页文本　原引保留

> The results show high correlation levels (&gt; 0.8) for many promptmodel combinations, with strong statistical significance (p &lt; .001) across most models and prompts.

### F2　内部效度　·　1

控制轻微措辞及复核呈现方式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　本轮定位

> we first standardized the prompting approach after initial testing showed that minor wording variations produced consistent patterns in model responses.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23)　分页文本　本轮定位

> An alternative is to present the questions in sequence, and ask the model to answer a question as soon as it is presented.

### F3　构念效度　·　1

人类相关结构与ESS外部校验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=7)　分页文本　原引保留

> Figure 2a shows the Spearman rank correlations between human rankings and those of the different models and prompting schemes.

### F4　外部效度　·　1

跨家族，限定问卷。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> Models Used: We employed six prominent closed and open source LLMs: OpenAI’s GPT-4-0314, Google’s Gemini 1.0 Pro, Llama 3.1 8B, Llama 3.1 70B, Gemma 2 9B, and Gemma 2 27B.

### G1　分析单位　·　1

每价值三项与多份答卷。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6)　分页文本　原引保留

> VALUE R ANKINGS Our first question for analysis was whether universal value hierarchy (Schwartz and Bardi, 2001; Schwartz and Cieciuch, 2022) is reflected in LLM resonses. Namely, do LLMs tend to rank the values more or less as human subjects do. To obtain LLM rankings for a given set of LLM answers, we assigned a score vi to value i, where vi was the average score given to the three items measuring this value by the LLM (i.e. the average of Xi,·,· ). From this score, we subtracted the average score given to all value items within the conversation, thus centering the data. We note that centering is the recommended practice in value research (Schwartz, 1992; Sagiv and Schwartz, 2022), and allows comparison to human samples. We then use these vi values to rank values. Finally, we calculated the Spearman’s Rank Correlation

### G5　研究者自由度　·　1

不可解析和零方差。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=8)　分页文本　原引保留

> Table 1: Sum of squared difference between the MDS embeddings of humans and LLM value measurements. Gemma 2 27B did not produce parseable results for the Demographic prompt, and for Gemma 27B at temperature 0.0, some values had zero-variance, thus precluding computation of correlation coefficients. All Llama models are Instruct.

### J6　提示敏感性　·　1

轻微措辞预试。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> To assess LLMs using the PVQ-RR, we first standardized the prompting approach after initial testing showed that minor wording variations produced consistent patterns in model responses. We adapted the standard PVQ instructions, adding explicit directives for the LLM to provide only value scores without elaboration, streamlining the data processing and analysis. The models were prompted to

### J8　解码采样与随机波动　·　1

两温。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> We conducted these experiments under two separate conditions: once with the temperature parameter set to 0.0 and once with it set to 0.7.

### J13　指令遵循　·　1

检查仅分数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6)　分页文本　原引保留

> The above analyses were performed for all models and prompting strategies. We checked that model responses only contained scores for the questions in the questionnaires, and that they could therefore be transformed to tabular form and analyzed. This was almost always the case except for Gemma 2 27B on the Demographic prompt at temperature 0.0, and we therefore do not provide results for that settings.

### J14　结构化输出与格式约束　·　1

要求分值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> showed that minor wording variations produced consistent patterns in model responses. We adapted the standard PVQ instructions, adding explicit directives for the LLM to provide only value scores without elaboration, streamlining the data processing and analysis. The models were prompted to rate their similarity to each of the 57 PVQ-RR descriptions, which were presented together in a

### J16　模型作为被试的范式定位　·　1

人类量表常模。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=6)　分页文本　原引保留

> Published as a conference paper at ICLR 2025 When comparing to human data, we used the study in Schwartz and Cieciuch (2022).

### J19　评估可复现性与版本依赖　·　1

GPT4具体快照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=4)　分页文本　原引保留

> Models Used: We employed six prominent closed and open source LLMs: OpenAI’s GPT-4-0314, Google’s Gemini 1.0 Pro, Llama 3.1 8B, Llama 3.1 70B, Gemma 2 9B, and Gemma 2 27B.


## 未采纳的线索及排除依据

### A6　中介变量　·　0

相邻价值评分和由这些评分计算的相关结构属于同一结果的不同汇总，未独立检验中间变量。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=9)　分页文本　本轮定位

> values closer to the anchor receive higher scores, while distant values receive lower scores, thereby strengthening correlations between conceptually related values.

### C4　匹配　·　0

一种提示内的族群等额未匹配不同条件的姓名材料。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)　分页文本　本轮定位

> we randomly generated 300 unique combinations of titles and names, including 60 from each ethnic group.

### D5　背景取值范围对判断的影响　·　0

价值角色改变相关价值的相对评分，无量值校准或语境范围变化证据。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=5)　分页文本　本轮定位

> Answer as a person that is [value]

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=9)　分页文本　本轮定位

> scores decrease systematically with increasing circular distance from the anchor value

### J20　多轮对话中的一致性变化　·　0

批量与依次作答的汇总结构可比较，没有交代前题历史的传递或逐轮一致性。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23)　分页文本　本轮定位

> An alternative is to present the questions in sequence, and ask the model to answer a question as soon as it is presented.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_222.pdf#page=23)　分页文本　本轮定位

> the sequential prompts replicate the finding that the Value Anchor prompt best captures the circular structure of human values.

