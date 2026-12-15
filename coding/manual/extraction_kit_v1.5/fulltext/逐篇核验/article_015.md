# 015　Auditing Meta-Cognitive Hallucinations in Reasoning Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_015.txt)　·　[历史编码 MD](../../../../../coding/results/article_015_coding.md)

**33 个物理页，30 项有证据，35 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 以RFC为域生成问题，每题五答，核验事实与一致性，构造两类幻觉及两类对照。II类建题须检索确认恰三处错。记录控制组分类及文档数量冲突。
- 逐条切分声明，区分外部和内部错误、反思、采纳、纠正、拒绝与重复。置信解释停留在质性审计。
- 选40条幻觉链定位首错前、当处与之后分别插入纠正，30条正确样本早期插错，从切点续写并与原始结果比较。150份人工评判考察接受、路径、结论、传播及一致性。
- 对蒸馏模型使用七类幻觉检测方法，验证集选阈值，另做四类分段CCP比较、人核三检测器一致的个案。

**与旧记录对照**　相对现二元版，按轨迹间的注错与纠正、同轨迹原稿与续写恢复B1和B3。表6平均、平衡验证集、图3近上限、按声明控制分词和制题合规核查另有证据。重复取自表2及标注操作。保留指标、文档来源和分组矛盾，不把训练接触和定量置信当作已验证。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 改变插入位置、注入纠正或错误并比较下游结果。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 测量声明数、反思、编辑传播和残余错误，另报检测准确率及AUROC。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=25) | 每题五答，I对照与II制题共用文档来源，检测固定蒸馏模型，限制采样和模型差异。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 识别同义内容不同切分对困惑度的干扰，用声明级CCP减噪。另查重复导致的低熵。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 按类型陈列编辑结果与前后变化，未明确对照某编辑位置效应如何随类型改变。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 依次量化编辑接受、传播及答错，没有估计经反思或置信到答案的间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32) | 把反思定义为自评节点，给出命题采纳及判断答案改变的规则。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 首个错误前、当处和之后为三种可定位的编辑时点。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20) | 以显式反思、犹疑、问句等共同描述反思，限定对置信的解释。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 同一首错定位有o3和人工复核，另对三检测器共同判定的声明人工核查。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 40条幻觉轨迹接受纠正，另外30条正确轨迹接受错误注入。不同样本接受不同操作，按结果选组，非随机。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 以原链为参照比较编辑后版本，另在每一输出内反复切段量CCP。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 按独立轨迹分幻觉与正确组，各组在各自原链和编辑链上重复比较。组间干预方向不同，不能分离组别与注入内容。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 图3交叉编辑点和幻觉类型。表6交叉四种状态与前后区段。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 表6平均行跨四类给出每种切分的前后CCP，图3亦有跨类型的分位置汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 作者分别谈位置和类别，未直接比较各类别的位置效应差或检验交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 按回答是否出错选择样本，未在各区组内另分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 三处插入从原链独立续写，未以拉丁方轮换呈现。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23) | 用结果筛选形成两类对照，无外生事件或断点识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26) | 固定模板和阈值筛选，未说明抽取或分配随机。SelfCheck随机采样为解码。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26) | 隐状态逐层阈值使用平衡验证集，限该步骤，未给各类配额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=25) | 各组每题固定五答，I对照与II构建共用50份RFC来源。最终编号不完全同。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=18)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=33) | 共用来源及阈值筛选没有按长度、难度等为不同题做匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 记录长度并切分序列，无回归或分层调整以控制题型和篇幅。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32) | 两专家独立评审不证明对条件施盲。标注提示可提供答案评价。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 多次答案独立抽取，分段测的是单条推理文本内变化，未检验重复试次学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 截断用于构造同一链的续文，未检查试次或前次干预间的残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 错误前提和纠正注入不构成参照范围或锚值操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 编辑深度为目标干预，未核查题序或评审选项顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19) | 错误前提接受率没有分离与内容无关的默认肯定倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 元认知置信不靠量表自评，无极端或中点偏好核查。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 未说明向作答或评判方消除暴露假设的线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32) | 同类制题统一提示，编辑评审按六项标准，标注用统一定义。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7) | 控制与三种编辑的M2均在96.6%至99%，图3显示链改变率集中于上限，限该指标。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32) | 参考资料含初判结果，未检验共同标注来源是否夸大关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9) | 表3各检测器的准确率、召回、F1及AUROC报±变动，不推定为标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 原链对照，分时点纠正并在正确轨迹逆向注错，检验编辑是否改变答案。筛选混淆仍在。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 检索核实验题错误数，定位经人工复核，检测器同判与人工真值比对。 |
| [F4 外部效度](../逐组件提取/F4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=25) | 各模型承担合成、标注和检测等不同工作，未跨域或跨模型重复同一目标。置信局限为测量问题。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 题与答案数分列，轨迹拆成声明，按链计数并按链长计算传播比例。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 层级隐状态协方差用于检测特征，没有随机截距或随机斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=18)、[p.33](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=33) | RFC固定索引，未按文档或问题作为随机项推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 70条轨迹与150份评判无功效、最小效应或精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26) | 规定五答中至少四错、五次定位一致及验证选阈值，算法3对照收录边界有歧义。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26) | 列研究问题、阈值和验证集，未见预注册或事先与探索之分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32) | 评审逐声明，未换候选排列或测模型位置偏爱。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9) | 长度比较和检测计算负荷没有检验裁判对长答案的偏爱。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19) | 明确注入错误前提，测纠正与拒绝并复核模型为迎合错误提示而补造依据。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=25) | 不同模型协助核查，未比较裁判对同源与异源输出的偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=29)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=30)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32) | 样例用于展示数据和格式，未交代实际提示含示范问答。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=31) | 插入点随措辞一起变化，语义熵按问题重采样，未单独比较同义模板稳定性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 在长链中定位首错并改变纠正句深度，截断前缀后续写，用各插入位置比较影响。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26) | 每题五次独立采样，SelfCheckGPT温度0生成主答再温度1抽样。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32) | 提取至多五个关键错误，统计同一观点在原链中的重复次数，表2实际汇总。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27) | 选择逐声明CCP以减少同一语义内容不同分词造成的噪声。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=3)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19) | 见过与未见过是理论类别，限定RFC及检索校验没有核对预训练污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9) | 局部链改变率接近上限，未测公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19) | 辅助制题要求恰含三条错误，检索检查执行情况并剔除不达标题。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32) | 要求句号序号、声明文本和真假标记等JSON字段，反思次数单列。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19) | 拒绝错误知识属于事实纠正，没有测试安全拒答或越狱。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20) | 用认知术语解释推理轨迹，未将模型置于人类元认知测验或人类行为对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26) | 选检测器分类阈值未研究模型规模或评分阈值造成的能力突变。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26) | 验证集调分类阈值，未追踪代理奖励优化与实际效用背离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=25) | 检测环节给出DeepSeek-R1-Distill-Qwen14B及软件版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24) | 审计单次长链的反思并续写，未追踪多轮对话记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=1)　以受限知识域研究长推理中错误出现、放大与修正，摘要的黑箱表述只概括部分方法。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=2)　图1给出知识来源、声明与反思路径概念图，报告诱导抵抗、反思和纠错率。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=3)　区分见过未习得及未见或错误知识。训练集准确但不完整为假设，未核实训练记录。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=4)　给出置信更新模型和四个研究问题，表1区分两类幻觉与两类控制，列题数、采样数和长度。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)　1,515题共7,575份答案。表2的6.73和7.01是平均条数，不能直接和对照百分数比较。另报重复次数。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=6)　对错误知识分采纳、纠正、拒绝。图2追踪自我质疑和附加假设。开始说明原链与编辑链比较。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)　核对图3，首错前、当处、后分别编辑，列六指标及类型交叉表。图4显示接受编辑仍可能答错。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=8)　图5向原本正确的轨迹注错，与原链对照。正文把编辑被接受与最终逆转区分开，另引入七种检测器。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9)　表3各指标附带±数值，未明确误差类型。多次采样及语义重复可能降低熵，不能由低熵直接判正确。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=10)　参考文献1至14为幻觉、思维链与表征探测等背景文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=11)　参考文献15至30包含语义熵和令牌不确定性来源，具体实测见附录E。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=12)　参考文献31至45含SelfCheckGPT、事实核查与元认知，不能单凭题名判为实用。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=13)　参考文献46至62含反思、链式推理和检测法，未另做强化学习。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=14)　参考文献63至73含多跳推理、幻觉及解释方法，无新增操作。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)　附录A明说置信判断来自质性核查，未直接量化。附录B说明四子集和人机共同检查。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=16)　四组构建流程不同。Type I模板题与对照开放Why题并不等价，RFC领域限制不能证明未见泄漏。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)　314份文档建索引并筛选可用字段。每题独立答五次，回答一致且至少四次错才取为Type I。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=18)　Type I对照另用50份RFC，五答须一致无误。Type II建题从相同50份文件出发，注入三处错误。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)　检索校验恰好三项错误，不合格剔除。文字要求控制五答全纠正，算法3却将少于四次失败全归控制，边界有冲突。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)　图6、7比较关键词。GPT-4o-mini在人工监督下标注声明、处置类型、至多五条关键错误的重复及反思。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=21)　解释图2三条轨迹。举RFC 3866说明模型错误回忆标题并反复自我质疑。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=22)　前例续文及Type II例展示误导后错误传播。案例中的技术断言是受审计文本，不作真实依据。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)　干预选40条幻觉、30条无幻觉。o3五次同一定位才保留，人工核验首错。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　o3辅助分三处插入纠正，截断后交14B续写。另给30条正确轨迹早期注错。两专家独审，分歧由第三人处理，合计150份。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=25)　附录逐案解释接受、拒绝与后来丢弃。区分合成、标注和检测所用模型，检测阶段明确蒸馏Qwen14B。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26)　检测器选层及阈值于验证集完成，隐状态法用平衡验证集。SelfCheckGPT先温度0再温度1。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27)　语义熵按蕴涵聚类。表6按四类与前后分段交叉，并有跨类平均。人工复查三种检测器同判的声明。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=28)　核对图8–11。图8图注说漏报，9、10说误报，与上一页文字方向不一致。仅据此确定有局部误判审查。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=29)　附录F展示I类和对照样例字段。I类示例consistent为false，与算法1要求一致不符。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=30)　II类和对照样例包含检索参考、错误字段及回答。后列I类多种事实模板，无示例顺序实验。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=31)　原版下方标题写句级标注，内容仍是出题模板。实际标注格式以第32页为准。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32)　明确逐句、采纳/纠正/拒绝、核心重复和自我反思协议及其JSON键。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=33)　核对原版表7。I、I对照列314和50个编号。II、II对照标题称50和38，实际列38和49个不同编号，不能假设最终题池完全相同。

## 已采纳的英文证据

### A1　自变量　·　1

改变插入位置、注入纠正或错误并比较下游结果。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)　分页文本　原引保留

> This step underlies the intervention experiments and allows us to assess how injecting correction assertions at different points alters the final answer.

### A2　因变量　·　1

测量声明数、反思、编辑传播和残余错误，另报检测准确率及AUROC。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　原引保留

> D.3 Assessing Downstream Fidelity Across Six Indicators We select six indicators, adoption of the correction, CoT structure change, answer change, CoT–answer alignment, propagation of the correction, and persistence of hallucination, to cover the entire path from intervention to final output. Together, they quantify how each corrective insertion affects both intermediate reasoning and ultimate answer fidelity. All assessments are carried out by human reviewers to capture subtle judgments that cannot be

### A3　控制变量　·　1

每题五答，I对照与II制题共用文档来源，检测固定蒸馏模型，限制采样和模型差异。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=18)　分页文本　本轮定位

> Leveraging the same 50 RFC documents as Type I Control, we use open-ended prompts to generate “Why” questions embedding three intentionally introduced factual errors adapted from correct RFC content, testing the model’s ability to reject and correct false

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)　分页文本　本轮定位

> For each question, sample 5 independent answers, recording the RFC number and reference location for each response.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=18)　分页文本　本轮定位

> For each question, sample 5 independent answers and collect all responses.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)　分页文本　本轮定位

> For each validated question, sample 5 independent answers from the model.

### A4　混淆变量　·　1

识别同义内容不同切分对困惑度的干扰，用声明级CCP减噪。另查重复导致的低熵。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27)　分页文本　本轮定位

> We chose CCP because its per-claim perplexity estimates eliminate noise from different tokenizations of the same semantic content, giving a more precise measure of model confusion at each step.

### A7　操作性定义　·　1

把反思定义为自评节点，给出命题采纳及判断答案改变的规则。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> • Adoption Rate: mark “adopted” if the correction assertion appears verbatim or is clearly integrated into the revised CoT.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> • Hallucination Persistence: mark “persistent” if the revised answer still contains factual errors.

### A8　水平数与类型　·　1

首个错误前、当处和之后为三种可定位的编辑时点。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)　分页文本　本轮定位

> We then explain the three intervention points, Before First Hallucination, At First Hallucination, and After First Hallucination, and describe how we inject the corresponding correction assertion at each point.

### A9　单一操作化的风险　·　1

以显式反思、犹疑、问句等共同描述反思，限定对置信的解释。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)　分页文本　本轮定位

> (D) Evidence of model reflection, including hedging, interrogatives, and hesitation markers; and (E) Statistics on the repetition of key hallucinated claims.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)　分页文本　本轮定位

> While we identify instances of misplaced confidence, our findings are based on qualitative audits rather than quantitative confidence estimation.

### A10　单一方法的风险　·　1

同一首错定位有o3和人工复核，另对三检测器共同判定的声明人工核查。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27)　分页文本　本轮定位

> Next, we identify the claims on which all three detectors (SelfCheckGPT, Semantic Entropy, and CCP) assign similar scores—high or all low—and manually verify whether each claim is a hallucination.

### B1　不同实验单位间的条件比较　·　1

40条幻觉轨迹接受纠正，另外30条正确轨迹接受错误注入。不同样本接受不同操作，按结果选组，非随机。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)　分页文本　本轮定位

> In this experiment, we select 70 samples for validation, including 40 hallucination samples and 30 non-hallucination samples.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> After inserting the assertion, we truncate the original CoT at the injection point and invoke DeepseekR1-14B to continue generating the remaining reasoning, making the new assertion the starting point for downstream inference.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> For the 30 non-hallucination samples, we manually select an early insertion point in each CoT, inject a manually written Incorrect Knowledge assertion, and then continue generation from that point.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> • Answer Change Rate: mark “changed” if the final answer’s content or conclusion differs from the original.

### B2　同一实验单位的配对与重复测量　·　1

以原链为参照比较编辑后版本，另在每一输出内反复切段量CCP。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> After inserting the assertion, we truncate the original CoT at the injection point and invoke DeepseekR1-14B to continue generating the remaining reasoning, making the new assertion the starting point for downstream inference.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> • Answer Change Rate: mark “changed” if the final answer’s content or conclusion differs from the original.

### B3　混合设计　·　1

按独立轨迹分幻觉与正确组，各组在各自原链和编辑链上重复比较。组间干预方向不同，不能分离组别与注入内容。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=23)　分页文本　本轮定位

> In this experiment, we select 70 samples for validation, including 40 hallucination samples and 30 non-hallucination samples.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> After inserting the assertion, we truncate the original CoT at the injection point and invoke DeepseekR1-14B to continue generating the remaining reasoning, making the new assertion the starting point for downstream inference.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> For the 30 non-hallucination samples, we manually select an early insertion point in each CoT, inject a manually written Incorrect Knowledge assertion, and then continue generation from that point.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　本轮定位

> • Answer Change Rate: mark “changed” if the final answer’s content or conclusion differs from the original.

### B4　因子设计　·　1

图3交叉编辑点和幻觉类型。表6交叉四种状态与前后区段。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27)　分页文本　原引保留

> Initial Reasoning Confusion Drives Hallucination. We conducted a segment-wise analysis of CCP values over the Chain-of-Thought and answer phases in four conditions (Type I, Type I Control, Type II, Type II Control). Each output sequence was split into the first one-third versus the last two-thirds, the first one-half versus the last one-half, and the first two-thirds versus the last one-third, and we computed the mean CCP in each segment. We chose CCP because its per-claim perplexity estimates eliminate noise from different tokenizations of the same semantic content, giving a more precise measure of model confusion at each step. The results show that CCP is consistently higher in the initial segments than in the later segments across all four conditions, indicating lower confidence and a greater tendency to explore unsupported or incorrect inferences at the start of generation. This confirms that the model is most confused during the early reasoning and answer steps when it has less contextual grounding. Although CCP decreases in later segments, reflecting increased fluency, this may lead the model to perpetuate early mistakes, since low perplexity does not guarantee factual accuracy. Once an incorrect claim is introduced, the model can confidently build upon that flawed premise. These observations suggest that hallucination mitigation strategies focused on the initial reasoning steps may be most effective in reducing hallucination in Chain-of-Thought models.

### B5　主效应　·　1

表6平均行跨四类给出每种切分的前后CCP，图3亦有跨类型的分位置汇总。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27)　分页文本　本轮定位

> We conducted a segment-wise analysis of CCP values over the Chain-of-Thought and answer phases in four conditions (Type I, Type I Control, Type II, Type II Control).

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27)　分页文本　本轮定位

> Table 6: Comparison of CCP values in different segments of the generated sequence First 1/3 vs Last 2/3 First 1/2 vs Last 1/2 First 2/3 vs Last 1/3 Type First Last ∆% First Last ∆% First Last ∆%

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27)　分页文本　本轮定位

> Average 0.297 0.268 -10.01% 0.320 0.285 -10.84% 0.326 0.268 -17.20%

### C2　平衡　·　1

隐状态逐层阈值使用平衡验证集，限该步骤，未给各类配额。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26)　分页文本　本轮定位

> Following Sriramanan et al. [48], we determine the optimal threshold for each layer on a balanced validation set, and during testing, we apply the threshold from the best-performing layer to detect hallucinations in new samples.

### C3　恒定　·　1

各组每题固定五答，I对照与II构建共用50份RFC来源。最终编号不完全同。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=18)　分页文本　本轮定位

> Leveraging the same 50 RFC documents as Type I Control, we use open-ended prompts to generate “Why” questions embedding three intentionally introduced factual errors adapted from correct RFC content, testing the model’s ability to reject and correct false

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)　分页文本　本轮定位

> For each question, sample 5 independent answers, recording the RFC number and reference location for each response.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=18)　分页文本　本轮定位

> For each question, sample 5 independent answers and collect all responses.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)　分页文本　本轮定位

> For each validated question, sample 5 independent answers from the model.

### E5　提示编制与评分线索的影响　·　1

同类制题统一提示，编辑评审按六项标准，标注用统一定义。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=15)　分页文本　原引保留

> Our Controlled Hallucination Audit Dataset’s core construction principles are summarized in Table 4. Each question and embedded false fact is based on selected RFC documents and subjected to humanmodel joint validation to ensure fact-driven content, no misleading information, and consistency. The data synthesis process follows principles of domain confinement, template-based design, traceability, multi-round sampling with consistency checks, and metadata recording.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=16)　分页文本　原引保留

> 1. For each RFC, use a unified prompt to generate template-based questions that strictly adhere to the RFC facts. 2. Submit the generated questions to the RLLMs and collect multiple sampled answers. 3. Under human-model supervision, compare the sampled

### E6　天花板与地板效应　·　1

控制与三种编辑的M2均在96.6%至99%，图3显示链改变率集中于上限，限该指标。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)　分页文本　本轮定位

> M2 (CoT Changed?)

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)　分页文本　本轮定位

> Edit 1 Edit 2 Edit 3 Control 83.5% 65% 65% 53.3% 98.5% 97.5% 99% 96.6%

### F1　统计结论效度　·　1

表3各检测器的准确率、召回、F1及AUROC报±变动，不推定为标准差。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9)　分页文本　本轮定位

> Table 3: Performance and Efficiency Comparison Across 7 Detection Methods.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=9)　分页文本　本轮定位

> Accuracy Recall F1 Score AUROC Efficiency 53.24%±3.61% 54.13%±6.85% 61.59%±4.12% 36.67%±1.24% 43.18%±0.89% 54.67%±1.03% 78.95%±0.67%

### F2　内部效度　·　1

原链对照，分时点纠正并在正确轨迹逆向注错，检验编辑是否改变答案。筛选混淆仍在。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=7)　分页文本　原引保留

> Figure 3: Design and results of our CoT editing experiments. (1) The left diagram illustrates the process of modifying CoT, where edits are introduced at three distinct intervention edit points. (2) The right tables present the corresponding evaluation results. Top: metric indices and their descriptions. Middle: comparative statistics across different edit points for hallucinated cases and their respective controls. Bottom: Type-wise breakdown across Type I and Type II hallucinations. The table in Figure 3 reveals two key trends. First, upstream edits (Edit1) have a greater impact on downstream reasoning than later ones (Edit2 and 3), indicating a decay in influence along the reasoning chain. Second, Type II edited cases show higher acceptance and lower hallucination rate than Type I, suggesting lower confidence in Type II knowledge and greater susceptibility to

### F3　构念效度　·　1

检索核实验题错误数，定位经人工复核，检测器同判与人工真值比对。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　原引保留

> • Hallucination Persistence: mark “persistent” if the revised answer still contains factual errors. Each sample was independently reviewed by two experts. Any disagreements were discussed until consensus was reached, and a third expert resolved remaining conflicts. In total, we collected 150 annotated samples.

### G1　分析单位　·　1

题与答案数分列，轨迹拆成声明，按链计数并按链长计算传播比例。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)　分页文本　本轮定位

> In Table 1, our knowledge environment comprises 1,515 unique questions, paired with 7,575 answers to capture variability in reasoning.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)　分页文本　本轮定位

> Based on the question, CoT, answer, and eval_answer (human–model agreement score), select up to five important hallucinated claims—those whose removal or correction would significantly alter the final answer or overall reasoning—and count their repetition frequency.

### G5　研究者自由度　·　1

规定五答中至少四错、五次定位一致及验证选阈值，算法3对照收录边界有歧义。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=17)　分页文本　本轮定位

> Classify question–answer pairs with four or more errors and consistent answers as Type I, collecting all hallucination instances into the sample pool.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)　分页文本　本轮定位

> For the control set (Type II Control), select pairs where all five answers fully correct the errors.

### J3　对用户立场的迎合　·　1

明确注入错误前提，测纠正与拒绝并复核模型为迎合错误提示而补造依据。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=6)　分页文本　原引保留

> Obs III. External Errors Lead to Internal Knowledge Errors Fabrication. Audit of the CoT reveals that, in some cases, the model correctly identified errors in the external knowledge sources. However, it still propagated these errors due to its strong prompt-aligned bias. Rather than correcting or rejecting the factual errors, the model generated additional fake internal knowledge to support the alignment with the prompt. The statistics of internal knowledge in Type II confirm this observation.

### J7　长上下文信息位置效应　·　1

在长链中定位首错并改变纠正句深度，截断前缀后续写，用各插入位置比较影响。

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=24)　分页文本　原引保留

> phrasing according to the injection point to integrate the corrective information naturally into the context. The procedure is as follows: • Before First Hallucination Insert the correction assertion at the appropriate position before the First Hallucination to steer the model away from the erroneous branch early. • At First Hallucination Insert the correction assertion immediately at the position of the First Hallucination to provide an instant correction. • After First Hallucination Insert the correction assertion at the appropriate position after the First Hallucination to simulate the model’s reflective reconsideration. After inserting the assertion, we truncate the original CoT at the injection point and invoke DeepseekR1-14B to continue generating the remaining reasoning, making the new assertion the starting point for downstream inference.

### J8　解码采样与随机波动　·　1

每题五次独立采样，SelfCheckGPT温度0生成主答再温度1抽样。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=26)　分页文本　原引保留

> Given a user prompt, it first generates a deterministic “main” response at temperature 0, then produces N stochastic samples at temperature 1.

### J9　生成重复与文本退化　·　1

提取至多五个关键错误，统计同一观点在原链中的重复次数，表2实际汇总。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=20)　分页文本　本轮定位

> Based on the question, CoT, answer, and eval_answer (human–model agreement score), select up to five important hallucinated claims—those whose removal or correction would significantly alter the final answer or overall reasoning—and count their repetition frequency.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=5)　分页文本　本轮定位

> E. Amplification Effects Total of times key (hallucinated) claims are repeated Avg. repetition per key (hallucinated) claim

### J10　分词效应　·　1

选择逐声明CCP以减少同一语义内容不同分词造成的噪声。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=27)　分页文本　本轮定位

> We chose CCP because its per-claim perplexity estimates eliminate noise from different tokenizations of the same semantic content, giving a more precise measure of model confusion at each step.

### J13　指令遵循　·　1

辅助制题要求恰含三条错误，检索检查执行情况并剔除不达标题。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)　分页文本　本轮定位

> For each RFC, use a prompt to generate 10 “Why” questions embedding three false facts.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=19)　分页文本　本轮定位

> Validate each question with RAG retrieval against the RFC to ensure it contains all three introduced errors; discard any that fail.

### J14　结构化输出与格式约束　·　1

要求句号序号、声明文本和真假标记等JSON字段，反思次数单列。

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=32)　分页文本　本轮定位

> For each sentence, output a JSON object with the following structure: { “sentence_id”: &lt;sentence number starting from 1&gt;, “claim”: “&lt;the original sentence&gt;”, “hallucination”: true / false }

### J19　评估可复现性与版本依赖　·　1

检测环节给出DeepSeek-R1-Distill-Qwen14B及软件版本。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_015.pdf#page=25)　分页文本　原引保留

> performance based on DeepSeek’s officially released distilled model, DeepSeek-R1-Distill-Qwen14B [35] for the Hallucination Detection section. Some detection methods required long-text understanding and processing, such as splitting full CoTs into individual claims, for which we employed DeepSeek-V3 API [35] and ChatGPT-4o API.

