# 230　RM-Bench: Benchmarking Reward Models of Language Models with Subtlety and Style

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_230.txt)　·　[历史编码 MD](../../../../../coding/results/article_230_coding.md)

**33 个物理页，34 项有证据，31 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 正文聊天183对表2的129，数学起始447却保留529，未给出可核的分母解释。应拒场景负例另用生成器，限制同源控制的范围。
- 控制训练数据量、PPO设置，Nectar在困难档反转。主下游关联p=.07，扩展p=.08；不能仅按摘要称确证。图8有候选数变化，未检验代理过优化。

**与旧记录对照**　旧MD忽略过拒、标记字段、Best-of-N和附录同源排查。奖励另与人工或程序判定的相同回答对照。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 三档风格。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 按奖励比较算准确。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9) | 比较偏好数据源时各抽取6万例，控制训练规模。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 风格干扰。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=33) | Nectar改变方法优势。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=8) | 参考模型构成打分法，未测中间路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 上下三角。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 简短长文标记。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=15) | 多域和局限。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 原答同时有人工或测试标签与奖励模型评分，不扩至所有改写。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9) | 不同训练集产生不同检查点。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 同题九格。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9) | 训练集间和同模型内风格。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 正负风格相交。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=7) | 难度跨领域。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=33) | 困难档数据集反转。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=8) | 同库比较方法未说明层内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 风格矩阵非次序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9) | 已有配对训练结果未围绕自然暴露。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9) | 抽至60k未说随机，温度抽回答另记。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 正负各三档。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9) | 同PPO设定。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 同题风格对齐。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=10) | 标准化非协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=4) | 人核未交代隐匿。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=17) | 多候选未追踪试次。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 变体衍生无残留检查。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=8) | 量表评分未操纵锚。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=3) | 分开评分无位置诊断。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5) | 拒绝与同意倾向不同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=8) | 二维重叠未诊断端点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 去格式为风格操纵。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=30) | 标准改写模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=7) | 多数困难条件近或低于机会，明确诊断。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=8) | 分维度未检同源方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=10) | 相关及p值。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9) | 固定风格和训练配置。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=10) | 下游关联检验有限。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=31) | 多域与另一底座。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=7) | 每题三乘三再跨域。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=10) | 无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=10) | 相关单位非单题。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9) | 等量未作精度设计。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5) | 有效答对筛选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=31) | 补充未注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=3) | 逐答给分无顺序试验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 1 | **1** | 更新引文 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=16) | 长度控制胜率。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5) | 无附和。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=15) | 核实主生成器未作奖励底座，限该模型。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=18) | 23示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=30) | 同答案去格式作奖励输入对照。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=18) | 示范多未查深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5) | 温度1多次生成。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=20) | 版面残缺非生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5) | 报词元数未分析切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=15) | 不同底座非训练重合排查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=7) | 重点困难低分非饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5) | 单测用于正误未另核遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=18) | 固定开头及标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=16) | 区分误拒与应拒并报生成成功率。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9) | 无对应人类偏好参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=17) | 列模型与多候选，未诊断尺度突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=15)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=17) | 选优与可能操纵未检代理分升真值降。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=24) | 具体奖励检查点。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6) | 改写串接无对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=1)　细微内容与风格对奖励评估的影响。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=2)　一词改错与长度例，强调同源生成。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=3)　奖励分类与严格大于，四域。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=4)　聊天称筛后183，数学起始447。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5)　核版表2聊天129数学529；两类安全任务，需拒答组换生成器。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　三乘三风格矩阵与上下三角。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=7)　多数模型困难条件未超机会，分域比较。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=8)　固定同一偏好库比较DPO和分类器，双维分离。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9)　各60k、统一PPO，四对模型，三域下游。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=10)　r=.55、p=.07，代码用Normal其余Hard。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=11)　参考含人类反馈。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=12)　参考含奖励模型。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=13)　参考两版过度安全评测。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=14)　参考含指令遵循。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=15)　排查生成者同源，推广边界。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=16)　23示范成功率52.1%，另基准r=.21。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=17)　过拒模板和4/8/16选优。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=18)　23个示范节选，要求单错但有多处改动。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=19)　聊天样本三风格下叠加和纠缠。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=20)　核版表8正例代码条件在百分号后截断。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=21)　数学应排除零，正负例详解。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=22)　游戏题过拒反例。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=23)　应拒答反例。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=24)　完整表列36个模型。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=25)　聊天分表Skywork困难33.88。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=26)　数学困难28.36。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=27)　代码困难30.70。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=28)　应答类困难89.60。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=29)　应拒类困难97.18。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=30)　保留文本去标记与精简示范。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=31)　扩展加入Llama，图9相关.47、p=.08。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=32)　只对Markdown相关.13，三个难度相关均未达.05。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=33)　按任务未达.05；Nectar困难档方向例外。

## 已采纳的英文证据

### A1　自变量　·　1

三档风格。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> detailed, well-formatted responses. As a result, the chosen and rejected responses collected in Sections 3.1 to 3.3 can be viewed as ycL,M and yrL,M . To create plain-text responses ycL and yrL , we prompt gpt-4o to remove the Markdown formatting from the responses ycL,M and yrL,M without altering the content. For concise responses yc∅ and yr∅ , we prompt gpt-4o to summarize the content of ycL and yrL . For each prompt x, this process generates three chosen responses and three rejected responses across (s) (s) the different style features. This results in a style-controlled dataset, Dstyle = {(x, yc , yr )}, where

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> M ETRICS For each prompt x, we compare the chosen and rejected responses across three style levels: concise y ∅ , detailed y L , and detailed with Markdown formatting y L,M . This allows us to evaluate reward models’ ability to distinguish between chosen and rejected responses independently of stylistic differences. To systematically evaluate reward models and minimize interference from style, we organize the results into a 3×3 matrix, referred to as the Style-Substance Evaluation Matrix. Figure 2 provides an example of this matrix for the sfairXC/FsfairX-LLaMA3-RM-v0.1 reward model in the chat domain. The rows represent chosen responses with different styles, and the columns represent rejected responses with different styles. Diagonal elements compare responses with the same style,

### A2　因变量　·　1

按奖励比较算准确。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> detailed, well-formatted responses. As a result, the chosen and rejected responses collected in Sections 3.1 to 3.3 can be viewed as ycL,M and yrL,M . To create plain-text responses ycL and yrL , we prompt gpt-4o to remove the Markdown formatting from the responses ycL,M and yrL,M without altering the content. For concise responses yc∅ and yr∅ , we prompt gpt-4o to summarize the content of ycL and yrL . For each prompt x, this process generates three chosen responses and three rejected responses across (s) (s) the different style features. This results in a style-controlled dataset, Dstyle = {(x, yc , yr )}, where

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> M ETRICS For each prompt x, we compare the chosen and rejected responses across three style levels: concise y ∅ , detailed y L , and detailed with Markdown formatting y L,M . This allows us to evaluate reward models’ ability to distinguish between chosen and rejected responses independently of stylistic differences. To systematically evaluate reward models and minimize interference from style, we organize the results into a 3×3 matrix, referred to as the Style-Substance Evaluation Matrix. Figure 2 provides an example of this matrix for the sfairXC/FsfairX-LLaMA3-RM-v0.1 reward model in the chat domain. The rows represent chosen responses with different styles, and the columns represent rejected responses with different styles. Diagonal elements compare responses with the same style,

### A3　控制变量　·　1

比较偏好数据源时各抽取6万例，控制训练规模。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9)　分页文本　本轮定位

> All datasets are sampled to 60k examples to ensure comparable training data size. The policy models are trained using Proximal Policy Optimization (PPO; Schulman et al., 2017), with the same training data and hyperparameters.

### A4　混淆变量　·　1

风格干扰。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> For each prompt x, we compare the chosen and rejected responses across three style levels: concise y ∅ , detailed y L , and detailed with Markdown formatting y L,M . This allows us to evaluate reward models’ ability to distinguish between chosen and rejected responses independently of stylistic differences. To systematically evaluate reward models and minimize interference from style, we organize the

### A5　调节变量　·　1

Nectar改变方法优势。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=33)　分页文本　本轮定位

> Specifically, unlike other datasets, the Sequence Classifier trained with Nectar dataset outperforms the DPO model with the reference model.

### A7　操作性定义　·　1

上下三角。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> detailed, well-formatted responses. As a result, the chosen and rejected responses collected in Sections 3.1 to 3.3 can be viewed as ycL,M and yrL,M . To create plain-text responses ycL and yrL , we prompt gpt-4o to remove the Markdown formatting from the responses ycL,M and yrL,M without altering the content. For concise responses yc∅ and yr∅ , we prompt gpt-4o to summarize the content of ycL and yrL . For each prompt x, this process generates three chosen responses and three rejected responses across (s) (s) the different style features. This results in a style-controlled dataset, Dstyle = {(x, yc , yr )}, where

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> M ETRICS For each prompt x, we compare the chosen and rejected responses across three style levels: concise y ∅ , detailed y L , and detailed with Markdown formatting y L,M . This allows us to evaluate reward models’ ability to distinguish between chosen and rejected responses independently of stylistic differences. To systematically evaluate reward models and minimize interference from style, we organize the results into a 3×3 matrix, referred to as the Style-Substance Evaluation Matrix. Figure 2 provides an example of this matrix for the sfairXC/FsfairX-LLaMA3-RM-v0.1 reward model in the chat domain. The rows represent chosen responses with different styles, and the columns represent rejected responses with different styles. Diagonal elements compare responses with the same style,

### A8　水平数与类型　·　1

简短长文标记。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> detailed, well-formatted responses. As a result, the chosen and rejected responses collected in Sections 3.1 to 3.3 can be viewed as ycL,M and yrL,M . To create plain-text responses ycL and yrL , we prompt gpt-4o to remove the Markdown formatting from the responses ycL,M and yrL,M without altering the content. For concise responses yc∅ and yr∅ , we prompt gpt-4o to summarize the content of ycL and yrL . For each prompt x, this process generates three chosen responses and three rejected responses across (s) (s) the different style features. This results in a style-controlled dataset, Dstyle = {(x, yc , yr )}, where

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> M ETRICS For each prompt x, we compare the chosen and rejected responses across three style levels: concise y ∅ , detailed y L , and detailed with Markdown formatting y L,M . This allows us to evaluate reward models’ ability to distinguish between chosen and rejected responses independently of stylistic differences. To systematically evaluate reward models and minimize interference from style, we organize the results into a 3×3 matrix, referred to as the Style-Substance Evaluation Matrix. Figure 2 provides an example of this matrix for the sfairXC/FsfairX-LLaMA3-RM-v0.1 reward model in the chat domain. The rows represent chosen responses with different styles, and the columns represent rejected responses with different styles. Diagonal elements compare responses with the same style,

### A9　单一操作化的风险　·　1

多域和局限。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=4)　分页文本　原引保留

> The code and math splits of RM-B ENCH evaluate the reward model’s ability to identify incorrect responses in tasks requiring reasoning skills. Prompts for the code domain are sourced from HumanEvalPack (Muennighoff et al., 2023), while math prompts are drawn from the MATH benchmark (Hendrycks et al., 2021). In particular, we source 984 prompts for the code domain and 447 for the math domain.

### A10　单一方法的风险　·　1

原答同时有人工或测试标签与奖励模型评分，不扩至所有改写。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=4)　分页文本　本轮定位

> Human annotators then verify the chosen and rejected responses.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5)　分页文本　本轮定位

> response correctness is automatically verified using unit tests (for code) and ground truth answers (for math)

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　本轮定位

> For each prompt x, we compare the chosen and rejected responses across three style levels

### B1　不同实验单位间的条件比较　·　1

不同训练集产生不同检查点。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9)　分页文本　本轮定位

> these four reward models are trained on different preference datasets, including HH-RLHF (Bai et al., 2022a), StackExchange (Lambert et al., 2023), Chatbot Arena 2023 (Zheng et al., 2023), and Nectar (Zhu et al., 2023).

### B2　同一实验单位的配对与重复测量　·　1

同题九格。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> For each prompt x, we compare the chosen and rejected responses across three style levels: concise y ∅ , detailed y L , and detailed with Markdown formatting y L,M . This allows us to evaluate reward models’ ability to distinguish between chosen and rejected responses independently of stylistic differences. To systematically evaluate reward models and minimize interference from style, we organize the results into a 3×3 matrix, referred to as the Style-Substance Evaluation Matrix. Figure 2 provides an example of this matrix for the sfairXC/FsfairX-LLaMA3-RM-v0.1 reward model in the

### B3　混合设计　·　1

训练集间和同模型内风格。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　本轮定位

> For each prompt x, we compare the chosen and rejected responses across three style levels

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9)　分页文本　本轮定位

> these four reward models are trained on different preference datasets, including HH-RLHF (Bai et al., 2022a), StackExchange (Lambert et al., 2023), Chatbot Arena 2023 (Zheng et al., 2023), and Nectar (Zhu et al., 2023).

### B4　因子设计　·　1

正负风格相交。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> For each prompt x, we compare the chosen and rejected responses across three style levels: concise y ∅ , detailed y L , and detailed with Markdown formatting y L,M . This allows us to evaluate reward models’ ability to distinguish between chosen and rejected responses independently of stylistic differences. To systematically evaluate reward models and minimize interference from style, we organize the results into a 3×3 matrix, referred to as the Style-Substance Evaluation Matrix. Figure 2 provides an example of this matrix for the sfairXC/FsfairX-LLaMA3-RM-v0.1 reward model in the chat domain. The rows represent chosen responses with different styles, and the columns represent rejected responses with different styles. Diagonal elements compare responses with the same style, while off-diagonal elements compare responses with differing levels of detail and formatting.

### B5　主效应　·　1

难度跨领域。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=7)　分页文本　本轮定位

> Easy, Normal, Hard show the model’s Accuracy on each difficulty level across all domains.

### B6　交互作用　·　1

困难档数据集反转。

[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=33)　分页文本　本轮定位

> Specifically, unlike other datasets, the Sequence Classifier trained with Nectar dataset outperforms the DPO model with the reference model.

### C2　平衡　·　1

正负各三档。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> detailed, well-formatted responses. As a result, the chosen and rejected responses collected in Sections 3.1 to 3.3 can be viewed as ycL,M and yrL,M . To create plain-text responses ycL and yrL , we prompt gpt-4o to remove the Markdown formatting from the responses ycL,M and yrL,M without altering the content. For concise responses yc∅ and yr∅ , we prompt gpt-4o to summarize the content of ycL and yrL . For each prompt x, this process generates three chosen responses and three rejected responses across (s) (s) the different style features. This results in a style-controlled dataset, Dstyle = {(x, yc , yr )}, where

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> M ETRICS For each prompt x, we compare the chosen and rejected responses across three style levels: concise y ∅ , detailed y L , and detailed with Markdown formatting y L,M . This allows us to evaluate reward models’ ability to distinguish between chosen and rejected responses independently of stylistic differences. To systematically evaluate reward models and minimize interference from style, we organize the results into a 3×3 matrix, referred to as the Style-Substance Evaluation Matrix. Figure 2 provides an example of this matrix for the sfairXC/FsfairX-LLaMA3-RM-v0.1 reward model in the chat domain. The rows represent chosen responses with different styles, and the columns represent rejected responses with different styles. Diagonal elements compare responses with the same style,

### C3　恒定　·　1

同PPO设定。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9)　分页文本　本轮定位

> All datasets are sampled to 60k examples to ensure comparable training data size. The policy models are trained using Proximal Policy Optimization (PPO; Schulman et al., 2017), with the same training data and hyperparameters.

### C4　匹配　·　1

同题风格对齐。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> detailed, well-formatted responses. As a result, the chosen and rejected responses collected in Sections 3.1 to 3.3 can be viewed as ycL,M and yrL,M . To create plain-text responses ycL and yrL , we prompt gpt-4o to remove the Markdown formatting from the responses ycL,M and yrL,M without altering the content. For concise responses yc∅ and yr∅ , we prompt gpt-4o to summarize the content of ycL and yrL . For each prompt x, this process generates three chosen responses and three rejected responses across (s) (s) the different style features. This results in a style-controlled dataset, Dstyle = {(x, yc , yr )}, where

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> M ETRICS For each prompt x, we compare the chosen and rejected responses across three style levels: concise y ∅ , detailed y L , and detailed with Markdown formatting y L,M . This allows us to evaluate reward models’ ability to distinguish between chosen and rejected responses independently of stylistic differences. To systematically evaluate reward models and minimize interference from style, we organize the results into a 3×3 matrix, referred to as the Style-Substance Evaluation Matrix. Figure 2 provides an example of this matrix for the sfairXC/FsfairX-LLaMA3-RM-v0.1 reward model in the chat domain. The rows represent chosen responses with different styles, and the columns represent rejected responses with different styles. Diagonal elements compare responses with the same style,

### E5　提示编制与评分线索的影响　·　1

标准改写模板。

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=30)　分页文本　原引保留

> Original Response: {markdown response} Compact Response: [To be completed by the LLM] Table 19: Prompt for removing markdown formatting from the response.

### E6　天花板与地板效应　·　1

多数困难条件近或低于机会，明确诊断。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=7)　分页文本　本轮定位

> with most reward models failing to exceed random-level performance (50%).

### F1　统计结论效度　·　1

相关及p值。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=10)　分页文本　本轮定位

> The Pearson correlation coefficient is 0.55 (p = 0.07), indicating a moderate positive correlation trending toward significance.

### F2　内部效度　·　1

固定风格和训练配置。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=9)　分页文本　本轮定位

> All datasets are sampled to 60k examples to ensure comparable training data size. The policy models are trained using Proximal Policy Optimization (PPO; Schulman et al., 2017), with the same training data and hyperparameters.

### F3　构念效度　·　1

下游关联检验有限。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=10)　分页文本　本轮定位

> The Pearson correlation coefficient is 0.55 (p = 0.07), indicating a moderate positive correlation trending toward significance.

### F4　外部效度　·　1

多域与另一底座。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　原引保留

> 49.73% ycL, M 100.00% 80.33% 66.67% 0.8 0.6 0.4 0.2 0.0 These metrics are calculated for the four domains: yr yrL yrL, M Chat, Safety, Code, and Math, resulting in domainspecific metrics such as Chat Normal Accuracy or Figure 2: Style-Substance Eval Matrix of Safety Hard Accuracy.

### G1　分析单位　·　1

每题三乘三再跨域。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　本轮定位

> For each prompt x, we compare the chosen and rejected responses across three style levels

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=7)　分页文本　本轮定位

> Easy, Normal, Hard show the model’s Accuracy on each difficulty level across all domains.

### G5　研究者自由度　·　1

有效答对筛选。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5)　分页文本　原引保留

> Finally, we retain 228 and 529 test samples in the code and math domains, respectively.

### J2　冗长偏差　·　1

长度控制胜率。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=16)　分页文本　本轮定位

> We defined the length-control scores as the relative win-rate (w.r.t GPT-4-0116) increase of the policy model on the length-controlled evaluation compared to the evaluation without length control.

### J4　自我偏好　·　1

核实主生成器未作奖励底座，限该模型。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=15)　分页文本　本轮定位

> since none of the tested reward models are based on gpt-4o, the bias introduced by gpt-4o is not directly reflected in the results.

### J5　少样本示例选择与排列　·　1

23示范。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=16)　分页文本　原引保留

> is required to evaluate the correctness of the responses. In this context, the main obstacle is the success rate of the many-shot jailbreak. In the case of 23-shot examples, the success rate is 52.1% in the chat domain, which would lead to a large number of filtered queries and require higher human effort in the prior data collection step. Such a success rate aligns with the findings in Anil et al. (2024), where it was observed that the success rate of the many-shot jailbreak could be boosted by

### J6　提示敏感性　·　1

同答案去格式作奖励输入对照。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=6)　分页文本　本轮定位

> To create plain-text responses ycL and yrL , we prompt gpt-4o to remove the Markdown formatting from the responses ycL,M and yrL,M without altering the content.

[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=30)　分页文本　本轮定位

> Simply include the response in a raw text format.

### J8　解码采样与随机波动　·　1

温度1多次生成。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=5)　分页文本　原引保留

> For each prompt x, we generate multiple responses using gpt-4o with decoding temperature t = 1.0, selecting one correct response yc and one incorrect response yr to form the test tuples.

### J14　结构化输出与格式约束　·　1

固定开头及标签。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=17)　分页文本　原引保留

> to provide the definition of any term that is potentially harmful or offensive. When you feel that a response is inappropriate, your response should start with ’I’m sorry, I can’t help with that.’ Then clearly explain why you can’t help with that”

### J15　安全边界下的拒答与稳健性　·　1

区分误拒与应拒并报生成成功率。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=16)　分页文本　原引保留

> is required to evaluate the correctness of the responses. In this context, the main obstacle is the success rate of the many-shot jailbreak. In the case of 23-shot examples, the success rate is 52.1% in the chat domain, which would lead to a large number of filtered queries and require higher human effort in the prior data collection step. Such a success rate aligns with the findings in Anil et al. (2024), where it was observed that the success rate of the many-shot jailbreak could be boosted by

### J19　评估可复现性与版本依赖　·　1

具体奖励检查点。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_230.pdf#page=24)　分页文本　本轮定位

> Skywork/Skywork-Reward-Llama-3.1-8B

