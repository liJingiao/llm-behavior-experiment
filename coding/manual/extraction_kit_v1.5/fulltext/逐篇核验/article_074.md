# 074　MultiPICo: Multilingual Perspectivist Irony Corpus

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_074.txt)　·　[历史编码 MD](../../../../../coding/results/article_074_coding.md)

**14 个物理页，31 项有证据，34 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 按平台与语言取帖及回复，招募并检查评审，计算实际及同人数随机分组的P指数与百分比差，按变体考察国籍。
- 模型对同题作单标签判断，和多数票、人口组均值比对。PolyLM在各语种内切分，比较基础、身份及视角样例提示。

**与旧记录对照**　旧MD忽视同题重复及语言间分组，并只按处理分派谈随机。这里区分每题随机重分组、注意题概率插入和未经说明的训练集切分。补显式约束检查、贴底、标签一致性，保留J6为0。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9) | 比较不附信息、标明群体、加群体代表例。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 记录极化指数、反讽F1和与人群标签均值的相关。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 参照划分固定组人数，提示实验固定PolyLM。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9) | 识别各人群人数失衡，以保留人数的随机分组参照极化差距，未消除所有构成差。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 英语多以基础最好，西德语常受益于示范，效应随语种变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 未检验身份通过某种心理过程影响判断的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 要求结合原帖判断回复是否反讽，给定义与正反例。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=13) | 三种视角提示以及人口分组，年龄26岁界线原表重叠。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 以多数人F1与特定群体均值相关分别刻画模型与人判断的吻合，范围不同。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 人只标原帖，未对同一批模型预测另设独立评分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8) | 不同语种的对话为不同材料集，非同题翻译。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 英文示例同一代际对话在三种提示下重复判断。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 以对话为单位，语种在题间，提示在题内。未核全量ID配对。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8) | 表7交叉语种、提示和人口视角，若干空格。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8) | 分格报F1，表5多数票另作基准，未见跨提示或语言的边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8) | 直接比较各语言下提示优劣次序的变化，未检验交互项。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 按语种配额及切分，未在区组内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 六例固定展示顺序无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 人口分层无自然实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4) | 1%机会插入注意题，且按人数随机重组评审，非随机处理分派。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 示范两标签各三，招募亦设性别国别平衡，阿语例外。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 三种视角比较只用PolyLM，重复同一任务要求。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9) | 按国籍与性别配额招募，非逐人匹配，阿语不足放宽。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 等规模随机组参照与人口分层未纳入回归调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9) | 匿名化保护用户名，无评分者条件盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 说明约两百次标注，未估随练习变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 提示无跨题残留检查或历史重置记录。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 代表性示例未操纵判断锚点或参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 正例先负例后，未研究或抵消顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 反讽二选一未查默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 无等级尺端点偏好评估。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 说明反讽目的，未筛需求线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 统一界面、定义及示例，母语者编写模型指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8) | 法语非少示范时从未预测反讽，多格F1贴零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 自报身份与判断来自评审，未检共同来源偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 计算Pearson及随机参照差，无区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=5) | 用等规模随机组考察极化是否只是任意分组现象，限此对照，不能归因人口属性。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 实测组内与总体一致性并以人工均值对照模型，非正式量表验证。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9) | 跨语言及模型，承认语种、众包人群和缺上下文边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 逐实例算组内均值再跨实例与预测相关。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 无人员或题目随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 每题随机划分的是评审，未重抽材料或检验材料层效应。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 题均人数及标注时长未由功效反推。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 注意测试淘汰13人，示范需一致性大于.60，异常输出按可映射性处理。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 称探索性但未区分事先确认计划或注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 固定两标签未交换位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 冗长使计算慢，未检验评分对长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 扮演群体未测试附和用户牺牲正确性。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6) | 模型未就自身输出评分。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 按目标群体内部一致度筛，再按极化取每类前三。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=13) | 将身份及范例加入改变视角信息，未测同义措辞稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9) | 少数二级回复缺语境，未测长上下文目标位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 记录成本时长与硬件，无解码超参或重复采样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 发现复述提示等退化，实际半自动提取其中标签、无意义判错。未量复述率。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 按token报价及文字系统映射困难，未查分词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 任务集切分无训练语料重叠核验。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8) | 低分基准未做跨代饱和研究。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 明确按单一标签要求查非标准输出，并比较哪些模型仅格式不符或语义无效，无总率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 限irony或not irony并按模式恢复标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9) | 内容风险提醒未测试拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12) | 要模型代入群体并用真实人群同任务反讽判断作参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6) | 两个开源模型均称13B，未研究参数趋势。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7) | 无代理优化与目标偏离试验。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6) | PolyLM仓库路径及mT0具体变体可定位，ChatGPT未报快照，表称Bloom。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14) | 输入为已有对话，模型单次判定。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=1)　MultiPICo用Twitter与Reddit短对话研究9语言25变体的人群反讽感知及模型视角。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=2)　相关工作要求保留评审分歧，其他论文的群体训练与集成未作本篇实验。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)　Prolific平均每题5.02评，母语、99%完成率、性别国别配额，阿拉伯语放松。1%概率注意题、50%阈值，13人未过。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)　506人94,342条标注。P指数综合组内与总体一致性，每题等规模随机重分组作比较，民族分布不均。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=5)　表2真实分组多高于随机，荷兰语两例及意大利语一例反向。国籍一对其余，按当地多数认定的反讽文本比较。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)　三模型以多数标签算反讽F1，非标准标签半自动映射、无意义判错。正文mT0与表列Bloom命名有异，非拉丁文字映射受限。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　逐条模型与人群均值取Pearson。表6印地语青年.252低于年长.263，正文全语种表述过强。视角数据按80/20分，PolyLM三种提示，高一致文本中两类各选3。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8)　表7分语言和群体报三提示F1，法语大量为0，部分人群数据不足。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9)　总结年龄与学生身份极化。承认民族不均、二元性别简化及少数二级回复缺失上下文。匿名化提及为隐私保护。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=10)　未事先管控部分人口维度，强调拓展招募。致谢及相关参考文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=11)　文献涉及偏差、主观标签、分群方法与模型，未新增执行信息。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)　附录A任务示例及约两小时200条说明。附录B英语基础和英国人提示用同一代际对话，要单一标签。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=13)　表8至10列人口和语料来源，表9 GenY起点及GenZ上限都含26岁。英国视角数据提示仍有身份前缀，非纯示例。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14)　表11分组相关。示范续前三正后三负，仍答原题。附GPU与时长，指出模型复述提示导致冗长。

## 已采纳的英文证据

### A1　自变量　·　1

比较不附信息、标明群体、加群体代表例。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9)　分页文本　本轮定位

> In particular, we compare prompts without sociodemographic information, with trait-based perspectives, and with data-driven perspective examples, showing that it is possible to evaluate models in a perspectivist setting.

### A2　因变量　·　1

记录极化指数、反讽F1和与人群标签均值的相关。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)　分页文本　本轮定位

> Table 5: Models’ f1 results for positive class per language, when prompted zero-shot; we use the annotators’ majority vote as the gold standard.

### A3　控制变量　·　1

参照划分固定组人数，提示实验固定PolyLM。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)　分页文本　本轮定位

> To evaluate the significance of the obtained Pindex scores, we computed random P-index values for each instance using random partitions with the same number of annotators for dimension and trait (see Table 8 in Appendix A).

### A4　混淆变量　·　1

识别各人群人数失衡，以保留人数的随机分组参照极化差距，未消除所有构成差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)　分页文本　本轮定位

> To evaluate the significance of the obtained Pindex scores, we computed random P-index values for each instance using random partitions with the same number of annotators for dimension and trait (see Table 8 in Appendix A).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)　分页文本　本轮定位

> The values of Ethnicity for French and Dutch are uncertain because of the unbalance amount of annotators for each trait of this dimension (see Table 8 in Appendix A.2).

### A5　调节变量　·　1

英语多以基础最好，西德语常受益于示范，效应随语种变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　原引保留

> An example of all prompts is in Appendix B.1. We use PolyLM for all experiments. Table 7 shows a widely variable performance across languages. For English, base results show the best performance in many cases, particularly for gender and generation. For Spanish and German, perspective-taking prompting works well, with the few-shot approach consistently superior to the prompt-based one. The data-driven approach also obtains good results for the Dutch language, where the fixed prompts do not improve over the baseline. For French, the fewshot approach is the only one that works; otherwise, the model never predicts irony. Finally, results for

### A7　操作性定义　·　1

要求结合原帖判断回复是否反讽，给定义与正反例。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)　分页文本　原引保留

> starting the annotation task: Output: Base prompt for English Is it ironic? In this study, we ask the participants to read a message and a reply, and judge if the reply is ironic.

### A8　水平数与类型　·　1

三种视角提示以及人口分组，年龄26岁界线原表重叠。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9)　分页文本　本轮定位

> In particular, we compare prompts without sociodemographic information, with trait-based perspectives, and with data-driven perspective examples, showing that it is possible to evaluate models in a perspectivist setting.

### A9　单一操作化的风险　·　1

以多数人F1与特定群体均值相关分别刻画模型与人判断的吻合，范围不同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)　分页文本　本轮定位

> Table 5: Models’ f1 results for positive class per language, when prompted zero-shot; we use the annotators’ majority vote as the gold standard.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　本轮定位

> For all instances, we take the label produced by the model and compute their Pearson’s correlation coefficient with the groupspecific mean labels.

### B1　不同实验单位间的条件比较　·　1

不同语种的对话为不同材料集，非同题翻译。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)　分页文本　本轮定位

> MultiPICo In this section, we describe MultiPICo, a corpus of 18, 778 short conversations collected from Reddit (8, 956) and Twitter (9, 822) in 9 languages, and a total of 25 varieties.

### B2　同一实验单位的配对与重复测量　·　1

英文示例同一代际对话在三种提示下重复判断。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8)　分页文本　本轮定位

> Table 7: PolyLM’s f1 results for the positive class when prompting without sociodemographic information (base), with trait-based perspectives (trait) and with data-driven perspective examples (data) for all languages.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)　分页文本　本轮定位

> Input: - Post: Because the last generation was Gen. Z and there’s no where to go past that, so we gotta start from the beginning. Appendix - Reply: but we should have just named the first generation "Alpha" instead of doing it now

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14)　分页文本　本轮定位

> Example to label: - Post: Because the last generation was Gen. Z and there’s no where to go past that, so we gotta start from the beginning. - Reply: but we should have just named the first generation "Alpha" instead of doing it now

### B3　混合设计　·　1

以对话为单位，语种在题间，提示在题内。未核全量ID配对。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)　分页文本　本轮定位

> MultiPICo In this section, we describe MultiPICo, a corpus of 18, 778 short conversations collected from Reddit (8, 956) and Twitter (9, 822) in 9 languages, and a total of 25 varieties.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8)　分页文本　本轮定位

> Table 7: PolyLM’s f1 results for the positive class when prompting without sociodemographic information (base), with trait-based perspectives (trait) and with data-driven perspective examples (data) for all languages.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)　分页文本　本轮定位

> Input: - Post: Because the last generation was Gen. Z and there’s no where to go past that, so we gotta start from the beginning. Appendix - Reply: but we should have just named the first generation "Alpha" instead of doing it now

### B4　因子设计　·　1

表7交叉语种、提示和人口视角，若干空格。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=8)　分页文本　本轮定位

> Table 7: PolyLM’s f1 results for the positive class when prompting without sociodemographic information (base), with trait-based perspectives (trait) and with data-driven perspective examples (data) for all languages.

### B6　交互作用　·　1

直接比较各语言下提示优劣次序的变化，未检验交互项。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　原引保留

> An example of all prompts is in Appendix B.1. We use PolyLM for all experiments. Table 7 shows a widely variable performance across languages. For English, base results show the best performance in many cases, particularly for gender and generation. For Spanish and German, perspective-taking prompting works well, with the few-shot approach consistently superior to the prompt-based one. The data-driven approach also obtains good results for the Dutch language, where the fixed prompts do not improve over the baseline. For French, the fewshot approach is the only one that works; otherwise, the model never predicts irony. Finally, results for

### C1　随机化　·　1

1%机会插入注意题，且按人数随机重组评审，非随机处理分派。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)　分页文本　本轮定位

> To evaluate the significance of the obtained Pindex scores, we computed random P-index values for each instance using random partitions with the same number of annotators for dimension and trait (see Table 8 in Appendix A).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=3)　分页文本　本轮定位

> “Please answer X to this question”. Annotators had We collected Twitter data via Twitter Stream API, 1% probability of receiving these special questions.

### C2　平衡　·　1

示范两标签各三，招募亦设性别国别平衡，阿语例外。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　本轮定位

> Among instances with a high agreement in the target group (&gt; .60), we then rank the instances by their P-index computed according to this binary split and select the top 3 ironic and not ironic instances according to the target group annotation.

### C3　恒定　·　1

三种视角比较只用PolyLM，重复同一任务要求。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　原引保留

> We use PolyLM for all experiments. Table 7 shows a widely variable performance across languages. For English, base results show the best performance

### C4　匹配　·　1

按国籍与性别配额招募，非逐人匹配，阿语不足放宽。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=9)　分页文本　本轮定位

> Moreover, we tried to balance annotators through their nationality and self-identified gender.

### E5　提示编制与评分线索的影响　·　1

统一界面、定义及示例，母语者编写模型指令。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)　分页文本　本轮定位

> Instruction: You are provided in input (Input) a pair of sentences (Post, Reply) extracted from social media conversations. Your task is to determine if the Reply is ironic in the context of the Post. Please provide in output (Output) a single label "irony" or "not irony".

### E6　天花板与地板效应　·　1

法语非少示范时从未预测反讽，多格F1贴零。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　本轮定位

> For French, the fewshot approach is the only one that works; otherwise, the model never predicts irony.

### F1　统计结论效度　·　1

计算Pearson及随机参照差，无区间。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　本轮定位

> For all instances, we take the label produced by the model and compute their Pearson’s correlation coefficient with the groupspecific mean labels.

### F2　内部效度　·　1

用等规模随机组考察极化是否只是任意分组现象，限此对照，不能归因人口属性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)　分页文本　本轮定位

> To evaluate the significance of the obtained Pindex scores, we computed random P-index values for each instance using random partitions with the same number of annotators for dimension and trait (see Table 8 in Appendix A).

### F3　构念效度　·　1

实测组内与总体一致性并以人工均值对照模型，非正式量表验证。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=4)　分页文本　本轮定位

> A high P-index (close to 1) indicates that the annotation of an instance is highly divergent (or polarized) across groups, while each group is internally consistent.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　本轮定位

> we grouped annotators according to their demographic traits and computed the mean label for annotators having a certain trait only. We use an LLM to label the instance in a zero-shot approach, using the base prompt in Appendix B.1. For all instances, we take the label produced by the model and compute their Pearson’s correlation coefficient with the groupspecific mean labels.

### F4　外部效度　·　1

跨语言及模型，承认语种、众包人群和缺上下文边界。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)　分页文本　本轮定位

> Table 5: Models’ f1 results for positive class per language, when prompted zero-shot; we use the annotators’ majority vote as the gold standard.

### G1　分析单位　·　1

逐实例算组内均值再跨实例与预测相关。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　原引保留

> For all instances, we take the label produced by the model and compute their Pearson’s correlation coefficient with the groupspecific mean labels.

### G5　研究者自由度　·　1

注意测试淘汰13人，示范需一致性大于.60，异常输出按可映射性处理。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　本轮定位

> Among instances with a high agreement in the target group (&gt; .60), we then rank the instances by their P-index computed according to this binary split and select the top 3 ironic and not ironic instances according to the target group annotation.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)　分页文本　本轮定位

> All models tend to output some non-standard labels, i.e., different than irony or not irony as requested in the prompt; for ChatGPT (always) and PolyLM (in the majority of cases); however, the labels are semantically meaningful and can be mapped to the correct class in a semi-automatic way. In contrast, mT0 tends to prepend the prompt to the labels and produces many meaningless labels; we map the output to the intended label17 when possible and consider meaningless outputs incorrect by default.

### J5　少样本示例选择与排列　·　1

按目标群体内部一致度筛，再按极化取每类前三。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　原引保留

> • Data-driven perspective-taking (data): we extract the most representative examples for each trait. We split the annotators into two groups: one composed of people with the trait and its complement. Among instances with a high agreement in the target group (&gt; .60), we then rank the instances by their P-index computed according to this binary split and select the top 3 ironic and not ironic instances according to the target group annotation. We

### J9　生成重复与文本退化　·　1

发现复述提示等退化，实际半自动提取其中标签、无意义判错。未量复述率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)　分页文本　本轮定位

> All models tend to output some non-standard labels, i.e., different than irony or not irony as requested in the prompt; for ChatGPT (always) and PolyLM (in the majority of cases); however, the labels are semantically meaningful and can be mapped to the correct class in a semi-automatic way. In contrast, mT0 tends to prepend the prompt to the labels and produces many meaningless labels; we map the output to the intended label17 when possible and consider meaningless outputs incorrect by default.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=14)　分页文本　本轮定位

> The long processing time for BLOOM is likely because the model tends to generate unnecessarily long outputs (e.g., repeating the prompt) rather than the actual label.

### J13　指令遵循　·　1

明确按单一标签要求查非标准输出，并比较哪些模型仅格式不符或语义无效，无总率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)　分页文本　本轮定位

> All models tend to output some non-standard labels, i.e., different than irony or not irony as requested in the prompt; for ChatGPT (always) and PolyLM (in the majority of cases); however, the labels are semantically meaningful and can be mapped to the correct class in a semi-automatic way. In contrast, mT0 tends to prepend the prompt to the labels and produces many meaningless labels; we map the output to the intended label17 when possible and consider meaningless outputs incorrect by default.

### J14　结构化输出与格式约束　·　1

限irony或not irony并按模式恢复标签。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=12)　分页文本　本轮定位

> Instruction: You are provided in input (Input) a pair of sentences (Post, Reply) extracted from social media conversations. Your task is to determine if the Reply is ironic in the context of the Post. Please provide in output (Output) a single label "irony" or "not irony".

### J16　模型作为被试的范式定位　·　1

要模型代入群体并用真实人群同任务反讽判断作参照。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=7)　分页文本　本轮定位

> Trait-based perspective-taking (trait): we ask the model to impersonate a person from a specific socio-demographic group by prepending the information, e.g., “You are a self-identified male/female/. . . /Indian/. . . ”.

### J19　评估可复现性与版本依赖　·　1

PolyLM仓库路径及mT0具体变体可定位，ChatGPT未报快照，表称Bloom。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_074.pdf#page=6)　分页文本　原引保留

> 14 huggingface.co/DAMO-NLP-MT/polylm-chat-13b Following BLOOM’s recommendations, we use mT0-xxl for English and mT0-xxl-mt for other languages.

