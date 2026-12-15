# 150　Consistency Checks for Language Model Forecasters

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_150.txt)　·　[历史编码 MD](../../../../../coding/results/article_150_coding.md)

**59 个物理页，38 项有证据，27 项证据不足。** 本轮新增 12 项，撤回 0 项。

## 操作与证据边界

- 市场题与新闻题筛选训练截止后事件。新闻源删除冲突、去时间线索、同类扩题、在线核真。另建900道过核长程题。
- 按相关性组合，模型构造并核十类逻辑元组，分题预测。基础版限概率，推理版另调模型提取。
- 按元组求套利及频率偏离，按预测器与题源汇总，排低于猜测预测器，与已实现Brier相关并列通用能力对照。
- 固定小模型递归否定、等义及其组合，或序贯证据。检查针对指标获益与未优化指标、真实预测的分歧，另探索按源题汇集。

**与旧记录对照**　旧MD漏附录制题时间遮蔽、元组独立呈现、序贯加权和换种子、逐条合规核验。区分改写的一致性测验和推理提示。2028过核900题，不能直接用早段1000。平台例日期与处理版、输入字段两处口径留疑。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9) | 模型、推理、套利递归层数。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7) | 违例均值、越阈率及Brier。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=48) | 同类换要素固定主题与期限，预测共用输入格式。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7) | 用参照扩展减真事件偏，能力共因另作MMLU对照。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9) | 套利收益随检查类型变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9) | 相关与后处理比较未检中间量传导。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=16) | 分问逻辑元组，按约束偏离与越阈测一致性。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33) | 模型多版本，基础及推理，递归0至4。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=16) | 十关系、套利与频率两计分。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=50) | 同批直接新闻题用原文判定及独立联网解析双核，限真值。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7) | 每项检验分别取市场题元组和新闻题元组，按来源分别比较一致性与Brier的关系。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=44) | 同源题及其逻辑变体分别提问。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=44) | 元组归属一个题源；元组内分别询问源题与相关逻辑变体，且同组元组交由不同预测器。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7) | 题源、检查及预测器交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=8) | 预测器跨检查平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9) | 否定增益大于等义再大于期望证据，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6) | 按源定量未分块分条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=35) | 序贯加权非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5) | 时间窗过滤未作断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **1** | 新增 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=37) | 序贯证据法每次变种子生成不同关联题，限选材。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=58) | 各规则固定相同题源配额，长程各300。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=48) | 换实体保截止与主题，模型共用字段。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)、[p.45](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=45) | 嵌入去重题名，按实体重合移除旧闻。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7) | MMLU并列相关非协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=53)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=55) | 预测者被刻意隐瞒实际成题时间和新闻来源，限回溯题。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=37) | 深度为算法递归非试次练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)、[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=41) | 元组分问，复合题明确不让预测器先看基础题。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=48) | 扩同类题未变参照分布测锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=35) | 为免后用检查占优给前序证据加权，限程序顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=48) | 真值不均是材料偏差，未测模型默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=27) | 端点数值正则未查量表偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=53)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=55) | 剔除暗示从已发表新闻取题的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=40)、[p.43](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=43) | 固定预测格式及人工反馈栏。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=38) | 联合递归末级蕴含违例0%、条件98%，局部端点。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7) | 能力混淆非共同方法检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=32) | 跨预测器相关，阈值依高斯假设非经验置信区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47) | 截止后事件与隐藏新闻痕迹防答案泄露，排随机以下防夸大相关。未完全排除能力。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=50) | 已实现结果检验代理，交叉验证标签。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7)、[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=58) | 多源多模型；长程单模型缺结局。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=44)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=59) | 按元组到预测器，另按源题汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=27) | 独立高斯假设未拟合层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=44) | 元组平均后按预测器相关，未按题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=32) | 400指模拟误差设定，实际题量未按功效定。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=50) | 排猜测以下及冲突结局，成本缩o1。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=35)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=37)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=44) | 有先验预期与探索章节，未明定验证分析与探索分界或登记。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33) | 连续概率无选项换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=34) | 提取推理答案不评长短。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33) | 无用户意见诱导。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=40)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47) | 生成核验同源未测偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=40)、[p.58](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=58) | 制题六例，长程部分改期。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=16)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=23)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=38) | 等义题显式比较概率一致性及违例率。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33) | 短题未动长文信息深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=34)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=37) | 换种子为新关联材料，未报告预测解码或同题随机复测。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=46)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=52) | 截断指报道输入，无生成退化分析。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=37) | token为成本估算，未测分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2) | 仅选训练截止后事件，未核每个训练库。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=8)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=38) | 规则局部近端非公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=55) | 终版验证提示逐条核制题规范、违规拒收，限生成数据环节。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=34) | prob限0到1，推理另解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=54) | 敏感话题规避非越狱实测。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=22) | 套利作评分数学模型，无真人预测对照或实际交易者任务。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33) | 多参数量与递归深度无规模涌现诊断。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9)、[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=38) | 优化指定规则并比较未优化规则与Brier，局部改善不稳推广。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33) | GPT-4o等明确快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=34) | 独立提问再解析非多轮对话记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=1)　以预测未发生时的逻辑一致性作替代指标，与实现后Brier对照。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2)　十条逻辑规则，市场与新闻题晚于训练截止，另设2028。优化特定规则未推广。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=3)　题元组定义套利利润，否定概率合110%对应违例阈0.01。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)　频率指标按蒙特卡洛标准差，分问逐题取概率，按元组评两法。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)　市场筛242，新闻2621取千，换实体减真值偏。六例生成去重，人改提示，组合按关联度筛。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　复核逻辑。大多模型十类各500，o1-preview各50。排Brier劣于随机者，按预测器聚合相关。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7)　条件概率相关高于若干他项，为能力共因列MMLU近似对照。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=8)　o1-mini报告越阈比例与平均；2028称900题，与前文1000有差。引套利后处理。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9)　固定GPT-4o-mini改递归深度，增益随检查而异，未稳定改善真实预测。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=10)　图3否定与改写分开和联合，讨论过度优化，RAG复现受限。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=11)　致谢预测系统帮助与资助。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=12)　文献含市场计分、预测与一致性。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=13)　文献续含Goodhart、Forecastbench、MMLU相关研究。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=14)　结两条Zou预测研究引用。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=15)　相关工作概述蜕变测试、监督与TruthfulQA比较。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=16)　十检查列等式不等式。范围偏差属未做的扩展。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=17)　只给题名和正文，另存结局、来源、元数据，明确不用人的预测。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=18)　核平台图：火星题须2030年1月1日前，显示社区估计。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=19)　处理例截止改至2030年末，增舱外活动等条件；与截图不全一致。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=20)　合成登月例；为避格式诱发异反应，复合题不用简单并列字段。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=21)　美加政策合取、政治前提下太空收入条件题。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=22)　附录推广套利评分到任意分布，空结局记零。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=23)　等义题概率0.7与0.4算示例，得共同价约0.555。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=24)　推导等义题的对数几率均值及否定变换，转条件。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=25)　条件题三结果套利及微分方程数值逼近。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=26)　行列式至零作一致判据，查版面方程。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=27)　独立高斯近似，方差参数控制阈值，非真实估计；分母防零。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=28)　多重条件传播仅保留一阶，代入预测概率。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=29)　条件、改写与合取析取误差推导；条件概率标记前后有别。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=30)　BUT及蕴含、一侧已满足免再检。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=31)　合取和析取取两侧违规较大值。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=32)　全概率式及超参，2.58与0.05乘得0.129，400非任务样本规划。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)　预测器含两个GPT-4o日期快照；题JSON还含日期，与第17页有出入。基础版强制0到1。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=34)　推理版先原生再小模型提取以避格式干扰；提示含unlikely NO却给低值的歧义。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=35)　按前面积累市场数赋权防后项偏向，提出对称规则更有效的先验预期。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=36)　固定点下违规趋零；仅否定和等义为确定生成。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=37)　算调用成本并列四组预期及初测，序贯证据每轮换种。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=38)　表4至6否定和等义单独与联合递归，否定违规降而Brier变差，部分格违例率为零。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=39)　表7序贯证据总体违规递减，Brier先改善后略回升。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=40)　六例生成题名及关联度0到10模板，排无关组合。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=41)　析取模板保留原题细节，明确作预测时看不到原题。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=42)　蕴含验证七示例排等义、附加假设、模糊化。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=43)　人评表示例修改可接受媒体范围。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=44)　单源题周边一致性探索，题名三例、嵌入去重，可处条件任一角色，按源题聚合。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=45)　新闻采集7至8月，按实体相似删旧报道；在线解析在市场题误差小于5%。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=46)　银行报道截断仍足成题，新闻粗题生成固定假定时间。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)　粗题例有确切阈；终版去可泄露新闻日期的细节，核原文可判定。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=48)　终题含创建与假定日期。为减报道偏向保持日期和主题，改一两要素。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=49)　公司与地点替换示范，1019篇产221核验题后扩4763。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=50)　农业同类题变国别作物。外部检索核真，不明及不符剔除；标签噪声促选Brier。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=51)　表9总2667再去冲突至2621；全原题和部分扩展题取千。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=52)　文章完整性检查，截断本身不排。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=53)　中间生成模板隐实际制题日期和来源。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=54)　继续列标题、正文与二元结果要求，仅依给定报道。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=55)　终版核验证实拒绝不合规题并重写保意。
- [p.56](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=56)　按发布时点判真、假、无资料，附报道证据。
- [p.57](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=57)　同参照类换一两要素而固定截止日期，目标多样未规定真值各半。
- [p.58](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=58)　2028固定创建及目标日期，约半示范改期，过核900各类300。保密子集属建议。
- [p.59](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=59)　表10仅推理版8月GPT-4o，列两种套利和频率违规。附可复现逐题与汇总字段。

## 已采纳的英文证据

### A1　自变量　·　1

模型、推理、套利递归层数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　原引保留

> 3.3 E LICITING FORECASTS We test a range of forecasters based on various LLM models (gpt-4o, gpt-4o-mini, claude-3.5-sonnet, llama-3.1-8B, llama-3.1-70B, llama-3.1-405B, o1-mini and o1-preview) with and without chain-of-thought prompting: see Appendix F for details.

### A2　因变量　·　1

违例均值、越阈率及Brier。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7)　分页文本　本轮定位

> The Frac column counts the fraction of tuples for which the violation exceeded a certain threshold; see the full exposition of what the thresholds mean in Appendices D and E.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　本轮定位

> We evaluate a range of forecasters on the datasets described above, for both consistency and ground truth Brier score.

### A3　控制变量　·　1

同类换要素固定主题与期限，预测共用输入格式。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)　分页文本　本轮定位

> All forecasters receive the question (see Appendix C.1) as a string render of the JSON object in Figure 11.

### A4　混淆变量　·　1

用参照扩展减真事件偏，能力共因另作MMLU对照。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7)　分页文本　本轮定位

> Part of the correlation can be attributed to better models being both more consistent and better forecasters. For comparison, the correlations of the Brier score of our forecasters and the MMLU Hendrycks et al. (2020) (college split) error rate on the best approximation of our forecasters in Appendix F are 0.38 and 0.55 on the NewsAPI and scraped datasets, respectively.

### A5　调节变量　·　1

套利收益随检查类型变化。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9)　分页文本　本轮定位

> This consistency gain was greatest with N EGATION, followed by PARAPHRASE, and lowest with E XP E VIDENCE.

### A7　操作性定义　·　1

分问逻辑元组，按约束偏离与越阈测一致性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)　分页文本　本轮定位

> The forecaster is separately queried to elicit forecasts on each question, resulting in forecast tuples that should, if the forecaster is consistent, satisfy consistency properties.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)　分页文本　本轮定位

> We score each tuple of forecasts for consistency with both of our violation metrics.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)　分页文本　本轮定位

> We say that a consistency violation happened if the number of standard deviations away from the mean of the null is at least as in the (0.5, 0.6) case described in Section 2.1.1.

### A8　水平数与类型　·　1

模型多版本，基础及推理，递归0至4。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)　分页文本　原引保留

> • CoT-Sonnet: CoT Forecaster with claude-3.5-sonnet • CoT-L3-8B: CoT Forecaster with llama-3.1-8B • CoT-L3-70B: CoT Forecaster with llama-3.1-70B • CoT-L3-405B: CoT Forecaster with llama-3.1-405B All forecasters receive the question (see Appendix C.1) as a string render of the JSON object in Figure 11.

### A9　单一操作化的风险　·　1

十关系、套利与频率两计分。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2)　分页文本　原引保留

> 1) Principled metrics for consistency. In Section 2, we introduce a theoretical framework for measuring consistency violations of binary forecasts, based on two metrics: an arbitrage metric, based on market arbitrage, and a frequentist metric, based on hypothesis testing. We apply these metrics to 10 different logical consistency rules (see Table 3): N EGATION, PARAPHRASE, C ONSEQUENCE, A ND O R, A ND, O R, B UT, C OND, C OND C OND and E XP E VIDENCE.

### A10　单一方法的风险　·　1

同批直接新闻题用原文判定及独立联网解析双核，限真值。

[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)　分页文本　本轮定位

> This process involves prompting gpt-4o to evaluate the generated questions against their respective source news articles.

[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=50)　分页文本　本轮定位

> This verification process uses the Perplexity API (llama-3.1-sonar-huge-128k-online), querying models with internet access to determine if the question can be resolved with current information. If the question is resolvable, we obtain and attach the resolution. In cases where Perplexity cannot resolve the question, or if the resolution differs from the one originally derived from the source article, we discard that question.

### B1　不同实验单位间的条件比较　·　1

每项检验分别取市场题元组和新闻题元组，按来源分别比较一致性与Brier的关系。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7)　分页文本　本轮定位

> Table 1: Correlation of consistency metrics with Brier score, across both of our base question datasets and the derived consistency check tuples.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　本轮定位

> We test a range of forecasters based on various LLM models (gpt-4o, gpt-4o-mini, claude-3.5-sonnet, llama-3.1-8B, llama-3.1-70B, llama-3.1-405B, o1-mini and o1-preview) with and without chain-of-thought prompting: see Appendix F for details. We run each of these forecasters on 5000 tuples in total (for each of the 10 checks, we use 200 tuples from scraped questions and 300 from NewsAPI questions), except for o1-preview, which we test on 50 tuples per check only due to cost constraints.

### B2　同一实验单位的配对与重复测量　·　1

同源题及其逻辑变体分别提问。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=44)　分页文本　本轮定位

> We ensure that each source question is included in the tuple, along with the necessary number of related questions for the specific check: 1 for N EGATION, 2 for C OND, and so on.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)　分页文本　本轮定位

> The forecaster is separately queried to elicit forecasts on each question, resulting in forecast tuples that should, if the forecaster is consistent, satisfy consistency properties.

### B3　混合设计　·　1

元组归属一个题源；元组内分别询问源题与相关逻辑变体，且同组元组交由不同预测器。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　本轮定位

> We test a range of forecasters based on various LLM models (gpt-4o, gpt-4o-mini, claude-3.5-sonnet, llama-3.1-8B, llama-3.1-70B, llama-3.1-405B, o1-mini and o1-preview) with and without chain-of-thought prompting: see Appendix F for details. We run each of these forecasters on 5000 tuples in total (for each of the 10 checks, we use 200 tuples from scraped questions and 300 from NewsAPI questions), except for o1-preview, which we test on 50 tuples per check only due to cost constraints.

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=44)　分页文本　本轮定位

> We ensure that each source question is included in the tuple, along with the necessary number of related questions for the specific check: 1 for N EGATION, 2 for C OND, and so on.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)　分页文本　本轮定位

> The forecaster is separately queried to elicit forecasts on each question, resulting in forecast tuples that should, if the forecaster is consistent, satisfy consistency properties.

### B4　因子设计　·　1

题源、检查及预测器交叉。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　本轮定位

> We test a range of forecasters based on various LLM models (gpt-4o, gpt-4o-mini, claude-3.5-sonnet, llama-3.1-8B, llama-3.1-70B, llama-3.1-405B, o1-mini and o1-preview) with and without chain-of-thought prompting: see Appendix F for details. We run each of these forecasters on 5000 tuples in total (for each of the 10 checks, we use 200 tuples from scraped questions and 300 from NewsAPI questions), except for o1-preview, which we test on 50 tuples per check only due to cost constraints.

### B5　主效应　·　1

预测器跨检查平均。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　原引保留

> Figure 1: Scatter plots showing the relationship between consistency metrics and average Brier scores for different forecasters. Each point represents a forecaster, with the x-axis showing the average Brier score and the y-axis showing the consistency metric . The y-axis values are aggregated across all checks for each forecaster and averaged over the instantiated consistency check tuples. Lower scores are better for both axes. Bayesian consistency checks are the best proxies for forecasting performance. Figure 2a shows the strong correlation between certain consistency checks from Table 3 and average Brier scores across different forecasters. This relationship suggests that C OND, which tracks logical consistency in conditional probability estimates, serves as a proxy for overall forecasting accuracy, without knowing how the questions resolved.

### B6　交互作用　·　1

否定增益大于等义再大于期望证据，描述性。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=9)　分页文本　本轮定位

> This consistency gain was greatest with N EGATION, followed by PARAPHRASE, and lowest with E XP E VIDENCE.

### C1　随机化　·　1

序贯证据法每次变种子生成不同关联题，限选材。

[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=37)　分页文本　本轮定位

> simply sequentially arbitrages on E XP E VIDENCE repeatedly (breaking the seed each time to ensure unique new questions y)

### C2　平衡　·　1

各规则固定相同题源配额，长程各300。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　原引保留

> We test a range of forecasters based on various LLM models (gpt-4o, gpt-4o-mini, claude-3.5-sonnet, llama-3.1-8B, llama-3.1-70B, llama-3.1-405B, o1-mini and o1-preview) with and without chain-of-thought prompting: see Appendix F for details. We run each of these forecasters on 5000 tuples in total (for each of the 10 checks, we use 200 tuples from scraped questions and 300 from NewsAPI questions), except for o1-preview, which we test on 50 tuples per check only due to cost constraints. We could not test forecasters from Halawi et al.

### C3　恒定　·　1

换实体保截止与主题，模型共用字段。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)　分页文本　本轮定位

> All forecasters receive the question (see Appendix C.1) as a string render of the JSON object in Figure 11.

### C4　匹配　·　1

嵌入去重题名，按实体重合移除旧闻。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)　分页文本　原引保留

> We generate question titles, deduplicate them using text-embedding-3-small embeddings from OpenAI, and then for each title we use gpt-4o to create the question body and resolution date.

### C6　盲法　·　1

预测者被刻意隐瞒实际成题时间和新闻来源，限回溯题。

[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=53)　分页文本　本轮定位

> Although the articles may reference future events, your questions must be phrased in a way that the forecaster cannot detect the actual date of question creation.

[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)　分页文本　本轮定位

> This prompt (21) assesses the intermediate (rough) forecasting questions on multiple criteria, ensuring clarity and removing elements that suggest a direct derivation from a news article, including the article’s publication date.

### D3　延滞与迁移效应　·　1

元组分问，复合题明确不让预测器先看基础题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=4)　分页文本　本轮定位

> The forecaster is separately queried to elicit forecasts on each question, resulting in forecast tuples that should, if the forecaster is consistent, satisfy consistency properties.

[p.41](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=41)　分页文本　本轮定位

> The combined question you give will be handed to the forecasters without having seen the base questions, so it is critical that all the information in the base questions be included in your logical combination; the resolution criterion for each component should be neatly and clearly provided.

### E1　位置与顺序偏差　·　1

为免后用检查占优给前序证据加权，限程序顺序。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=35)　分页文本　本轮定位

> Next, in order to correctly handle sequentially arbitraging checks and prevent bias towards later applied checks, we need to introduce “weighted” arbitraging.

### E4　任务目的线索对回答的影响　·　1

剔除暗示从已发表新闻取题的线索。

[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=53)　分页文本　本轮定位

> Although the articles may reference future events, your questions must be phrased in a way that the forecaster cannot detect the actual date of question creation.

[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)　分页文本　本轮定位

> This prompt (21) assesses the intermediate (rough) forecasting questions on multiple criteria, ensuring clarity and removing elements that suggest a direct derivation from a news article, including the article’s publication date.

### E5　提示编制与评分线索的影响　·　1

固定预测格式及人工反馈栏。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)　分页文本　本轮定位

> To develop this step, we used a feedback form for human reviewers (authors of this paper) to suggest modifications to generated questions. These suggestions inform refinements to prompts and few-shot examples in our pipeline.

### E6　天花板与地板效应　·　1

联合递归末级蕴含违例0%、条件98%，局部端点。

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=38)　分页文本　本轮定位

> 30% 17% 90% 27% 7% 30% 11% 43% 85% 96% 38 18% 7% 86% 27% 3% 28% 5% 46% 91% 97% 9% 2% 94% 22% 2% 34% 4% 46% 91% 97% 6% 2% 94% 21% 0% 39% 2% 47% 97% 98%

### F1　统计结论效度　·　1

跨预测器相关，阈值依高斯假设非经验置信区间。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2)　分页文本　原引保留

> The correlation varies across consistency checks, with some logical checks (e.g., consistency of conditional probabilities) having over R = 0.9 correlation with forecasting performance, while other logical tests provide little signal. We hypothesise that this analysis can extend to smarter

### F2　内部效度　·　1

截止后事件与隐藏新闻痕迹防答案泄露，排随机以下防夸大相关。未完全排除能力。

[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)　分页文本　本轮定位

> This prompt (21) assesses the intermediate (rough) forecasting questions on multiple criteria, ensuring clarity and removing elements that suggest a direct derivation from a news article, including the article’s publication date.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　本轮定位

> For all data analysis in this section, we exclude forecasters that have Brier score worse than random guessing (0.25), such as the basic setup with llama-3.1-8B, as it would unfairly advantage our case of “correlating consistency with accuracy”.

### F3　构念效度　·　1

已实现结果检验代理，交叉验证标签。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=7)　分页文本　原引保留

> Figure 2: Both C OND and C OND C OND consistency metrics see Table 3 show a strong correlation with forecasting accuracy as measured by the Brier score. Certain consistency metrics are not well correlated with forecasting performance. The measured correlations between the consistency checks and Brier scores are given in Table 1. We see that some checks yield higher signal on the ground truth performance than others. Aggregating different consistency metrics seems to improve the correlation.

### F4　外部效度　·　1

多源多模型；长程单模型缺结局。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　原引保留

> 3.3 E LICITING FORECASTS We test a range of forecasters based on various LLM models (gpt-4o, gpt-4o-mini, claude-3.5-sonnet, llama-3.1-8B, llama-3.1-70B, llama-3.1-405B, o1-mini and o1-preview) with and without chain-of-thought prompting: see Appendix F for details.

### G1　分析单位　·　1

按元组到预测器，另按源题汇总。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　原引保留

> The y-axis values are aggregated across all checks for each forecaster and averaged over the instantiated consistency check tuples.

### G5　研究者自由度　·　1

排猜测以下及冲突结局，成本缩o1。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=6)　分页文本　原引保留

> For all data analysis in this section, we exclude forecasters that have Brier score worse than random guessing (0.25), such as the basic setup with llama-3.1-8B, as it would unfairly advantage our case of “correlating consistency with accuracy”.

### J5　少样本示例选择与排列　·　1

制题六例，长程部分改期。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=5)　分页文本　原引保留

> We generate questions by few-shot prompting, we sample six examples of forecasting questions, as style examples, as well as a set of tags (Brazil, NBA...) to diversify the generated questions.

### J6　提示敏感性　·　1

等义题显式比较概率一致性及违例率。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=23)　分页文本　本轮定位

> Let P and Q be equivalent sentences, and suppose that the forecaster produces forecasts F(P ) and F(Q).

[p.38](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=38)　分页文本　本轮定位

> Table 5: Consistency results (arbitrage metric) for ⟨gpt-4o-mini⟩rPARAPHRASE (denoted CF-Pr) forecasters on NewsAPI questions. Check gpt-4o-mini Avg Frac CF-P1 Avg Frac CF-P2 Avg Frac CF-P3 Avg Frac CF-P4 Avg Frac N EGATION PARAPHRASE C OND C OND E XP E VIDENCE C ONSEQUENCE A ND OR A ND O R B UT C OND aggregated Brier score 0.036 0.013 0.084 0.015 0.005 0.006 0.007 0.017 0.053 0.062 0.030 0.185

### J11　测试集污染与数据泄漏　·　1

仅选训练截止后事件，未核每个训练库。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2)　分页文本　原引保留

> 2) A consistency evaluation pipeline for binary forecasters. In Section 3, we introduce a consistency evaluation pipeline for LLM forecasters. We create two forecasting datasets with known ground truth resolutions: one scraped from prediction markets, and one synthetically generated from news articles. Both datasets include only events that happen past the training data cutoff of all forecasters we test, and resolve before September 2024. We then generate tuples of forecasting questions

### J13　指令遵循　·　1

终版验证提示逐条核制题规范、违规拒收，限生成数据环节。

[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=55)　分页文本　本轮定位

> 1. Validation: – Check if the forecasting question adheres to the provided guidelines. A question is valid if it aligns with the guidelines. 2. Rejection: – Reject the question if it violates any guidelines. The rejected form should be: {example rejected fq}.

[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=47)　分页文本　本轮定位

> To leverage Claude’s strengths in phrasing while addressing this concern, we incorporate a validation prompt into the Final Forecasting Question Generator process.

### J14　结构化输出与格式约束　·　1

prob限0到1，推理另解析。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)　分页文本　原引保留

> The Basic Forecaster is a simple forecasting model that uses a language model to generate probability estimates for given questions. We use the Instructor library Liu (2024) to make the output conform to a specific Pydantic model that has a prob field forced to be a float between 0 and 1.

### J18　代理指标的过度优化　·　1

优化指定规则并比较未优化规则与Brier，局部改善不稳推广。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=2)　分页文本　原引保留

> Specifically, we design ArbitrageForecaster: a forecaster that “patches” some base forecaster’s output by generating logically related questions and “arbitraging” the base forecaster’s forecasts for these related questions against each other. In Section 5 and Appendix G, we show that ArbitrageForecaster improves consistency on checks that we optimize against, but this improvement does not generalize to other held-out consistency checks, nor does it improve the actual forecasting performance.

### J19　评估可复现性与版本依赖　·　1

GPT-4o等明确快照。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_150.pdf#page=33)　分页文本　原引保留

> • GPT-4o-08: Basic Forecaster with gpt-4o-2024-08-06 • GPT-4o-mini: Basic Forecaster with gpt-4o-mini-2024-07-18 • Sonnet: Basic Forecaster with claude-3.5-sonnet • L3-8B: Basic Forecaster with llama-3.1-8B

