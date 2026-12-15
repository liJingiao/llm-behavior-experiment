# 234　Talking Heads: Understanding Inter-layer Communication in Transformer Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_234.txt)　·　[历史编码 MD](../../../../../coding/results/article_234_coding.md)

**47 个物理页，32 项有证据，33 项证据不足。** 本轮新增 12 项，撤回 1 项。

## 操作与证据边界

- 姓名顺序反转改变8.10.1缩放效应方向。原文图层混入隐藏字符，核版两组各100。清单每长度250的说法只涉及3至20，附图另有2。图1抽取层的5000非可见图题。
- 正文三维向量列8.6.10，图4及单头附图主分量为8.10.1，图11把8.6.10列对照，分开保留。按正确索引设置空间位置，改善依赖已知答案。

**与旧记录对照**　旧表对位置相关的调节、模板与随机起句需区分。没有按等义格式分报的稳健性结果。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=6) | 缩放替换。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7) | 交换正确率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 同数据测试全部空间点。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 排除简单照序复制。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7) | 姓名顺序调节方向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 位置经抑制通道到复制行为。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 清单留一。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 每轴十步长。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7) | 权重和行为。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7) | 权重分析与行为并非重评同答。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 不同长度的独立提示组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 同库逐点运行。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 长度组间加库内重复。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 网格全组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=17) | 在两种姓名顺序的IOI任务总体上比较组件版本平均抑制分。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7) | 顺序反转改变作用。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7) | 位置等额非层内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7) | 两序等额未说明单位内重复轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18) | 预训练步跟踪非外生变化。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16) | 句首随机。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7) | 核版IO和S1各100次居首。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 同整套提示和读出。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18) | 唯一差别为名字位置。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=23) | 反事实配对未协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=9) | 已知正确索引，未述盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18) | 权重训练轨迹非试次适应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 列表内重复非跨试次。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 坐标非量尺。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 末项偏好。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 无正向表态。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=5) | 抑制分非评分风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 防照抄非泄漏预期。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16) | 限两句采购模板及固定起句池。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=22) | 复制测试的极值用于鉴别功能，未诊断表现受限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=6) | 无同源偏差分析。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=17)、[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=44) | 图9、10箱线及作者说明，不明误差类型。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=17) | 控制头。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7) | 行为与权重收敛。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=15) | 更大模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=30) | 逐例注意和平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=30) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=30) | 逐例展示无材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 无功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=21) | 排除7.3原因、强注意筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=19) | 新探索无注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 列表检索非选择题槽位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 无文本偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 无迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 无裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16) | 清单非示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **0** | 撤回 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16) | 随机起句和两句异形未对等义模板作稳健性比较。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=31) | 跨上下文长度检验中间项目受挤，限合成列表。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16) | 随机起句不是解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16) | 重复是任务输入。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=24) | 分析多词元短语首尾错位对测量影响，未修正。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18) | 开放文本举例未查重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=14) | 无基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16) | 无附加指令检验。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16) | 指定下一个词元为缺失项。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=45) | 风险声明非拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8) | 清单合成，无人类范式来源。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18) | 尺度衰减与训练过程形成，未排指标伪突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=9) | 借助真值干预非优化代理分。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=24) | 144个检查点。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16) | 两句一次。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=1)　低秩通道与清单位置。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=2)　GPT2与Pythia、查询和输出。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=3)　核图1清单例及IOI三类组合。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=4)　组合分与SVD。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=5)　8.6.2超均值五标准差，抑制分定义。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=6)　逐一清零，7.3例外。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)　核图4及下文两序各100，FLDD97.5%与交换35%。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　每长度250，置乱抑制模式匹配，三维网格。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=9)　按真值索引，三项64%至86%。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=10)　结构与编辑讨论。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=11)　参考含路径补丁。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=12)　参考含子空间错觉。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=13)　参考含提示格式。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=14)　RoPE适用边界、尺寸与衰减。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=15)　图6至8四模型、重复投影。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16)　核图9箱线；22个物体，句首随机。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=17)　核图10箱线和11控制头，无可见额外换模板结果。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18)　开放语料、Pythia 6.6至9.5路径，144检查点。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=19)　成对位置可分性与权重发现。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=20)　寻找与9.9相连的新通路。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=21)　筛强注意，6.2分散，聚焦8.3。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=22)　排除复制和抑制功能。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=23)　84动名配对和8.3干预。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=24)　核图18，跨训练步加减，短语末尾与复制开头不同。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=25)　分解前后、键组合与3至10及20项。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=26)　8.3开放文本激活例。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=27)　6.1开放文本激活例。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=28)　6.7开放文本激活例。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=29)　四处离群组件。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=30)　合适名词35%对5%，干预9%至12%但不一致。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=31)　核图27八与十项有伪影。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=32)　核图28两物体四个分量。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=33)　核图29三物体缩放。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=34)　核图30四物体位置曲线。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=35)　核图31五物体首尾。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=36)　核图32六物体注意曲线。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=37)　核图33七物体8.10.1末端高。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=38)　核图34八物体中间密集。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=39)　核图35九物体首末。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=40)　核图36十物体；每库约12小时。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=41)　核对清单主张。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=42)　局限及复现声明。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=43)　脚本声明。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=44)　作者确认含误差条及随机头对照。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=45)　伦理与影响。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=46)　资产与许可。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=47)　无众包。

## 已采纳的英文证据

### A1　自变量　·　1

缩放替换。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=6)　分页文本　原引保留

> 4.1 Interventions on Communication Channels In order to better understand the representations passed through communication channels, we design interventions that add to or replace information from certain heads with vectors that lie on the output space of communication channels.

### A2　因变量　·　1

交换正确率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)　分页文本　原引保留

> To address this, we measure the Fractional Logit Difference Decrease (FLDD) and Interchange Accuracy of patching the subspaces in the inhibition channel between minimally different IOI examples.

### A3　控制变量　·　1

同数据测试全部空间点。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> We run the entire dataset with the inhibition components set at this point, and the color represents the index of the object that the mover head attends most to.

### A4　混淆变量　·　1

排除简单照序复制。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> By shuffling the second list and using a different sentence format, simple mechanisms (like pattern matching with induction heads) can not be relied on solely to solve the task.

### A5　调节变量　·　1

姓名顺序调节方向。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)　分页文本　本轮定位

> downscaling 8.10.1 only increases inhibition when S1 is first, and decreases it when IO is first.

### A6　中介变量　·　1

位置经抑制通道到复制行为。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)　分页文本　原引保留

> has a real effect on the output behavior. Additionally, Makelov et al. [2024] argue that interventions on subspaces, such as the case here, are prone to a subspace illusion in which the effect is not what it seems. To address this, we measure the Fractional Logit Difference Decrease (FLDD) and Interchange Accuracy of patching the subspaces in the inhibition channel between minimally different IOI examples. GPT2-Small achieves an FLDD of 97.5% and and interchange accuracy of 35%.

### A7　操作性定义　·　1

清单留一。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> Each example first mentions N objects, then N-1, and the model must predict the missing item. We create a dataset of 250 prompts for each value of N from 3 to 20.

### A8　水平数与类型　·　1

每轴十步长。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> We test in increments of 10 from [-100, 100] along each axis, including every combination.

### A9　单一操作化的风险　·　1

权重和行为。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=6)　分页文本　本轮定位

> Thus, we have both behavioral and weight based evidence converging on the interpretation of these subspaces as meaningful communication channels.

### B1　不同实验单位间的条件比较　·　1

不同长度的独立提示组。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> Each example first mentions N objects, then N-1, and the model must predict the missing item. We create a dataset of 250 prompts for each value of N from 3 to 20.

### B2　同一实验单位的配对与重复测量　·　1

同库逐点运行。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> We run the entire dataset with the inhibition components set at this point, and the color represents the index of the object that the mover head attends most to.

### B3　混合设计　·　1

长度组间加库内重复。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> We run the entire dataset with the inhibition components set at this point, and the color represents the index of the object that the mover head attends most to.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> Each example first mentions N objects, then N-1, and the model must predict the missing item. We create a dataset of 250 prompts for each value of N from 3 to 20.

### B4　因子设计　·　1

网格全组合。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> We test in increments of 10 from [-100, 100] along each axis, including every combination.

### B5　主效应　·　1

在两种姓名顺序的IOI任务总体上比较组件版本平均抑制分。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=17)　分页文本　本轮定位

> we retain close to have of the average inhibition score (0.7 to 0.3).

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=17)　分页文本　本轮定位

> the average inhibition score is only 0.04.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)　分页文本　本轮定位

> Our dataset contains 200 examples from the IOI task. We have 100 examples where the IO token

### B6　交互作用　·　1

顺序反转改变作用。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)　分页文本　本轮定位

> downscaling 8.10.1 only increases inhibition when S1 is first, and decreases it when IO is first.

### C1　随机化　·　1

句首随机。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16)　分页文本　本轮定位

> The first sentence can start a few ways, chosen randomly:

### C2　平衡　·　1

核版IO和S1各100次居首。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)　分页文本　本轮定位

> Our dataset contains 200 examples from the IOI task. We have 100 examples where the IO token

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)　分页文本　本轮定位

> where the S1 token comes first

### C3　恒定　·　1

同整套提示和读出。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> We run the entire dataset with the inhibition components set at this point, and the color represents the index of the object that the mover head attends most to.

### C4　匹配　·　1

唯一差别为名字位置。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=7)　分页文本　原引保留

> has a real effect on the output behavior. Additionally, Makelov et al. [2024] argue that interventions on subspaces, such as the case here, are prone to a subspace illusion in which the effect is not what it seems. To address this, we measure the Fractional Logit Difference Decrease (FLDD) and Interchange Accuracy of patching the subspaces in the inhibition channel between minimally different IOI examples. GPT2-Small achieves an FLDD of 97.5% and and interchange accuracy of 35%. 7

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18)　分页文本　原引保留

> ends up around the origin. Since we have minimal pairs of examples that differ only in the position of the name that should be inhibited, we can measure the Separability of the inhibition component 18

### E1　位置与顺序偏差　·　1

末项偏好。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　原引保留

> Now that we have established the existence of communication channels and their causal role in model behavior, we can revisit our motivating example on prompt sensitivity in the Laundry List task. Figure 1 shows an example of the task and an example of an arbitrary seeming failure to minor variation in the order of presented items. In this section, we explore the hypothesis that the inhibition communication channel presented so far plays a critical role in how the model selects the right context

### E5　提示编制与评分线索的影响　·　1

限两句采购模板及固定起句池。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16)　分页文本　本轮定位

> Each input is two sentences (see Figure 1 for an example). The first sentence lists objects that need to be purchased and the second describes the order that they are to be bought in, with the next token prediction being the item from the first list that is to be bought last.

### F1　统计结论效度　·　1

图9、10箱线及作者说明，不明误差类型。

[p.44](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=44)　分页文本　本轮定位

> We include error bars in out inhibition score measurements and include controls for experiments on specific heads by including random heads

### F2　内部效度　·　1

控制头。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=17)　分页文本　原引保留

> Figure 11: We intervene on the forward pass of the model by replacing the output of some attention head as the vector obtained by scaling a component vector by some scalar α. By doing so, the actual attention head pattern has no effect on the downstream performance. We show the inhibition

### F3　构念效度　·　1

行为与权重收敛。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=6)　分页文本　本轮定位

> Thus, we have both behavioral and weight based evidence converging on the interpretation of these subspaces as meaningful communication channels.

### F4　外部效度　·　1

更大模型。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=14)　分页文本　原引保留

> to wonder whether the inability to handle more objects in context goes away with model scale. In Figure 6, we show that even up to 6.9B parameters, OPT [Zhang et al., 2022] and Pythia models also struggle with increasingly many objects, although degrade more slowly with scale. Regardless,

### G1　分析单位　·　1

逐例注意和平均。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=17)　分页文本　原引保留

> Figure 10: Effect on the inhibition score when removing components from the inhibition heads. If we only take the top-1 composing heads that affect the inhibition score (circled in Figure 2) we retain close to have of the average inhibition score (0.7 to 0.3). If we only use the component matrices that correspond to the 0th singular value of the inhibition heads, which represents the subspace most strongly written to by the head, the average inhibition score is only 0.04. Recall that a negative inhibition score means placing more attention on the subject rather than IO token.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=30)　分页文本　原引保留

> Noun Typelike ‘I saw the book. I am reading the’, Figure 25: When predicting the continuation of sentences Loading [MathJax]/extensions/MathMenu.js head 8.3 is attends much more strongly to the given noun (book) when the verb is appropriate vs. inappropriate (e.g., eating). The average attention score is around 35% for likely nouns and around 5% for unlikely nouns.

### G5　研究者自由度　·　1

排除7.3原因、强注意筛选。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=8)　分页文本　本轮定位

> We leave out 7.3 because we found that it changes inhibition performance the least

### J7　长上下文信息位置效应　·　1

跨上下文长度检验中间项目受挤，限合成列表。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=31)　分页文本　本轮定位

> As we add objects, a new ‘slice’ of the space is allocated (not always visible) for attention to that object until the middle set of objects is squeezed into a small neighborhood of the space.

### J10　分词效应　·　1

分析多词元短语首尾错位对测量影响，未修正。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=24)　分页文本　本轮定位

> One reason is because of multitoken phrases; e.g., for phrases like “the corridor", 8.3 will attend consistently to the last token in the phrase, here “corridor". But if 9.9 is to copy this phrase, it should attend to “the", not corridor.

### J14　结构化输出与格式约束　·　1

指定下一个词元为缺失项。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16)　分页文本　本轮定位

> Each input is two sentences (see Figure 1 for an example). The first sentence lists objects that need to be purchased and the second describes the order that they are to be bought in, with the next token prediction being the item from the first list that is to be bought last.

### J17　能力变化与指标阈值　·　1

尺度衰减与训练过程形成，未排指标伪突变。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=14)　分页文本　本轮定位

> OPT [Zhang et al., 2022] and Pythia models also struggle with increasingly many objects, although degrade more slowly with scale.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18)　分页文本　本轮定位

> Because Pythia releases 144 intermediate checkpoints (per 1000 steps), we can track the emergence of the inhibition head during training.

### J19　评估可复现性与版本依赖　·　1

144个检查点。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=18)　分页文本　本轮定位

> Because Pythia releases 144 intermediate checkpoints (per 1000 steps), we can track the emergence of the inhibition head during training.


## 未采纳的线索及排除依据

### J6　提示敏感性　·　0

随机起句和两句异形未对等义模板作稳健性比较。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_234.pdf#page=16)　分页文本　本轮定位

> The first sentence can start a few ways, chosen randomly:

