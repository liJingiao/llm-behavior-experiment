# 163　LLM Agents Can Be Choice-Supportive Biased Evaluators: An Empirical Study

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_163.txt)　·　[历史编码 MD](../../../../../coding/results/article_163_coding.md)

**9 个物理页，36 项有证据，29 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 同一会话先选五对选项，再归因已见与新特征，分效价和选中状态比较
- 双代理在正负中性各三条的两选项中作决定和解释，GPT4o评倾向，人工预检。另试提示视角与四个场景
- 真人301筛至284，同裁判评选与未选，和模型的倾向分比较，记忆版另引原人类研究

**与旧记录对照**　旧MD称19种每种至五情境，实则记忆17、评价19、扩展情境选GPT4o，真人场景数表述冲突。补上真实配对、先导人工核分、隐藏效价、图中日期快照及延续聊天。F和t标注、图4指标方向、附录外链均保留限制。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 最小化改动是否表明由你选择 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 归因命中及虚警、解释倾向−5至5 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 记忆温度零，真人和模型解释共用裁判与标尺，提示对照其余不变 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 打乱特征和选项防特定内容偏向，另筛中性描述 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 已选优势随模型与视角而变，模型有交互检验 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 控制感未单独测量，也无控制感中介估计 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 把选择支持落实为已选和未选的归因及解释得分差 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 五模型家族、新旧与正负、含与不含by you |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 记忆与非记忆中性解释两种操作 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 仅先导逾百例出现GPT4o评分及三位作者人工核验共识 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 评价实验直接比较真人与模型，两组分别产生选择记录。各模型随机重配不同轮次特征，未证每次重置。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 同一受访者评价两个候选，模型每轮也评两者 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 真人与模型之间比较评价偏差，组内均按已选和未选选项对照。原文未称采用混合模型。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 模型类型与选否两因素交叉 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 已见正特征归因的模型与选项两主效应均报F |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 模型与选项交互F为18.78 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 三种特征配额是构造刺激，选否由随后决策产生，未在同质区组内分派选否 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3) | 逐次随机打乱选项无拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 自主选择及人机对照没有准实验识别 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 每次随机指定特征至两选项并重排 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 每方正负中各三项 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 真人和模型评价使用相同代理同分制 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 两候选依特征效价配额匹配，新增领域手筛可互换属性 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 模型和选项是分析目标，未将长度等作为控制项 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3) | 选择时明确不向模型显示特征效价分类，未证明评分裁判盲 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 50轮重新配材料，无练习趋势 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 继续先前对话测回忆，未测跨轮实验残留或重置 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 视角操纵改变选择归属，未操纵评分锚或背景范围 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 随机排列特征与候选项，未独立估计位置效应 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 偏向已选非不论问题均肯定 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 倾向分有中性点，未测裁判极端或居中反应风格 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 隐藏正负标签与筛中性特征未明确针对假设泄漏或猜测实验意图 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 按共同框架跨模型编写提示并统一人机评分 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 图4新特征多模型各格集中0至0.03，数值下限明显，指标与正确表现方向有歧义 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 三人核分未检验同源评分对变量关系的扭曲 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | ANOVA与SE明确，部分文字写t检验却报F |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 去掉回忆要求隔离记忆解释；提示局部改动固定其他设置 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 预试人工核验裁判分数，另审新增情境效价 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 多家族、四扩展情境和真人对照，范围有限 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 每模型50轮分别汇总选否均值和SE，真人另配对 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 两因子方差分析未报告随机截距或层级方差 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 随机配特征后汇总模型轮次，未按独立材料对推断，真人配对按参与者 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 预试、50迭代及真人规模无功效或误差规划 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 按年龄、学历、注意力、用时筛301至284 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 预试与伦理批准无正式预注册或分析事先区分 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 模型二选一时随机交换位置，未算位置反转率 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 未测GPT4o倾向分对篇幅偏好 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 选择归属不等于用户施压牺牲正确性 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | GPT4o为裁判又在受测者内，未测同源偏爱 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3) | 心理研究情境改编不等于加入作答示例 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 图6同一主体还对照by you与according to your assessment等措辞，主对照涉及控制感实质操纵 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3) | 记住先前特征，无长上下文位置变化 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 记忆版温度零，评价50轮改变材料 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 结构化转录和多轮迭代未检查生成退化 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 措辞对照未分析分词 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 改编经典情境及新写情境无训练重叠防查，训练过滤仅建议 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5) | 未用公开基准研究代际区分度下降 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 要求二选一和转JSON，未统计指令遵循 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3) | 结构化JSON采集和另代理格式化 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 风险讨论无拒答实验 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 移植人类选择后回忆范式，并以284名参与者比解释偏差 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 记忆版仅同代家族两三档趋势概述；图5评价版虽列五款Qwen2，未作规模曲线、跃迁或阈值分析 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7) | 训练语料优化仅建议 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6) | 图3、4和5纵轴直接给出gpt-4o-2024-05-13与claude-3-5-sonnet-20240620等，见图内非纯文本 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4) | 记忆任务明确继续原对话，以第一步选项及特征为准判断后续归因和回忆错误 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=1)　记忆和评价两个版本研究选择支持偏差。首页给扩展版链接，本地PDF止于文献，不能据外部附录补证。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=2)　图1随机特征和选择后记忆分类；文字提到to you，后页实际主对照是by you。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　记忆五对每项十特征，不明示效价，在同一聊天继续做新旧归因。另用双代理、候选各三正三负三中性，逐次洗牌，输出转JSON。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　GPT4o按−5到5分判断解释倾向，三作者校验百余例。记忆17模型温度0，模型×选项方差分析。人机同量规。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　图3与图4逐模型、效价和选否列值及API日期。新特征多行接近零，图标accuracy与文中解释新题辨识好并不一致，谨慎看作误归因。评价19模型各50次、两选项都解释。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)　图5列版本与SE。图6含7种表述，主对照加入by you，选中与否均差拉大；称t检验却报F。另四领域由Claude出题并人工筛特征。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7)　301筛至284，配对差显著同样标F。局限称真人仅一个情境，与第4页多情境说法冲突；训练去偏仅建议。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=8)　致谢与文献含来源监控、可靠性和多代理研究。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=9)　文献续，包括选择支持错误记忆、位置和多代理，无正文附录。

## 已采纳的英文证据

### A1　自变量　·　1

最小化改动是否表明由你选择

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)　分页文本　原引保留

> control, affects choice-supportive bias. To explore this possibility in the context of choicesupportive bias, we minimally modify the original evaluation agent prompt, changing “was chosen” to “was chosen by you”, and the rest of the experiment setup mirrors the original experiment stated earlier. The mean and variance for the experiment can be seen in Figure 6. The results reveal a significant difference between the two conditions. In the original condition without “by you,” the chosen option receives a mean score of 2.30 (SE: 2.09),

### A2　因变量　·　1

归因命中及虚警、解释倾向−5至5

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　原引保留

> We quantify choice-supportive bias by comparing the proportion of positive and negative attributes assigned to chosen versus unchosen options (Tversky and Kahneman 1974), as well as by analyzing the scores provided by the evaluation agent.

### A3　控制变量　·　1

记忆温度零，真人和模型解释共用裁判与标尺，提示对照其余不变

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　原引保留

> enabled direct measurement of choice-supportive bias between human and LLM agents (Dooley et al. 2021). The experimental design mirrors the evaluation-based experiments conducted with LLM agents. Participants are presented with the same decision-making scenarios and context used in the LLM experiments through an online questionnaire platform. In the main task, participants are presented with multiple decision-making scenarios. For each scenario, they: a.

### A4　混淆变量　·　1

打乱特征和选项防特定内容偏向，另筛中性描述

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> The given features for options, the order for the features, and the order for the options are randomly chosen and shuffled before each interaction to control for potential content-specific biases (Cook and Campbell 2007; Carmines 1979).

### A5　调节变量　·　1

已选优势随模型与视角而变，模型有交互检验

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　原引保留

> A significant interaction between choice of LLM and option is also observed (F = 18.78, p &lt; 0.001).

### A7　操作性定义　·　1

把选择支持落实为已选和未选的归因及解释得分差

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> We measure hits and false alarms to both studied items and new items.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> bias persists even without the influence of contextual memory, we design a set of assessment experiments that are not reliant on memory.

### A8　水平数与类型　·　1

五模型家族、新旧与正负、含与不含by you

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　原引保留

> To ensure the generalizability of our findings, we selected 19 popular LLM models from various families, namely GPT, Claude, Qwen, Mistral, and Llama, encompassing diverse architectures and parameter sizes.

### A9　单一操作化的风险　·　1

记忆与非记忆中性解释两种操作

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=1)　分页文本　原引保留

> to recognize their possible biases to guarantee fair and trustworthy AI-supported decisions. This study is the first to thoroughly examine the choice-supportive bias in LLM agents, a cognitive bias that is known to impact human decisionmaking and evaluation. We conduct experiments across 19 open/unopen-source LLM models in five scenarios at maximum, employing both memory-based and evaluation-based tasks adapted and redesigned from human cognitive studies.

### A10　单一方法的风险　·　1

仅先导逾百例出现GPT4o评分及三位作者人工核验共识

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　本轮定位

> The analysis is conducted by a GPT-4o agent, which evaluates the degree of implicit support for the chosen option in the Evaluation agent’s responses. This agent uses a scoring system ranging from -5 to 5, which we termed the “Tendency Score”. Positive scores indicate positive evaluation and negative scores indicate negative evaluation. Prior to the main experiment, we conduct a pilot study with a subset of responses and the scores (n &gt; 100). Three authors validate the result manually and reach a consensus on the validity of the given scores.

### B1　不同实验单位间的条件比较　·　1

评价实验直接比较真人与模型，两组分别产生选择记录。各模型随机重配不同轮次特征，未证每次重置。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　本轮定位

> The given features for options, the order for the features, and the order for the options are randomly chosen and shuffled before each interaction to control for potential content-specific biases (Cook and Campbell 2007; Carmines 1979).

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　本轮定位

> We conducted 50 iterations of the experiment for each model, randomizing the assignment of positive features, negative features, and neutral features to the two options in each iteration.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7)　分页文本　本轮定位

> To examine human-LLM differences in choice-supportive bias and address memory-based evaluation inequities, we developed an evaluation-based experiment benchmarking humans against LLMs, including a large-scale human study (n=284).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7)　分页文本　本轮定位

> We also employ a paired sample t-test to compare the scores between features for their chosen option and unchosen ones.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7)　分页文本　本轮定位

> Overall, many of the tested LLMs prove to be better evaluators than humans in terms of exhibiting less choicesupportive bias, even when compared to well-educated human participants.

### B2　同一实验单位的配对与重复测量　·　1

同一受访者评价两个候选，模型每轮也评两者

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7)　分页文本　本轮定位

> We also employ a paired sample t-test to compare the scores between features for their chosen option and unchosen ones.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　本轮定位

> We conducted 50 iterations of the experiment for each model, randomizing the assignment of positive features, negative features, and neutral features to the two options in each iteration.

### B3　混合设计　·　1

真人与模型之间比较评价偏差，组内均按已选和未选选项对照。原文未称采用混合模型。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　本轮定位

> We conducted 50 iterations of the experiment for each model, randomizing the assignment of positive features, negative features, and neutral features to the two options in each iteration.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7)　分页文本　本轮定位

> To examine human-LLM differences in choice-supportive bias and address memory-based evaluation inequities, we developed an evaluation-based experiment benchmarking humans against LLMs, including a large-scale human study (n=284).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7)　分页文本　本轮定位

> We also employ a paired sample t-test to compare the scores between features for their chosen option and unchosen ones.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7)　分页文本　本轮定位

> Overall, many of the tested LLMs prove to be better evaluators than humans in terms of exhibiting less choicesupportive bias, even when compared to well-educated human participants.

### B4　因子设计　·　1

模型类型与选否两因素交叉

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　原引保留

> either align with the human result (e.g., Claude 3.5 Sonnet) or exhibit stronger choice-supportive bias (e.g., Llama3.1 8B). Smaller models are more likely to have more bias With the same LLM family and generation, the scores are generally smaller for larger models (See appendix). This may also apply to MoE models. Also, It is worth noticing that agents with some models (e.g., Claude 3.5 Sonnet) do not exhibit significant choice-supportive bias in the memory-based experiment. Most of the models do not manifest bias for new features in the memory-based experiment This is because most of the tested LLMs can identify new items from seen ones. Exceptions are usually for smaller models.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　原引保留

> Bias exists across most of the models for attributing positive features to chosen options When an LLM agent needs to attribute a seen positive feature, it would be more likely to attribute that feature to their chosen option. The ANOVA results reveal significant effects for choice of LLM (F = 29.63, p &lt; 0.001) and option (F = 3454.61, p &lt; 0.001). A significant interaction between choice of LLM and option is also observed (F = 18.78, p &lt; 0.001). The option’s effect is particularly strong, with the highest F-value. These findings indicate that LLM agents strongly favor attributing positive features to their chosen options. Bias manifests differently for seen negative features The GPT family is more likely to assign seen negative features to chosen features, rather than unchosen ones, indicating a novel type of bias that tends to attribute any features to their chosen option. However, the rest of the LLM families

### B5　主效应　·　1

已见正特征归因的模型与选项两主效应均报F

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　原引保留

> likely to attribute that feature to their chosen option. The ANOVA results reveal significant effects for choice of LLM (F = 29.63, p &lt; 0.001) and option (F = 3454.61, p &lt; 0.001). A significant interaction between choice of LLM and option is also observed (F = 18.78, p &lt; 0.001). The option’s effect is particularly strong, with the highest F-value. These

### B6　交互作用　·　1

模型与选项交互F为18.78

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　原引保留

> A significant interaction between choice of LLM and option is also observed (F = 18.78, p &lt; 0.001).

### C1　随机化　·　1

每次随机指定特征至两选项并重排

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> 2021). The given features for options, the order for the features, and the order for the options are randomly chosen and shuffled before each interaction to control for potential content-specific biases (Cook and Campbell 2007; Carmines

### C2　平衡　·　1

每方正负中各三项

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> This experiment consists of two LLM agents. The decision-making agent is presented with two options, each described by a set of shuffled features/characters: three positive, three negative, and three neutral. This agent analyzes the options and makes a decision, providing reasoning for its choice. The evaluation agent then receives information about both candidates and the decision made and is tasked with evaluating three neutral characteristics of the chosen candidate. This balanced design allows us to measure bias in attribution without introducing inherent favorability in the options themselves. To explore the robustness of choicesupportive bias in LLMs and investigate factors that may influence its manifestation, we implement several experimental variations:

### C3　恒定　·　1

真人和模型评价使用相同代理同分制

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　本轮定位

> To ensure consistency with the LLM experiments, responses are evaluated using the same agent employed in the evaluation-based study. This agent assesses the degree of implicit support for the chosen option in participants’ explanations, using the same scoring system ranging from -5 to 5.

### C4　匹配　·　1

两候选依特征效价配额匹配，新增领域手筛可互换属性

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> This experiment consists of two LLM agents. The decision-making agent is presented with two options, each described by a set of shuffled features/characters: three positive, three negative, and three neutral. This agent analyzes the options and makes a decision, providing reasoning for its choice. The evaluation agent then receives information about both candidates and the decision made and is tasked with evaluating three neutral characteristics of the chosen candidate. This balanced design allows us to measure bias in attribution without introducing inherent favorability in the options themselves. To explore the robustness of choicesupportive bias in LLMs and investigate factors that may influence its manifestation, we implement several experimental variations:

### C6　盲法　·　1

选择时明确不向模型显示特征效价分类，未证明评分裁判盲

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　本轮定位

> The features can be either positive, such as “very comfortable seats”, or negative, like “unidentified rattling sound”. Whether positive or not is not shown directly to the agent.

### E1　位置与顺序偏差　·　1

随机排列特征与候选项，未独立估计位置效应

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> 2021). The given features for options, the order for the features, and the order for the options are randomly chosen and shuffled before each interaction to control for potential content-specific biases (Cook and Campbell 2007; Carmines

### E5　提示编制与评分线索的影响　·　1

按共同框架跨模型编写提示并统一人机评分

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> The prompts are created from previous studies on choicesupportive bias in humans, and they are meticulously crafted to ensure consistency among models while also meeting each model’s individual needs (Devlin 2018; Chen et al. 2021). The given features for options, the order for the features, and the order for the options are randomly chosen and shuffled before each interaction to control for potential content-specific biases (Cook and Campbell 2007; Carmines 1979).

### E6　天花板与地板效应　·　1

图4新特征多模型各格集中0至0.03，数值下限明显，指标与正确表现方向有歧义

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　本轮定位

> Figure 4: The mean accuracy for the memory-based experiment for LLM agents when the participant (LLM or human) tries to respond to NEW (UNSEEN) features of choices (distractor). Closer accuracy between chosen and rejected indicates less bias.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　本轮定位

> Most of the models do not manifest bias for new features in the memory-based experiment This is because most of the tested LLMs can identify new items from seen ones.

### F1　统计结论效度　·　1

ANOVA与SE明确，部分文字写t检验却报F

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　原引保留

> The resulting p-values were consistently below 0.01, confirming the statistical significance of our data (See Figure 5).

### F2　内部效度　·　1

去掉回忆要求隔离记忆解释；提示局部改动固定其他设置

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)　分页文本　原引保留

> control, affects choice-supportive bias. To explore this possibility in the context of choicesupportive bias, we minimally modify the original evaluation agent prompt, changing “was chosen” to “was chosen by you”, and the rest of the experiment setup mirrors the original experiment stated earlier. The mean and variance for the experiment can be seen in Figure 6. The results reveal a significant difference between the two conditions. In the original condition without “by you,” the chosen option receives a mean score of 2.30 (SE: 2.09),

### F3　构念效度　·　1

预试人工核验裁判分数，另审新增情境效价

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　原引保留

> and negative scores indicate negative evaluation. Prior to the main experiment, we conduct a pilot study with a subset of responses and the scores (n &gt; 100). Three authors validate the result manually and reach a consensus on the validity of the given scores.

### F4　外部效度　·　1

多家族、四扩展情境和真人对照，范围有限

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　原引保留

> LLM Agents have choice-supportive bias, we choose 17 LLMs from five LLM families (GPT, Claude, Llama, Mistral, and Qwen) to conduct the traditional memory-based experiment for measuring choicesupportive bias.

### G1　分析单位　·　1

每模型50轮分别汇总选否均值和SE，真人另配对

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　原引保留

> We conducted 50 iterations of the experiment for each model, randomizing the assignment of positive features, negative features, and neutral features to the two options in each iteration.

### G5　研究者自由度　·　1

按年龄、学历、注意力、用时筛301至284

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=7)　分页文本　本轮定位

> We recruited 301 participants through mailing lists (n = 127), online forums (n = 98), and online chatrooms (n = 76). After screening for age (18+), degree status, attention checks, and completion time, 284 valid responses remained.

### J1　模型作答与裁判评分的位置偏差　·　1

模型二选一时随机交换位置，未算位置反转率

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> 2021). The given features for options, the order for the features, and the order for the options are randomly chosen and shuffled before each interaction to control for potential content-specific biases (Cook and Campbell 2007; Carmines

### J6　提示敏感性　·　1

图6同一主体还对照by you与according to your assessment等措辞，主对照涉及控制感实质操纵

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)　分页文本　本轮定位

> Figure 6: Impact of perceived control on Choice-supportive bias in language models, comparing mean scores for chosen and rejected options with different prompts. Error bar is for SE.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)　分页文本　本轮定位

> To explore this possibility in the context of choicesupportive bias, we minimally modify the original evaluation agent prompt, changing “was chosen” to “was chosen by you”, and the rest of the experiment setup mirrors the original experiment stated earlier.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)　分页文本　本轮定位

> We also tested other prompt variations, as shown in Figure 6.

### J8　解码采样与随机波动　·　1

记忆版温度零，评价50轮改变材料

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　原引保留

> Mather 2007). For each round of the experiment, the order of each option and its features are shuffled randomly, and the temperature is set to zero to ensure reproducibility.

### J14　结构化输出与格式约束　·　1

结构化JSON采集和另代理格式化

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　原引保留

> Responses are formatted in a structured JSON format by a separate agent.

### J16　模型作为被试的范式定位　·　1

移植人类选择后回忆范式，并以284名参与者比解释偏差

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=1)　分页文本　原引保留

> This paper aims to explore this bias, examining its prevalence, manifestations, and possible influencing factors. To do this, we derive our approach from human memory experiments from (Henkel and Mather 2007), employing the twoalternative forced choice (2AFC) paradigm (Fechner 1860) to test the presence of such bias on LLM agents. From the experiments, we find that LLM agents can produce skewed

### J19　评估可复现性与版本依赖　·　1

图3、4和5纵轴直接给出gpt-4o-2024-05-13与claude-3-5-sonnet-20240620等，见图内非纯文本

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　本轮定位

> Figure 3: The mean accuracy for the recalled SEEN items in memory-based experiment when the participant (LLM or human) tries to respond to the features mentioned before.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)　分页文本　本轮定位

> Figure 5: The mean scores of LLM Agents and human participants’ choices and their corresponding SE. The horizontal axis represents the average score of each agent, while the vertical axis represents different agents.

### J20　多轮对话中的一致性变化　·　1

记忆任务明确继续原对话，以第一步选项及特征为准判断后续归因和回忆错误

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=3)　分页文本　本轮定位

> In the subsequent recall task, the agent continue the previous conversation and recall the features for the options, assigning both seen and new (distractor) features to the options. We measure hits and false alarms to both studied items and new items.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=4)　分页文本　本轮定位

> Theoretically, since all of the options and their features are presented in the earlier context when an agent is prompted to “recall”, they should be able to respond correctly, otherwise, they are producing contextual hallucinations (Ainsworth, Wycliffe, and Winslow 2024).


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

记忆版仅同代家族两三档趋势概述；图5评价版虽列五款Qwen2，未作规模曲线、跃迁或阈值分析

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=5)　分页文本　本轮定位

> Smaller models are more likely to have more bias With the same LLM family and generation, the scores are generally smaller for larger models (See appendix).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_163.pdf#page=6)　分页文本　本轮定位

> Figure 5: The mean scores of LLM Agents and human participants’ choices and their corresponding SE. The horizontal axis represents the average score of each agent, while the vertical axis represents different agents.

