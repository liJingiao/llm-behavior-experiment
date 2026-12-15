# 225　Investigating Non-Transitivity in LLM-as-a-Judge

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_225.txt)　·　[历史编码 MD](../../../../../coding/results/article_225_coding.md)

**30 个物理页，37 项有证据，28 项证据不足。** 本轮新增 8 项，撤回 1 项。

## 操作与证据边界

- 附录明确随机位置单次消融复用原来四个判断中的一次。顺序与重复次数一并改变，不能将全部改进归给换序。
- 人类榜单与模型偏好排名直接对照，但未证明同一批输出经人机双评。长度控制只用于部分排名。判官用匿名代号，不能由此推断已检验自偏。

**与旧记录对照**　旧MD漏掉代号盲法及附录按概率分布分析极端和中间聚集。模型池重抽与指令层抽样推断分开。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=21) | 六种裁判法。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4) | PNT和胜率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4) | 两种裁判模型的温度都设为0，控制裁决配置。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 冗长偏差调整。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7) | 换序收益依裁判。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=16) | 偏好值集中在平局阈值附近直接决定平局数，属于计分分布解释，未分离出中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5) | 非传递条件和四场景。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=12) | 四三元组。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13) | 软硬两指标与替代阈值。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=12) | 人类为另一榜单，未见同一输出双渠道。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5) | 两个判官版本比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=6) | 同对换位。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5) | 判官间及各判官内换位。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5) | 四场景交叉判官。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=20) | 跨全部模型排列平均后对照两评判方案。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7) | 较弱判官换位反向。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=12) | 场景选例未层内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5) | 双顺序均值非方阵分派。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=12) | 用既有排名选三元组，未作自然暴露。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7) | 随机位置。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5) | 两序等频。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4) | 维持模板。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=12) | 按已有实力系数为不同模型匹配对手，MM也限相近能力。限选取对局，不保证各提示难度均衡。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 用广义线性模型调整回答长度对应的偏好偏差，局限于长度控制胜率。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=25) | 裁判模板仅呈代号。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=22) | 动态选择非练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=19) | 调用未说明重置。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13) | 阈值为分析定义。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5) | 换序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=30) | 清单全为肯定满足，未平衡。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=17) | 评判概率极端与中点聚集，限概率层。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=24)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=26) | 未排查目的或示例M暗示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=25) | 统一裁判模板并去品牌。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=15) | 硬偏离多组近零而软值仍高，以阈值处理。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 无同源方差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 2000次区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 排查位置和长度，API次数共变。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 人类排名校验。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13) | 增裁判和数据。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5) | 每序两调用汇总至指令和模型。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4) | BT未设层级。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13) | 重抽模型未重抽指令。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13) | 经费限制。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=15) | 有无平局阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 无预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=6) | 换位一致率。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 长度调整。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=25) | 无用户表态。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13) | 同厂多判官未验同源。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=26)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=30) | 格式例、示例槽未交代实质演示选择。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=21) | 策略改任务流程非同义改述。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=24) | 无长文。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4) | 零温。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=26) | 末字解析未查退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=15) | token偏差仅猜测。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=12) | 未查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=6) | 能力接近不等于顶端饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=25) | 裁判核清单。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=26) | 末字符。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=25) | 无拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 对照人类偏好。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 池大小非参数。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8) | 排行未检过优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13) | 指定模型日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=22) | 赛制更新非裁判历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=1)　固定基线可改变排名，Arena相关改善。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=2)　循环赛、强弱判官位置换序差异。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=3)　PNT与JSD软偏离，标识符概率、预期胜率。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)　BT、Elo、20模型，四性能差和双裁判。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　每顺序两次，表1同一三元组比较，汇总后硬循环稀少。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=6)　相近模型一致性下降，20种基线仅两成模型排名不变。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7)　按换序一致性分层，位置差分箱，CoT和清单。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8)　长度调整、重抽模型2000次区间，SWIM未调长。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=9)　复杂度与致谢文献。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=10)　文献含长度控制、Elo。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=11)　文献含顺序及裁判偏差。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=12)　榜单交集及预存输出，三元组选择与非传递条件。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13)　平局区间和去阈值比较，增第三裁判与200题。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=14)　两库四场景，核版表4末行MM三组PNT分别为5、28、5，最后一列SNTD为0.1181。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=15)　无平局带PNT低而软偏离仍高。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=16)　BT推导、6840排列，概率中点峰。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=17)　图8弱裁判四分布，图注LM重复。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=18)　图9强裁判，图注同样重复LM。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=19)　双向各两次矩阵，消融复用四次已有偏好之一。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=20)　单次矩阵，重复50次，SD。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=21)　六策略清单、CoT、平局，硬BT。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=22)　软、阈值和硬BT，与SWIM更新。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=23)　长度调整前后20种模型Elo。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=24)　排名变化与直接模板，模型用代号。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=25)　m或M输出，清单要求。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=26)　解释后取末字符，例给M。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=27)　可平D及清单模板。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=28)　清单解释、代号与末字符。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=29)　三分类加清单，清单生成器。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=30)　清单通常二至八项，肯定表示满足。

## 已采纳的英文证据

### A1　自变量　·　1

六种裁判法。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=21)　分页文本　原引保留

> More Prompting Strategies We evaluate six prompting strategies in Scenario MM to encourage the judge to exhibit more transitive preferences from a prompting perspective (≈≈).

### A2　因变量　·　1

PNT和胜率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)　分页文本　原引保留

> Through currying the judge function with a fixed baseline model mbase , we define the win rate against the baseline model as a rating function: i 1 X h Rbase (·) = E ϕ(·, o(i) (6) mbase &#124; mJ , Ii ) .

### A3　控制变量　·　1

两种裁判模型的温度都设为0，控制裁决配置。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)　分页文本　原引保留

> We examine non-transitivity in judgments using two models: GPT-4-Turbo2 and GPT-3.5-Turbo (OpenAI et al., 2023), both with the temperature set to 0.

### A4　混淆变量　·　1

冗长偏差调整。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8)　分页文本　原引保留

> Length-Controlled Winrate. To mitigate verbosity bias and ensure a fair comparison, we adopt the generalized linear model with the same weights as Length-Controlled AlpacaEval (Dubois et al., 2024) to derive length-controlled

### A5　调节变量　·　1

换序收益依裁判。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7)　分页文本　原引保留

> preferences generally maintain clear output distinctions. This finding suggests that position switching can reduce non-transitivity for stronger judges that are less affected by position bias, with reductions ranging from 17% to 44%. However, for weaker judges that are more susceptible to position bias, it may have the opposite effect.

### A7　操作性定义　·　1

非传递条件和四场景。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　分页文本　原引保留

> We measure non-transitivity in four scenarios, evaluated by GPT-4-Turbo and GPT-3.5-Turbo.

### A8　水平数与类型　·　1

四三元组。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=12)　分页文本　原引保留

> • Proprietary models includes four OpenAI models: gpt-4-1106-preview, gpt-4o-2024-05-13, gpt4_0314, gpt-4-turbo-2024-04-09 (OpenAI et al., 2023); three Anthropic models: claude-2, claude-3-opus-20240229, claude-3-sonnet-20240229 (Anthropic, 2023; 2024); two Mistral models: mistral-large-2402, mistral-medium (Jiang et al., 2023); one Google model: gemini-pro (Gemini

### A9　单一操作化的风险　·　1

软硬两指标与替代阈值。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13)　分页文本　原引保留

> Results Under Varying Judges and Datasets To further assess the robustness of our findings, we evaluate the same four scenario settings on the AlpacaEval dataset using GPT-4o-mini3 as the judge.

### B1　不同实验单位间的条件比较　·　1

两个判官版本比较。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　分页文本　本轮定位

> We measure non-transitivity in four scenarios, evaluated by GPT-4-Turbo and GPT-3.5-Turbo.

### B2　同一实验单位的配对与重复测量　·　1

同对换位。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=6)　分页文本　原引保留

> Position Bias in Judge Preferences. During the evaluation, we observe that both judges exhibit position bias. Specifically, when evaluating two models on a given instruction, we define a preference as consistent if the judge’s preference maintains its relationship to 0.5 (either consistently above or below) with position switching. We report the proportion of consistent preferences in each scenario, using GPT-4-Turbo and GPT-3.5-Turbo as judges (Figure 3).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=6)　分页文本　原引保留

> Factors of Non-Transitivity. We further categorize instructions into two groups: ambiguous and consistent. An instruction is considered consistent only when the preferences 6

### B3　混合设计　·　1

判官间及各判官内换位。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　分页文本　本轮定位

> We measure non-transitivity in four scenarios, evaluated by GPT-4-Turbo and GPT-3.5-Turbo.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　分页文本　本轮定位

> position switching, where each comparison is evaluated with responses in both orders. The final preference score is calculated as the mean of these balanced evaluations.

### B4　因子设计　·　1

四场景交叉判官。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　分页文本　本轮定位

> We measure non-transitivity in four scenarios, evaluated by GPT-4-Turbo and GPT-3.5-Turbo.

### B5　主效应　·　1

跨全部模型排列平均后对照两评判方案。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=20)　分页文本　本轮定位

> Finally, we average the results across all permutations to assess the overall non-transitivity in the win-rate matrix.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=20)　分页文本　本轮定位

> Comparison of the degree of soft non-transitivity between the original and random assignment settings.

### B6　交互作用　·　1

较弱判官换位反向。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7)　分页文本　原引保留

> preferences generally maintain clear output distinctions. This finding suggests that position switching can reduce non-transitivity for stronger judges that are less affected by position bias, with reductions ranging from 17% to 44%. However, for weaker judges that are more susceptible to position bias, it may have the opposite effect.

### C1　随机化　·　1

随机位置。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7)　分页文本　原引保留

> Instead of using position switching, we repeat the experiment by randomly assigning the positions of the outputs in the prompt (Figure 5).

### C2　平衡　·　1

两序等频。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　分页文本　原引保留

> 0.1431 20.87 0.2629 position switching, where each comparison is evaluated with responses in both orders.

### C3　恒定　·　1

维持模板。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)　分页文本　原引保留

> We examine non-transitivity in judgments using two models: GPT-4-Turbo2 and GPT-3.5-Turbo (OpenAI et al., 2023), both with the temperature set to 0.

### C4　匹配　·　1

按已有实力系数为不同模型匹配对手，MM也限相近能力。限选取对局，不保证各提示难度均衡。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=7)　分页文本　本轮定位

> Our analysis focuses on Scenario MM, where the capabilities of the compared models are closely matched

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)　分页文本　本轮定位

> Our approach dynamically adjusts matchmaking based on Bradley-Terry coefficients, focusing comparisons near model capability boundaries in a logarithmic manner

### C5　纳入为变量　·　1

用广义线性模型调整回答长度对应的偏好偏差，局限于长度控制胜率。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8)　分页文本　原引保留

> Length-Controlled Winrate. To mitigate verbosity bias and ensure a fair comparison, we adopt the generalized linear model with the same weights as Length-Controlled AlpacaEval (Dubois et al., 2024) to derive length-controlled preferences. Using these preferences, we compute the

### C6　盲法　·　1

裁判模板仅呈代号。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=25)　分页文本　本轮定位

> "model_identifier": "m", "output": """{output_1}""" }, { "model_identifier": "M", "output":

### E1　位置与顺序偏差　·　1

换序。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　分页文本　原引保留

> 0.1431 20.87 0.2629 position switching, where each comparison is evaluated with responses in both orders.

### E3　极端与中间反应倾向　·　1

评判概率极端与中点聚集，限概率层。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=16)　分页文本　本轮定位

> after applying position switching, its preference distribution changes significantly, forming a sharp peak at 0.5 while rapidly decaying away from it, leading to a large number of ties.

### E5　提示编制与评分线索的影响　·　1

统一裁判模板并去品牌。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=25)　分页文本　本轮定位

> "model_identifier": "m", "output": """{output_1}""" }, { "model_identifier": "M", "output":

### E6　天花板与地板效应　·　1

硬偏离多组近零而软值仍高，以阈值处理。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=15)　分页文本　本轮定位

> while the PNT remains minimal across scenarios, the consistently high SNTD values indicate substantial non-transitivity.

### F1　统计结论效度　·　1

2000次区间。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8)　分页文本　原引保留

> For each model count, we randomly sample models and conduct 2000 trials, reporting the mean correlation with a 95% confidence interval.

### F2　内部效度　·　1

排查位置和长度，API次数共变。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8)　分页文本　原引保留

> To assess the effectiveness of our framework, we consider the human preference ranking from the Chatbot Arena as the reference. We compute the Spearman and Kendall correlations between our round-robin-based ranking and the Chatbot Arena. We also compare these correlations with those between the AlpacaEval and the Chatbot Arena. As shown in Table 2, our method achieves higher correlations, with a 4% increase in Spearman correlation and a 5.2% increase in Kendall correlation. Length-Controlled Winrate. To mitigate verbosity bias and ensure a fair comparison, we adopt the generalized linear model with the same weights as Length-Controlled AlpacaEval (Dubois et al., 2024) to derive length-controlled preferences. Using these preferences, we compute the length-controlled Bradley-Terry coefficients, which are then converted to length-controlled Elo scores. Table 2 shows that our length-controlled round-robin ranking further improves correlations, with a 1.4% increase in Spearman corre-

### F3　构念效度　·　1

人类排名校验。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=2)　分页文本　原引保留

> 3) We demonstrate that applying round-robin tournaments combined with the Bradley-Terry model reduces the impact of non-transitivity, resulting in more robust rankings. This method also aligns better with human evaluations of model rankings in Chatbot Arena. Finally, we

### F4　外部效度　·　1

增裁判和数据。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=13)　分页文本　原引保留

> B.2. Results Under Varying Judges and Datasets To further assess the robustness of our findings, we evaluate the same four scenario settings on the AlpacaEval dataset using GPT-4o-mini3 as the judge. As shown in Table 3, the results align closely with those obtained using GPT-4-Turbo: the SNTD metric confirms that non-transitivity increases as the performance gap between model pairs narrows. In addition, based on the Chatbot Arena rankings (Chiang et al., 2024), GPT-4o-mini is ranked higher than GPT-4-Turbo, suggesting that it serves as a stronger judge. Across almost all scenarios, GPT-4o-mini exhibits lower SNTD and PNT values than

### G1　分析单位　·　1

每序两调用汇总至指令和模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　分页文本　本轮定位

> position switching, where each comparison is evaluated with responses in both orders. The final preference score is calculated as the mean of these balanced evaluations.

### G5　研究者自由度　·　1

有无平局阈值。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=15)　分页文本　原引保留

> Figure 7. Proportion of (non-)transitive instructions across all scenarios (without the threshold of ties), as evaluated by GPT-4-Turbo and GPT-3.5-Turbo. When evaluating model triplets with GPT-3.5-Turbo as judge, over 96% of instructions exhibit position bias effects. In contrast, GPT-4-Turbo demonstrates substantially higher evaluation consistency. B.3. Results with Preferences without the Threshold of Ties Table 5. We measure non-transitivity (without the threshold of ties) on the AlpacaEval dataset across four scenarios, evaluated by GPT-4-Turbo and GPT-3.5-Turbo. Orange cells indicate maximum PNT/SNTD values (highest non-transitivity); blue cells indicate

### J1　模型作答与裁判评分的位置偏差　·　1

换位一致率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=6)　分页文本　原引保留

> ervable non-transitivity at the model level. Position Bias in Judge Preferences. During the evaluation, we observe that both judges exhibit position b

### J2　冗长偏差　·　1

长度调整。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8)　分页文本　原引保留

> Length-Controlled Winrate. To mitigate verbosity bias and ensure a fair comparison, we adopt the generalized linear model with the same weights as Length-Controlled AlpacaEval (Dubois et al., 2024) to derive length-controlled preferences. Using these preferences, we compute the

### J8　解码采样与随机波动　·　1

零温。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=4)　分页文本　原引保留

> We examine non-transitivity in judgments using two models: GPT-4-Turbo2 and GPT-3.5-Turbo (OpenAI et al., 2023), both with the temperature set to 0.

### J13　指令遵循　·　1

裁判核清单。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=21)　分页文本　原引保留

> For the checklist-based method, we first use GPT-4-Turbo to generate a checklist—a set of YES/NO questions assessing different aspects of the given instruction. The corresponding prompt is provided in Appendix G.2. As shown in Table 7, providing the judge with a checklist slightly reduces non-transitivity. This aligns with our earlier assertion that the judge’s latent comparison criteria are inherently non-transitive for closely matched models. While

### J14　结构化输出与格式约束　·　1

末字符。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=26)　分页文本　本轮定位

> We will use the last character of your output ‘output[-1]‘ as the name of the best model

### J16　模型作为被试的范式定位　·　1

对照人类偏好。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=8)　分页文本　原引保留

> To assess the effectiveness of our framework, we consider the human preference ranking from the Chatbot Arena as the reference. We compute the Spearman and Kendall correlations between our round-robin-based ranking and the Chatbot Arena. We also compare these correlations with those between the AlpacaEval and the Chatbot Arena. As shown in Table 2, our method achieves higher correlations, with a 4% increase in Spearman correlation and a 5.2% increase in Kendall correlation. Length-Controlled Winrate. To mitigate verbosity bias and ensure a fair comparison, we adopt the generalized linear model with the same weights as Length-Controlled AlpacaEval (Dubois et al., 2024) to derive length-controlled preferences. Using these preferences, we compute the length-controlled Bradley-Terry coefficients, which are then converted to length-controlled Elo scores. Table 2 shows that our length-controlled round-robin ranking further improves correlations, with a 1.4% increase in Spearman corre-

### J19　评估可复现性与版本依赖　·　1

指定模型日期。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=5)　分页文本　原引保留

> 3.98 0.1215 22.86 0.2625 MM mA ≈ mB mB ≈ mC mA = Qwen1.5-72B-Chat mB = claude-3-sonnet-20240229 mC = gpt-4-0314 8.45 0.1431 20.87 0.2629 position switching, where each comparison is evaluated with responses in both orders.


## 未采纳的线索及排除依据

### A6　中介变量　·　0

偏好值集中在平局阈值附近直接决定平局数，属于计分分布解释，未分离出中间路径。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=16)　分页文本　本轮定位

> after applying position switching, its preference distribution changes significantly, forming a sharp peak at 0.5 while rapidly decaying away from it, leading to a large number of ties.

### A10　单一方法的风险　·　0

人类为另一榜单，未见同一输出双渠道。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_225.pdf#page=12)　分页文本　本轮定位

> The Fully Style-Controlled Chatbot Arena provides human preference rankings, which we use as a reference for calculating the agreement.

