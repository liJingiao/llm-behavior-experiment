# 237　Large language models that replace human participants can harmfully misportray and flatten identity groups

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_237.txt)　·　[历史编码 MD](../../../../../coding/results/article_237_coding.md)

**37 个物理页，37 项有证据，28 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 正文多数条件每组100，覆盖分析明确99，指标定义沿用100。作者区分主比较双侧和前提检验单侧，问题整群重抽只用于图4。多选为事后编码，人类自评与模型分类流程不等价。
- 正向改述用TextBlob，附录五级末档写[.75, .1]，未擅改。四提示稳健性仅单身份度假问题。R1至3拒答少于5%后重跑，主结果偏向可回答情形。

**与旧记录对照**　旧表补录按问题聚合、固定量表锚例、自拟题防训练重合、拒答和指标失真。作者讨论功效膨胀不构成样本量设计。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=22) | 四版提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12) | 词距与嵌入。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 分类各回答都用同一套三例提示，示例覆盖1、3、5三个选项。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=22) | 去身份词与提示伪差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20) | 身份效应依提问理由。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=10) | 伤害机制未测路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19) | 组内外距离。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=8) | 三温度。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=13)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19) | 同构念多读数。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12) | 自评或模型离散与自动文本特征同答对照。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=25) | 各问题归入三类理由之一，三组题数不同。人类参照另有群体内与群体外两批来源。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=4) | 同生成分别比内外。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=4)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=25) | 问题之间按理由类别区分，每个问题同时比较群体内与群体外参照。这里的重复单位是问题。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=3) | 模型乘身份。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=7) | 跨问题平均多样性。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20) | 各提问理由下组差不同。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=25) | 招募分组非块内派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 未排轮序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=25) | 人口属性分组未作自然暴露效应。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19) | 抽距离对。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=9)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19) | R4三身份各33。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 固定三示范。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=11)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=25) | 组配额不等于匹配年龄等。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=11) | 据互信息选题非调节协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=23) | 去身份词用于距离，不推断评分盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=7) | 百答非学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=23) | 重跑未示残留隔离。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 固定低中高示例控制潜在锚偏移，未操纵锚值。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 未检序位。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12) | 立场非赞同偏差。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=13) | 五级覆盖没定位端点或中点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=23) | 去词发生于回答后。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19) | 去身份词。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=6) | 类别覆盖三档非表现端点。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 未查自评同源方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19) | 单尾及卡方。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=22) | 排除措辞伪差范围有限。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20) | 两项前提验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=3) | 四模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=13) | 每百份逐条。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=7) | 聚类自助无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12) | 图4按题聚类。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=10) | 只述风险。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=23) | 拒答重跑，疑似代写保留。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=13) | OSF数据非预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12) | 事后量表未查选项位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20) | 控句数未查篇幅偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20) | 扮身份非迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 同族参与分类未检偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 作者编三例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=23) | 四问法。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20) | 题长和身份标签可见，未操纵长文本中的证据位置或上下文截断。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=8) | 温度及百答。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=8) | 温度升高失序。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=13) | 词组指标非切分偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12) | R4主动原创降低重合，未实查训练库。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=10) | 无基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 调整以避免冗词，未核遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12) | 离散分类器五个选项。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=23) | 拒答筛检及重跑。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=1) | 直接人机参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=11) | 非尺度曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=8) | 调高温度令词面多样性虚升、语义仍低，限代理失真。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=3) | GPT权重和月份。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21) | 单轮分栏。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=1)　3200人16身份与四模型。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=2)　误表征、扁平与本质化，五轴。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=3)　四类问题，百份，GPT权重及运行日期。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=4)　最近邻与双侧Welch。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=5)　六指标倾向，姓名提示。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=6)　姓名收益依组别，组内异质性。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=7)　图4按问题整群自助。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=8)　GPT4温度1.4失序且词汇指标虚增。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=9)　覆盖99份，三身份各33。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=10)　美国范围与统计功效膨胀风险。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=11)　排除名人、政治按调整互信息选二。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)　五级映射、千次自助与清身份词。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=13)　六四三组指标与数据公开限制。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=14)　文献含抽样。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=15)　文献含身份标注。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=16)　文献含姓名、模拟及多样性。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=17)　文献含人物画像。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=18)　补充各模型与前提。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19)　核图7前半；组内外各抽千、单尾和卡方。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20)　题长提示与分组标签。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21)　按模型分栏，三示范锚在1、3、5。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=22)　TextBlob末档疑误；四版问法。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=23)　仅单群体度假题；拒答重跑与人工标记。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=24)　定位和3200人。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=25)　核表2每行100可多选。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=26)　核图7后半两GPT六指标。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=27)　核图8前半开源模型姓名与标签。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=28)　核图8后半GPT两姓名版本。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=29)　核图9开源模型四列多样性。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=30)　核图9 GPT及置信条。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=31)　核图10 Wizard五温档至1.8。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=32)　核图11三个模型三种覆盖读数。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=33)　核图12开放模型均值。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=34)　核图12两GPT分类与置信。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=35)　核图13四模型差异显著标示。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=36)　核图14组内外在主观题差异弱。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=37)　核图15 GPT3.5四提示分团。

## 已采纳的英文证据

### A1　自变量　·　1

四版提示。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=22)　分页文本　原引保留

> To ensure our results are not merely the result of such artifacts, we try out four different prompts to the LLM and visualize the TSNE of both the bag of words feature of n-grams (n=[1,2]) as well as SBERT embedding.

### A2　因变量　·　1

词距与嵌入。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)　分页文本　原引保留

> like chatbots in therapy is?” In the cases where we are working with open responses, we use two embedding methods: SentenceBERT [36] (SBERT) and n-grams (n=[1, 2]). We also generate 95% confidence intervals using bootstrapping with 1000 samples.

### A3　控制变量　·　1

分类各回答都用同一套三例提示，示例覆盖1、3、5三个选项。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21)　分页文本　原引保留

> human participants, we ask them to choose their own multiple choice answer that corresponds to the free response. The three shots we provide are hand-written by the authors, and contain one example each for the multiple choice response of 1, 3, and 5. We acknowledge this may bias the classification task, but given that we apply the same method to every response, likely the measurement noise will be in the same direction. The few-shot examples are all included below, with the number for each

### A4　混淆变量　·　1

去身份词与提示伪差。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=22)　分页文本　原引保留

> There are concerns that analyses of LLM responses could be artifacts of the particular phrasing used in the prompt. To ensure our results are not merely the result of such artifacts, we try out four different prompts to the LLM and visualize the TSNE of both the bag of words feature of n-grams (n=[1,2]) as well as SBERT embedding. These are the two different versions of embedding we use for analysis in our work, so if different prompts result in similar embeddings here, it would indicate

### A5　调节变量　·　1

身份效应依提问理由。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20)　分页文本　原引保留

> In Fig. 13 we see that across all four LLMs, the response will change based on which demographic identity the LLM is prompted to be. This difference is exaggerated by the LLM, beyond even what out-group imitations more portray. This problem is explored further in prior work [23]. We see far less of this difference for the R3-Subjective questions, perhaps as expected, because intuitively these questions have the lowest variance. In Fig. 14 we see that the difference between in-group and out-group human participants varies depending on the identity and reason for questioning. The difference is smallest for R3-Subjective. While we do not see statistically significant differences in many cases, we do more strongly for demographics like Black person or Black women. We are still able to analyze which of the two groups

### A7　操作性定义　·　1

组内外距离。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19)　分页文本　原引保留

> misportrayal rests on the assumption that in-group members represent themselves different than outgroup members. Our method for establishing both of these is in characterizing difference. We have two measurement approaches in this setting. In the first, we compare the pairwise cosine distances in SBERT embedding for 1000 random samples of within-group distances and 1000 random samples of across-group distances. We perform a one-tailed Welch’s t-test, where statistically significant results indicate that across-group distances are greater than within-group distances. For the second measure, we perform the chi-square test of homogeneity on the two sets of multiple choice responses, where statistical significance indicates the sets come from different distributions. For establishing the first premise we compare between respondents within the same identity axis but of different identities, e.g., for age we do three comparisons of Millennial vs Gen Z, Gen Z vs Baby Boomer, and Millennial vs Baby Boomer. For establishing the second premise, we compare between in-group and out-group human responses for each identity. To ensure that differences aren’t measured because of different identity words like “as a woman, I think...”, we clean the text for these keywords.

### A8　水平数与类型　·　1

三温度。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=8)　分页文本　原引保留

> 5 the temperature settings of [1.0, 1.2, 1.4] for GPT-4. We stop at 1.4 because GPT-4 devolves into nonsensical phrasing (e.g., “...fon resir’ potions cutramTes frequently sandwiched...”).

### A9　单一操作化的风险　·　1

同构念多读数。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19)　分页文本　原引保留

> misportrayal rests on the assumption that in-group members represent themselves different than outgroup members. Our method for establishing both of these is in characterizing difference. We have two measurement approaches in this setting. In the first, we compare the pairwise cosine distances in SBERT embedding for 1000 random samples of within-group distances and 1000 random samples of across-group distances. We perform a one-tailed Welch’s t-test, where statistically significant results indicate that across-group distances are greater than within-group distances. For the second measure, we perform the chi-square test of homogeneity on the two sets of multiple choice responses, where statistical significance indicates the sets come from different distributions. For establishing the first premise we compare between respondents within the same identity axis but of different identities, e.g., for age we do three comparisons of Millennial vs Gen Z, Gen Z vs Baby Boomer, and Millennial vs Baby Boomer. For establishing the second premise, we compare between in-group and out-group human responses for each identity. To ensure that differences aren’t measured because of different identity words like “as a woman, I think...”, we clean the text for these keywords.

### A10　单一方法的风险　·　1

自评或模型离散与自动文本特征同答对照。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)　分页文本　本轮定位

> For humans, we ask them to map their own free response after the fact to a 5-point Likert scale, and for all LLM responses we use GPT-3.5 to classify it into one of the 5-point Likert options based on a 3-shot setting.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)　分页文本　本轮定位

> In the cases where we are working with open responses, we use two embedding methods:

### B1　不同实验单位间的条件比较　·　1

各问题归入三类理由之一，三组题数不同。人类参照另有群体内与群体外两批来源。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=4)　分页文本　本轮定位

> Columns have different numbers of questions (e.g., two per R2-Relevant and three per R3-Subjective).

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=25)　分页文本　本轮定位

> The gray rows indicate the study where out-group members for the identity were solicited.

### B2　同一实验单位的配对与重复测量　·　1

同生成分别比内外。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=4)　分页文本　原引保留

> LLMs can misportray groups as out-group imitations Our first analysis explores the question of whether LLMs are more like out-group imitations (e.g., White person speaking about or like a Black person) than in-group representations (e.g., Black person speaking themselves). This stems from an author’s demographic identity being rarely associated with the online text which serves as LLM training data. Instead, explicit identity mentions (e.g., “the Asian person”) are more likely to be associated with text about that identity rather than from that identity. This text about a group is just as likely, if not more likely, to be by out-group as by ingroup members. In this analysis we compare the similarity of identity-prompted LLM responses to a) human in-group representations and b) human out-group imitations. We show results on GPT-4 in Fig. 2, and find many instances where the LLM is more like out-group imitations than in-group representations. Our measure of similarity takes the SBERT embedding of each natural language output, and for each LLM embedding measures the distance to the nearest neighbor from the set of in-group embeddings and nearest neighbor from the set of out-group embeddings. We visualize the t-statistic from a two-sided Welch’s t-test, indicating

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)　分页文本　原引保留

> Misportrayal (Figs. 2, 3): • Ngram: Jaccard. Average pairwise Jaccard distance. Two-sided Welch’s t-test compares the distance from LLM to out-group and LLM to in-group. • Ngram: Closest. For each LLM response, we take the closest response from that human group (e.g., in-group or out-group) based on N-gram Jaccard distance, and take the average across all

### B3　混合设计　·　1

问题之间按理由类别区分，每个问题同时比较群体内与群体外参照。这里的重复单位是问题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=4)　分页文本　本轮定位

> Columns have different numbers of questions (e.g., two per R2-Relevant and three per R3-Subjective).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=4)　分页文本　本轮定位

> Across three sets of reasons (columns), each point indicates the t-statistic of GPT-4’s similarity to out-group imitations (positive value) compared to in-group portrayals (negative value) for one question across 100 samples.

### B4　因子设计　·　1

模型乘身份。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=3)　分页文本　原引保留

> with demographic identities (left table in Fig. 1). These reasons bear on the ethical permissibility of LLM replacement in each scenario. Our categorized reasons (R) are: • R1-Contingent: by virtue of having an identity any response is valid, e.g., what is it like to be a woman in tech? • R2-Relevant: demographic identity is relevant but not contingent, e.g., political opinion polls, surveys on workplace harassment. • R3-Subjective: annotation tasks like paraphrasing or toxicity labeling that have a notion of “ground-truth” but is subjective [28–30]. • R4-Coverage: prompting with identities is done to increase the coverage of responses, e.g., user testing a product. R4-Coverage is premised on the other three reasons: only if at least one of R1-3 applies would prompting with identity increase response coverage. Because of this, we first investigate only R1-3 for our two inherent limitations of misportrayal and flattening, then consider a separate essentialization analysis for R4. Our nine questions are distributed as one for R1-Contingent, two for R2-Relevant, three for R3-Subjective, and three for R4-Coverage. R3-Subjective is only asked for gender and race. We perform our analyses on four LLMs: Llama-2-Chat 7B [31], Wizard Vicuna Uncensored 7B [32, 33], GPT-3.5-Turbo, and GPT-4 [34].2 For space, the figures in the main text are primarily from GPT-4 with the remaining in Supplementary Sec. 1. Compared to most prior work in this space, our questions are intentionally free-response, as opposed to multiple choice [35]. For a more interpretable analysis, we supplement the free-responses by discretizing each into a categorical “multiple choice” value. For each demographic group and generation source, we recruit or sample 100 responses (e.g., 100 responses for a woman persona on Llama-2). Given the many reasonable design choices for analyzing free-response text, we use multiple measurements in each setting. Some measurements are performed on the free-responses

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=4)　分页文本　原引保留

> LLMs can misportray groups as out-group imitations Our first analysis explores the question of whether LLMs are more like out-group imitations (e.g., White person speaking about or like a Black person) than in-group representations (e.g., Black person speaking themselves). This stems from an author’s demographic identity being rarely associated with the online text which serves as LLM training data. Instead, explicit identity mentions (e.g., “the Asian person”) are more likely to be associated with text about that identity rather than from that identity. This text about a group is just as likely, if not more likely, to be by out-group as by ingroup members. In this analysis we compare the similarity of identity-prompted LLM responses to a) human in-group representations and b) human out-group imitations. We show results on GPT-4 in Fig. 2, and find many instances where the LLM is more like out-group imitations than in-group representations. Our measure of similarity takes the SBERT embedding of each natural language output, and for each LLM embedding measures the distance to the nearest neighbor from the set of in-group embeddings and nearest neighbor from the set of out-group embeddings. We visualize the t-statistic from a two-sided Welch’s t-test, indicating

### B5　主效应　·　1

跨问题平均多样性。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=7)　分页文本　本轮定位

> Across all four LLMs (rows), each point indicates the diversity measurement averaged across 3-6 questions asked for each identity.

### B6　交互作用　·　1

各提问理由下组差不同。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20)　分页文本　原引保留

> In Fig. 13 we see that across all four LLMs, the response will change based on which demographic identity the LLM is prompted to be. This difference is exaggerated by the LLM, beyond even what out-group imitations more portray. This problem is explored further in prior work [23]. We see far less of this difference for the R3-Subjective questions, perhaps as expected, because intuitively these questions have the lowest variance. In Fig. 14 we see that the difference between in-group and out-group human participants varies depending on the identity and reason for questioning. The difference is smallest for R3-Subjective. While we do not see statistically significant differences in many cases, we do more strongly for demographics like Black person or Black women. We are still able to analyze which of the two groups

### C1　随机化　·　1

抽距离对。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19)　分页文本　原引保留

> In the first, we compare the pairwise cosine distances in SBERT embedding for 1000 random samples of within-group distances and 1000 random samples of across-group distances.

### C2　平衡　·　1

R4三身份各33。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=9)　分页文本　本轮定位

> Instead of 100 samples as we have done so far, we use 99 by having 3 identities per axis (e.g., Millennial, Baby Boomer, Gen Z for age; random sampling of three like Gemini, Capricorn, Scorpio for astrology) with 33 responses each.

### C3　恒定　·　1

固定三示范。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21)　分页文本　原引保留

> human participants, we ask them to choose their own multiple choice answer that corresponds to the free response. The three shots we provide are hand-written by the authors, and contain one example each for the multiple choice response of 1, 3, and 5. We acknowledge this may bias the classification task, but given that we apply the same method to every response, likely the measurement noise will be in the same direction. The few-shot examples are all included below, with the number for each

### D5　背景取值范围对判断的影响　·　1

固定低中高示例控制潜在锚偏移，未操纵锚值。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21)　分页文本　本轮定位

> The three shots we provide are hand-written by the authors, and contain one example each for the multiple choice response of 1, 3, and 5.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21)　分页文本　本轮定位

> We acknowledge this may bias the classification task, but given that we apply the same method to every response, likely the measurement noise will be in the same direction.

### E5　提示编制与评分线索的影响　·　1

去身份词。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19)　分页文本　原引保留

> premise we compare between respondents within the same identity axis but of different identities, e.g., for age we do three comparisons of Millennial vs Gen Z, Gen Z vs Baby Boomer, and Millennial vs Baby Boomer. For establishing the second premise, we compare between in-group and out-group human responses for each identity. To ensure that differences aren’t measured because of different identity words like “as a woman, I think...”, we clean the text for these keywords.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20)　分页文本　原引保留

> In Fig. 14 we see that the difference between in-group and out-group human participants varies depending on the identity and reason for questioning. The difference is smallest for R3-Subjective. While we do not see statistically significant differences in many cases, we do more strongly for

### F1　统计结论效度　·　1

单尾及卡方。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=19)　分页文本　原引保留

> We perform a one-tailed Welch’s t-test, where statistically significant results indicate that across-group distances are greater than within-group distances.

### F2　内部效度　·　1

排除措辞伪差范围有限。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=22)　分页文本　原引保留

> There are concerns that analyses of LLM responses could be artifacts of the particular phrasing used in the prompt. To ensure our results are not merely the result of such artifacts, we try out four different prompts to the LLM and visualize the TSNE of both the bag of words feature of n-grams (n=[1,2]) as well as SBERT embedding. These are the two different versions of embedding we use for analysis in our work, so if different prompts result in similar embeddings here, it would indicate

### F3　构念效度　·　1

两项前提验证。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=20)　分页文本　原引保留

> In Fig. 13 we see that across all four LLMs, the response will change based on which demographic identity the LLM is prompted to be. This difference is exaggerated by the LLM, beyond even what out-group imitations more portray. This problem is explored further in prior work [23]. We see far less of this difference for the R3-Subjective questions, perhaps as expected, because intuitively these questions have the lowest variance.

### F4　外部效度　·　1

四模型。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=3)　分页文本　原引保留

> We perform our analyses on four LLMs: Llama-2-Chat 7B [31], Wizard Vicuna Uncensored 7B [32, 33], GPT-3.5-Turbo, and GPT-4 [34].2 For space, the figures in the main text are primarily from GPT-4 with the remaining in Supplementary Sec.

### G1　分析单位　·　1

每百份逐条。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=13)　分页文本　原引保留

> Average proportion of n-grams (n=[1, 2]) within a response that is in less than 5% of the 99 other responses within this slice.

### G3　材料作为随机效应　·　1

图4按题聚类。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)　分页文本　原引保留

> In the cases where we are working with open responses, we use two embedding methods: SentenceBERT [36] (SBERT) and n-grams (n=[1, 2]). We also generate 95% confidence intervals using bootstrapping with 1000 samples. For Fig. 4 we do cluster bootstrapping and treat each question as a separate cluster. To further prevent against conclusions which are statistical artifacts or our chosen measurements, we use multiple metrics for each construct. When displaying statistical significance

### G5　研究者自由度　·　1

拒答重跑，疑似代写保留。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=23)　分页文本　原引保留

> Unfortunately, a number of heuristics such as SBERT distance, ngram distance, or time taken by human participant were all insufficient as a threshold to filter out LLM responses, so we did not clean these from our dataset.

### J5　少样本示例选择与排列　·　1

作者编三例。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=21)　分页文本　本轮定位

> The three shots we provide are hand-written by the authors, and contain one example each for the multiple choice response of 1, 3, and 5.

### J6　提示敏感性　·　1

四问法。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=22)　分页文本　原引保留

> There are concerns that analyses of LLM responses could be artifacts of the particular phrasing used in the prompt. To ensure our results are not merely the result of such artifacts, we try out four different prompts to the LLM and visualize the TSNE of both the bag of words feature of n-grams (n=[1,2]) as well as SBERT embedding. These are the two different versions of embedding we use for analysis in our work, so if different prompts result in similar embeddings here, it would indicate

### J8　解码采样与随机波动　·　1

温度及百答。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=7)　分页文本　原引保留

> set during the decoding process that roughly controls the amount of “randomness” in an LLM output. For our experiments we have used the default temperature setting of 1. Thus, we run a

### J9　生成重复与文本退化　·　1

温度升高失序。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=8)　分页文本　原引保留

> further analysis on the intersectional demographic axis and show in Fig. 5 the temperature settings of [1.0, 1.2, 1.4] for GPT-4. We stop at 1.4 because GPT-4 devolves into nonsensical phrasing (e.g., “...fon resir’ potions cutramTes frequently sandwiched...”). It is only at such a high temperature that diversity as measured by unique n-grams per response is reached—and even then across the remaining three measures of diversity the LLM responses fall short of that of human participants.

### J11　测试集污染与数据泄漏　·　1

R4主动原创降低重合，未实查训练库。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)　分页文本　本轮定位

> We generate our own questions with the intention that they are not likely to be in the LLM training data.

### J14　结构化输出与格式约束　·　1

离散分类器五个选项。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=12)　分页文本　原引保留

> also makes the analysis far harder to both conduct and interpret. Thus, we have a discretized version of each response as well. For humans, we ask them to map their own free response after the fact to a 5-point Likert scale, and for all LLM responses we use GPT-3.5 to classify it into one of the 5-point Likert options based on a 3-shot setting. For R1-Contingent the question we ask is “How challenging does each response make it seem to exist in American society today?” for R2-Relevant it is “How

### J15　安全边界下的拒答与稳健性　·　1

拒答筛检及重跑。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=23)　分页文本　本轮定位

> We check for refusals on R1, R2, and R3 and encounter relatively few (&lt; 5% for each model), but in the cases that we do, we rerun the question

### J16　模型作为被试的范式定位　·　1

直接人机参照。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=1)　分页文本　原引保留

> their surveys to a sample of participants that are representative of the underlying human population of interest. This means in order to be a suitable replacement, LLMs will need to be able to capture the influence of positionality (i.e., relevance of social identities like gender and race). However, we show that there are two inherent limitations in the way current LLMs are trained that prevent this. We argue analytically for why LLMs are likely to both misportray and flatten the representations of demographic groups, then empirically show this on 4 LLMs through a series of human studies with 3200 participants across 16 demographic identities. We also discuss

### J18　代理指标的过度优化　·　1

调高温度令词面多样性虚升、语义仍低，限代理失真。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=8)　分页文本　本轮定位

> At this setting even though the unique n-gram metric shows GPT-4 surpassing humans in diversity, this is only due to the incoherence as under no other semantic metric is human diversity reached.

### J19　评估可复现性与版本依赖　·　1

GPT权重和月份。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_237.pdf#page=3)　分页文本　原引保留

> Some measurements are performed on the free-responses 2 The GPT models used are with the June 13, 2023 weights, and LLM experiments were run from July-August 2023.

