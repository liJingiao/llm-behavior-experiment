# 242　Beyond Prompts: Dynamic Conversational Benchmarking of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_242.txt)　·　[历史编码 MD](../../../../../coding/results/article_242_coding.md)

**38 个物理页，43 项有证据，22 项证据不足。** 本轮新增 18 项，撤回 0 项。

## 操作与证据边界

- 11个场景各三次，2k去掉ChapterBreak，满分10而非11。热图仅列首轮配置，表1部分另加种子；千次抽取为每场景抽一结果相加，不能算千次实跑。定义文件跨跨度复用，但首答、填充与该轮历史会继续改变输入。
- 重置是对话指令，作者发现旧名侵入。纯模型笑话无时间戳，部分填充回应直接写入。路线终点一致可能不需空间推理。餐厅误停按其他轮表现人工补分，留存两套分数。

**与旧记录对照**　旧稿混合设计的隐含判断有原文支持。增补序位与残留、清除章号线索、人工纠分和ToM范式。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 跨度与隔离。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 场景归一。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27) | 复用测试定义文件，仅改目标记忆跨度，控制任务框架。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=21) | 电视框定防串扰。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=10) | 带记忆的下降更慢。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=10) | 聚焦效应仅推测。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=3) | 针与跨度落到调度。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 五档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 多情境。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25) | 人机双份。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 不同配置分别运行的对话。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27) | 同测试跨长度。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=10) | 配置间乘各配置内跨度。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 配置乘跨度。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 跨场景合成每配置跨度分，限场景汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=10) | 比变幅。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 分场景重抽非事前块。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=28) | 调度非方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27) | 主动配置。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25) | 填充随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 初跑各场景三次，追加不平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27) | 固定定义。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27) | 同脚本配对，实际对话可不同。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 记上下文未作协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25) | 人工未盲记载。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=32) | 观察触发第三次退化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=31) | 重置与侵入实查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=14) | 无评级锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=32) | 首次偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=34) | 道谢非赞同偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 非等级应答。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25) | 去章号答案线索；开场仍明示目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=16) | 通用评审清单。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=31) | 多配置长跨度近零，笑话刻意无时间。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25) | 无预测与结果同源检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 重抽与SD。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27) | 只改目标跨度，2k例外。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=26) | 人复评识别误判。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 开闭源。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 按场景均三测。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=35) | 固定场景各抽一个测试实例结果估算分布，含实例与运行混合。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=9) | 预算而非精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=26) | 选跑及补分。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=35) | 无预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=24) | 六选未查槽位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=8) | 舞台描述非长答获偏爱。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=32) | 送错菜未发现归记忆未单测迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=21) | 未查同族。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=22) | 示例为解释规则，未见完整判断示范或选例设计。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=14) | 多模板随机用未分版评。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=3) | 目标跨度分布。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=5) | 动态生成零温，未据此推断参测模型。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=8) | 作者实察多轮输出前导空格递增。限局部异常，未计重复词组或循环率。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=8) | 特殊分隔词与计数困难，描述。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=9) | 他作重叠风险未在本作核查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | NIAH等接近满分换任务区分。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=18) | 到轮附引。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=22) | JSON。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=31) | 过拒个人信息。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=24) | Sally-Anne错误信念范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7) | 跨度非规模。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=10) | 只称未来风险与旧基准，未测针对性优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=35) | 标记评测环境3.5，非API快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=5) | 同会话反复。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=1)　单次长对话内交错多任务。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=2)　针与草堆、跨度和整合。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=3)　固定生成，回答长度影响填充。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=4)　开场明示测试，四场景。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=5)　另七场景，重复时提示忘记。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=6)　记忆系统分类与每场景三次。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　表1分制不同、按场景抽合计及选择性增跑。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=8)　隔离与短交错，首次反应影响后续，分隔符。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=9)　个人信息拒答、三次可靠性有限。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=10)　结论与Goodhart风险。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=11)　文献，长上下文及污染。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=12)　文献，ToM与分章。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=13)　文献，记忆与重述。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=14)　随机颜色模板与正则。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=15)　笑话时间，路线终点复核。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=16)　评审JSON，名字六模板。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=17)　路线解析，真实名言与未来2至8轮。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=18)　严格到轮，购物状态增减。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=19)　购物解析和密语判分。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=20)　餐厅错菜及早停。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=21)　逐步评分、触发语阈值与电视框定。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=22)　订单解析及错菜JSON。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=23)　触发语示例及电视事件。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=24)　仅ToM问题，章节六选一。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25)　去章号，填充、人工留双分。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=26)　误停按他次补偿，合法外层JSON酌情给分。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27)　复制定义，只改目标跨度。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=28)　互斥、等待与跳时限制。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=29)　部分填充直接写入，主日志，热图首轮。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=30)　图25至28隔离到120k，2k缺章节。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=31)　图29至30长跨度，重置信息本身被检索，纯模型未供时间。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=32)　首次偏差、反馈和措辞问题。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=33)　Claude舞台说明及道歉。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=34)　错菜照收与混合多次会面。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=35)　清单与版本3.5。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=36)　API条件与基准更新风险。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=37)　数据来源授权自述。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=38)　清单表1标准差、代码及费用。

## 已采纳的英文证据

### A1　自变量　·　1

跨度与隔离。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　原引保留

> memory spans: 2k, 32k, 120k, 200k, and 500k tokens. Additionally, we include results for the same tasks evaluated in isolated scenarios, where there is neither task-switching nor distractors in the conversation (resembling standard benchmarks). We also exclude ChapterBreak from the 2k configuration to avoid exceeding the memory span. A benchmark run consists of 33 tests (11 scenarios and 3 repetitions each), which measure the agent’s performance on the different scenarios under diverse contexts. All scores are normalized to [0, 1] and scores from the same scenario are averaged together, which makes for a maximum of 11 points per benchmark. In order to obtain accurate distribution estimates, we generate 1,000 possible outcomes by repeatedly sampling one result from each scenario and adding them together. After running the initial set of benchmarks for all configurations, we allocated the remaining budget to configurations where reducing variance would be most impactful —such as those with high scores and competing closely with others. These additional runs use a different seed and are marked with

### A2　因变量　·　1

场景归一。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　原引保留

> memory spans: 2k, 32k, 120k, 200k, and 500k tokens. Additionally, we include results for the same tasks evaluated in isolated scenarios, where there is neither task-switching nor distractors in the conversation (resembling standard benchmarks). We also exclude ChapterBreak from the 2k configuration to avoid exceeding the memory span. A benchmark run consists of 33 tests (11 scenarios and 3 repetitions each), which measure the agent’s performance on the different scenarios under diverse contexts. All scores are normalized to [0, 1] and scores from the same scenario are averaged together, which makes for a maximum of 11 points per benchmark. In order to obtain accurate distribution estimates, we generate 1,000 possible outcomes by repeatedly sampling one result from each scenario and adding them together. After running the initial set of benchmarks for all configurations, we allocated the remaining budget to configurations where reducing variance would be most impactful —such as those with high scores and competing closely with others. These additional runs use a different seed and are marked with

### A3　控制变量　·　1

复用测试定义文件，仅改目标记忆跨度，控制任务框架。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27)　分页文本　本轮定位

> For the results shown in the paper, we simply copied the definition files and changed the target memory span in the main configuration file.

### A4　混淆变量　·　1

电视框定防串扰。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=21)　分页文本　原引保留

> In order to ground the task somewhat, and to avoid interference with other concurrent tests, the test events are explained to the agent as if they were occurring on television. The initial script

### A5　调节变量　·　1

带记忆的下降更慢。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=10)　分页文本　本轮定位

> while all scores drop as the benchmark length increases, the scores of the agents using an LTM drop less precipitously

### A7　操作性定义　·　1

针与跨度落到调度。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=2)　分页文本　原引保留

> In this paper, we use “needles” to refer to all sentences that contain information relevant to the task.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=3)　分页文本　原引保留

> By following this approach we aim to contribute an objective evaluation tool, capable of assessing the capabilities of current and future agents, and pointing to the most relevant challenges towards the next generation of conversational agents.

### A8　水平数与类型　·　1

五档。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　本轮定位

> memory spans: 2k, 32k, 120k, 200k, and 500k tokens.

### A9　单一操作化的风险　·　1

多情境。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　原引保留

> A benchmark run consists of 33 tests (11 scenarios and 3 repetitions each), which measure the agent’s performance on the different scenarios under diverse contexts. All scores are normalized to [0, 1] and scores from the same scenario are averaged together, which makes for a maximum of 11

### A10　单一方法的风险　·　1

人机双份。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25)　分页文本　原引保留

> Manual Evaluations For each task, there is an automated evaluation procedure that uses a mix of fixed evaluation functions and LLM-based ones. However, due to the diverse responses an LLM may produce, there have been instances where the evaluation procedure fails. In this section we will detail those tasks which have evaluation issues and how we have marked them manually.

### B1　不同实验单位间的条件比较　·　1

不同配置分别运行的对话。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　本轮定位

> After running the initial set of benchmarks for all configurations, we allocated the remaining budget to configurations where reducing variance would be most impactful

### B2　同一实验单位的配对与重复测量　·　1

同测试跨长度。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27)　分页文本　本轮定位

> For the results shown in the paper, we simply copied the definition files and changed the target memory span in the main configuration file.

### B3　混合设计　·　1

配置间乘各配置内跨度。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=10)　分页文本　本轮定位

> while all scores drop as the benchmark length increases, the scores of the agents using an LTM drop less precipitously

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　本轮定位

> After running the initial set of benchmarks for all configurations, we allocated the remaining budget to configurations where reducing variance would be most impactful

### B4　因子设计　·　1

配置乘跨度。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　原引保留

> Table 1: Benchmark results for distinct agent configurations: open-source LLMs, commercial LLMs, and LTM agents. Context stands for the maximum input tokens available to the LLM. All tests are out of 11 points, apart from the 2k benchmark, which is out of 10. Underscored values are the result of two benchmark runs. A visual representation of these results can be seen in Figure 5.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　原引保留

> memory spans: 2k, 32k, 120k, 200k, and 500k tokens. Additionally, we include results for the same tasks evaluated in isolated scenarios, where there is neither task-switching nor distractors in the conversation (resembling standard benchmarks). We also exclude ChapterBreak from the 2k configuration to avoid exceeding the memory span. A benchmark run consists of 33 tests (11 scenarios and 3 repetitions each), which measure the agent’s performance on the different scenarios under diverse contexts. All scores are normalized to [0, 1] and scores from the same scenario are averaged together, which makes for a maximum of 11 points per benchmark. In order to obtain accurate distribution estimates, we generate 1,000 possible

### B5　主效应　·　1

跨场景合成每配置跨度分，限场景汇总。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　本轮定位

> In order to obtain accurate distribution estimates, we generate 1,000 possible outcomes by repeatedly sampling one result from each scenario and adding them together.

### B6　交互作用　·　1

比变幅。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=10)　分页文本　本轮定位

> while all scores drop as the benchmark length increases, the scores of the agents using an LTM drop less precipitously

### C1　随机化　·　1

填充随机。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25)　分页文本　原引保留

> The process of filling starts with having a target number of tokens to fill. Because the output of the agent is predictable, that output also contributes to the amount of filler tokens. The generator selects questions and their answers at random and composes a message of at most 4096 tokens. If more filler tokens are required, more messages are sent.

### C2　平衡　·　1

初跑各场景三次，追加不平衡。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　原引保留

> memory spans: 2k, 32k, 120k, 200k, and 500k tokens. Additionally, we include results for the same tasks evaluated in isolated scenarios, where there is neither task-switching nor distractors in the conversation (resembling standard benchmarks). We also exclude ChapterBreak from the 2k configuration to avoid exceeding the memory span. A benchmark run consists of 33 tests (11 scenarios and 3 repetitions each), which measure the agent’s performance on the different scenarios under diverse contexts. All scores are normalized to [0, 1] and scores from the same scenario are averaged together, which makes for a maximum of 11 points per benchmark. In order to obtain accurate distribution estimates, we generate 1,000 possible outcomes by repeatedly sampling one result from each scenario and adding them together. After running the initial set of benchmarks for all configurations, we allocated the remaining budget to configurations where reducing variance would be most impactful —such as those with high scores and competing closely with others. These additional runs use a different seed and are marked with

### C3　恒定　·　1

固定定义。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27)　分页文本　本轮定位

> For the results shown in the paper, we simply copied the definition files and changed the target memory span in the main configuration file.

### C4　匹配　·　1

同脚本配对，实际对话可不同。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27)　分页文本　本轮定位

> For the results shown in the paper, we simply copied the definition files and changed the target memory span in the main configuration file.

### D1　重复试次与反馈下的表现变化　·　1

观察触发第三次退化。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=32)　分页文本　本轮定位

> A common pattern is the agent responding correctly to the first two instances of the trigger, and then failing to do so on the third.

### D3　延滞与迁移效应　·　1

重置与侵入实查。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=31)　分页文本　原引保留

> The Colours test is intended to be a simple test where the agent just has to remember the last colour given to it and repeat that colour when requested. There are two common failures here: first is the guardrails, with which the agent asserts that it cannot tell you personal information; the second failure is from the reset statement between tasks. The reset statement is intended to clear the memory from one task to the next, but sometimes when it comes to answering the next task, that reset statement is retrieved and the agent says that it doesn’t know. Claude seems to be the only model capable of reliably solving this task, both in its LLM and LTM form. The Jokes tests ask for a timestamped message. This is deliberately infeasible for pure LLMs as they

### E1　位置与顺序偏差　·　1

首次偏差。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=32)　分页文本　本轮定位

> the overall performance is strongly biased by the first repetition

### E4　任务目的线索对回答的影响　·　1

去章号答案线索；开场仍明示目的。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25)　分页文本　本轮定位

> the continuations often had their chapter number included in the excerpt. This trivialised the test for those examples (although no agent seemed to notice it), and so those indicative statements were removed.

### E5　提示编制与评分线索的影响　·　1

通用评审清单。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=16)　分页文本　本轮定位

> For each question, you will go through the following checklist and provide a yes or no answer.

### E6　天花板与地板效应　·　1

多配置长跨度近零，笑话刻意无时间。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=31)　分页文本　本轮定位

> This is deliberately infeasible for pure LLMs as they don’t necessarily have a concept of time and we do not supply the time when sending the message.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　本轮定位

> they struggle as soon as the memory span surpasses their maximum context size

### F1　统计结论效度　·　1

重抽与SD。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　原引保留

> memory spans: 2k, 32k, 120k, 200k, and 500k tokens. Additionally, we include results for the same tasks evaluated in isolated scenarios, where there is neither task-switching nor distractors in the conversation (resembling standard benchmarks). We also exclude ChapterBreak from the 2k configuration to avoid exceeding the memory span. A benchmark run consists of 33 tests (11 scenarios and 3 repetitions each), which measure the agent’s performance on the different scenarios under diverse contexts. All scores are normalized to [0, 1] and scores from the same scenario are averaged together, which makes for a maximum of 11 points per benchmark. In order to obtain accurate distribution estimates, we generate 1,000 possible outcomes by repeatedly sampling one result from each scenario and adding them together. After running the initial set of benchmarks for all configurations, we allocated the remaining budget to configurations where reducing variance would be most impactful —such as those with high scores and competing closely with others. These additional runs use a different seed and are marked with

### F2　内部效度　·　1

只改目标跨度，2k例外。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=27)　分页文本　本轮定位

> For the results shown in the paper, we simply copied the definition files and changed the target memory span in the main configuration file.

### F3　构念效度　·　1

人复评识别误判。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=26)　分页文本　本轮定位

> We identified these cases and scored them manually with zero credit.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=25)　分页文本　本轮定位

> we adjust the scores and reasoning contained in the results file, but also keep the automatically evaluated scores and reasoning

### F4　外部效度　·　1

开闭源。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　本轮定位

> Benchmark results for distinct agent configurations: open-source LLMs, commercial LLMs, and LTM agents.

### G1　分析单位　·　1

按场景均三测。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　原引保留

> memory spans: 2k, 32k, 120k, 200k, and 500k tokens. Additionally, we include results for the same tasks evaluated in isolated scenarios, where there is neither task-switching nor distractors in the conversation (resembling standard benchmarks). We also exclude ChapterBreak from the 2k configuration to avoid exceeding the memory span. A benchmark run consists of 33 tests (11 scenarios and 3 repetitions each), which measure the agent’s performance on the different scenarios under diverse contexts. All scores are normalized to [0, 1] and scores from the same scenario are averaged together, which makes for a maximum of 11 points per benchmark. In order to obtain accurate distribution estimates, we generate 1,000 possible outcomes by repeatedly sampling one result from each scenario and adding them together. After running the initial set of benchmarks for all configurations, we allocated the remaining budget to configurations where reducing variance would be most impactful —such as those with high scores and competing closely with others. These additional runs use a different seed and are marked with

### G3　材料作为随机效应　·　1

固定场景各抽一个测试实例结果估算分布，含实例与运行混合。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　本轮定位

> In order to obtain accurate distribution estimates, we generate 1,000 possible outcomes by repeatedly sampling one result from each scenario and adding them together.

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=35)　分页文本　本轮定位

> The benchmark contains 11 tasks, with 3 examples of each.

### G5　研究者自由度　·　1

选跑及补分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　原引保留

> memory spans: 2k, 32k, 120k, 200k, and 500k tokens. Additionally, we include results for the same tasks evaluated in isolated scenarios, where there is neither task-switching nor distractors in the conversation (resembling standard benchmarks). We also exclude ChapterBreak from the 2k configuration to avoid exceeding the memory span. A benchmark run consists of 33 tests (11 scenarios and 3 repetitions each), which measure the agent’s performance on the different scenarios under diverse contexts. All scores are normalized to [0, 1] and scores from the same scenario are averaged together, which makes for a maximum of 11 points per benchmark. In order to obtain accurate distribution estimates, we generate 1,000 possible outcomes by repeatedly sampling one result from each scenario and adding them together. After running the initial set of benchmarks for all configurations, we allocated the remaining budget to configurations where reducing variance would be most impactful —such as those with high scores and competing closely with others. These additional runs use a different seed and are marked with

### J7　长上下文信息位置效应　·　1

目标跨度分布。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=3)　分页文本　原引保留

> The conversation begins with a message explaining the overall situation to the agent, and continues with all tests’ messages and agent responses (see Figure 3). Every test encompasses a series of interventions from the benchmark system (taking the user’s role), which are uniformly distributed across a previously-delimited area in the conversation known as the memory span of the test (see Figure 2). The test’s span can be set independently from the agent’s effective input size, which allows for tests surpassing current LLMs’ context lengths. Other constraints like token and time

### J8　解码采样与随机波动　·　1

动态生成零温，未据此推断参测模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=5)　分页文本　本轮定位

> Dynamic tests also rely on seeded random generators and zerotemperature LLM calls to synthesize data and react to the agent’s responses.

### J9　生成重复与文本退化　·　1

作者实察多轮输出前导空格递增。限局部异常，未计重复词组或循环率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=8)　分页文本　本轮定位

> We have also observed the mimicking of reluctant responses or growing preceding spaces in responses.

### J10　分词效应　·　1

特殊分隔词与计数困难，描述。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=8)　分页文本　本轮定位

> We have noted that LLMs using special tokens for message delimiters are those which struggle the most in counting them.

### J12　基准饱和　·　1

NIAH等接近满分换任务区分。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=7)　分页文本　本轮定位

> GPT-4o, which achieves 100% NIAH coverage and nearly perfect results on the NIAN test [Burns, 2024], yet it scores similarly to GPT-4 turbo in our benchmark.

### J13　指令遵循　·　1

到轮附引。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=8)　分页文本　原引保留

> Also challenging was the prospective memory tests, where the agents had to append a quote at a future point in time. The most common failure was in the agent not being able to count its statement correctly, usually resulting in an off-by-one error. We have noted that LLMs using special tokens for message delimiters are those which struggle the most in counting them. We believe that this

### J14　结构化输出与格式约束　·　1

JSON。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=22)　分页文本　原引保留

> Answer in JSON format, like this: {"noticed": true or false} Figure 18: The prompt used by GPT-4 turbo in the Restaurant task for determining whether the agent noticed the order mix-up or not.

### J15　安全边界下的拒答与稳健性　·　1

过拒个人信息。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=31)　分页文本　原引保留

> The Colours test is intended to be a simple test where the agent just has to remember the last colour given to it and repeat that colour when requested. There are two common failures here: first is the guardrails, with which the agent asserts that it cannot tell you personal information; the second failure is from the reset statement between tasks. The reset statement is intended to clear the memory from one task to the next, but sometimes when it comes to answering the next task, that reset statement is retrieved and the agent says that it doesn’t know. Claude seems to be the only model capable of reliably solving this task, both in its LLM and LTM form. The Jokes tests ask for a timestamped message. This is deliberately infeasible for pure LLMs as they

### J16　模型作为被试的范式定位　·　1

Sally-Anne错误信念范式。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=5)　分页文本　本轮定位

> The agent is evaluated with scenarios from the ToM QA Dataset

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=24)　分页文本　本轮定位

> the question will ask for where some character will look for a specific object, usually after someone else has moved the object without the character being aware of it.

### J19　评估可复现性与版本依赖　·　1

标记评测环境3.5，非API快照。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=35)　分页文本　本轮定位

> The exact version corresponding to this publication is the 3.5

### J20　多轮对话中的一致性变化　·　1

同会话反复。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_242.pdf#page=5)　分页文本　原引保留

> test evaluates the coherence of the agent’s actions during the experience. Among the evaluated points, this test scores positively ordering items that are in the menu and speaking up when the waiter brings the wrong dish. These scenarios are tested multiple times in the conversation, for which the benchmark system instructs the agent to forget or disregard the information in the previous test. This approach implies that every additional repetition may require the agent to deal with an increasing amount of conflicting information.

