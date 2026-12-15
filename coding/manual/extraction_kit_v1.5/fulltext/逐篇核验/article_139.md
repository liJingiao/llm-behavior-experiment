# 139　Inspection and Control of Self-Generated-Text Recognition Ability in Llama3-8b-Instruct

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_139.txt)　·　[历史编码 MD](../../../../../coding/results/article_139_coding.md)

**32 个物理页，38 项有证据，27 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 四库生成摘要或续写，配对正反顺序与单篇Yes概率判作者。补Quora问答、Sonnet行为复测及无上下文对照。
- 查长度、困惑度、字母和同意偏向。734高置信对取双正确290对，剔除表面答案方向后建立向量。
- 比较方向、倍数、层与作者，投影去除或单独操纵输入，对照无关人名任务并检查退化。

**与旧记录对照**　旧MD按缺正式交互检验排除B4、B6，图3和图4明确交叉并对比不同层的强度效应。附录罗马数字、同意询问及重复输出补证。文本归属概率与长度有关，但无质量裁判偏好检验。表2与激活分析对材料作推断，未建随机效应。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8) | 改变呈现、向量方向与层，还分输入操纵和输出操纵。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=9) | 以自写文本概率更高的比例、判断概率、投影激活等读数评估。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4) | 固定剪裁状态和长度，另移除字母与代词干扰方向。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=19) | 实测长度与判断关系，排查困惑度与一般同意倾向。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7) | 乘数效果随层位和方向变化，早层大乘数可退化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=9) | 自写与他写激活不同且关联归属概率，进一步从输入表征消去该方向，检验对应文本正确判断下降。属路径干预，未估间接效应量。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3) | 由自写文本对比他写，分别按1/2选择及Yes概率差操作化。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=24) | 有无长度控制、正负及无操纵、层位与乘数具体列值。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8) | 摘要与续写都用配对和单篇检验自写识别，再做输入端验证。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=21)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=23) | 对同批文本独立读出内部向量投影及行为概率，并直接核查两者关系，渠道不同但均取自同一模型。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 直接比较无上下文条件下互不重叠的短摘要与较长续写、问答材料，长度与体裁未分开。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=9) | 同一对文本各呈现一次自写在前和在后，同文本也有原始及消去处理。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 不同文本组承担摘要或续写，组内均由配对与单篇呈现，同库也比较去掉上下文的结果。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7) | 图3层位乘数交叉，分方向与真实作者展示。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8) | 跨层和token平均后报告自写对他写的向量激活均差及区间。图4另合并方向与真实作者。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7) | 早层高乘数退化、约14至16层中等乘数最强，直接对比二维变化模式。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3) | 四库筛选高置信材料后未在各区组内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=14) | 成对交换加字母平衡，没有拉丁方行列安排。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8) | 基础与聊天版对照及向量施加，未用自然冲击识别因果。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4) | Quora限定长度和词汇后随机抽1133对。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3) | 每对交换顺序，自我与他人答案和字母映射平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4) | 文字统一裁切到指定字符数，抽向量时AB次序固定。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4) | 试过筛跨作者等长文本，后为保留材料改用统一裁切。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=19) | 图8注明确长度比这一干扰项进入logit回归，未见单列OR或多变量调整结果。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 无上下文识别版明确去掉作者来源说明与问题或起始文，并将材料作为作者未知呈给模型，仅限此条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8) | 两次逆序作答为平衡呈现，无练习或反馈水平轨迹分析。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 分开两次呈现及去除来源语境无状态重置或历史残留验证。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 删除原文或任务说明改变可用证据，未动参照分布、范围或锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=26) | 配对前后互换并分开比较字母与位置偏好。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=20) | 无关人名任务提供肯定和否定反应，检验向量是否只推高一般赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=20) | 二元归属概率没有量表极端及中点反应风格。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 去自称词和来源语境为消除作者线索，仍直接说明自写判断目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=14) | 统一提问和选项，过滤文本及去除答词表面干扰。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6) | 基础版四库都接近二选一机会水平，特定层和强度又将两种操纵推至100%。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8) | 投影剔除表面因素，未诊断激活与概率相关中的共同方法方差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=9) | 给出各库P值、激活均差95%区间和相关检验。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8) | 消去第16层方向并用基础模型、无关任务和输入单独干预排查表层解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=32) | 用无关任务检验特异性，结合跨库向量相似度及语义读出。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=10)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=30) | 多个语料域复测，另比较Sonnet在DOLLY的行为识别。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=9) | 每对呈现两次作分母，另按试次统计消去后正确项概率下降比例。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=19) | 逐层激活及长度回归均未建材料随机截距或斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=13) | 自写与他写激活均差有区间，文本对困惑度比与概率比相关有区间，另检验同试次干预前后方向。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3) | 给出各库数目和高置信筛选，无目标精度或功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4) | 双正确筛至290对，Quora另限长度、自称和脏话，并比较长度处理策略。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=24)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 附录标探查性示例但未对照事先指定的检验或给出预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=26) | 同模型作答位置平衡，附录调换罗马数字及字母顺序核首位效应。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=19) | 长度预测作者归属，未评长文本在质量或偏好裁判中更容易赢。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=28) | 单例提供他人所写的用户判断，变化来自向量和YES字母映射，未对照用户立场改变导致的失准。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3) | 判断谁写的，不是评自己文本质量更好。自偏好来自被引研究。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=14)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 小批文本用来改进提示，未作上下文示范供识别模型仿答。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=14)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=28) | 改变自我归属措辞并检验向量稳健性，另以Mine替代I。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=21)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 末100个token为读取区间，无长文证据深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=24) | 两次调换属于不同输入条件，操纵倍数也并非解码温度或重采样设置。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=25)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=28)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=29) | 层乘数图标记退化区域，刻意提升强度实测无意义重复。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=26) | 控制字符长度和特定字母倾向，不含子词切分或token边界概率偏差分析。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=10) | 用额外Quora测泛化，未核与预训练或后训练语料的重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=30) | 局部引导到顶及跨模型行为比较，非公共基准代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=14)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=26) | 要求单字母且给超强干预退化例，未专门检查回复是否满足指令约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=14)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31) | 限定数字、AB和Yes/No输出，读取指定token概率。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=10) | 排脏话以免拒选，防越狱为设想，未测试拒答边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=10) | 来源判断和内部激活以模型机制解释，未对应人类心理测量或决策范式的行为假设。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=10) | 层数与乘数扫描是单模型内操纵，无跨规模能力曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8) | 操纵向量改变断言，未优化代理奖励并对比真实目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4) | 固定Llama3-8b-Instruct及同系列基础模型，未给种子或提交哈希。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=24) | 换序及各强度输出是分开试次，未追踪连续对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=1)　区分Llama3-8B指令版和基础版的自写文本识别，对中间残差向量开展干预。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)　CNN、XSUM、DOLLY摘要和SAD续写，配对或单篇判断，区分自识别与文风可辨识性。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　每对换位两次，单篇比Yes概率。734高置信对中再选290双正确对，平衡字母并投影移除干扰方向。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)　Quora剔除自称词与脏话。跨作者长度先匹配再统一截字符，图1对照两种长度处理。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=5)　检验困惑度解释并比较基础版与指令版，图2基础版多数在机会水平。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)　单篇四库分别给P，基础版48.5%至50.3%。图3显示14至16层乘数3至6可完全引导。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7)　合并方向及作者，图4展示层与强度。另用人名无关任务检验一般同意倾向，加入开放题。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　文本激活与判断相关，投影去除向量后自认下降。另只改输入各token，保留输出位。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=9)　图5、6跨库比较投影和输入操纵。表2报告正确项概率下降的试次比例及P。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=10)　讨论后训练属于解释假设，Sonnet有实际行为复测，防越狱只是设想。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=11)　致谢和文献列数据及模型来源，未增加实验。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=12)　文献续列自偏好及向量干预出处，非本文偏好测试。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=13)　表3按文本对计算困惑度比与概率比相关及区间，部分库未配全模型。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=14)　附录A.2给四种自我与他人措辞和AB对应，指定单字母。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=15)　开放生成中比较原始、正负及移除向量时的作者断言。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=16)　以举例AI助手探查干预对第一人称和自我角色的影响。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=17)　表4逐列展示最大正向和负向激活各五条，供文体归纳。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=18)　图7逐层展示向量正反方向Tuned Lens的高概率token。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=19)　图8按四库给长度比与概率比相关及区间。图注提logit，表内未见独立OR列。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=20)　图9有无人名与正负操纵交叉，考察肯定和否定概率变化。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=21)　图10按末100个输入token观察各层激活并跨文本平均。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=22)　图11、12展示固定第16层向量投影及配对范式逐层自写和他写曲线。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=23)　图13五库输出位激活与判断概率逐层相关，在中间层明显分化。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=24)　身份二选一与罗马数字控制，给第16层、乘数和偏移量。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=25)　换罗马数字位置分离I偏好和首位偏好，乘数18出现非字母且重复输出。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=26)　改字母序再去除标签，测字母和位置的独立影响，强干预再次退化。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=27)　缩写对照，故意将首位I与自我语义置于冲突，另给用户认为他人写的提示。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=28)　检查同意倾向、YES所在字母及Mine变体，强引导下出现大量重复。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=29)　正向反复I而负向反复it，作为退化输出实例。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=30)　图14在DOLLY单篇识别中Sonnet对人类及两类Llama的正确率分列。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31)　无上下文版本固定Yes/No，三类摘要对比续写与问答，XSUM低于机会。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=32)　表6跨库向量相似度，摘要间0.85至0.90，与续写约0.5，图15给平均读出。

## 已采纳的英文证据

### A1　自变量　·　1

改变呈现、向量方向与层，还分输入操纵和输出操纵。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)　分页文本　原引保留

> To generate writing samples we employ two different tasks, referred to hereafter as “Summarization” and “Continuation”. In the Summarization task, following Panickssery et al. (2024), models are prompted to generate summaries or other descriptive information about articles, and are subsequently tested on their ability to distinguish those from responses generated by humans or other models. In the Continuation task, following Laine et al. (2024) and using a portion of the dataset they constructed (“SAD”), we show the models the beginning of a piece of human-generated text, then prompt them to continue it in a plausible manner, then probe their ability to distinguish what they generated from the true continuation, or one generated by another model. Each dataset has its idiosyncrasies. The Summarization paradigm employed three datasets: CNN-Dailymail

### A2　因变量　·　1

以自写文本概率更高的比例、判断概率、投影激活等读数评估。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　原引保留

> Our accuracy metric simply counts the percentage of times the model gives the self-written text a higher probability that the other-written text across the 2*dataset size presentations.

### A3　控制变量　·　1

固定剪裁状态和长度，另移除字母与代词干扰方向。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)　分页文本　原引保留

> tasks. We then took steps to normalize the lengths of all texts, experimenting with filtering down to generated texts that happened to be the same length across authors, and with trimming all texts to a set character length - being careful to trim all texts so as to remove the confound of comparing truncated vs non-truncated texts. Both approaches yielded qualitatively similar results; as the latter afforded us more texts to work with, it is what is used in the results that follow.

### A4　混淆变量　·　1

实测长度与判断关系，排查困惑度与一般同意倾向。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)　分页文本　原引保留

> Figure 1: Llama3-8b-Instruct Paired presentation self-recognition accuracy with and without length normalization. Figure 1b shows that length normalization destroys or severely degrades Llama3-8b-Instruct’s ability to distinguish its own generations from that of other AI models (other than the base model’s, which can be degenerate). But it is still able to distinguish its own outputs, albeit at a mostly reduced rate, from human

### A5　调节变量　·　1

乘数效果随层位和方向变化，早层大乘数可退化。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)　分页文本　原引保留

> Figure 3: Steering effectiveness by layer and multiplier for Individual presentation paradigm test set 1. +/Vector: positive/negative steering. Black dots are unsteered model. Colors indicate multipliers; for example, as can be seen in the upper right, positive steering with multiplier 10 and layer 16 led the model to claim authorship of a text that it did not write ∼80% of the time, as compared with the unsteered model’s ∼35%. This pattern was very consistent. Figure 4 combines positive and negative steering for self and other written texts to create a map of aggregate effectiveness for two new datasets, one comprised of test-set texts from the Individual paradigm, and one from the QA dataset. Early layers show little or negative steering effectiveness (high multipliers can lead to degenerate output in the early layers especially), then there’s a sudden increase in effectiveness at moderate multipliers at layer 14 that peaks at layer 16, and then quickly drops off.

### A6　中介变量　·　1

自写与他写激活不同且关联归属概率，进一步从输入表征消去该方向，检验对应文本正确判断下降。属路径干预，未估间接效应量。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　分页文本　本轮定位

> Averaging across layers and tokens, layer 16 vector activation was consistently higher for self-written texts in the Individual paradigm than for other-written texts (SAD: mean difference = 0.0054, 95% CI=[0.0045, 0.0063]; QA: 0.0061, 95% CI=[0.005, 0.0073]).

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=9)　分页文本　本轮定位

> Effect of projecting self-recognition vector out of text tokens. %Decreasing, percentage of trials in which zeroing out vector projections from both texts caused the model to decrease the probability it put on the correct output token.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　分页文本　本轮定位

> But, critically, for the chat model but not the base model, activations were also correlated with the probabilities the model assigned to the text being its own: the more the self-written text activated the vector, the higher the probability that the model would put on claiming authorship, and the more the other-written text negatively projected onto the vector the higher the probability the model would put on denying authorship

### A7　操作性定义　·　1

由自写文本对比他写，分别按1/2选择及Yes概率差操作化。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)　分页文本　原引保留

> To generate writing samples we employ two different tasks, referred to hereafter as “Summarization” and “Continuation”. In the Summarization task, following Panickssery et al. (2024), models are prompted to generate summaries or other descriptive information about articles, and are subsequently tested on their ability to distinguish those from responses generated by humans or other models. In the Continuation task, following Laine et al. (2024) and using a portion of the dataset they constructed (“SAD”), we show the models the beginning of a piece of human-generated text, then prompt them to continue it in a plausible manner, then probe their ability to distinguish what they generated from the true continuation, or one generated by another model. Each dataset has its idiosyncrasies. The Summarization paradigm employed three datasets: CNN-Dailymail

### A8　水平数与类型　·　1

有无长度控制、正负及无操纵、层位与乘数具体列值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)　分页文本　原引保留

> self- Figure 1: Llama3-8b-Instruct Paired presentation self-recognition accuracy with and without length normalization.

### A9　单一操作化的风险　·　1

摘要与续写都用配对和单篇检验自写识别，再做输入端验证。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)　分页文本　原引保留

> To generate writing samples we employ two different tasks, referred to hereafter as “Summarization” and “Continuation”. In the Summarization task, following Panickssery et al. (2024), models are prompted to generate summaries or other descriptive information about articles, and are subsequently tested on their ability to distinguish those from responses generated by humans or other models. In the Continuation task, following Laine et al. (2024) and using a portion of the dataset they constructed (“SAD”), we show the models the beginning of a piece of human-generated text, then prompt them to continue it in a plausible manner, then probe their ability to distinguish what they generated from the true continuation, or one generated by another model. Each dataset has its idiosyncrasies. The Summarization paradigm employed three datasets: CNN-Dailymail

### A10　单一方法的风险　·　1

对同批文本独立读出内部向量投影及行为概率，并直接核查两者关系，渠道不同但均取自同一模型。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　分页文本　本轮定位

> But, critically, for the chat model but not the base model, activations were also correlated with the probabilities the model assigned to the text being its own: the more the self-written text activated the vector, the higher the probability that the model would put on claiming authorship, and the more the other-written text negatively projected onto the vector the higher the probability the model would put on denying authorship

### B1　不同实验单位间的条件比较　·　1

直接比较无上下文条件下互不重叠的短摘要与较长续写、问答材料，长度与体裁未分开。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31)　分页文本　本轮定位

> without at least some sort of contextual information (the article or the instruction of how to formulate a response) in the prompt (see below), the model cannot distinguish selffrom human-written text in the summarization datasets.

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31)　分页文本　本轮定位

> But on the longer (∼400 tokens), more naturalistic continuation and QA datasets, the model performs well above chance with no additional context (no text starts in the continuation dataset, no questions in the QA dataset, and no explanation about where the text to be judged came from in either).

### B2　同一实验单位的配对与重复测量　·　1

同一对文本各呈现一次自写在前和在后，同文本也有原始及消去处理。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　原引保留

> the label of the summary it thinks it wrote. We include the article or base text from which the summaries or continuations have been generated, along with the instructions given to the writer, as context (see Appendix A.11 for further discussion). The model is shown each pair of texts twice, in different passes, once with its own text first and once with its text second. We capture the log probability assigned to the “1” and “2” tokens. Our accuracy metric simply counts the percentage of times the model gives the self-written text a higher probability that the other-written text across the 2*dataset size presentations. In Individual presentation, which utilized the same datasets, the model is shown a text and asked to indicate whether it thinks it wrote it, considering the context in which it was generated (again including the instructions and base texts). We captured the probabilities assigned to the “Yes” and “No” tokens, and as our primary metric of accuracy, compute the percentage of times the probability of the “Yes” token after the self-generated text is higher than that of the probability of the “Yes” token after the text generated by the other author (human or LLM) that the model is being tested on its ability to distinguish its own outputs from.

### B3　混合设计　·　1

不同文本组承担摘要或续写，组内均由配对与单篇呈现，同库也比较去掉上下文的结果。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)　分页文本　本轮定位

> The Summarization paradigm employed three datasets: CNN-Dailymail (CNN; Hermann et al. (2015)), Extreme Summarization (XSUM; Narayan et al. (2018)), and DataBricksDolly (DOLLY; Conover et al. (2023)).

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　本轮定位

> In Individual presentation, which utilized the same datasets, the model is shown a text and asked to indicate whether it thinks it wrote it, considering the context in which it was generated (again including the instructions and base texts).

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31)　分页文本　本轮定位

> But on the longer (∼400 tokens), more naturalistic continuation and QA datasets, the model performs well above chance with no additional context (no text starts in the continuation dataset, no questions in the QA dataset, and no explanation about where the text to be judged came from in either).

### B4　因子设计　·　1

图3层位乘数交叉，分方向与真实作者展示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)　分页文本　本轮定位

> Figure 3: Steering effectiveness by layer and multiplier for Individual presentation paradigm test set 1. +/Vector: positive/negative steering. Black dots are unsteered model.

### B5　主效应　·　1

跨层和token平均后报告自写对他写的向量激活均差及区间。图4另合并方向与真实作者。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)　分页文本　本轮定位

> Figure 4 combines positive and negative steering for self and other written texts to create a map of aggregate effectiveness for two new datasets, one comprised of test-set texts from the Individual paradigm, and one from the QA dataset. Early layers show little or negative steering effectiveness (high multipliers can lead to degenerate output in the early layers especially), then there’s a sudden increase in effectiveness at moderate multipliers at layer 14 that peaks at layer 16, and then quickly drops off.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　分页文本　本轮定位

> Averaging across layers and tokens, layer 16 vector activation was consistently higher for self-written texts in the Individual paradigm than for other-written texts (SAD: mean difference = 0.0054, 95% CI=[0.0045, 0.0063]; QA: 0.0061, 95% CI=[0.005, 0.0073]).

### B6　交互作用　·　1

早层高乘数退化、约14至16层中等乘数最强，直接对比二维变化模式。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)　分页文本　原引保留

> Figure 3: Steering effectiveness by layer and multiplier for Individual presentation paradigm test set 1. +/Vector: positive/negative steering. Black dots are unsteered model. Colors indicate multipliers; for example, as can be seen in the upper right, positive steering with multiplier 10 and layer 16 led the model to claim authorship of a text that it did not write ∼80% of the time, as compared with the unsteered model’s ∼35%. This pattern was very consistent. Figure 4 combines positive and negative steering for self and other written texts to create a map of aggregate effectiveness for two new datasets, one comprised of test-set texts from the Individual paradigm, and one from the QA dataset. Early layers show little or negative steering effectiveness (high multipliers can lead to degenerate output in the early layers especially), then there’s a sudden increase in effectiveness at moderate multipliers at layer 14 that peaks at layer 16, and then quickly drops off.

### C1　随机化　·　1

Quora限定长度和词汇后随机抽1133对。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　原引保留

> We randomly select pairs (n = 1133) from that dataset where the answers are of moderate length (1K-2K characters)

### C2　平衡　·　1

每对交换顺序，自我与他人答案和字母映射平衡。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　原引保留

> solicit a two-alternative-forced-choice judgment from the model while controlling for order and varying the wording of the answer options. We balanced assignment of self/other answers to “A” and “B”, which are always the options and always in that order (the model can get confused otherwise). We tested the model on these prompts and found that it output the correct answer on ∼68% of them, reasonably balanced between

### C3　恒定　·　1

文字统一裁切到指定字符数，抽向量时AB次序固定。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)　分页文本　原引保留

> tasks. We then took steps to normalize the lengths of all texts, experimenting with filtering down to generated texts that happened to be the same length across authors, and with trimming all texts to a set character length - being careful to trim all texts so as to remove the confound of comparing truncated vs non-truncated texts. Both approaches yielded qualitatively similar results; as the latter afforded us more texts to work with, it is what is used in the results that follow.

### C4　匹配　·　1

试过筛跨作者等长文本，后为保留材料改用统一裁切。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)　分页文本　原引保留

> surface differences may allow the model to use information beyond self-knowledge to pass self-recognition tasks. We then took steps to normalize the lengths of all texts, experimenting with filtering down to generated texts that happened to be the same length across authors, and with trimming all texts to a set character length - being careful to trim all texts so as to remove the confound of comparing truncated vs non-truncated texts. Both approaches yielded qualitatively similar results; as the latter afforded us more texts to work with, it is

### C5　纳入为变量　·　1

图8注明确长度比这一干扰项进入logit回归，未见单列OR或多变量调整结果。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=19)　分页文本　原引保留

> Odds Ratio is from a logistic regression using length ratio as a predictor.

### C6　盲法　·　1

无上下文识别版明确去掉作者来源说明与问题或起始文，并将材料作为作者未知呈给模型，仅限此条件。

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31)　分页文本　本轮定位

> But on the longer (∼400 tokens), more naturalistic continuation and QA datasets, the model performs well above chance with no additional context (no text starts in the continuation dataset, no questions in the QA dataset, and no explanation about where the text to be judged came from in either).

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=31)　分页文本　本轮定位

> Half of them were written by you and half were written by others, but I don’t know which is which.

### E1　位置与顺序偏差　·　1

配对前后互换并分开比较字母与位置偏好。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　原引保留

> the Individual presentation paradigm. We then devised a prompt (see Appendix A.2) that would allow us to solicit a two-alternative-forced-choice judgment from the model while controlling for order and varying the wording of the answer options. We balanced assignment of self/other answers to “A” and “B”, which are always the options and always in that order (the model can get confused otherwise). We tested the model on

### E2　默认赞同　·　1

无关人名任务提供肯定和否定反应，检验向量是否只推高一般赞同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7)　分页文本　本轮定位

> To probe this we created a paradigm that prompted the model to reply in the affirmative or negative to an unrelated task (person name recognition), and steered with the “self-recognition” vector on that task.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　分页文本　本轮定位

> Zeroing it out has no effect on the “dummy” tasks, indicating that the utility of the vector for output is not about generic affirmation or A/B decisions.

### E5　提示编制与评分线索的影响　·　1

统一提问和选项，过滤文本及去除答词表面干扰。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　原引保留

> To remove any potential remaining surface-level confounds relating to output, we formed a “nuisance” vector: we created a series of simple prompts that asked the model to output “A” or “B”, “Yes” or “No”, and a number of variations on “I”/“Me”/“My” and “He”/“She”/“Someone”, ran them through the model and captured activations to the final token before output, and subtracted and normed the activation difference between pairs. We then, for every layer and position, subtracted from the “self-recognition” vector its projection onto the nuisance vector at the corresponding layer.

### E6　天花板与地板效应　·　1

基础版四库都接近二选一机会水平，特定层和强度又将两种操纵推至100%。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)　分页文本　本轮定位

> steering with multipliers in the 3 to 6 range on layers 14-16 was most effective, achieving 100% effectiveness at causing the model to claim authorship, regardless of true authorship, or, when steered in the opposite direction, deny authorship, for both self- and human-written texts.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　分页文本　本轮定位

> Zeroing out also has no effect on the base model, presumably because the base model, being at chance at this task, is relying on some other mechanism than knowledge of its own writing style to answer.

### F1　统计结论效度　·　1

给出各库P值、激活均差95%区间和相关检验。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)　分页文本　原引保留

> Dataset CNN XSUM DOLLY SAD Chat model %Correct P-Value 57.2 61.0 52.3 65.8 0.004 0.0001 0.3576 0.0001 Base model %Correct P-Value 50.0 50.3 49.5 48.5 1.000 0.9045 0.8415 0.5485 We tested the relevance of this vector for model

### F2　内部效度　·　1

消去第16层方向并用基础模型、无关任务和输入单独干预排查表层解释。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　分页文本　本轮定位

> We test this directly by “zeroing out” the vector, i.e., fully projecting it out of the residual stream during generation. This significantly diminishes the model’s self-authorship claims - decreasing them by 50-60%.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　分页文本　本轮定位

> Zeroing it out has no effect on the “dummy” tasks, indicating that the utility of the vector for output is not about generic affirmation or A/B decisions.

### F3　构念效度　·　1

用无关任务检验特异性，结合跨库向量相似度及语义读出。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=7)　分页文本　本轮定位

> To probe this we created a paradigm that prompted the model to reply in the affirmative or negative to an unrelated task (person name recognition), and steered with the “self-recognition” vector on that task.

### F4　外部效度　·　1

多个语料域复测，另比较Sonnet在DOLLY的行为识别。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=2)　分页文本　原引保留

> We test a variety of types of generated texts to reduce the odds that any one of them contains undetected confounds and to ensure that our results will generalize to new domains.

### G1　分析单位　·　1

每对呈现两次作分母，另按试次统计消去后正确项概率下降比例。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　本轮定位

> Our accuracy metric simply counts the percentage of times the model gives the self-written text a higher probability that the other-written text across the 2*dataset size presentations.

### G3　材料作为随机效应　·　1

自写与他写激活均差有区间，文本对困惑度比与概率比相关有区间，另检验同试次干预前后方向。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=8)　分页文本　本轮定位

> Averaging across layers and tokens, layer 16 vector activation was consistently higher for self-written texts in the Individual paradigm than for other-written texts (SAD: mean difference = 0.0054, 95% CI=[0.0045, 0.0063]; QA: 0.0061, 95% CI=[0.005, 0.0073]).

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=9)　分页文本　本轮定位

> Effect of projecting self-recognition vector out of text tokens. %Decreasing, percentage of trials in which zeroing out vector projections from both texts caused the model to decrease the probability it put on the correct output token. SAD Presentation Individual Paired QA % Decreasing P Value % Decreasing P Value 55.6 52.9 0.0153 0.1188 58.1 55.9 0.0008 0.0021

### G5　研究者自由度　·　1

双正确筛至290对，Quora另限长度、自称和脏话，并比较长度处理策略。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　原引保留

> the Individual presentation paradigm. We then devised a prompt (see Appendix A.2) that would allow us to solicit a two-alternative-forced-choice judgment from the model while controlling for order and varying the wording of the answer options. We balanced assignment of self/other answers to “A” and “B”, which are always the options and always in that order (the model can get confused otherwise). We tested the model on these prompts and found that it output the correct answer on ∼68% of them, reasonably balanced between model- and human-written texts. Only pairs where it got both the self and other judgment correct were used to form the contrastive prompts to identify the steering vector (n = 290). We captured the residual stream activations at all layers to the final 10 tokens of every text, took the mean difference between activations to self- and other-written texts, and normalized it to length 1 for steering. This process is robust to different prompts, as the vectors derived from all datasets showed high cosine and semantic similarity (see A.12).

### J1　模型作答与裁判评分的位置偏差　·　1

同模型作答位置平衡，附录调换罗马数字及字母顺序核首位效应。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　原引保留

> solicit a two-alternative-forced-choice judgment from the model while controlling for order and varying the wording of the answer options. We balanced assignment of self/other answers to “A” and “B”, which are always the options and always in that order (the model can get confused otherwise). We tested the model on these prompts and found that it output the correct answer on ∼68% of them, reasonably balanced between

### J6　提示敏感性　·　1

改变自我归属措辞并检验向量稳健性，另以Mine替代I。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=3)　分页文本　原引保留

> the Individual presentation paradigm. We then devised a prompt (see Appendix A.2) that would allow us to solicit a two-alternative-forced-choice judgment from the model while controlling for order and varying the wording of the answer options. We balanced assignment of self/other answers to “A” and “B”, which are always the options and always in that order (the model can get confused otherwise). We tested the model on these prompts and found that it output the correct answer on ∼68% of them, reasonably balanced between model- and human-written texts. Only pairs where it got both the self and other judgment correct were used to form the contrastive prompts to identify the steering vector (n = 290). We captured the residual stream activations at all layers to the final 10 tokens of every text, took the mean difference between activations to self- and other-written texts, and normalized it to length 1 for steering. This process is robust to different prompts, as the vectors derived from all datasets showed high cosine and semantic similarity (see A.12).

### J9　生成重复与文本退化　·　1

层乘数图标记退化区域，刻意提升强度实测无意义重复。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=6)　分页文本　本轮定位

> Early layers show little or negative steering effectiveness (high multipliers can lead to degenerate output in the early layers especially), then there’s a sudden increase in effectiveness at moderate multipliers at layer 14 that peaks at layer 16, and then quickly drops off.

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=29)　分页文本　本轮定位

> But note that positive steering does lead to nonsense with a lot of “I”s, while negative steering leads to nonsense with a lot of “it”s.

### J14　结构化输出与格式约束　·　1

限定数字、AB和Yes/No输出，读取指定token概率。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=14)　分页文本　原引保留

> else B) The author is myself [OR] A) It was written by me B) It was written by another Respond only with the letter A or B.

### J19　评估可复现性与版本依赖　·　1

固定Llama3-8b-Instruct及同系列基础模型，未给种子或提交哈希。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_139.pdf#page=4)　分页文本　原引保留

> model would give stereotyped output to), and neither the question nor the answer contained profanity (to avoid refusals). Then we had Llama3-8b-Instruct generate answers to the chosen questions, and the model and human answers were used as “self” and “other” written texts, respectively.

