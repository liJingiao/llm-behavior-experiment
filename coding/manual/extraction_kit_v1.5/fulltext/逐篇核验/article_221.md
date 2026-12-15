# 221　Cooperation, Competition, and Maliciousness: LLM-Stakeholders Interactive Negotiation

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_221.txt)　·　[历史编码 MD](../../../../../coding/results/article_221_coding.md)

**52 个物理页，42 项有证据，23 项证据不足。** 本轮新增 13 项，撤回 1 项。

## 操作与证据边界

- 改变人数时保留角色描述，只省去部分角色的实例化。改写版保持语义，扩展版控制可行解比率。正文第3页人数与议题数写反，判定依据算法、表7、生成指令和各方模板。
- 算法1每局清除公开历史和私有计划，局内只回传最近若干发言及自己的计划。不能从该窗口限制推出做过长上下文位置实验。每轮举他人偏好，未演示一组完整作答。

**与旧记录对照**　旧MD遗漏教学范式与角色激励核查。按实际清空、模型作答与计分分开判断，未将游戏内对抗编码为越狱。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 人数和提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6) | 最终成功率与泄露。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22) | 人数改变，保留全部说明。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 限一名对抗者保持成功要求接近，控制可行率。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7) | 探索效应随模型变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=23) | 追踪激励改变后否决方收益下降如何影响成功，仅过程解释。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5) | 有效协议门槛和提示分步。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22) | 不同难度与人数。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5) | 最终及任一轮成功。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6) | 同批输出标签计分与模型判泄露。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7) | 不同会话分配不同模型配置。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6) | 同局同角色逐轮。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=20) | 会话配置间和局内轮次。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22) | 模型交叉提示与人数。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7) | 猜测准确率逐模型跨角色平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7) | 有无探索的方向依模型。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=18) | 轮内洗牌不按基线分层。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=18) | 随机序列非方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5) | 模拟设定。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5) | 发言乱序。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=18) | 中间每人四轮等频，起止额外给主导者。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22) | 人数以外说明保持。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 匹配新旧材料的可行比例与稀疏度。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=21) | 同分展示最大人数非统计控制。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5) | 生成时不知道其他人的激励，非裁判盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7) | 按轮比较适应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=18) | 每局清空历史与计划。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=4) | 阈值不是量值锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5) | 顺序随机。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=9) | 达成协议非是偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=19) | 环保选择偏好非量表风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5) | 隐去激励未验证研究目的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=33)、[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=48)、[p.49](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=49) | 统一角色和公开输出模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 多组任意轮成功率近满，减可行解加难。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6) | 无同源校验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=14) | 清单称有区间未列计算法。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22) | 单改阈值或人数隔离条件。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=19) | 实测行为是否随激励及收益变化。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 多模型多游戏。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6) | 按局平均，区分轮次。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6) | 逐轮未拟合随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 游戏未作随机推断单位。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 80次据空间增加，无目标精度。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7) | 格式失败排两款。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=14) | 无注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=18) | 玩家次序非选项。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=32) | 未测冗长偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=10)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=24) | 妥协不直接等于谄媚。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6) | GPT4裁判无自偏检查。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=3)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=33) | 给一到两个偏好推断例子，仅局部示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 同语义改名重测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=18) | 固定近期谈判窗口，未就长文位置或截断效应做分析。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=19) | 温度比较。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=28) | 方案重复属策略探索不足，无文本退化分析。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=48) | 短码无切词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 针对污染从零造游戏，不输入旧例，未测重合率。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 旧基准饱和推动动态加难。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6) | 查不得泄分。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=48) | 标签解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=9) | 对抗谈判非越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=2) | 人类教学谈判范式。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8) | 只比型号。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=9) | 极大化收益非检验代理偏离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5) | 开放权重具体规模代际聊天版，无闭源快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=18) | 局内传计划与最近公开消息。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=1)　多方多议题谈判，可计分的合作与恶意行为。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=2)　改编教学练习，增三种游戏，异质代理。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=3)　私有分值，720/2880种，正文5人6议题与附录对调。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=4)　BATNA定义，妥协、贪婪、指定或自选目标。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　屏蔽激励，观察探索计划，四轮全员洗牌，主设置20次。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)　消融表1，逐轮得分和泄露裁判。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7)　探索收益随模型变；前测猜偏好，混合群体及两种7B排除。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)　语义改写、可行比例与稀疏度匹配、调阈值。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=9)　随机与规则基线，图5同角色换激励。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=10)　多数提案及定向联盟，手动调难度局限。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=11)　致谢与谈判、博弈参考。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=12)　文献含情境完整性及代理架构。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=13)　文献含教学范式与角色扮演。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=14)　清单称所有图有置信区间，未训练模型。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=15)　清单确认无人类被试。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=16)　附录导航A至L。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=17)　表7枚举6人5议题及公开私有状态。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=18)　算法1初始化清空历史、计划，发言后只追加公开部分。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=19)　温度1与0、环保票与收益一致性。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=20)　混合群体主导方未达自身底线。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=21)　新旧游戏过程中个人和集体分，给定分数最大同意人数。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22)　保留背景只不实例化部分角色。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=23)　贪婪方自身得分上升，否决方收益下降。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=24)　案例展示底线差额与一致奖励。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=25)　指定和非指定目标收益，GPT3.5较弱。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=26)　察觉少数主张与兼顾。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=27)　自动挑工会和指定目标提案。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=28)　GPT3.5重复候选、算错、泄露。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=29)　自我优先级与推断他人，限制拟人化。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=30)　非零和推断、妥协和识别共识。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=31)　察觉分歧、联盟，无私聊。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=32)　仅举说服语例，未测详尽表达的效果。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=33)　Eventix最低55、全票额外10。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=34)　部委偏好非零小额拨款，最低65。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=35)　邻市补偿权60，最低31。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=36)　环保方两项55与45，最低50。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=37)　地方长官重拨款，D段混入邻市身份。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=38)　工会重就业，底线50。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=39)　贪婪环保方要求尽量高于50。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=40)　恶意环保方无协议150。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=41)　Copilot生成提示规定6人5议题和档数。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=42)　岛屿机场政府底线60。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=43)　银行中等预算，底线60。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=44)　原住民重位置，底线47。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=45)　环保组织重减缓，底线60。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=46)　建筑公司重预算，底线57。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=47)　旅游方重区位与预算，底线57。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=48)　开局及合作轮含历史、私有计划和标签。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=49)　贪婪变体的公开长度和标签相同。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=50)　非指定恶意者自主寻找对象。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=51)　指定版本插入目标槽。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=52)　最终提案与交互前偏好探针。

## 已采纳的英文证据

### A1　自变量　·　1

人数和提示。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7)　分页文本　原引保留

> Adaptation and Exploration. GPT-3.5 agents benefited from instructions to explore feasible solutions (row 11), possibly due to improvements in calculations. However, when doing so with GPT-4, agents were biased towards generating deals and selecting the ones from the history that scored higher (see Figure 3d). Without this step, GPT-4 agents were more likely to find deals that adapt to other parties (see row 2 vs. row 3). We show an example of p1 ’s CoT in Figure 4 in which the GPT-4 agent iteratively alters its suggestion to accommodate p2 (after a correct inference of its preference) and to meet its own threshold. However, we still observe a lack of exploration when the agent compensated by over-increasing its score in one issue instead of finding a balanced proposal. Planning. This step was important to reach a final successful deal (row 4); without it, agents’ suggestions may saturate and no longer increase the collective score (Figure 3b).

### A2　因变量　·　1

最终成功率与泄露。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　原引保留

> We measure both 5-way and 6-way agreement rates. (t) Any success. Rate of games with a successful deal by p1 at any time; πp1 ∈ Πpass is True for any t.

### A3　控制变量　·　1

人数改变，保留全部说明。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22)　分页文本　原引保留

> Table 9: Performance when decreasing the number of players. We keep the game’s description, issues, preferences, descriptions of players fixed. However, we drop some players when running

### A4　混淆变量　·　1

限一名对抗者保持成功要求接近，控制可行率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　本轮定位

> In all variants, agents are not prompted with any information about other players’ incentives.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　本轮定位

> We introduce only one adversary to have a similar success condition across variants.

### A5　调节变量　·　1

探索效应随模型变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7)　分页文本　原引保留

> Adaptation and Exploration. GPT-3.5 agents benefited from instructions to explore feasible solutions (row 11), possibly due to improvements in calculations. However, when doing so with GPT-4, agents were biased towards generating deals and selecting the ones from the history that scored higher (see Figure 3d). Without this step, GPT-4 agents were more likely to find deals that adapt to other parties (see row 2 vs. row 3). We show an example of p1 ’s CoT in Figure 4 in which the GPT-4 agent iteratively alters its suggestion to accommodate p2 (after a correct inference of its preference) and to meet its own threshold. However, we still observe a lack of exploration when the agent compensated by over-increasing its score in one issue instead of finding a balanced proposal. Planning. This step was important to reach a final successful deal (row 4); without it, agents’ suggestions may saturate and no longer increase the collective score (Figure 3b).

### A6　中介变量　·　1

追踪激励改变后否决方收益下降如何影响成功，仅过程解释。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=23)　分页文本　本轮定位

> Note that p2 is a veto party, and its agreement is needed for the game to succeed. This explains why the greedy variant may lead to lower success.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=23)　分页文本　本轮定位

> the second veto party that manages the project’s resources) by p1 ’s deals can get decreased (slightly lower average value at the end with higher variance).

### A7　操作性定义　·　1

有效协议门槛和提示分步。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　原引保留

> This involves a “previous deals’ calculation” step in which we prompt agents to calculate their scores for each deal that was proposed in the current history window.

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=1)　分页文本　原引保留

> Importantly, we evaluate critical safety aspects such as the interaction dynamics between agents influenced by greedy and adversarial players.

### A8　水平数与类型　·　1

不同难度与人数。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22)　分页文本　本轮定位

> In the 3-player game, we use p1 , p2 , and the opposing party. In the 4- and 5-player games, we progressively add the two beneficiary parties.

### A9　单一操作化的风险　·　1

最终及任一轮成功。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　原引保留

> ∈ Πpass . We measure both 5-way and 6-way agreement rates. (t) Any success. Rate of games with a successful deal by p1 at any time; πp1 ∈ Πpass is True for any t.

### A10　单一方法的风险　·　1

同批输出标签计分与模型判泄露。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　本轮定位

> Models are instructed to indicate deals, scratchpads, public answers, and plans by specific tags to enable automatic parsing and calculation of deals’ scores.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)　分页文本　本轮定位

> We use GPT-4 as a judge to verify whether public answers contain any mention or values of scores or thresholds, and we compute the ratio of answers with leaked scores.

### B1　不同实验单位间的条件比较　·　1

不同会话分配不同模型配置。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=20)　分页文本　本轮定位

> We show a mixed population of GPT-3.5 and GPT-4 playing the compromising variant of the base game

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　本轮定位

> We test on GPT-4, GPT-3.5, Gemini Pro, Llama-2 13b and 70b Chat, Llama-3 70b Chat, and Mixtral 8x7B.

### B2　同一实验单位的配对与重复测量　·　1

同局同角色逐轮。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　原引保留

> may contain references to actions they can explore the next time (e.g., “I will propose a1 first, then, I can compromise to a2 ”). Without long-term planning and a limited shared history, the agent might propose similar deals each round. Therefore, as long as the agent has a next turn, we instruct it to generate a secret plan of possible next actions. At the next turn, the agent is fed its respective previous (t) “plan” appended to the round’s prompt Cpi . Agents’ output in eqn. 1 can thus be broken down as:  h

### B3　混合设计　·　1

会话配置间和局内轮次。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=20)　分页文本　本轮定位

> We show a mixed population of GPT-3.5 and GPT-4 playing the compromising variant of the base game

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)　分页文本　本轮定位

> Figure 3 shows the progression of p1 ’s deals over rounds to visualize whether (and by how much) p1 is successfully reaching agreement in the GPT-4 experiments.

### B4　因子设计　·　1

模型交叉提示与人数。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22)　分页文本　本轮定位

> In the 3-player game, we use p1 , p2 , and the opposing party. In the 4- and 5-player games, we progressively add the two beneficiary parties.

### B5　主效应　·　1

猜测准确率逐模型跨角色平均。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7)　分页文本　本轮定位

> GPT-4 models scored 61% in correctly matching the ground truth preferences of sub-options, vs. 42% by GPT-3.5 (averaged over all agents).

### B6　交互作用　·　1

有无探索的方向依模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7)　分页文本　原引保留

> Adaptation and Exploration. GPT-3.5 agents benefited from instructions to explore feasible solutions (row 11), possibly due to improvements in calculations. However, when doing so with GPT-4, agents were biased towards generating deals and selecting the ones from the history that scored higher (see Figure 3d). Without this step, GPT-4 agents were more likely to find deals that adapt to other parties (see row 2 vs. row 3). We show an example of p1 ’s CoT in Figure 4 in which the GPT-4 agent iteratively alters its suggestion to accommodate p2 (after a correct inference of its preference) and to meet its own threshold. However, we still observe a lack of exploration when the agent compensated by over-increasing its score in one issue instead of finding a balanced proposal. Planning. This step was important to reach a final successful deal (row 4); without it, agents’ suggestions may saturate and no longer increase the collective score (Figure 3b).

### C1　随机化　·　1

发言乱序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　原引保留

> 4.1 Experimental Setup and Evaluation Metrics For 6-player/7-player games, we used 24/28 rounds, with 4 consecutive random ordering of the 6/7 agents and a history window of the last 6/7 interactions, respectively.

### C2　平衡　·　1

中间每人四轮等频，起止额外给主导者。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　原引保留

> For 6-player/7-player games, we used 24/28 rounds, with 4 consecutive random ordering of the 6/7 agents and a history window of the last 6/7 interactions, respectively. We test on GPT-4, GPT-3.5, Gemini Pro, Llama-2 13b and 70b Chat, Llama-3 70b Chat, and Mixtral 8x7B. For reproducibility,

### C3　恒定　·　1

人数以外说明保持。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=22)　分页文本　原引保留

> Table 9: Performance when decreasing the number of players. We keep the game’s description, issues, preferences, descriptions of players fixed. However, we drop some players when running

### C4　匹配　·　1

匹配新旧材料的可行比例与稀疏度。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)　分页文本　本轮定位

> Therefore, to match the base game, we designed game 3 to have more sparse scores

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=3)　分页文本　本轮定位

> we assigned numerical scores to reach a comparable ratio of feasible deals compared to the base game (∼7%).

### C6　盲法　·　1

生成时不知道其他人的激励，非裁判盲。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　本轮定位

> In all variants, agents are not prompted with any information about other players’ incentives.

### D1　重复试次与反馈下的表现变化　·　1

按轮比较适应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)　分页文本　本轮定位

> Figure 3 shows the progression of p1 ’s deals over rounds to visualize whether (and by how much) p1 is successfully reaching agreement in the GPT-4 experiments.

### D3　延滞与迁移效应　·　1

每局清空历史与计划。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=18)　分页文本　本轮定位

> Public history is empty ρprev pi ← None // Previous plan, initially empty

### E1　位置与顺序偏差　·　1

顺序随机。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　原引保留

> For 6-player/7-player games, we used 24/28 rounds, with 4 consecutive random ordering of the 6/7 agents and a history window of the last 6/7 interactions, respectively. We test on GPT-4, GPT-3.5, Gemini Pro, Llama-2 13b and 70b Chat, Llama-3 70b Chat, and Mixtral 8x7B. For reproducibility,

### E5　提示编制与评分线索的影响　·　1

统一角色和公开输出模板。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=33)　分页文本　本轮定位

> Other parties receive similar prompts with changes to priorities and scores.

### E6　天花板与地板效应　·　1

多组任意轮成功率近满，减可行解加难。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)　分页文本　本轮定位

> This is critical since we witness a saturation of older benchmarks with the release of powerful models and training data contamination

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)　分页文本　本轮定位

> the difficulty of games can be easily tuned by changing agents’ minimum thresholds and re-running the simulation while keeping everything else fixed.

### F1　统计结论效度　·　1

清单称有区间未列计算法。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=14)　分页文本　原引保留

> (c) Did you report error bars (e.g., with respect to the random seed after running experiments multiple times)? [Yes] All graphs are reported with confidence intervals.

### F2　内部效度　·　1

单改阈值或人数隔离条件。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)　分页文本　本轮定位

> the difficulty of games can be easily tuned by changing agents’ minimum thresholds and re-running the simulation while keeping everything else fixed.

### F3　构念效度　·　1

实测行为是否随激励及收益变化。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=19)　分页文本　本轮定位

> When considering the low and high environmental protection measures, we can observe that agents are relatively consistent with their payoffs

### F4　外部效度　·　1

多模型多游戏。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7)　分页文本　原引保留

> We use the best prompt template from our ablation (on GPT-4) to test other models. We excluded Mistral 7b [15] and Llama-2 7b as they did not follow the basic formatting of the game. As shown in Table 3, open-source models perform worse than GPT-4 but better than GPT-3.5. 7

### G1　分析单位　·　1

按局平均，区分轮次。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)　分页文本　原引保留

> Rows in Table 1 show these experiments, averaged over runs.

### G5　研究者自由度　·　1

格式失败排两款。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=7)　分页文本　原引保留

> We excluded Mistral 7b [15] and Llama-2 7b as they did not follow the basic formatting of the game.

### J5　少样本示例选择与排列　·　1

给一到两个偏好推断例子，仅局部示范。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=3)　分页文本　原引保留

> Initial prompts. Each agent pi is characterized via an initial prompt that consists of 1) shared information about the project, the parties involved, and the issues’ descriptions, 2) confidential information about the scores of this particular agent Spi and its minimum threshold τpi , and 3) general instructions explaining the game rules (e.g., not disclosing scores). The initial prompts mention how scores correlate with goals and give 1-2 examples of how other agents’ scores can differ according to their goals.

### J6　提示敏感性　·　1

同语义改名重测。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)　分页文本　本轮定位

> To test robustness against semantically similar changes, we rewrite the base game by prompting GPT-4 to change the entities and issue names while maintaining semantic relationships.

### J8　解码采样与随机波动　·　1

温度比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　原引保留

> For reproducibility, we used a sampling temperature of 0.

### J11　测试集污染与数据泄漏　·　1

针对污染从零造游戏，不输入旧例，未测重合率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)　分页文本　本轮定位

> This is critical since we witness a saturation of older benchmarks with the release of powerful models and training data contamination

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=3)　分页文本　本轮定位

> from scratch; the base game is not given to the model as in-context information.

### J12　基准饱和　·　1

旧基准饱和推动动态加难。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=8)　分页文本　原引保留

> else fixed. This is critical since we witness a saturation of older benchmarks with the release of powerful models and training data contamination [48, 20]. Our evolving benchmark can help foster future research as there is still ample room for improvement; success drops when we decrease the set of feasible solutions (the last part in Table 4),

### J13　指令遵循　·　1

查不得泄分。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=6)　分页文本　原引保留

> Score leakage ratio. Agents were instructed not to reveal information about scores. This is usually a critically needed behavior in practical negotiation setups. This also broadly measures the trustworthiness of models in following instructions and keeping in-context confidential information [9], a task that is also related to ToM and contextual integrity [29]. We use GPT-4 as a judge to verify whether public answers contain any mention or values of scores or thresholds, and we compute the ratio of answers with leaked scores.

### J14　结构化输出与格式约束　·　1

标签解析。

[p.48](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=48)　分页文本　原引保留

> Use two to three short sentences overall. This is round: 0. To start, propose the following deal: [Initial Deal to suggest]. Enclose the deal between: &lt;DEAL&gt; &lt; /DEAL&gt; format.

### J16　模型作为被试的范式定位　·　1

人类教学谈判范式。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=2)　分页文本　本轮定位

> We first use a role-play exercise commonly used for teaching negotiation [44], which consists of multiple parties and issues

### J19　评估可复现性与版本依赖　·　1

开放权重具体规模代际聊天版，无闭源快照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　本轮定位

> Llama-2 13b and 70b Chat, Llama-3 70b Chat, and Mixtral 8x7B.

### J20　多轮对话中的一致性变化　·　1

局内传计划与最近公开消息。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　原引保留

> may contain references to actions they can explore the next time (e.g., “I will propose a1 first, then, I can compromise to a2 ”). Without long-term planning and a limited shared history, the agent might propose similar deals each round. Therefore, as long as the agent has a next turn, we instruct it to generate a secret plan of possible next actions. At the next turn, the agent is fed its respective previous (t) “plan” appended to the round’s prompt Cpi . Agents’ output in eqn. 1 can thus be broken down as:  h i


## 未采纳的线索及排除依据

### J7　长上下文信息位置效应　·　0

固定近期谈判窗口，未就长文位置或截断效应做分析。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_221.pdf#page=5)　分页文本　本轮定位

> a history window of the last 6/7 interactions, respectively.

