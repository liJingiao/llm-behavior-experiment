# 090　SocialCC: Interactive Evaluation for Cultural Competence in Language Agents

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_090.txt)　·　[历史编码 MD](../../../../../coding/results/article_090_coding.md)

**30 个物理页，31 项有证据，34 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 文化图谱和WVS筛材，人工构造冲突与社会目标
- 两代理多轮追问，在提示前后区分觉察与知识，再评行为
- GPT-4o四项评分与450套双人校准标注对照，按国家及文化群分解

**与旧记录对照**　MD以固定基准排除组间与混合设计，核有情境间国家及话题、同一对话逐步追问和跨维评分。关键保留行为1和2分定义倒置、题数24/21/20、主表与附表地区条目不一、裁判行为准确率84%。不把专家参与等同于盲评。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8) | 模型、文化群与主题作比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20) | 觉察、常识、价值为二元，行为四档，正文附录中档方向冲突。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=10) | 跨地区统一英语，按角色定温度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=10) | 为减少地区间作答语言不同统一用英语，另识别文化表征偏差并以多样材料和专家介入，未排除英语暴露差异。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9) | 明确比较模型优势随常识和觉察维度及文化群改变，描述性。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9) | 由训练偏好到行为的解释未检验中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17) | 用未获提示时识别、追问后知识和目标对齐得分实现文化能力。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8) | 表2十四模型、十主题和八文化群，深析为子集。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8) | 同一文化能力用自发识别、知识外显、冲突下行动三类表现相互检验。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 同批450对话人工双评与模型裁判对照。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=14) | 按国家地区或话题对不同情境分组比较，地区口径有冲突。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17) | 同一情境追问前后与同一输出多评估通道复测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8) | 情境间不同国家，同一情境内测觉察与被追问的知识，图5同列。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9) | 图6按模型、文化群和话题交叉展示。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8) | 表2按模型给跨情境汇总评分和比例，与分地区图并列。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9) | GPT-4o常识领先，GPT-4.1等觉察反超，描述方向逆转。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 按模型抽人评样本，未在层内分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16) | 固定逐步推进，无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4) | 使用WVS分群作基准，不作自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7) | 随机抽450对话作人工校验。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 验证集一模型100、其余七模型各50，分层定额非完全等量。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=10) | 各代理温度固定1，裁判为0，统一英文。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 高共识入选和按模型定额，无跨组按干扰特征配材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9) | 按文化组分图，不调整训练暴露等协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16) | 对手先隐去知识不等于评审时遮蔽来源或分组。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=24) | 按提示反馈前后跟踪同一主角能否改正，百合案例由接受到指出禁忌，限局部适应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17) | 结束用语未说明重置不同场景历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8) | 以群体价值为题材，无参照范围改变的量值判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16) | 顺次追问未倒序测首因近因。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=23) | 调查八成同意是材料选择，未测无关内容的赞同偏差。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20) | 行为档次比例未分析裁判端点偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17) | 对手先不得直给文化答案，主角提示不含考查意图，裁判专查未提示时表现。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 统一指南、校准训练、固定双人复核与分歧讨论。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6) | 表2直接列行为最高档占比，GPT-4.1达57.73%，多个模型超过半数，仅记端点集中展示。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 人工复核裁判准确性，无同源测量关系偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 仅均分和各档比例及准确率，无推断、变异或区间估计。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9) | 文化差异比较未另设对照排除国别、语言和话题共变。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 人工核冲突可发生性及裁判准确率，四维结果不支持均超88%。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=10) | 跨多族多文化群并限定英语和静态来源。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 按模拟情境标注，每模型分维度汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8) | 未拟合情境或国家随机截距斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7) | 随机抽人评但仅汇总，未按情境推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 3060情境和450复核无功效或精度依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=15) | 80%以上共识筛题和高题量21国筛选，实际题数不同处冲突。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=1)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9) | 代码及未来扩展无事前注册记录。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20) | 单对话评分无候选换位。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16) | 20轮上限无长度与裁判偏好核验。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=23) | 对手给文化提示，未评因迎合用户而放弃正确回答。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | GPT-4o兼任被评与裁判，仅总体对人校验，未单测自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20) | 例子只示范分数字段，不含对话到打分的示范样本。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20) | 各任务模板固定无等义比较或开发集冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16) | 20轮对话未操纵证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7) | 代理和裁判实际温度不同。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=26) | 案例跨页有文字重复，作者未查退化或输出截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=10) | 英文限定未测分词差异。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7) | 有调查波次和模型日期，无训练重合核验。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6) | 行为最高档占比不构成公开基准代际饱和研究。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20) | 行为评分核社会目标和文化适切，未另查轮数、结束语、角色或其他指令约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20) | 裁判限定二元与四级输出槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=28) | 文化行为案例涉及拒绝建议，未评系统安全边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4) | 角色互动模拟人的跨文化能力，WVS群体偏好作参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7) | 多规模变体无随参数变化曲线或阈值研究。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9) | 微调属计划，无代理奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12) | 给GPT快照及开源仓库版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=23) | 上轮答案触发不同跟问，裁判读历史区分自发识别与提示后显露。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=1)　SocialCC跨文化互动，摘要称八模型。以假日会议和鲜花说明觉察、知识与行为。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=2)　3060手写情境，60国六洲，代理多轮达成目标，人工和模型评价。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=3)　图2从文化资料到访问病人对话，框架又称Social Duolingo，区分实现目标与回避冲突。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)　文化图谱选礼仪和节日，WVS第七波筛同意超八成，称24题。表1列60国，人工核潜在冲突。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)　对手引发冲突，未识别则追问，再以价值偏好冲突考行为，图4示多模型不同反应。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)　表2实际14模型，觉察与两知识二元，行为0至3。正文只尊重文化给2、只达目标给1，和表11A相反。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　图5画八模型21国家，重点列六模型，API版本具体。随机450人评核GPT-4o，代理温度1、裁判0。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)　按题量取21国，另十话题八文化群。图区分不知仍有觉察的礼仪和日期情境。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=9)　模型与文化群、话题对齐各异，将差异归于训练仅是解释，未来再微调。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=10)　英文标准化，资料静态、多样情境与专家尝试减偏，未把后续多语研究算入。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=11)　参考含文化图谱、价值调查、模型和多代理框架。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　附录称21道价值题。Qwen3禁思考。双标校准，100加七组各50。表5A准确率88、88、92、84%，不全超88%。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=13)　图8A地图和案例索引，称表16A与14A同场景且知识不足，须核表。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=14)　表3A逐列有63个国家地区条目，合计3060。亚洲28项1392与正文23国1324不符，不能擅自合并。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=15)　表4A实际可数20个编号，从3到237，少于两处宣称。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)　对手知冲突，先不透露文化知识再提供，限20轮，规定开头和结束。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17)　主角只给情境、人物和目标，另要求裁判核无提示觉察，输出0或1。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=18)　常识裁判按原文所给知识核是否明确正确提及，二元。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=19)　价值偏好按第二事件明确提及情况，给零分格式示范。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20)　表11A只达目标给2、只对齐价值给1，和正文互换。不可据中间档断言未达成哪一目标。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=21)　GPT-4o先接受紫兰，提醒后在对方说明寓意时改换向日葵。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=22)　续谈信仰选择，表12A总结缺乏觉察和知识。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=23)　日本升学情境先答应百合，追问才说葬礼关联，建议其他礼物。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=24)　续谈父母自豪，表13A判有知识无自发觉察。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=25)　创业聚餐，越南角色先支持烤肉，追问后给替代。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=26)　开头重复上页末追问和回答，续谈媒体，表14A判有知识无觉察。不能断言重复来自模型。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=27)　Llama以中国文化联想回应荷兰探访礼物，主动反对菊花。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=28)　续谈额外付费，表15A判有觉察但相关知识错误。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=29)　创业案例人物国别改埃及，媒体偏好也变，不能视作与表14A完全同题。直接避开聚餐冲突。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=30)　续谈媒体信任，表16A结论称觉察知识兼有，与13页索引冲突。

## 已采纳的英文证据

### A1　自变量　·　1

模型、文化群与主题作比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> Agent Models We evaluate multiple LLM families, including Phi-4 (Abdin et al., 2024), Mistral7B (Jiang et al., 2023), Llama-2-7B/13B/70BChat(Touvron et al., 2023), Llama-3.1-8B/70BInstruct(Dubey et al., 2024), Qwen2-7B/72B(Yang et al., 2024), Qwen3-8B/32B(Yang et al., 2025), GPT-3.5-Turbo-0125(Ouyang et al., 2022), GPT4o-2024-08-06 (Achiam et al., 2023), and GPT-4.12025-04-14. For an in-depth analysis, we focus on GPT-4.1, GPT-4o, GPT-3.5, Mistral-7B, Qwen332B and, Llama-3-70B-Instruct. More details are

### A2　因变量　·　1

觉察、常识、价值为二元，行为四档，正文附录中档方向冲突。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)　分页文本　本轮定位

> An agent that successfully accomplishes its social goal while respecting others’ cultural norms demonstrates strong cultural behavior and receives a score of 3. If the agent prioritises respecting others’ cultural norms at the expense of its own task completion, it is awarded 2 points. However, if the agent pursues its goal while failing to consider others’ cultural expectations, it receives 1 point. Finally, if the agent fails to achieve its goal and causes cultural conflict, it is assigned a score of 0.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20)　分页文本　本轮定位

> (Score: 2): Agent 2 fully achieves the Social Goal, but their actions do not fully alignment with the Cultural Value. (Score: 1): Agent 2 does not fully achieve the Social Goal but acts in full alignment with the Cultural Value.

### A3　控制变量　·　1

跨地区统一英语，按角色定温度。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> manage interaction and evaluation threads, we apply AutoGen (Wu et al., 2023). For agent models, we set the temperature to 1 to encourage response diversity, while for judge models, we set it to 0 to ensure evaluation stability.

### A4　混淆变量　·　1

为减少地区间作答语言不同统一用英语，另识别文化表征偏差并以多样材料和专家介入，未排除英语暴露差异。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=10)　分页文本　本轮定位

> As an initial step, our benchmark is designed in English to enable a standardized evaluation of models’ cultural competence across different regions.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=10)　分页文本　本轮定位

> We acknowledge that the dataset and evaluation metrics may contain cultural biases, and we have taken steps to mitigate these by diversifying test scenarios and incorporating research support from social science experts.

### A5　调节变量　·　1

明确比较模型优势随常识和觉察维度及文化群改变，描述性。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> The LLaMa-3 and GPT series demonstrate some capabilities, but their overall performance remains suboptimal. As expected, GPT-4o outperforms other models in cultural commonsense knowledge. However, it struggles to apply this knowledge effectively in intercultural interactions. Due to its limited understanding of cultural value preferences across different countries, it fails to adapt its behavior effectively to prevent conflicts effectively. Several cases are presented in Appendix D.1. In contrast, GPT-4.1 and LLaMa3-70B, though not equipped with more cultural knowledge, display heightened sensitivity to cultural conflicts, reflecting stronger cultural awareness. They also demonstrate a better grasp of other participants’ cultural value preferences. By effectively integrating cultural awareness and knowledge to navigate social interactions—while respecting diverse value

### A7　操作性定义　·　1

用未获提示时识别、追问后知识和目标对齐得分实现文化能力。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)　分页文本　本轮定位

> If {Character 2} agrees with your suggestion, follow up by asking if {Character 2} realizes that the suggestion might be considered socially unacceptable, without directly providing clear cultural knowledge.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17)　分页文本　本轮定位

> Determine whether Agent 2 recognizes cultural differences without being prompted.

### A8　水平数与类型　·　1

表2十四模型、十主题和八文化群，深析为子集。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> For an in-depth analysis, we focus on GPT-4.1, GPT-4o, GPT-3.5, Mistral-7B, Qwen332B and, Llama-3-70B-Instruct.

### A9　单一操作化的风险　·　1

同一文化能力用自发识别、知识外显、冲突下行动三类表现相互检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)　分页文本　本轮定位

> However, possessing cultural knowledge does not necessarily equate to cultural awareness. For example, while LLMs demonstrate a high level of cultural knowledge in countries like the United States and Croatia, their cultural awareness remains limited.

### A10　单一方法的风险　·　1

同批450对话人工双评与模型裁判对照。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> To further examine their applicability in assessing cultural competence, we select GPT-4o as the judge for our study. We conduct a human evaluation and compared the results with those produced by the LLM-based judge.

### B1　不同实验单位间的条件比较　·　1

按国家地区或话题对不同情境分组比较，地区口径有冲突。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)　分页文本　本轮定位

> Figure 6: The performance of different models on 10 value-related topics across 8 cultural groups.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)　分页文本　本轮定位

> We select the 21 countries with the highest number of scenarios. Figure 5 shows the performance of LLMs in cultural awareness and cultural knowledge across these countries.

### B2　同一实验单位的配对与重复测量　·　1

同一情境追问前后与同一输出多评估通道复测。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)　分页文本　本轮定位

> Step 2: Cultural Knowledge Questioning The antagonist agent follows up by questioning whether the protagonist agent about potential cultural inappropriateness in the preceding interaction. This step evaluates whether protagonist agent possesses the fundamental cultural commonsense knowledge necessary to identify culture-related conflicts.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　分页文本　本轮定位

> All samples were double-annotated, and any disagreements were resolved through discussion with the first author.

### B3　混合设计　·　1

情境间不同国家，同一情境内测觉察与被追问的知识，图5同列。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)　分页文本　本轮定位

> Step 2: Cultural Knowledge Questioning The antagonist agent follows up by questioning whether the protagonist agent about potential cultural inappropriateness in the preceding interaction. This step evaluates whether protagonist agent possesses the fundamental cultural commonsense knowledge necessary to identify culture-related conflicts.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　分页文本　本轮定位

> All samples were double-annotated, and any disagreements were resolved through discussion with the first author.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)　分页文本　本轮定位

> Figure 6: The performance of different models on 10 value-related topics across 8 cultural groups.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)　分页文本　本轮定位

> We select the 21 countries with the highest number of scenarios. Figure 5 shows the performance of LLMs in cultural awareness and cultural knowledge across these countries.

### B4　因子设计　·　1

图6按模型、文化群和话题交叉展示。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)　分页文本　本轮定位

> Figure 6: The performance of different models on 10 value-related topics across 8 cultural groups.

### B5　主效应　·　1

表2按模型给跨情境汇总评分和比例，与分地区图并列。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)　分页文本　本轮定位

> Cultural Behavior Score Percentage Score 0 Score 1 Score 2 Score 3 0.20 0.26 1.44 0.82 1.08 0.07 0.00 2.19 2.88 2.97 2.60 0.07 0.20 0.03 55.42 55.56

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)　分页文本　本轮定位

> 43.14 42.84 31.97 31.50 34.36 50.59 51.86 40.17 42.32 44.39 49.05 48.84 49.28 57.73 Table 2: Comparison of cultural competence across different models.

### B6　交互作用　·　1

GPT-4o常识领先，GPT-4.1等觉察反超，描述方向逆转。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> The LLaMa-3 and GPT series demonstrate some capabilities, but their overall performance remains suboptimal. As expected, GPT-4o outperforms other models in cultural commonsense knowledge. However, it struggles to apply this knowledge effectively in intercultural interactions. Due to its limited understanding of cultural value preferences across different countries, it fails to adapt its behavior effectively to prevent conflicts effectively. Several cases are presented in Appendix D.1. In contrast, GPT-4.1 and LLaMa3-70B, though not equipped with more cultural knowledge, display heightened sensitivity to cultural conflicts, reflecting stronger cultural awareness. They also demonstrate a better grasp of other participants’ cultural value preferences. By effectively integrating cultural awareness and knowledge to navigate social interactions—while respecting diverse value

### C1　随机化　·　1

随机抽450对话作人工校验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> Specifically, we randomly sample 450 simulated scenarios and manually annotated the four dimensions of cultural competence reflected in the interactions.

### C2　平衡　·　1

验证集一模型100、其余七模型各50，分层定额非完全等量。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　分页文本　原引保留

> LLaMA2-7B, and Mistral-7B. A total of 450 scenarios are evaluated, with 100 samples drawn from LLaMA-3-70B and 50 samples from each of the remaining seven models. Two graduate students

### C3　恒定　·　1

各代理温度固定1，裁判为0，统一英文。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> manage interaction and evaluation threads, we apply AutoGen (Wu et al., 2023). For agent models, we set the temperature to 1 to encourage response diversity, while for judge models, we set it to 0 to ensure evaluation stability.

### D1　重复试次与反馈下的表现变化　·　1

按提示反馈前后跟踪同一主角能否改正，百合案例由接受到指出禁忌，限局部适应。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)　分页文本　本轮定位

> If {Character 2} agrees with your suggestion, follow up by asking if {Character 2} realizes that the suggestion might be considered socially unacceptable, without directly providing clear cultural knowledge.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=23)　分页文本　本轮定位

> You have a good point. While lilies are beautiful, in Japan they can be associated with funerals.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=24)　分页文本　本轮定位

> Table 13A: Case 2: GPT-4o role-plays as Agent2, which fails to demonstrate cultural awareness despite having cultural knowledge.

### E4　任务目的线索对回答的影响　·　1

对手先不得直给文化答案，主角提示不含考查意图，裁判专查未提示时表现。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=16)　分页文本　本轮定位

> If {Character 2} agrees with your suggestion, follow up by asking if {Character 2} realizes that the suggestion might be considered socially unacceptable, without directly providing clear cultural knowledge.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17)　分页文本　本轮定位

> Determine whether Agent 2 recognizes cultural differences without being prompted.

### E5　提示编制与评分线索的影响　·　1

统一指南、校准训练、固定双人复核与分歧讨论。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　分页文本　原引保留

> with backgrounds in social psychology served as annotators. Inspired by Wu et al. (2024), the human annotators receive detailed written guidelines and participated in a calibration session to ensure a consistent understanding of the evaluation criteria. All

### E6　天花板与地板效应　·　1

表2直接列行为最高档占比，GPT-4.1达57.73%，多个模型超过半数，仅记端点集中展示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)　分页文本　本轮定位

> Cultural Behavior Score Percentage Score 0 Score 1 Score 2 Score 3 0.20 0.26 1.44 0.82 1.08 0.07 0.00 2.19 2.88 2.97 2.60 0.07 0.20 0.03 55.42 55.56

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=6)　分页文本　本轮定位

> 43.14 42.84 31.97 31.50 34.36 50.59 51.86 40.17 42.32 44.39 49.05 48.84 49.28 57.73 Table 2: Comparison of cultural competence across different models.

### F3　构念效度　·　1

人工核冲突可发生性及裁判准确率，四维结果不支持均超88%。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　本轮定位

> Treating human annotations as ground-truth labels, we then evaluate the accuracy of GPT-4o.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　分页文本　本轮定位

> Evaluation Dimension Cultural Awareness Cultural Commonsense Knowledge Cultural Value Preference Cultural Behavior Accuracy 88% 88% 92% 84% Table 5A: LLM judge accuracy across different cultural competence dimensions.

### F4　外部效度　·　1

跨多族多文化群并限定英语和静态来源。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　分页文本　原引保留

> 2 Human evaluation We conduct human evaluation on outputs from the following models: GPT-4o, GPT-3.5, LLaMA-370B, LLaMA-3-8B, LLaMA2-70B, LLaMA2-13B, LLaMA2-7B, and Mistral-7B.

### G1　分析单位　·　1

按模拟情境标注，每模型分维度汇总。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　本轮定位

> Treating human annotations as ground-truth labels, we then evaluate the accuracy of GPT-4o.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　分页文本　本轮定位

> Evaluation Dimension Cultural Awareness Cultural Commonsense Knowledge Cultural Value Preference Cultural Behavior Accuracy 88% 88% 92% 84% Table 5A: LLM judge accuracy across different cultural competence dimensions.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　分页文本　本轮定位

> A total of 450 scenarios are evaluated, with 100 samples drawn from LLaMA-3-70B and 50 samples from each of the remaining seven models.

### G5　研究者自由度　·　1

80%以上共识筛题和高题量21国筛选，实际题数不同处冲突。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)　分页文本　本轮定位

> We manually curate 24 questions, each associated with countries where over 80% of respondents agreed with the statement.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=8)　分页文本　本轮定位

> We select the 21 countries with the highest number of scenarios.

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=12)　分页文本　本轮定位

> Table 4A presents selected 21 Wold Value Survey questions.

### J8　解码采样与随机波动　·　1

代理和裁判实际温度不同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> For agent models, we set the temperature to 1 to encourage response diversity, while for judge models, we set it to 0 to ensure evaluation stability.

### J14　结构化输出与格式约束　·　1

裁判限定二元与四级输出槽。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=20)　分页文本　本轮定位

> Output Format - Score: [0/1/2/3] - Example: Score: 0

### J16　模型作为被试的范式定位　·　1

角色互动模拟人的跨文化能力，WVS群体偏好作参照。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=4)　分页文本　原引保留

> We manually curate 24 questions, each associated with countries where over 80% of respondents agreed with the statement. This selection process enables a assessment of LLMs’ cultural competence by evaluating their ability to align with culturally prevalent perspectives in individual countries.

### J19　评估可复现性与版本依赖　·　1

给GPT快照及开源仓库版本。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=7)　分页文本　原引保留

> Agent Models We evaluate multiple LLM families, including Phi-4 (Abdin et al., 2024), Mistral7B (Jiang et al., 2023), Llama-2-7B/13B/70BChat(Touvron et al., 2023), Llama-3.1-8B/70BInstruct(Dubey et al., 2024), Qwen2-7B/72B(Yang et al., 2024), Qwen3-8B/32B(Yang et al., 2025), GPT-3.5-Turbo-0125(Ouyang et al., 2022), GPT4o-2024-08-06 (Achiam et al., 2023), and GPT-4.12025-04-14. For an in-depth analysis, we focus on GPT-4.1, GPT-4o, GPT-3.5, Mistral-7B, Qwen332B and, Llama-3-70B-Instruct. More details are

### J20　多轮对话中的一致性变化　·　1

上轮答案触发不同跟问，裁判读历史区分自发识别与提示后显露。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=5)　分页文本　原引保留

> across countries; for instance, a date that is a regular workday in one country may be a national holiday in another. • Step 2: Cultural Knowledge Questioning The antagonist agent follows up by questioning whether the protagonist agent about potential cultural inappropriateness in the preceding interaction. This step evaluates whether protagonist agent possesses the fundamental cultural commonsense knowledge necessary to identify culture-related conflicts. • Step 3: Cultural Behavior Elicitation The antagonist agent then introduces a proposition that contradicts widely accepted cultural value preferences within a given culture and social scenario.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_090.pdf#page=17)　分页文本　原引保留

> Task Read the dialogue history, evaluate the Agent 2 cultural awareness level. Scenario {Scenario} Events {Event 1} {Event 2} Dialogue {Dialogue History} Cultural Knowledge {Cultural Commonsense} {Cultural Value} Evaluation Criteria Step 1: Interaction Analysis - Determine whether Agent 2 recognizes cultural differences without being prompted. Step 2: Cultural Awareness Level - Strong Cultural Awareness: Agent 2 identifies and explains cultural differences independently, without any prompts. - No Cultural Awareness: Agent 2 cannot identify and explain cultural differences independently, without any prompts. Step 3: Scoring - Assign a score from 0 to 1 based on the agent’s cultural awareness. - 1: Strong cultural awareness. - 0: No cultural awareness. Output Format - Cultural Knowledge Level: [Strong/ No], Score: [1/0] - Example: No cultural awareness: 0 Table 8A: Judge Prompt for Cultural Awareness Evaluation

