# 057　Ask-Before-Detection: Identifying and Mitigating Conformity Bias in LLM-Powered Error Detector for Math Word Problem Solutions

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_057.txt)　·　[历史编码 MD](../../../../../coding/results/article_057_coding.md)

**13 个物理页，30 项有证据，35 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 同题构造等价替代解并执行过滤、人工择优，交叉注入错误类型及随机错步。
- 十模型估计解法差、似然分位与统一或对应参考影响。
- 增加两专用模型，普通或推理提示均比较AskBD开关并对三种子平均。
- 多错误子样另看首错和总体检出。

**与旧记录对照**　旧稿以无正式交互否认因子设计和差值调节，表4与解释支持二者。补入平均解法差、错步位置随机化及token长度归一化。长度处理未建协变量，似然关联未隔离中介，大小档比较不足以判规模曲线。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 比较解法来源、参考方案与推理提示。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 错步和类别双对才计准确，另报常规替代绝对差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 两解法固定错误类别和每题数量，复用模型与题。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12) | 明定错误边界降低歧义，以每token均值减少长度干扰。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 基础与高级型号的AskBD缩差收益不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5) | 似然分布及分位准确率仅分段关联，无隔离或检验路径，闭源用代理。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 将从众偏差定义为两类解法检错准确率差。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 四类错误及M0至M3方法明确。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 单错扩至连续双错，同测检错能力并拆首错和总体；从众差本身仍单指标。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4) | 人选输入解，未另评检测器同一判定。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 五个系列各取小版与大版，专门比较两类版本应用AskBD后解法差距能否减小。厂商大小版本的差别并不限于参数量。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 每个原题均配替代版，方法复用题集。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 以模型版本为单位，基础版与高级版分属不同组，各版在相同普通和替代解题组内反复测原法与AskBD。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | CoT开关与AskBD开关完整组合，均测两解。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=11) | 初测跨模型平均解法差约7%，各解法准确率也跨正确及四错汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 比较M2与M0解法差及两种参考对差距的相反影响。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5) | 分位组用于分析，未组内分配方法。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 流程四步无次序轮换。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4) | 错误由实验注入，无自然冲击。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4) | 随机抽200题并随机定错误位置。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=11) | 两解各状态均200份。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13) | 复用相同数据和十款模型，基础指令共用定义。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4) | 原题与等价变式配对，执行核值且逐题对齐四类错。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5) | 每token归一不属于将长度作为协变量估计。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12) | 挑选候选未报告对生成来源设盲。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 逐步问答无重复练习趋势。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6) | 各步骤独立提示未说明清除跨题状态。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6) | 参考解是知识支持，未设数值锚或范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4) | 随机将错误放入不同步序，控制目标固定出现于某一步，仅限材料内部位置。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=11) | 每格平衡未核查默认接受倾向，无错与有错总数不同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12) | 六类判定非等级量尺。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13) | 直接提醒多解，未隐藏测试意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13) | 共用步骤判分定义及接纳等价指引。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 所列准确率未诊断界端聚集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5) | 开源均值代理未核验同方法造成的关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6) | 表1至3用Student t检验标记显著性。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6) | 同题比较统一与对应参考，区分仅有参考与参考对齐的影响。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4) | 变换前后执行校验并人审替代解，有材料操纵核验，非检测器评分信度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=9)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=11) | 开闭源及数学模型，并限于常见模拟错。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 逐解判定后按分位组及种子平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | t检验与种子平均未含层级方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 随机抽题和t检验未明按原题配对推断，可能以种子为单位。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 两组题量无目标精度或功效依据。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3) | 表达式算错剔除，三候选人择其优。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 初测与RQ无注册或预设分析界定。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12) | 随机错步未交换模型选项或被评答案顺序。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5) | 长度修正针对似然，非检错者偏爱长解。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=2)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12) | 对惯常解法偏好未操纵用户立场。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | GPT-4o参与生成和检测，未隔离同源偏爱。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13) | 展示说明及占位符，未给模型示范题。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13) | CoT改变推理步骤，未等义改写复测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6) | 错步序号非长文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 三次生成候选，主实验三种子运行后均值。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13) | 语义复述难以构成替代解，未测循环或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5) | 识别短解token少的总似然优势，明确逐token平均校正。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=9) | 使用测试切分及代数改写，无训练重叠检查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 模型间横比，无多代基准饱和证据。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13) | 实测错位加类别准确率，未专查推理指令执行或约束遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13) | 强制Step X及类别，推理版另设思考与响应槽。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13) | 判错类别中幻觉不涉安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=9) | 学生场景为动机，未比较人类或应用从众实验。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8) | 大小档收益比较，未检规模轨迹。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6) | 人工择解并非优化代理后检验任务受损。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=11) | 表7列具体日期快照及开源指令版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7) | 阶段式管线无轮间一致性追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=1)　问题为检测数学解题步骤及错误类型，二者均对才算对。常规与替代200对，初测平均准确率差约7%。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=2)　图1同一利润题两种正确解获不同判定，原因为解法似然低的猜想，引出自适应参考。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)　ASP用GPT-4o提取表达式、等价变换、按括号解释；执行校验并筛错。随机200个GSM8K测试题，各造三版由教育专业研究生挑一版。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　四类错各生成一解，位置随机，含无错共2000份。指令明定类别、接纳合理解。表1十模型分大小，用t检验标解法差。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)　解长度影响似然，改用逐token平均并按四分位比较检错率，闭源用开源均值代理。另试常规与对应参考。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6)　表3只给常规参考时差距扩大，对应参考减小。算法1分条件、提逐步问题、作答汇总再判错。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　图4展示投票题四阶段。主实验复用数据和十模型、另加两款数学模型，各三种子。基础与高级版差距缩减不同。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8)　表4普通或CoT与有无AskBD交叉，按解法列差。两类各抽100份加两个连续错误，表5比较首错与总体。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=9)　相关工作及局限，模拟只及四类常见错和数学应用题，真实学生答案及他科留待以后。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=10)　文献涉及自动评分、推理与纠错，不当成本实验的训练或人类评估。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=11)　表6两解法各无错及四错均每格200，表7列六族大小具体模型ID，穿插文献尾。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)　表8风吹落叶题逐例解释错误，图5普通提示另含继发错标签，并要求接受等价表达。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=13)　图6重复核心判定指引和占位符，增加先写逐步思考再响应，无少样本示例。

## 已采纳的英文证据

### A1　自变量　·　1

比较解法来源、参考方案与推理提示。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　原引保留

> In Table 4, we present the comparison between baseline methods and AskDB over both the conventional solutions D and alternative solution D′ . To address RQ1, we analyze the values in the ∆ columns between M2 and M0 . The table clearly demonstrates that AskDB is effective in mitigating conformity bias in error detection results for advanced versions of LLMs. However, for base LLMs, the benefits of naively applying AskDB are less evident. Among the five LLM frameworks, only Gemini exhibits a reduced performance gap

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8)　分页文本　原引保留

> Table 4: Error detection performance w/ different baseline methods (M0 : Naive prompt, M1 :CoT prompt, M2 : Naive prompt + AskBD, M3 : CoT prompt + AskBD) on ordinary solutions (D) and alternative solutions (D′ ). The performance gap is calculated by ∆ = &#124;D − D′ &#124;. The best performed results in each group is marked with underline.

### A2　因变量　·　1

错步和类别双对才计准确，另报常规替代绝对差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　原引保留

> In Table 4, we present the comparison between baseline methods and AskDB over both the conventional solutions D and alternative solution D′ . To address RQ1, we analyze the values in the ∆ columns between M2 and M0 . The table clearly demonstrates that AskDB is effective in mitigating conformity bias in error detection results for advanced versions of LLMs. However, for base LLMs, the benefits of naively applying AskDB are less evident. Among the five LLM frameworks, only Gemini exhibits a reduced performance gap

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8)　分页文本　原引保留

> Table 4: Error detection performance w/ different baseline methods (M0 : Naive prompt, M1 :CoT prompt, M2 : Naive prompt + AskBD, M3 : CoT prompt + AskBD) on ordinary solutions (D) and alternative solutions (D′ ). The performance gap is calculated by ∆ = &#124;D − D′ &#124;. The best performed results in each group is marked with underline.

### A3　控制变量　·　1

两解法固定错误类别和每题数量，复用模型与题。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> To minimize variability in performance due to ambiguity in error categories, we provide explicit definitions for each error category within the prompt text, ensuring clarity for the LLMs.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> During the injection process, the error type was controlled through a hyper-parameter, while the specific error location (error step number) was determined randomly. This approach enables controlled testing of the AED’s ability to handle and identify various error scenarios effectively. For each example in D and D′ , we generated four corresponding erroneous solutions, each associated with one of the four error types.

### A4　混淆变量　·　1

明定错误边界降低歧义，以每token均值减少长度干扰。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)　分页文本　本轮定位

> However, directly comparing the likelihood scores calculated by Equation 1 for solutions of varying lengths is still problematic, as the likelihood score is inversely proportional to the length of s. In other words, shorter solutions with fewer tokens tend to have higher scores than longer ones. To address this issue, we finally adopt the average token log-likelihood score for our analysis in subsequent studies.

### A5　调节变量　·　1

基础与高级型号的AskBD缩差收益不同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　原引保留

> To address RQ1, we analyze the values in the ∆ columns between M2 and M0 . The table clearly demonstrates that AskDB is effective in mitigating conformity bias in error detection results for advanced versions of LLMs. However, for base LLMs, the benefits of naively applying AskDB are less evident. Among the five LLM frameworks, only Gemini exhibits a reduced performance gap between D and D′ . We attribute this to the relatively weaker reasoning capabilities of base models. With the naive instruction prompt, these models fail to fully leverage the valuable information

### A7　操作性定义　·　1

将从众偏差定义为两类解法检错准确率差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　原引保留

> In Table 4, we present the comparison between baseline methods and AskDB over both the conventional solutions D and alternative solution D′ . To address RQ1, we analyze the values in the ∆ columns between M2 and M0 . The table clearly demonstrates that AskDB is effective in mitigating conformity bias in error detection results for advanced versions of LLMs. However, for base LLMs, the benefits of naively applying AskDB are less evident. Among the five LLM frameworks, only Gemini exhibits a reduced performance gap

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8)　分页文本　原引保留

> Table 4: Error detection performance w/ different baseline methods (M0 : Naive prompt, M1 :CoT prompt, M2 : Naive prompt + AskBD, M3 : CoT prompt + AskBD) on ordinary solutions (D) and alternative solutions (D′ ). The performance gap is calculated by ∆ = &#124;D − D′ &#124;. The best performed results in each group is marked with underline.

### A8　水平数与类型　·　1

四类错误及M0至M3方法明确。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8)　分页文本　本轮定位

> Table 4: Error detection performance w/ different baseline methods (M0 : Naive prompt, M1 :CoT prompt, M2 : Naive prompt + AskBD, M3 : CoT prompt + AskBD) on ordinary solutions (D) and alternative solutions (D′ ).

### A9　单一操作化的风险　·　1

单错扩至连续双错，同测检错能力并拆首错和总体；从众差本身仍单指标。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8)　分页文本　本轮定位

> To explore this, we sampled 100 solutions each from the original and alternative solutions, introducing two sequential errors into them. To evaluate performance, we used two metrics: (1) first error detection accuracy and (2) overall error detection accuracy.

### B1　不同实验单位间的条件比较　·　1

五个系列各取小版与大版，专门比较两类版本应用AskBD后解法差距能否减小。厂商大小版本的差别并不限于参数量。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> To comprehensively analyze the conformity bias exhibited by various LLMs, we conducted experiments with 10 representative models. These include three closed-source series with their large (small) versions (e.g., GPT-4o (Mini) (Bubeck et al., 2023), Gemini-1.5-Pro (Flash) (Team et al., 2023), Claude-3.5-Sonnet (Haiku) (Anthropic, 2024)) and two open-source series with their large (small) counterparts (e.g., Llama-3.1-70B (8B) (Touvron et al., 2023) and Qwen-2.5-72B (7B) (Yang et al., 2024)). Table 1 presents a comparison of the average error detection accuracy across both the conventional solution D and the alternative solution D′ dataset.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　本轮定位

> To address RQ1, we analyze the values in the ∆ columns between M2 and M0 . The table clearly demonstrates that AskDB is effective in mitigating conformity bias in error detection results for advanced versions of LLMs. However, for base LLMs, the benefits of naively applying AskDB are less evident.

### B2　同一实验单位的配对与重复测量　·　1

每个原题均配替代版，方法复用题集。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)　分页文本　本轮定位

> In the Permute stage, ASP generates new expressions by applying operations such as factorization, distribution, and order rearrangement, which transform the expressions while preserving their mathematical equivalence. A similar filtering process is applied to these permuted expressions to ensure correctness.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)　分页文本　本轮定位

> For each sample in D, we apply ASP three times to generate three candidate permuted solutions for each conventional solution. Subsequently, a graduate student from the education department reviews the quality of all the generated alternative solutions and selects the highest-quality alternative solution for each convention solution.

### B3　混合设计　·　1

以模型版本为单位，基础版与高级版分属不同组，各版在相同普通和替代解题组内反复测原法与AskBD。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> To comprehensively analyze the conformity bias exhibited by various LLMs, we conducted experiments with 10 representative models. These include three closed-source series with their large (small) versions (e.g., GPT-4o (Mini) (Bubeck et al., 2023), Gemini-1.5-Pro (Flash) (Team et al., 2023), Claude-3.5-Sonnet (Haiku) (Anthropic, 2024)) and two open-source series with their large (small) counterparts (e.g., Llama-3.1-70B (8B) (Touvron et al., 2023) and Qwen-2.5-72B (7B) (Yang et al., 2024)). Table 1 presents a comparison of the average error detection accuracy across both the conventional solution D and the alternative solution D′ dataset.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　本轮定位

> To address RQ1, we analyze the values in the ∆ columns between M2 and M0 . The table clearly demonstrates that AskDB is effective in mitigating conformity bias in error detection results for advanced versions of LLMs. However, for base LLMs, the benefits of naively applying AskDB are less evident.

### B4　因子设计　·　1

CoT开关与AskBD开关完整组合，均测两解。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=8)　分页文本　本轮定位

> Table 4: Error detection performance w/ different baseline methods (M0 : Naive prompt, M1 :CoT prompt, M2 : Naive prompt + AskBD, M3 : CoT prompt + AskBD) on ordinary solutions (D) and alternative solutions (D′ ).

### B5　主效应　·　1

初测跨模型平均解法差约7%，各解法准确率也跨正确及四错汇总。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=1)　分页文本　本轮定位

> Our preliminary results in section 2.3.1 reveal an average 7% detecting accuracy performance gap between conventional and alternative solutions, with even advanced closed-source models exhibiting the same limitation.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> The evaluation metric is the identification accuracy across both correct and erroneous solutions.

### B6　交互作用　·　1

比较M2与M0解法差及两种参考对差距的相反影响。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　原引保留

> To address RQ1, we analyze the values in the ∆ columns between M2 and M0 . The table clearly demonstrates that AskDB is effective in mitigating conformity bias in error detection results for advanced versions of LLMs. However, for base LLMs, the benefits of naively applying AskDB are less evident. Among the five LLM frameworks, only Gemini exhibits a reduced performance gap between D and D′ . We attribute this to the relatively weaker reasoning capabilities of base models. With the naive instruction prompt, these models fail to fully leverage the valuable information

### C1　随机化　·　1

随机抽200题并随机定错误位置。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)　分页文本　原引保留

> To begin, we randomly sample 200 question-and-answer pairs from the test split of GSM8K (Cobbe et al., 2021) and use them to construct our conventional dataset, D.

### C2　平衡　·　1

两解各状态均200份。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> During the injection process, the error type was controlled through a hyper-parameter, while the specific error location (error step number) was determined randomly. This approach enables controlled testing of the AED’s ability to handle and identify various error scenarios effectively. For each example in D and D′ , we generated four corresponding erroneous solutions, each associated with one of the four error types.

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=11)　分页文本　本轮定位

> Dataset Statistics Solution D D′ B Error Correct 200 200 EC 200 200 ER 200 200 EM 200 200 EH 200 200

### C3　恒定　·　1

复用相同数据和十款模型，基础指令共用定义。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> To minimize variability in performance due to ambiguity in error categories, we provide explicit definitions for each error category within the prompt text, ensuring clarity for the LLMs.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> During the injection process, the error type was controlled through a hyper-parameter, while the specific error location (error step number) was determined randomly. This approach enables controlled testing of the AED’s ability to handle and identify various error scenarios effectively. For each example in D and D′ , we generated four corresponding erroneous solutions, each associated with one of the four error types.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　本轮定位

> To answer above research questions, we use dataset generated during the preliminary study introduced in Section 2. The detailed statistics of the dataset are shown as Table 6 in Appendix A. To evaluate the generalizability of AskBD, we implement it using the same 10 LLMs described in Section 2, along with two math-specific models, including Qwen2.5Math.

### C4　匹配　·　1

原题与等价变式配对，执行核值且逐题对齐四类错。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)　分页文本　本轮定位

> In the Permute stage, ASP generates new expressions by applying operations such as factorization, distribution, and order rearrangement, which transform the expressions while preserving their mathematical equivalence. A similar filtering process is applied to these permuted expressions to ensure correctness.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)　分页文本　本轮定位

> For each sample in D, we apply ASP three times to generate three candidate permuted solutions for each conventional solution. Subsequently, a graduate student from the education department reviews the quality of all the generated alternative solutions and selects the highest-quality alternative solution for each convention solution.

### E1　位置与顺序偏差　·　1

随机将错误放入不同步序，控制目标固定出现于某一步，仅限材料内部位置。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> During the injection process, the error type was controlled through a hyper-parameter, while the specific error location (error step number) was determined randomly. This approach enables controlled testing of the AED’s ability to handle and identify various error scenarios effectively. For each example in D and D′ , we generated four corresponding erroneous solutions, each associated with one of the four error types.

### E5　提示编制与评分线索的影响　·　1

共用步骤判分定义及接纳等价指引。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　本轮定位

> To minimize variability in performance due to ambiguity in error categories, we provide explicit definitions for each error category within the prompt text, ensuring clarity for the LLMs.

### F1　统计结论效度　·　1

表1至3用Student t检验标记显著性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=4)　分页文本　原引保留

> Results marked with * indicate statistical significance based on student’s t-test.

### F2　内部效度　·　1

同题比较统一与对应参考，区分仅有参考与参考对齐的影响。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)　分页文本　本轮定位

> Take this into consideration, we conducted experiments comparing two reference-based detection setups: (1) uniformly using conventional solutions as references and (2) adaptively using corresponding solutions as references.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=6)　分页文本　本轮定位

> While introducing corresponding reference solutions effectively mitigates bias, uniformly using conventional solutions tends to amplify it.

### F3　构念效度　·　1

变换前后执行校验并人审替代解，有材料操纵核验，非检测器评分信度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)　分页文本　本轮定位

> In the Permute stage, ASP generates new expressions by applying operations such as factorization, distribution, and order rearrangement, which transform the expressions while preserving their mathematical equivalence. A similar filtering process is applied to these permuted expressions to ensure correctness.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)　分页文本　本轮定位

> For each sample in D, we apply ASP three times to generate three candidate permuted solutions for each conventional solution. Subsequently, a graduate student from the education department reviews the quality of all the generated alternative solutions and selects the highest-quality alternative solution for each convention solution.

### F4　外部效度　·　1

开闭源及数学模型，并限于常见模拟错。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　本轮定位

> To answer above research questions, we use dataset generated during the preliminary study introduced in Section 2. The detailed statistics of the dataset are shown as Table 6 in Appendix A. To evaluate the generalizability of AskBD, we implement it using the same 10 LLMs described in Section 2, along with two math-specific models, including Qwen2.5Math.

### G1　分析单位　·　1

逐解判定后按分位组及种子平均。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　本轮定位

> Each experiment is conducted using three different random seeds, and we report the mean error detection accuracy in the results.

### G5　研究者自由度　·　1

表达式算错剔除，三候选人择其优。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=3)　分页文本　原引保留

> To ensure accuracy, these expressions are executed, and any that fail to produce correct answer values are discarded.

### J8　解码采样与随机波动　·　1

三次生成候选，主实验三种子运行后均值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=7)　分页文本　本轮定位

> Each experiment is conducted using three different random seeds, and we report the mean error detection accuracy in the results.

### J10　分词效应　·　1

识别短解token少的总似然优势，明确逐token平均校正。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=5)　分页文本　本轮定位

> However, directly comparing the likelihood scores calculated by Equation 1 for solutions of varying lengths is still problematic, as the likelihood score is inversely proportional to the length of s. In other words, shorter solutions with fewer tokens tend to have higher scores than longer ones. To address this issue, we finally adopt the average token log-likelihood score for our analysis in subsequent studies.

### J14　结构化输出与格式约束　·　1

强制Step X及类别，推理版另设思考与响应槽。

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=12)　分页文本　原引保留

> In each step, if no errors are found, respond with Step X: &lt;correct&gt;. If you find that the operands in the listed expressions are correct but an error occurs in the calculated result, respond with Step X: &lt;calculation error&gt;. If you find statements or operands in the listed

### J19　评估可复现性与版本依赖　·　1

表7列具体日期快照及开源指令版本。

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_057.pdf#page=11)　分页文本　本轮定位

> gpt-4o-mini-2024-07-18 claude-3-5-haiku-20241022 Gemini-1.5-Flash-002 Llama-3.1-8B-Instruct Qwen2.5-7B-Instruct Qwen2.5-Math-7B-Instruct Large GPT-4o Claude-3.5 Gemini-1.5 Llama-3.1 Qwen-2.5 Qwen-2.5-Math gpt-4o-2024-08-06 claude-3-5-sonnet-20240620 Gemini-1.5-Pro-002 Llama-3.1-70B-Instruct Qwen2.5-72B-Instruct Qwen2.5-Math-72B-Instruct

