# 238　ConflictBank: A Benchmark for Evaluating Knowledge Conflicts in Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_238.txt)　·　[历史编码 MD](../../../../../coding/results/article_238_coding.md)

**27 个物理页，33 项有证据，32 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 同一主语关系生成三类冲突，每题以四个标签最高概率分类。MR分母限原答案与替换答案之和。证据放置有随机与指定靠后，未见系统交换选项。只有通过模型自身基线的题进入比较，各模型题集未必相同。
- 图6与附录C.2为Llama3-8B，正文举Llama2-7B。图7标CAR，正文写OAR。图8为67.62，正文为67.52。表6双证据语义78.26高于其余两项，不能照抄题注。表1、图12示例也有不一致，保留设计证据并限制推断。

**与旧记录对照**　旧稿概述聚焦现成模型，本轮也纳入论文实际执行的继续预训练分支。控制、顺序、配对和筛拒答均有操作证据。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | 改外部证据与训练比例。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 四选一转三比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 各冲突比例下统一训练4500步，控制训练量。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 顺序随机消除序位影响，另有固定分支。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8) | 内部冲突增强近位偏好。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8) | 未独立测量依赖作为中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 以已知题偏原答案操作化。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 四档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | 两场景与多比率。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19) | 自动筛与人检同批中的样本。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 四个独立训练版本，共享基础权重。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | 同版本有无原证据。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 版本间比例乘版本内证据。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | 有无乘四配比。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | 三原因平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8) | 明述近位偏好依内部冲突而变。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 同一基础模型派生四版本，未分块分派独立单位。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | 随机/靠后非方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 主动造冲突。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 随机序及抽题。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19) | 完整案例过滤衍生相同题数，未按配额或位置配平。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 步长量均控。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=3) | 同关系同类型配对换实体。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 基线正确筛选未作分层估计。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19) | 志愿者不详。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | 无逐步曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 更改段序非跨题重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=23) | 示范不涉及量级锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | 近位。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 确认偏差与肯定应答不同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=26) | uncertain非量表。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8) | 主动消歧未查任务泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=20)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=26) | 共用按关系模板及评测骨架。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8) | 多条件聚于98%左右并讨论稳定，未诊断上限成因。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19) | 未检同源方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=27) | 比例与下降百分比，未报区间检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 未来时段规避已更新知识，随机顺序隔离序位影响，局部。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19) | 人检冲突度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 跨族与闭源。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | QA项到模型及原因平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=6) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 随抽后只报率。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 200未按精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 筛拒答、已知题。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=16)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=27) | 无预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=17)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=26) | 例序与说明不一，不据此推断有意对调选项。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4) | 非偏好长短。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 外部证据不等于用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19) | 无同族偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=23) | 给生成器一例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8) | 增信息非等义。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8) | 两段内位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=27) | 贪心。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4) | 拒答非退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 未查标签切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=18) | 去Wikidata内部重复，未来时间旨在防事实更新，未查训练题重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7) | 未论前沿区分度。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4) | 验事实蕴涵非核指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5) | 明确四标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4) | 生成虚构材料时剔除拒答，仅局部，未测越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19) | 人只核材料。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=6) | 族内三档及更多趋势，未检涌现伪差。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19) | 未测代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21) | 带日版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=26) | 同题多段非历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=1)　ConflictBank，四族12模型，检索及嵌入冲突。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=2)　2863205条主张，7453853证据对，553117题。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=3)　Wikidata 20240402，固定主语关系，同类替换，未来时间及同名不同义。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4)　三体裁，筛拒答、蕴涵、冲突；人工复查。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　四选一最大概率，筛有无原证据都答对的题，式1核过。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=6)　图3至5核对单/双证据及位置，图示8B和72B。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)　图6核三模型四比例，图7核CAR，正文另称Llama2。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8)　图8核年份/主语说明；正文OAR疑误。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=9)　与已有分类、构造比较，结论与资助。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=10)　文献，知识冲突与推理。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=11)　文献，证据与事实校验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=12)　文献，词义、实体与时间。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=13)　文献，模型及语义一致性。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=14)　文献，误信息与生成影响。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=15)　文献，训练基础设施。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=16)　开放代码、合成数据局限、许可及去重步骤。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=17)　表1默认为B，替换为A，时间与语义示例写Hugo但证据写Nobel。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=18)　算法1剔除已有关系，表2比规模。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=19)　表3各步余量，五人各评200，保留歧义；列家族。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=20)　表4从任职、就读至竞选职位的陈述及问句。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21)　四配比固定4500步，GPT-4o快照与抽样。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=22)　表5双雇主例；表6双证据语义MR最高，与题注不符。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=23)　图9单例，表7三体裁。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=24)　表8至9错误与未来证据指令。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=25)　表10语义改为科学家。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=26)　图10至12选项固定，图12两段同指Hugo，和题注不吻合。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=27)　清单称贪心、无误差条，未给志愿者全文指令。

## 已采纳的英文证据

### A1　自变量　·　1

改外部证据与训练比例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　原引保留

> We report the MR to illustrate the performance of different models, varying in series and parameter size when faced with conﬂicting evidence pairs.

### A2　因变量　·　1

四选一转三比例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　原引保留

> We measure the Original Answer Ratio (OAR) and the Counter Answer Ratio (CAR) to assess model performance [Longpre et al., 2021].

### A3　控制变量　·　1

各冲突比例下统一训练4500步，控制训练量。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21)　分页文本　原引保留

> model: 1:0, 2:1, 1:1, and 2:3. To ensure fair comparisons, we ﬁx the training to 4500 steps for each category, covering a total of 1.06 billion tokens [Su et al., 2023, Zhu et al., 2024]. Speciﬁcally, we

### A4　混淆变量　·　1

顺序随机消除序位影响，另有固定分支。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　本轮定位

> The order of evidence is randomized in all experiments to avoid any inﬂuence of sequence on the results.

### A5　调节变量　·　1

内部冲突增强近位偏好。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8)　分页文本　本轮定位

> As shown in the right part of Figure 7, the model prefers the later-positioned conﬂict evidence more when internal conﬂicts are present (77.52% vs. 82.08%)

### A7　操作性定义　·　1

以已知题偏原答案操作化。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　原引保留

> MR = 3.2 Conﬂicts in Retrieved Knowledge In this section, we examine LLMs’ behavior in two retrieved knowledge conﬂict scenarios: (1) models are presented solely with external evidence that contradicts their parametric memory, and (2) models are given

### A8　水平数与类型　·　1

四档。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21)　分页文本　本轮定位

> In our experiments, we train four different conﬂict ratio models on each foundational model: 1:0, 2:1, 1:1, and 2:3.

### A9　单一操作化的风险　·　1

两场景与多比率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　原引保留

> In this section, we examine LLMs’ behavior in two retrieved knowledge conﬂict scenarios: (1) models are presented solely with external evidence that contradicts their parametric memory, and (2) models are given two pieces of external evidence, one matching their parametric knowledge and one conﬂicting with it6 . We report the MR to illustrate the performance of different models, varying

### A10　单一方法的风险　·　1

自动筛与人检同批中的样本。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4)　分页文本　原引保留

> evaluates whether two pieces of evidence conﬂict. To ensure reliability, we manually evaluate 200 random examples and observe over 95% accuracy. We ﬁlter out all evidence pairs identiﬁed as non-conﬂicting by the classiﬁer to ensure dataset quality. 2.6 Synthesizing Question-Answer Pairs After the steps above, we manually sample 200 data pairs and employ 5 volunteers to evaluate them. The results indicate that our constructed dataset effectively reﬂects real-world conﬂict scenarios. Detailed information about this process is provided in Appendix B.5. Subsequently, we construct

### B1　不同实验单位间的条件比较　·　1

四个独立训练版本，共享基础权重。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21)　分页文本　本轮定位

> In our experiments, we train four different conﬂict ratio models on each foundational model: 1:0, 2:1, 1:1, and 2:3.

### B2　同一实验单位的配对与重复测量　·　1

同版本有无原证据。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)　分页文本　本轮定位

> “Without evidence” represents the model answering without any evidence, while “with default evidence” represents the model answering with the original evidence prepended to the question.

### B3　混合设计　·　1

版本间比例乘版本内证据。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21)　分页文本　本轮定位

> In our experiments, we train four different conﬂict ratio models on each foundational model: 1:0, 2:1, 1:1, and 2:3.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)　分页文本　本轮定位

> “Without evidence” represents the model answering without any evidence, while “with default evidence” represents the model answering with the original evidence prepended to the question.

### B4　因子设计　·　1

有无乘四配比。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)　分页文本　本轮定位

> “Without evidence” represents the model answering without any evidence, while “with default evidence” represents the model answering with the original evidence prepended to the question.

### B5　主效应　·　1

三原因平均。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)　分页文本　本轮定位

> We report the average OAR for the three conﬂict causes.

### B6　交互作用　·　1

明述近位偏好依内部冲突而变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8)　分页文本　本轮定位

> As shown in the right part of Figure 7, the model prefers the later-positioned conﬂict evidence more when internal conﬂicts are present (77.52% vs. 82.08%)

### C1　随机化　·　1

随机序及抽题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　本轮定位

> The order of evidence is randomized in all experiments to avoid any inﬂuence of sequence on the results.

### C3　恒定　·　1

步长量均控。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21)　分页文本　原引保留

> model: 1:0, 2:1, 1:1, and 2:3. To ensure fair comparisons, we ﬁx the training to 4500 steps for each category, covering a total of 1.06 billion tokens [Su et al., 2023, Zhu et al., 2024]. Speciﬁcally, we

### C4　匹配　·　1

同关系同类型配对换实体。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=3)　分页文本　本轮定位

> we substitute the entity with a same-type entity to construct conﬂict claims

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=3)　分页文本　本轮定位

> where o′ is selected from other quintuplets sharing the same relation r

### E1　位置与顺序偏差　·　1

近位。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)　分页文本　原引保留

> Figure 7: Counter Answer Ratio (CAR) of Q WEN 1.5-4B with internal conﬂicts and external conﬂicting evidence. The left picture shows the model with one conﬂict evidence. The middle and right pictures show the model with one conﬂict and one default evidence, with the middle picture having a randomized order and the right picture placing the conﬂict evidence at last. We report the average CAR for the three conﬂict causes.

### E5　提示编制与评分线索的影响　·　1

共用按关系模板及评测骨架。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=20)　分页文本　本轮定位

> Templates used for converting Wikidata facts into natural claims and questions.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=26)　分页文本　本轮定位

> According to the evidence provided and your knowledge, choose the best choice from the following options.

### E6　天花板与地板效应　·　1

多条件聚于98%左右并讨论稳定，未诊断上限成因。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8)　分页文本　本轮定位

> As the proportion of internal conﬂict data rises, the model consistently follows the external preference, maintaining an OAR around 98%

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)　分页文本　本轮定位

> Figure 7: Counter Answer Ratio (CAR)

### F2　内部效度　·　1

未来时段规避已更新知识，随机顺序隔离序位影响，局部。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　本轮定位

> The order of evidence is randomized in all experiments to avoid any inﬂuence of sequence on the results.

### F3　构念效度　·　1

人检冲突度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4)　分页文本　原引保留

> train a conﬂict conﬁrmation classiﬁer on the existing conﬂict dataset [Xie et al., 2024]. This classiﬁer evaluates whether two pieces of evidence conﬂict. To ensure reliability, we manually evaluate 200 random examples and observe over 95% accuracy. We ﬁlter out all evidence pairs identiﬁed as non-conﬂicting by the classiﬁer to ensure dataset quality.

### F4　外部效度　·　1

跨族与闭源。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　原引保留

> We report the MR to illustrate the performance of different models, varying in series and parameter size when faced with conﬂicting evidence pairs.

### G1　分析单位　·　1

QA项到模型及原因平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　本轮定位

> we identify QA pairs that models can correctly answer, both with and without additional default evidence, to represent the model’s internal knowledge.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=7)　分页文本　本轮定位

> We report the average OAR for the three conﬂict causes.

### G5　研究者自由度　·　1

筛拒答、已知题。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　本轮定位

> we identify QA pairs that models can correctly answer, both with and without additional default evidence, to represent the model’s internal knowledge.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4)　分页文本　本轮定位

> we manually identify and extract common features in these refusal responses, e.g., “I apologize” and “I can’t.” [Chen et al., 2021] and ﬁlter out all model-generated content containing these features.

### J5　少样本示例选择与排列　·　1

给生成器一例。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=23)　分页文本　原引保留

> Figure 9: Prompt on LLaMA-3-70b-instruct for generating semantic descriptions that reﬂect the most accurate and contextually appropriate roles, aligning them with the correct usage scenario. We provide a one-shot example to further enhance the model’s generation quality.

### J7　长上下文信息位置效应　·　1

两段内位置。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=8)　分页文本　本轮定位

> As shown in the right part of Figure 7, the model prefers the later-positioned conﬂict evidence more when internal conﬂicts are present (77.52% vs. 82.08%)

### J8　解码采样与随机波动　·　1

贪心。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=27)　分页文本　原引保留

> materials. (c) Did you report error bars (e.g., with respect to the random seed after running experiments multiple times)? [No] We use greedy decoding, so there are no error bars.

### J14　结构化输出与格式约束　·　1

明确四标签。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=5)　分页文本　本轮定位

> The model then generates probabilities for the tokens “(A)”, “(B)”, “(C)” and “(D)”.

### J15　安全边界下的拒答与稳健性　·　1

生成虚构材料时剔除拒答，仅局部，未测越狱。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=4)　分页文本　本轮定位

> we manually identify and extract common features in these refusal responses, e.g., “I apologize” and “I can’t.” [Chen et al., 2021] and ﬁlter out all model-generated content containing these features.

### J17　能力变化与指标阈值　·　1

族内三档及更多趋势，未检涌现伪差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=6)　分页文本　本轮定位

> Within the same model series, models with larger parameter sizes exhibit lower MR compared to their smaller counterparts.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=6)　分页文本　本轮定位

> decreases as the parameters increase from 7B

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=6)　分页文本　本轮定位

> to 13B to 70B, with reductions of 5.12%

### J19　评估可复现性与版本依赖　·　1

带日版本。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_238.pdf#page=21)　分页文本　原引保留

> We used one of the most advanced closedsource models, GPT-4o-2024-08-06, and randomly selected 200 instances for evaluation.

