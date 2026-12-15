# 199　Working Memory Capacity of ChatGPT: An Empirical Study

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_199.txt)　·　[历史编码 MD](../../../../../coding/results/article_199_coding.md)

**9 个物理页，31 项有证据，34 项证据不足。** 本轮新增 12 项，撤回 0 项。

## 操作与证据边界

- 言语与ASCII空间n-back按n分块，每块24试次逐轮判断，8匹配与16非匹配
- 加入随机噪声、上一试次正误或推理指令，另变网格和匹配规则
- 比较四种指标及50块均值标准误，另七模型只测言语基础版

**与旧记录对照**　旧MD把试次设计按人类分派排除，也漏掉排查字符串捷径和提示内三例。按序列块复原负荷及匹配结构，不推断重置或跨条件复用相同流。正文提到统计附录，本地9页未收录，仅按可见SEM与结果判定。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 改变回溯步数、噪声和空间规则 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 命中、虚报、正确率及辨别力 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 两种任务统一块长及匹配比例 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 加噪阻断逐字串相同这一捷径 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 分述各任务容量阈及负荷趋势，未明确比较斜率或差中差 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=7) | 干扰与注意机制只属解释 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 以辨别力下降到约1时的n定义容量上限 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 回溯1到3步，四档网格 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=7) | 言语空间两类测法及四指标，承认需其他广度任务 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 人类历史数据作参照，模型输出只有真值核分 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 各n分别生成50个序列块，负荷分属不同块，未报随机分派 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 同一24试次块内重复接受匹配与非匹配，分别计命中和虚报 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 块间n负荷，块内匹配状态两类，不把同一模型当独立被试 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 各版本均覆盖三个n |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=7) | 按n和变体分别画图未报跨n边际结果 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 提及不同版本容量差异，未直接估计负荷效应差 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 块为单一n的序列，未按干扰变量分层后配处理 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 块内试次无拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 主动设置任务和模型，无外生识别 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 加入随机干扰字符 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 每块统一8次匹配16次非匹配，跨块配额而非两类等频 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 两任务保持块长及固定反应标签 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 相同数量规则未见不同序列据干扰属性配对 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | d′为检测指标，未加入统计调整项 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 逐次提供任务未报告盲法 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 下一试次反馈前题正误并比较有无反馈表现，无试次斜率 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 未交代跨块清除会话 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 改变网格可选位置未测量幅值参照偏差 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 记忆时距即任务，未检验序列位置偏差 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 虚报属辨别指标，未核查默认肯定 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2) | 匹配符号无等级反应偏好 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 未遮掩任务要求或筛研究目的线索 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 用模板按n和变体插换相应指令并列示具体文本 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=7) | 少数均值接近满分，未见按块端点分布或饱和诊断 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 多种分数同源未查关系偏误 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 每条件50块算SEM并作误差棒 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 干扰版和基础版比较以排除只比较字符串，仍可能混入难度 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 以既有人类n-back下降模式作外部定性对照，未核实相同机制 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=7) | 基础言语任务扩至七个其他模型 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 试次形成序列块，以块间成绩计算SEM |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 按块误差线无随机效应 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 每种负荷生成50个不同刺激序列块，据块间变异估均值误差，非单字符随机项 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 50块可估SEM，未按精度或功效推导 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 按任务难度取d′约1为容量界，GPT4因成本不再提高负荷 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5) | 明确区分有方向预期的抽象推理和无预期的网格探索，无注册证据 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2) | 逐次单刺激无选项排序效应 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 理由长短未影响评分 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 反馈仅给正误，无意见诱导 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 按真值评判，无同源裁判 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 推理提示嵌入首试、匹配和不匹配示范，空间也示例化规则 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 反馈和推理改变实质要求，无等义改写复测 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 回溯短时试次未改长输入证据深度 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2) | GPT3.5温度1其余默认 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 无重复输出或终止异常检查 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 噪声字符防字符串匹配，未检验分词 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 新制序列未针对训练泄漏验证 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=7) | 未作历代公开基准饱和研究 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=7) | 专设排除相同位置的附加指令并按变更后真值比较，未单列遵循率 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 匹配报m否则横线，推理版随后给理由 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 记忆测试不检查安全边界 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 人类n-back转模型并比较人类容量 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=7) | 按n定容量界，未检验规模跃迁或阈值导致的涌现 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4) | 辨别力指标未作代理优化 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6) | 明确ChatGLM6B两个版本，GPT无日期 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3) | 逐轮记忆前n步并将反馈嵌入下一输入 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=1)　工作记忆容量以n-back随负荷下落衡量，拟类比已有人的行为。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　图2重绘人类均值标准差。GPT3.5温度1逐次输入，各n五十块，每块24题中8匹配。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)　噪声阻止字符串匹配，逐次反馈上一题正误或推理。空间ASCII九格与相同试次数。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　给三则言语回答示范；同列行包含与排除原位，四种网格。50块SEM和d′约1作为容量阈值。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=5)　图4与图5逐项真值和言语指标，噪声条件较低；正文称CoT提高空间表现。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6)　表2空间示例，其他提示另指代码。图6与网格解释。另七模型，GPT4成本限制只到n=3。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=7)　图7至9显示抽象、网格和模型对照，尚待其他记忆范式外推。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=8)　参考含工作记忆及n-back行为数据来源。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=9)　参考续，提示及工作记忆理论。本文PDF止于此，正文所称统计附录未见。

## 已采纳的英文证据

### A1　自变量　·　1

改变回溯步数、噪声和空间规则

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> In the base version of the verbal n-back task (see Figure 3a), for n = {1, 2, 3}, respectively, we generated 50 blocks of letter sequences using an alphabet commonly found in the literature (“bcdfghjklnpqrstvwxyz”). Each block contained a sequence of 24 letters, which are presented one at a time as user input to the API. We included 8 match trials and 16 nonmatch trials in each block.

### A2　因变量　·　1

命中、虚报、正确率及辨别力

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　原引保留

> Results To analyze the model’s performance in our experiments, we used four widely accepted performance metrics reported in numerous human behavioral studies: hit rate, false alarm rate, accuracy and detection sensitivity.

### A3　控制变量　·　1

两种任务统一块长及匹配比例

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> In the base version of the verbal n-back task (see Figure 3a), for n = {1, 2, 3}, respectively, we generated 50 blocks of letter sequences using an alphabet commonly found in the literature (“bcdfghjklnpqrstvwxyz”). Each block contained a sequence of 24 letters, which are presented one at a time as user input to the API. We included 8 match trials and 16 nonmatch trials in each block.

### A4　混淆变量　·　1

加噪阻断逐字串相同这一捷径

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)　分页文本　本轮定位

> We added 3 to 6 noise symbols to the input on every trial to examine the LLM’s behavior when it is impossible to get the correct answer by simply doing a string match between stimulus inputs (see Figure 3b).

### A7　操作性定义　·　1

以辨别力下降到约1时的n定义容量上限

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> Based on the overall difficulty of the current task, we set d′ = 1 as the threshold to determine the working memory capacity of a model: if, at a certain level of n, the model’s d′ drops to around 1, we can define that its working memory capacity is limited to n.

### A8　水平数与类型　·　1

回溯1到3步，四档网格

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> We also explored whether the size of the grid (3 × 3, 4 × 4, 5 × 5 or 7 × 7) would influence the LLM’s performance (see Figure 4b).

### A9　单一操作化的风险　·　1

言语空间两类测法及四指标，承认需其他广度任务

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> We devised two categories of n-back tasks involving verbal and spatial working memory (Szmalec et al. 2011) respectively and prompted ChatGPT (using the OpenAI API, model = “gpt-3.5-turbo”, temperature = 1, other parameters are set to default values) to complete the tasks in a trial-by-trial manner.

### B1　不同实验单位间的条件比较　·　1

各n分别生成50个序列块，负荷分属不同块，未报随机分派

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> In the base version of the verbal n-back task (see Figure 3a), for n = {1, 2, 3}, respectively, we generated 50 blocks of letter sequences using an alphabet commonly found in the literature (“bcdfghjklnpqrstvwxyz”). Each block contained a sequence of 24 letters, which are presented one at a time as user input to the API. We included 8 match trials and 16 nonmatch trials in each block.

### B2　同一实验单位的配对与重复测量　·　1

同一24试次块内重复接受匹配与非匹配，分别计命中和虚报

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> In the base version of the verbal n-back task (see Figure 3a), for n = {1, 2, 3}, respectively, we generated 50 blocks of letter sequences using an alphabet commonly found in the literature (“bcdfghjklnpqrstvwxyz”). Each block contained a sequence of 24 letters, which are presented one at a time as user input to the API. We included 8 match trials and 16 nonmatch trials in each block.

### B3　混合设计　·　1

块间n负荷，块内匹配状态两类，不把同一模型当独立被试

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> In the base version of the verbal n-back task (see Figure 3a), for n = {1, 2, 3}, respectively, we generated 50 blocks of letter sequences using an alphabet commonly found in the literature (“bcdfghjklnpqrstvwxyz”). Each block contained a sequence of 24 letters, which are presented one at a time as user input to the API. We included 8 match trials and 16 nonmatch trials in each block.

### B4　因子设计　·　1

各版本均覆盖三个n

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> In the current study, we did 50 blocks of tests for n = {1, 2, 3} in each experiment, which allows us to calculate the standard error of the mean (SEM) and draw error bars to visualize the reliability of our findings.

### C1　随机化　·　1

加入随机干扰字符

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)　分页文本　原引保留

> Figure 3: Illustrations of the variants of verbal n-back tasks (also applicable to spatial tasks). We use n = 2 in the figure. (a): base version identical to the case presented in Figure 1 (top row); (b): stimulus on each trial now contains 3-6 random noise characters (chosen from “#$%&@ˆ˜”) in addition to a single alphabetical letter that the LLM should compare across trials. The LLM is instructed to ignore these noise characters, and the alphabetical letter may appear in any position in the noise-corrupted

### C2　平衡　·　1

每块统一8次匹配16次非匹配，跨块配额而非两类等频

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　原引保留

> using an alphabet commonly found in the literature (“bcdfghjklnpqrstvwxyz”). Each block contained a sequence of 24 letters, which are presented one at a time as user input to the API. We included 8 match trials and 16 nonmatch trials in each block. The LLM was instructed to respond with “m” on match trials and “-” on nonmatch trials.

### C3　恒定　·　1

两任务保持块长及固定反应标签

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> In the base version of the verbal n-back task (see Figure 3a), for n = {1, 2, 3}, respectively, we generated 50 blocks of letter sequences using an alphabet commonly found in the literature (“bcdfghjklnpqrstvwxyz”). Each block contained a sequence of 24 letters, which are presented one at a time as user input to the API. We included 8 match trials and 16 nonmatch trials in each block.

### D1　重复试次与反馈下的表现变化　·　1

下一试次反馈前题正误并比较有无反馈表现，无试次斜率

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)　分页文本　本轮定位

> Here in the variant, after the LLM gave a response for the current trial, we provided feedback on whether its response was correct or wrong alongside the stimulus input of the following trial (see Figure 3c).

### E5　提示编制与评分线索的影响　·　1

用模板按n和变体插换相应指令并列示具体文本

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> Table 1: Prompts used in different verbal task variants. Texts in curly brackets are selected as appropriate depending on the value of n. Texts in square brackets are inserted as appropriate depending on task variants.

### F1　统计结论效度　·　1

每条件50块算SEM并作误差棒

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　原引保留

> In the current study, we did 50 blocks of tests for n = {1, 2, 3} in each experiment, which allows us to calculate the standard error of the mean (SEM) and draw error bars to visualize the reliability of our findings.

### F2　内部效度　·　1

干扰版和基础版比较以排除只比较字符串，仍可能混入难度

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)　分页文本　本轮定位

> We added 3 to 6 noise symbols to the input on every trial to examine the LLM’s behavior when it is impossible to get the correct answer by simply doing a string match between stimulus inputs (see Figure 3b).

### F3　构念效度　·　1

以既有人类n-back下降模式作外部定性对照，未核实相同机制

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> In the verbal task variants, we observed a performance pattern strikingly consistent with human participants, with the LLM’s performance declining significantly when n increased from 1 to 3 (Figure 5).

### F4　外部效度　·　1

基础言语任务扩至七个其他模型

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=6)　分页文本　原引保留

> cost of calling the API of GPT-4, we did not test it with n &gt; 3 to determine its exact working memory capacity. In contrast, other open-source LLMs (Bloomz-7B, Bloomz7B1-mt, ChatGLM-6B v1.0, ChatGLM-6B v1.1, Vicuna-7B, Vicuna-13B), which are considered less capable than GPT3.5 and GPT-4, have a very low working memory capacity

### G1　分析单位　·　1

试次形成序列块，以块间成绩计算SEM

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　原引保留

> In the current study, we did 50 blocks of tests for n = {1, 2, 3} in each experiment, which allows us to calculate the standard error of the mean (SEM) and draw error bars to visualize the reliability of our findings. Among the four

### G3　材料作为随机效应　·　1

每种负荷生成50个不同刺激序列块，据块间变异估均值误差，非单字符随机项

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> In the base version of the verbal n-back task (see Figure 3a), for n = {1, 2, 3}, respectively, we generated 50 blocks of letter sequences using an alphabet commonly found in the literature (“bcdfghjklnpqrstvwxyz”). Each block contained a sequence of 24 letters, which are presented one at a time as user input to the API. We included 8 match trials and 16 nonmatch trials in each block.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> In the current study, we did 50 blocks of tests for n = {1, 2, 3} in each experiment, which allows us to calculate the standard error of the mean (SEM) and draw error bars to visualize the reliability of our findings.

### G5　研究者自由度　·　1

按任务难度取d′约1为容量界，GPT4因成本不再提高负荷

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> Based on the overall difficulty of the current task, we set d′ = 1 as the threshold to determine the working memory capacity of a model: if, at a certain level of n, the model’s d′ drops to around 1, we can define that its working memory capacity is limited to n.

### G6　预先设定与预注册　·　1

明确区分有方向预期的抽象推理和无预期的网格探索，无注册证据

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> Given the increased difficulty of these two variants, we expect the LLM would have a worse performance on these two variants compared to other variants.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> We also explored whether the size of the grid (3 × 3, 4 × 4, 5 × 5 or 7 × 7) would influence the LLM’s performance (see Figure 4b). To the best of our knowledge, there have not been human studies exploring how the number of all possible spatial locations would impact behavioral performance in spatial n-back tasks. In light of this, we did not have specific assumptions for how the LLM would perform differently under these scenarios.

### J5　少样本示例选择与排列　·　1

推理提示嵌入首试、匹配和不匹配示范，空间也示例化规则

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> Here are examples of how to format your response: (1)“-:this is the first trial, so my response is -”. (2)“m:the letter {one, two, three} trial(s) ago was a, the current letter is a, so my response is m”. (3)“-:the letter {one, two, three} letter(s) ago was a, the current letter is b, so my response is -”. Now begins the task.

### J8　解码采样与随机波动　·　1

GPT3.5温度1其余默认

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　原引保留

> 2011) respectively and prompted ChatGPT (using the OpenAI API, model = “gpt-3.5-turbo”, temperature = 1, other parameters are set to default values) to complete the tasks in a trial-by-trial manner.

### J13　指令遵循　·　1

专设排除相同位置的附加指令并按变更后真值比较，未单列遵循率

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> For a second variant (see Figure 4d), a match is defined as when the letter X appears in the same row or column, but not both (i.e., excluding identical locations). This constraint would further force the LLM to use abstract reasoning and instruction-following abilities to perform this task.

### J14　结构化输出与格式约束　·　1

匹配报m否则横线，推理版随后给理由

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=4)　分页文本　本轮定位

> Your task is to respond with “m” whenever the current letter is the same as the letter {one, two, three} letter(s) ago, and “-” otherwise. Please think step by step and provide your thinking steps after responding with “m” or “-”.

### J16　模型作为被试的范式定位　·　1

人类n-back转模型并比较人类容量

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> We devised two categories of n-back tasks involving verbal and spatial working memory (Szmalec et al. 2011) respectively and prompted ChatGPT (using the OpenAI API, model = “gpt-3.5-turbo”, temperature = 1, other parameters are set to default values) to complete the tasks in a trial-by-trial manner.

### J19　评估可复现性与版本依赖　·　1

明确ChatGLM6B两个版本，GPT无日期

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=2)　分页文本　本轮定位

> To compare the performance of ChatGPT with other LLMs, we also used API of the following LLMs to perform the base version of the verbal task: {Bloomz-7B, Bloomz-7B1-mt, ChatGLM-6B v1.0, ChatGLM-6B v1.1, GPT-4, Vicuna-7B, Vicuna-13B}.

### J20　多轮对话中的一致性变化　·　1

逐轮记忆前n步并将反馈嵌入下一输入

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_199.pdf#page=3)　分页文本　本轮定位

> Here in the variant, after the LLM gave a response for the current trial, we provided feedback on whether its response was correct or wrong alongside the stimulus input of the following trial (see Figure 3c).

