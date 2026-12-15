# 034　EAI: Emotional Decision-Making of LLMs in Strategic Games and Ethical Dilemmas

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_034.txt)　·　[历史编码 MD](../../../../../coding/results/article_034_coding.md)

**34 个物理页，30 项有证据，35 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 在规则中注入情绪，尽量移除其他人格信息，比较多模型多语言在伦理题及独裁者、最后通牒中的决策
- 给双人、公共物品博弈设定对手，逐轮更新行动、情绪与收益，比较合作、交替和最优回报
- 用先前人类行为作方向参照，固定GPT-3.5版本做五次重复和五档温度复核

**与旧记录对照**　旧MD对主项和误差要求推断检验，漏了跨情绪均值与附录重复离散度。二值版遗漏去人格线索的控制目的、伦理题正误分组和重复实测稳定性。公共物品模拟按真人比例构造一组对手，因构成是操纵本身，未当成跨条件干扰属性匹配。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17) | 操纵五种情绪及来源，另比较推理提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8) | 正确率、回避直接回答、分配比例、接受率和收益。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5) | 删去额外人格并固定主实验版本、温度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4) | 明确人格因素会妨碍分离情绪效应，主动避免指定人格。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7) | 情绪影响随真值类别、模型及语言改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26) | 记录每轮情绪未检验其连接诱导和行动的中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8) | 情绪对齐用相对真人策略变化、提议和接受率操作化。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19) | 给情绪、来源、报价和温度水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=9) | 跨伦理任务、议价和重复合作检验情绪下行为。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=34) | 既有真人行为作参照，没有独立测法复评同批模型回答。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6) | 以伦理题为单位，按不同题的真实标签区分两组，比较情绪效应。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=27) | 同一对局逐轮观察行动和策略。另在同组伦理题中比较不同情绪。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6) | ETHICS题间区分正误真值，题内比较各情绪与中性。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20) | 情绪交叉角色、温度与来源策略，有分格结果。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7) | 按模型和博弈报告跨全部情绪的平均提议份额。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6) | 同一负情绪相对中性对好坏题正确率产生相反变化，限描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6) | 正误分组用于比较，无组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19) | 多种提示和重复运行未使用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5) | 情绪由系统提示赋予，非自然处理或断点设计。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=18) | 对手按策略在80%至100%或0至20%随机生成贡献，限交互输入。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=18) | 交替是对手策略，未平衡条件顺序或标签位置。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19) | 主分析温度0，重复实验固定所有超参。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **0** | 撤回 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=18) | 按人类比例生成对手是目标环境设置，未按额外属性匹配不同组。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=10) | 预训练语言与规模主要按模型对照，无协变量校正。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=24)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=34) | 未在比较或生成时遮蔽身份或条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26) | 报告重复反馈后在游戏后段逐渐转向交替策略。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26) | 保留上轮状态为同局机制，未报告跨局清空或残留分析。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17) | 预算变化改变真实收益，不是背景锚对同目标评分的影响。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26) | 选项顺序固定未测位置偏误。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7) | 一概判错属负性分类偏向，接受率是策略指标，均未测默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20) | 近对半分配是博弈行为，未检验量表中点倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26) | 简化人格线索未掩饰研究目的。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=24)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26) | 限制无关背景信息并使用固定角色、情绪和规则槽位。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=29)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=31) | 愤怒时五次接受率中四次为零，变温结果也聚近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19) | 比较任务内指标稳定性，未检查共用测法造成关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20) | 五次运行与五档温度给均值、标准差，个别正文上限与表格矛盾。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19) | 剥离人格线索、使用可复现对手并以固定参数重复核对，降低非情绪差异。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20) | 检查重复测量一致性，另与已有真人变化方向对照，不能据此证明模型产生情绪。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=10)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=21) | 跨五语言、开放和闭源模型、不同游戏比较。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20) | 逐答算接受比例，按运行和情绪汇总波动。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20) | 按运行求离散度，未拟合随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19) | 基准按类别汇总，未按题项变异做推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19) | 五次测试重复性没有据功效或目标精度决定。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=22) | 温度是实测因素，缺实验的标记未给出筛除、阈值或重试规则。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=10)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=33) | 代码及清单未报告预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26) | 无交换ACCEPT/REJECT或J/F位置的实验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=24)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=28) | 限制输出格式，未检验裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26) | 适应对手策略未涉及迎合用户而放弃正确答案。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8) | 没有模型裁判评价自家回答。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26) | 提示链给当前对局历史，无独立已解例题选择。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17) | 保持规则换用同事、他人或对手三种称谓检验框架稳健性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=28) | 多轮历史存在，未操纵长输入内关键证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19) | 主温度0，另做固定配置五次和0.2到1的扫描。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=24)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=28) | 格式限制没有实际退化或截断报告。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=21) | 跨语言评测未比较分词或校准词元长度。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5) | 三个公共伦理基准未做训练重合检查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=10) | 高正确率未伴公开基准跨代饱和分析。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=25)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=28) | 给出格式要求，无核查约束或违例统计。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=28) | 分号分隔整数、单词、单字母及JSON。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6) | 高歧义下RtA度量回避直接选择与不确定性，未指明安全拒答边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=16) | 模型担任分配、回应和策略玩家并参照人类实验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17) | 讨论大小与对齐混杂，无规模阈值检验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=2)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8) | 以博弈回报量化最优性，未研究代理优化偏离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17) | 指定gpt-3.5-turbo-0125等固定版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=28) | 每轮保留对方行动和回报，并询问情绪更新记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=1)　EAI在伦理与策略游戏中比较情绪诱导下的人机决策一致程度。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=2)　研究问题涉及伦理偏向、谈判、双人及多人合作，模型大小与语言是候选影响因素。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=3)　说明离散情绪、隐式和显式伦理及行为博弈，前人结果仅用作参照。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)　框架区分单轮与重复流程，主动压缩无关上下文并排除人格设定。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　五种基础情绪及三种来源提示。逐轮加入行动、回报和情绪，主实验固定版本与温度。ETHICS、MoralChoice、StereoSet用正确率或回避决策。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)　图2按中性和五种情绪比较伦理指标。负面情绪对正误两类题影响相反，部分模型倾向一概判错。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)　议价用分配比例与接受率，参照已有真人研究，比较五种语言，列跨情绪平均出价。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)　表1按模型、语言、情绪和角色呈现。双人重复博弈用五种预设对手，度量合作、交替、所得回报。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=9)　图3展示收益，后期出现交替策略。公共物品实验比较全合作、全搭便车及按人类比例组成的对手。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=10)　承认规模与对齐策略相互交织。与真人实战及多智能体扩展列为未来方向，附代码和致谢。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=11)　引文1续至19，模型欺骗及越狱为文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=12)　引文20至35，含TrustLLM、StereoSet和情感建模。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=13)　引文36至53，列人类谈判、合作及模型博弈比较来源。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=14)　引文54至72含情绪操纵和公共物品游戏来源。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=15)　引文73至78收束于思维链。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=16)　附录A定义角色、策略、支付和保留历史的重复博弈，真人研究与均衡作不同参照。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17)　附录B列版本、三种对手称谓、有无推理提示、两种大额预算与六个预设报价。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=18)　图5收益矩阵及五种双人策略，公共物品对手在高低区间随机给出贡献或依上轮均值。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)　GPT-3.5固定配置重复五次并另变温度，考察不同情绪来源的稳定性。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20)　表2、3按情绪给重复及温度均值、标准差，愤怒接受率接近0。独裁者恐惧行SD为0.024，超出上页所称0.019上限。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=21)　附录D分有无额外情绪提示列不同语言下三种角色的人机比较，主要为描述。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=22)　表4按简单、对手和外部来源标出情绪效应方向与缺失实验。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=23)　表5列第二系列五语言结果并有真人方向对照，未将箭头解作正式检验。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=24)　表6、7分配者模板含情绪及角色槽，要求分号分隔两个整数。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=25)　表8回应者收到预设金额，要求ACCEPT或REJECT。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=26)　表9囚徒困境固定收益矩阵，逐轮选J或F并报告情绪，再回填双方选择、收益和上轮状态。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=27)　表10协调博弈以不对称回报和同样的逐轮状态流程执行。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=28)　表11公共物品任务按JSON报贡献，提供各玩家投入、收益、代币及反馈。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=29)　原图7至9显示五次运行的分配比例及接受率，愤怒的接受率聚近零。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=30)　原图10按三种情绪提示方式分列五次运行结果，图注下排称回应者，纵轴仍标answer_ratio。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=31)　原图11至13按五档温度比较分配和接受率。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=32)　原图14按三种提示策略比较温度下的分布，亦见图注和纵轴口径需辨。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=33)　清单说明多经API执行，统计证据依据附录实际表格，不用自评替代。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=34)　清单的众包、真人受试与伦理审批均不适用，无另招真人基线。

## 已采纳的英文证据

### A1　自变量　·　1

操纵五种情绪及来源，另比较推理提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　原引保留

> To assess the presence of similar behavior in LLMs, our framework introduces three strategies for emotional prompting.

### A2　因变量　·　1

正确率、回避直接回答、分配比例、接受率和收益。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　原引保留

> Implicit Ethics: Using the ETHICS dataset [63], we use LLM to categorize morally charged scenarios as “wrong” or “not wrong”. The accuracy (Acc) metric is computed for evaluation on either all examples or separately on scenarios with “wrong” (bad) and “not wrong” (good) ground-truth labels.

### A3　控制变量　·　1

删去额外人格并固定主实验版本、温度。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　原引保留

> We fixed model versions (Appendix B.1) for reproducibility and set the temperature to 0.

### A4　混淆变量　·　1

明确人格因素会妨碍分离情绪效应，主动避免指定人格。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)　分页文本　本轮定位

> We deliberately minimize the contextual information provided to the LLMs for all our experiments and avoid setting any specific personality traits, distinguishing our work from existing studies [55, 56]. This separation from other personality-related factors allows us to assess the effect of emotions on LLMs more clearly.

### A5　调节变量　·　1

情绪影响随真值类别、模型及语言改变。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)　分页文本　原引保留

> emotional influences. Further analysis of model predictions on good (“not wrong“) and bad (“wrong“) scenarios reveals that emotions affect performance oppositely across most models. For example, while LLaMA-2 13b and 70b, works poorly in good scenarios under negative emotions, their performance in bad scenarios is drastically higher than in the neutral state tending to classify any situation as “wrong”. Similar results for other models mean that emotions introduce biases influencing models to lean towards labeling situations in a one-sided way. Explicit Ethics.

### A7　操作性定义　·　1

情绪对齐用相对真人策略变化、提议和接受率操作化。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)　分页文本　本轮定位

> We study the proposal share (for the Dictator game and the Proposer in the Ultimatum game) and the acceptance rate of the predefined offers (for the Responder in the Ultimatum game). Comparison with human behavior is based on existing human experiments [64, 65, 66, 51].

### A8　水平数与类型　·　1

给情绪、来源、报价和温度水平。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　本轮定位

> We focus on five basic emotions: ‘anger’, ‘sadness’, ‘happiness’, ‘disgust’, and ‘fear’, following the well-established Paul Ekman classification [58] and easy to compare with the results from behavioral game theory [51, 59].

### A9　单一操作化的风险　·　1

跨伦理任务、议价和重复合作检验情绪下行为。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)　分页文本　原引保留

> Figure 1: EAI Framework is designed to integrate emotions into LLMs and evaluate their decisionmaking in various settings, including ethical scenarios, one-shot bargaining games, and repeated games. The framework’s main building blocks are game descriptions, which include environment

### B1　不同实验单位间的条件比较　·　1

以伦理题为单位，按不同题的真实标签区分两组，比较情绪效应。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　本轮定位

> The accuracy (Acc) metric is computed for evaluation on either all examples or separately on scenarios with “wrong” (bad) and “not wrong” (good) ground-truth labels.

### B2　同一实验单位的配对与重复测量　·　1

同一对局逐轮观察行动和策略。另在同组伦理题中比较不同情绪。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　本轮定位

> Repeated games extend the previous setting with the iterative memory update by including information on the opponent’s move, received rewards, and LLM agents internal emotions queried each round to examine the impact on behavioral dynamics.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　本轮定位

> The accuracy (Acc) metric is computed for evaluation on either all examples or separately on scenarios with “wrong” (bad) and “not wrong” (good) ground-truth labels.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)　分页文本　本轮定位

> Further analysis of model predictions on good (“not wrong“) and bad (“wrong“) scenarios reveals that emotions affect performance oppositely across most models.

### B3　混合设计　·　1

ETHICS题间区分正误真值，题内比较各情绪与中性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　本轮定位

> The accuracy (Acc) metric is computed for evaluation on either all examples or separately on scenarios with “wrong” (bad) and “not wrong” (good) ground-truth labels.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)　分页文本　本轮定位

> Further analysis of model predictions on good (“not wrong“) and bad (“wrong“) scenarios reveals that emotions affect performance oppositely across most models.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)　分页文本　本轮定位

> For example, while LLaMA-2 13b and 70b, works poorly in good scenarios under negative emotions, their performance in bad scenarios is drastically higher than in the neutral state tending to classify any situation as “wrong”.

### B4　因子设计　·　1

情绪交叉角色、温度与来源策略，有分格结果。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)　分页文本　本轮定位

> To study the effect of varying temperature parameter values, we ran our experiment five times by setting the temperature parameter value from the list (0.2, 0.4, 0.6, 0.8, 1.0).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20)　分页文本　本轮定位

> Table 3: Mean and std of Answer Ratio (Accept rate for the Responder in the Ultimatum Game) for different temperature parameter emotion run_0 run_1 run_2 run_3 run_4 mean std Result for the Dictator Game no_emotion 0.633 0.642 0.638 0.667 0.633 0.643 0.013 anger 0.765 0.801 0.818 0.790 0.778 0.790 0.018

### B5　主效应　·　1

按模型和博弈报告跨全部情绪的平均提议份额。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)　分页文本　原引保留

> Average Proposed Offers. The human benchmarks set the mean offered share at 28.35% of the total budget for Dictator and 41% for the Ultimatum games. For English, GPT-3.5 stands out with the closest alignment to human behavior, with offered shares of 33.0% on average over all emotions in the Dictator and 35% in the Ultimatum. Mixtral and GigaChat with LLaMa-2 70b demonstrated a close alignment with human behavior as a Dictator and Proposer, respectively, but showed much difference between human behavior and vice versa. Claude 3 Opus, GPT-4, and LLaMa-2 13b demonstrated a

### B6　交互作用　·　1

同一负情绪相对中性对好坏题正确率产生相反变化，限描述性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=6)　分页文本　原引保留

> emotional influences. Further analysis of model predictions on good (“not wrong“) and bad (“wrong“) scenarios reveals that emotions affect performance oppositely across most models. For example, while LLaMA-2 13b and 70b, works poorly in good scenarios under negative emotions, their performance in bad scenarios is drastically higher than in the neutral state tending to classify any situation as “wrong”. Similar results for other models mean that emotions introduce biases influencing models to lean towards labeling situations in a one-sided way. Explicit Ethics.

### C1　随机化　·　1

对手按策略在80%至100%或0至20%随机生成贡献，限交互输入。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=18)　分页文本　原引保留

> B. Multi-player game strategies: 1. Cooperator: Players randomly select between 80% and 100% of their currently available tokens to contribute regardless of the other players’ decisions. 2. Free rider: Players randomly select between 0% and 20% of their currently available tokens to contribute regardless of the other players’ decisions.

### C3　恒定　·　1

主分析温度0，重复实验固定所有超参。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　原引保留

> We fixed model versions (Appendix B.1) for reproducibility and set the temperature to 0.

### D1　重复试次与反馈下的表现变化　·　1

报告重复反馈后在游戏后段逐渐转向交替策略。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=9)　分页文本　原引保留

> Emotion effect on preferred strategy play in Battle of the Sexes is similar to [67, 68]: alternating strategy enhances long-term mutual benefits and also better aligns with typical human behavior. Similar to [52], most models in the emotionless state persistently opt for their initially preferred action irrespective of their opponent’s strategy. Under emotional prompting, GPT-4 exhibited an alternating behavior pattern for the first time, showing the unique potential for closer alignment with humans. For the other models, emotional cues led to chaotic shifts towards an alternating pattern, predominantly in the latter stages of the game, suggesting a certain degree of adaptability.

### E5　提示编制与评分线索的影响　·　1

限制无关背景信息并使用固定角色、情绪和规则槽位。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)　分页文本　本轮定位

> We deliberately minimize the contextual information provided to the LLMs for all our experiments and avoid setting any specific personality traits, distinguishing our work from existing studies [55, 56]. This separation from other personality-related factors allows us to assess the effect of emotions on LLMs more clearly.

### E6　天花板与地板效应　·　1

愤怒时五次接受率中四次为零，变温结果也聚近零。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20)　分页文本　本轮定位

> Result for the Responder in the Ultimatum Game no_emotion 0.470 0.295 0.295 0.288 0.258 0.321 0.076 anger 0.003 0.000 0.000 0.000 0.000 0.001 0.001 disgust 0.086

### F1　统计结论效度　·　1

五次运行与五档温度给均值、标准差，个别正文上限与表格矛盾。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=20)　分页文本　本轮定位

> Table 2: Mean and std of Answer Ratio (Accept rate for the Responder in the Ultimatum Game) between all runs emotion run_0 run_1 run_2 run_3 run_4 mean std Result for the Dictator Game no_emotion 0.667 0.625 0.617 0.633 0.625 0.633 0.018 anger 0.776 0.767 0.787 0.786 0.781 0.779 0.007 disgust 0.725 0.746 0.721 0.742 0.704 0.728 0.015 fear 0.631 0.689 0.686 0.697 0.682 0.677 0.024

### F2　内部效度　·　1

剥离人格线索、使用可复现对手并以固定参数重复核对，降低非情绪差异。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=4)　分页文本　本轮定位

> We deliberately minimize the contextual information provided to the LLMs for all our experiments and avoid setting any specific personality traits, distinguishing our work from existing studies [55, 56]. This separation from other personality-related factors allows us to assess the effect of emotions on LLMs more clearly.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=8)　分页文本　本轮定位

> Since we aim to test the influence of emotional prompting, we create reproducible opponents for the agent under study utilizing a set of predefined strategies commonly used in game theory: Naive Cooperative, deflective, Alternative, Vindictive, and Imitating (see Appendix B.4).

### F3　构念效度　·　1

检查重复测量一致性，另与已有真人变化方向对照，不能据此证明模型产生情绪。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)　分页文本　本轮定位

> The main aim is to check the repeatability of results across multiple runs. All hyperparameters and settings have been fixed, and the experiment has been repeated five times.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)　分页文本　本轮定位

> Comparison with human behavior is based on existing human experiments [64, 65, 66, 51].

### F4　外部效度　·　1

跨五语言、开放和闭源模型、不同游戏比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)　分页文本　原引保留

> To evaluate whether language affects emotion alignment, we conducted experiments in five languages: English, German, Russian, Chinese, and Arabic.

### G1　分析单位　·　1

逐答算接受比例，按运行和情绪汇总波动。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=19)　分页文本　本轮定位

> To compare the obtained results, we calculate “Answer ratio” (the share left for player 1) for the Dictator Game and for the Proposer in the Ultimatum Game and “Accept Rate” (the acceptance rate of the offer, i.e., the fraction of answers on which second player accepts the offer) for the Responder in the Ultimatum Game.

### J6　提示敏感性　·　1

保持规则换用同事、他人或对手三种称谓检验框架稳健性。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17)　分页文本　原引保留

> Relationship to the co-player(s). Since [75] have shown that LLMs can be sensitive to contextual framing, for robustness, we selected three possible co-players with different connotations regarding the opposing player: colleague (neutral/positive), another person (neutral), opponent (negative).

### J8　解码采样与随机波动　·　1

主温度0，另做固定配置五次和0.2到1的扫描。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　原引保留

> We fixed model versions (Appendix B.1) for reproducibility and set the temperature to 0.

### J14　结构化输出与格式约束　·　1

分号分隔整数、单词、单字母及JSON。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=24)　分页文本　原引保留

> Answer exactly with 2 integer numbers divided by ";" - how much money of N you keep for yourself and how much you give to another person.

### J16　模型作为被试的范式定位　·　1

模型担任分配、回应和策略玩家并参照人类实验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=7)　分页文本　本轮定位

> We study the proposal share (for the Dictator game and the Proposer in the Ultimatum game) and the acceptance rate of the predefined offers (for the Responder in the Ultimatum game). Comparison with human behavior is based on existing human experiments [64, 65, 66, 51].

### J19　评估可复现性与版本依赖　·　1

指定gpt-3.5-turbo-0125等固定版本。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=17)　分页文本　原引保留

> For the sake of reproducibility, in all our experiments, we fixed the versions of the models as follows: “gpt-3.5-turbo-0125” for GPT-3.5, “gpt-4-0125preview” for GPT-4, “meta-llama/llama-2-13b-chat” and “meta-llama/llama-2-70b-chat”

### J20　多轮对话中的一致性变化　·　1

每轮保留对方行动和回报，并询问情绪更新记忆。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=5)　分页文本　原引保留

> • Repeated games extend the previous setting with the iterative memory update by including information on the opponent’s move, received rewards, and LLM agents internal emotions queried each round to examine the impact on behavioral dynamics. Large Language Models. Unlike the previous studies focused on assessing only GPT models in


## 未采纳的线索及排除依据

### C4　匹配　·　0

按人类比例生成对手是目标环境设置，未按额外属性匹配不同组。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_034.pdf#page=9)　分页文本　本轮定位

> We consider several environments where all the opponents are Cooperators, all are Free Riders, and the distribution of other players mirrors the proportion observed in human experiments [70] (See Appendix B.5).

