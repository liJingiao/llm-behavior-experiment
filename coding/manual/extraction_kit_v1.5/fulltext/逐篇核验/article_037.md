# 037　Microstructures and Accuracy of Graph Recall by Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_037.txt)　·　[历史编码 MD](../../../../../coding/results/article_037_coding.md)

**29 个物理页，37 项有证据，28 项证据不足。** 本轮新增 6 项，撤回 0 项。

## 操作与证据边界

- 每个领域独立抽取或生成图样本，同一图换五种叙事。固定关系、改变叙述，比较领域匹配和不匹配时的回忆表现。
- 独立改变图与查询之间的词广度干扰，另做角色启动和链接预测。只把同一子实验中实际组合的因素计为交叉。
- 图4横纵坐标与图注相反，表1与表3、表6部分差值符号冲突。保留分析操作与范围，不用冲突数值确定偏差方向。

**与旧记录对照**　旧MD曾因没有正式交互检验撤销因子设计。表7足以确认交叉，模型对噪声的趋势差另有文字比较。301人及按关系叙事分组来自前人，本文没有重新招募。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20) | 改变叙事、干扰强度及系统角色。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5) | 估计边概率、准确率、F1与ERGM系数差。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6) | 同图改写保持拓扑，标准流程使用同组干扰句。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 去掉间隔任务仍有错误，排查纯粹由过量干扰产生的解释。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 早期干扰增加对Gemini与GPT的影响方向不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=9) | 链接预测与回忆的相关未检验经回忆传递的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | 用逐边判定和局部模式系数差测回忆误差与结构偏差。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 五叙事，干扰为不插入及最大句数2至7。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 回忆表现由准确率、精确率、召回率与F1等刻画。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5) | 两类概率获取手段分属不同模型，人类为历史比较，未独立复评同一批输出。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 以图为单位，各领域使用各自抽取或生成的图，领域作为图间因素参与匹配比较。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 同一图在五种叙事版本下重复测量。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 各域使用不同图，同一图跨叙事，两因素合在表7。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 五个原领域逐一配上五种叙事，三个模型均有结果。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14) | 在两张人类范式图的模型对照中，汇总友情和亲缘两类叙事再按图和模型报告。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 对比不同模型受轻度干扰后的变化趋势，限描述性交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6) | 按域取图，每图测所有叙事，未见区组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 五乘五表呈现结果，无位置轮换或拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 跨域差别未借助自然分配作因果识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14) | 真实网络均匀取样、随机图的参数取样，部分节点随机赋名。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | 每域100张图，限定每域材料数。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6) | 跨模型固定标准干扰句与通用模板。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=16) | 社会网络比较中两套不同结构材料均取15个节点，限定这一结构比较，未匹配全部领域。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=9) | 网络结构系数是目标量，未按图密度或规模作额外协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20) | 事前告知回忆任务和角色，没有隐去处理身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 改变句数和干扰强度，未分析同一回忆任务经练习或反馈后的改进。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 插入词广度任务并比较无干扰条件，检验先前图信息保留，不代表清空模型缓存。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 改变间隔，未设置评价范围或锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=17) | 随机赋名和改变延迟均未检验节点、边或问题呈现顺序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5) | 边数量减少不等于测脱离图内容的默认肯定倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | 二值边判断未测等级量表应答倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | 预告记忆测验，未说明掩饰研究意图的程序。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 叙事由固定简单模板生成并统一作答说明。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 多个域GPT-4近满分，两个系列广度任务均为100%。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=9) | 同模型两项任务相关未校验同源方法偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20) | 报95%区间、ERGM估计及逐图相关。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 同图换叙事，另删去广度测试检查干扰解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20) | 系统角色启动后询问性别确认生效。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 跨域跨模型，并限定固定模板到真实文本的推广。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=9) | 每图分别建模，跨100图汇总，每图贡献一对任务准确率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3) | ERGM建模图分布，未拟合跨图或模型随机截距、斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | 从每域均匀抽100图计算区间，材料变异实际进入推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=26) | 预算限制和事后区间未给出样本量规划目标。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20) | Llama遵循失败未进主比较，角色启动失败改方法，相关分析另选GPT-3.5。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=24) | 代码和初始猜想无法证明注册或验证与探索分析的预先划分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 逐边0或1未改变候选位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5) | 回忆图无回答长度偏好打分。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20) | 指定角色后确认身份未操纵用户意见。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | 用原图作比较，未使用自评裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=17) | 零样本，附录为材料示例。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 同一图分别用五种叙述编码并比较，限关系结构等价，情境内容也发生变化。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 改变目标信息与查询的间隔及噪声量，未测精确词元位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | Gemini每条候选边重复查询100次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | Llama指令失败未说明重复、截断或生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | 归一化0与1概率是读出操作，未见分词或标签词元概率偏差的诊断。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14) | 针对复述疑虑现场构造关系叙述，仅能降低整段原文重合，原图和部分真名仍公开。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21) | 检查本任务得分空间，没有追踪公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20) | 明确发现Llama难以遵循指令并核查角色是否生效。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4) | 每条边限0或1。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20) | 不接受指定性别引发程序修改，没有证据表明测试安全拒答边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=29) | 使用既有人类图记忆范式和301人数据对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14) | 列出不同规模Llama但无能力尺度趋势检验。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=9) | 任务间相关没有代理奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14) | 可定位Llama两种公开权重，主API快照不完整。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8) | 在会话中追加中间回复并测经不同轮数干扰后对早先关系的回忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=1)　图回忆从早先文字重建关系，研究局部结构偏差、与人的差别及对其他任务的关系。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=2)　图1展示对话流程。参照人类记忆研究，插入词广度测试、提取边概率并拟合ERGM。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)　ERGM五个模式及先验，词广度从两句到七句。逐图走完整流程，前一步输出加入上下文。Llama遵循差。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　核图2与六阶段协议。GPT取0、1词元概率，Gemini每边重复100次。五类图每域100张，均匀抽取或生成。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5)　表1报告区间与准确率、F1。GPT-4在若干域接近满分。引入既有301人对两张15节点图的结果。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)　表2区分两种社会网络。每域的图均改写为五种叙事形式，讨论模型能力与匹配效应。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=7)　核图3强度包括0及2到7。图4图注和图内轴名相反，五域相关从约−0.08至0.82。自制文本减少原文复述风险。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　广度任务全对，另设立即提问以排查噪声解释。删20%边后做链接预测。表3中Reactome边系数正负与表1冲突。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=9)　以图为单位比较两任务相关，随机图上接近零。训练分布补偿和记忆增强仅为建议。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=10)　讨论人类记忆瓶颈与模型远距注意差异。后续拟考查高阶结构。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=11)　文献1至19，包括既有人类研究、词广度任务来源。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=12)　文献20至40，确认ERGM为网络结构模型。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=13)　文献41至60，非本研究实验结果。48和49为相同题名。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14)　附录B两种关系叙述合并汇报。蛋白和合著用真实名称，其他网络随机赋名。列两个Llama检查点。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=15)　核图5、6展示Facebook及Reactome示例，连通性差异清楚，不能据此推断图密度已匹配。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=16)　核图7随机图、图8两种社会网络。后者节点数相同，连接模式有别。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=17)　附录B.1列社交、交通、蛋白及随机图文字样例。交通示例仅4节点，正文称5至30节点。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=18)　附录B.2.1给两句、三句、七句的干扰材料示例。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=19)　核表4至6逐模型原图、回忆图及差。Gemini的CA Road交替二路径差为−6.82，表1为正。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20)　附录D初始提示失败后改用系统角色，事后询问确认。核图9三模型男女角色误差线为95%区间。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21)　表7五域五叙事三模型的四指标。附录F说明经费、固定简单叙事和复杂场景推广局限。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=22)　附录G区分与前人判边任务的研究目的、数据和流程。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=23)　会议清单开头与作者对论断和局限的回答。清单要求单独区分。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=24)　清单作者回复指向附录F和代码链接，未以一般性指南补填研究操作。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=25)　清单称代码和数据可得。通用检查点和复现条款不作为运行证据。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=26)　清单说明ERGM先验、合成参数、95%区间及云服务。指南示例不能证明实际自助法。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=27)　伦理及社会影响自述，风险示例不能证明做了安全评测。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=28)　作者说明引用既有数据，没有新发布资产。与代码开放条目分开。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=29)　清单明确没有直接开展人类受试研究，人类结果取自早期论文。

## 已采纳的英文证据

### A1　自变量　·　1

改变叙事、干扰强度及系统角色。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)　分页文本　原引保留

> To this end, we conduct cross-evaluation over the five different application domains and their corresponding narrative styles as introduced in Sec.3.1.

### A2　因变量　·　1

估计边概率、准确率、F1与ERGM系数差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> Specifically, for each microstructural pattern, we compute the gap between its estimated coefficient on the recalled graph against its estimated coefficient on the ground-truth graph.

### A3　控制变量　·　1

同图改写保持拓扑，标准流程使用同组干扰句。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> Step 3: Memory Clearance. A standard word span test [17] is conducted with the LLM. See Sec.2.2 for details. We use the same set of sentences as in [8]. Step 4: Prompting. We use zero-shot prompting with moderate formatting instructions for answers.

### A4　混淆变量　·　1

去掉间隔任务仍有错误，排查纯粹由过量干扰产生的解释。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> Since both GPT and Gemini are able to perform 100% correctly in the word span test, by design principle we always need to progress to the maximum set of seven sentences. This makes the memory clearance a significant source of noisy context between LLM’s first sight of the graph and the final prompt of the recall question. Therefore, it is natural to wonder if the relatively poor performance of LLMs in this graph recall test could have resulted from too much noisy context. In this mini-study,

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> we investigate how different strengths of memory clearance measured would affect the performance. The strength of memory clearance can be naturally measured by the maximum number of sentences of which the subject proceeds to recite the final words. The number in the standard word span test ranges from 2 to 7, and 0 if the test is dropped. Therefore, we vary this number in our experiment and record the performance of each model on each dataset.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> trends are clear from the three line plots: Gemini-Pro’s performance plunges in the first few clearance levels before it touches the bottom. GPT’s performance, in contrast, remain more stable, or even increases at initial clearance levels. This indicates that many of our results for GPT models may still likely hold when there is no memory clearance, i.e. prompt is given immediately after relevant context – which is default setting of most previous studies. Performance of GPT-3.5’s and Gemini-pro’s is poor even when the question prompt is provided

### A5　调节变量　·　1

早期干扰增加对Gemini与GPT的影响方向不同。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　本轮定位

> Gemini-Pro’s performance plunges in the first few clearance levels before it touches the bottom. GPT’s performance, in contrast, remain more stable, or even increases at initial clearance levels.

### A7　操作性定义　·　1

用逐边判定和局部模式系数差测回忆误差与结构偏差。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　本轮定位

> Specifically, for each microstructural pattern, we compute the gap between its estimated coefficient on the recalled graph against its estimated coefficient on the ground-truth graph.

### A8　水平数与类型　·　1

五叙事，干扰为不插入及最大句数2至7。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　本轮定位

> The number in the standard word span test ranges from 2 to 7, and 0 if the test is dropped. Therefore, we vary this number in our experiment and record the performance of each model on each dataset.

### A9　单一操作化的风险　·　1

回忆表现由准确率、精确率、召回率与F1等刻画。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21)　分页文本　原引保留

> Different Narrative Styles The full performance comparison of different narrative styles on five datasets for each LLM is present in Table 7.

### B1　不同实验单位间的条件比较　·　1

以图为单位，各领域使用各自抽取或生成的图，领域作为图间因素参与匹配比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　本轮定位

> Steps 1 - 6 are repeated for 100 different graphs uniformly sampled from the same domain to compute confidence intervals.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)　分页文本　本轮定位

> To this end, we conduct cross-evaluation over the five different application domains and their corresponding narrative styles as introduced in Sec.3.1. More concretely, for graphs from each domain, we describe it in five different ways, corresponding to the five different domains.

### B2　同一实验单位的配对与重复测量　·　1

同一图在五种叙事版本下重复测量。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)　分页文本　本轮定位

> To this end, we conduct cross-evaluation over the five different application domains and their corresponding narrative styles as introduced in Sec.3.1. More concretely, for graphs from each domain, we describe it in five different ways, corresponding to the five different domains.

### B3　混合设计　·　1

各域使用不同图，同一图跨叙事，两因素合在表7。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　本轮定位

> Steps 1 - 6 are repeated for 100 different graphs uniformly sampled from the same domain to compute confidence intervals.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)　分页文本　本轮定位

> To this end, we conduct cross-evaluation over the five different application domains and their corresponding narrative styles as introduced in Sec.3.1. More concretely, for graphs from each domain, we describe it in five different ways, corresponding to the five different domains.

### B4　因子设计　·　1

五个原领域逐一配上五种叙事，三个模型均有结果。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)　分页文本　本轮定位

> To this end, we conduct cross-evaluation over the five different application domains and their corresponding narrative styles as introduced in Sec.3.1. More concretely, for graphs from each domain, we describe it in five different ways, corresponding to the five different domains.

### B5　主效应　·　1

在两张人类范式图的模型对照中，汇总友情和亲缘两类叙事再按图和模型报告。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14)　分页文本　本轮定位

> The final result in their paper, however, was reported in an aggregated form that mixes up response to both narrative styles, as the authors reported to see no difference between caused by these two. To stay aligned we choose do the same with LLMs

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)　分页文本　本轮定位

> Table 2: LLMs vs. Humans: microstructural patterns and performance of graph recall, conducted on the two social networks used in [8].

### B6　交互作用　·　1

对比不同模型受轻度干扰后的变化趋势，限描述性交互。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　本轮定位

> Gemini-Pro’s performance plunges in the first few clearance levels before it touches the bottom. GPT’s performance, in contrast, remain more stable, or even increases at initial clearance levels.

### C1　随机化　·　1

真实网络均匀取样、随机图的参数取样，部分节点随机赋名。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> Graphs in the first four datasets are uniformly sampled as ego-network, with the central node removed so that no graph isomorphism gets excluded by the sampling scheme.

### C2　平衡　·　1

每域100张图，限定每域材料数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> interactions: Reactome [16]; (5) Erdős–Rényi graph: as in [18]. Each dataset comprises of 100 graphs and their corresponding textual descriptions in the domain’s narrative language, which are generated from templates that are intentionally kept simple: Fig.2’s Step 2 shows an example for the DBLP dataset. More examples and details are provided in Appendix B. Graphs in the first four datasets are uniformly sampled as ego-network, with the central node removed so that no graph isomorphism gets excluded by the sampling scheme. Each graph has 5 to 30 nodes.

### C3　恒定　·　1

跨模型固定标准干扰句与通用模板。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> Step 3: Memory Clearance. A standard word span test [17] is conducted with the LLM. See Sec.2.2 for details. We use the same set of sentences as in [8]. Step 4: Prompting. We use zero-shot prompting with moderate formatting instructions for answers.

### C4　匹配　·　1

社会网络比较中两套不同结构材料均取15个节点，限定这一结构比较，未匹配全部领域。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5)　分页文本　本轮定位

> To stay aligned with Brashears’ settings, we use their dataset which consists of two 15-node social networks: an irreducible one which contains no cliques, and a reducible one which contains multiple cliques.

### D3　延滞与迁移效应　·　1

插入词广度任务并比较无干扰条件，检验先前图信息保留，不代表清空模型缓存。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> Since both GPT and Gemini are able to perform 100% correctly in the word span test, by design principle we always need to progress to the maximum set of seven sentences. This makes the memory clearance a significant source of noisy context between LLM’s first sight of the graph and the final prompt of the recall question. Therefore, it is natural to wonder if the relatively poor performance of LLMs in this graph recall test could have resulted from too much noisy context. In this mini-study,

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> we investigate how different strengths of memory clearance measured would affect the performance. The strength of memory clearance can be naturally measured by the maximum number of sentences of which the subject proceeds to recite the final words. The number in the standard word span test ranges from 2 to 7, and 0 if the test is dropped. Therefore, we vary this number in our experiment and record the performance of each model on each dataset.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> trends are clear from the three line plots: Gemini-Pro’s performance plunges in the first few clearance levels before it touches the bottom. GPT’s performance, in contrast, remain more stable, or even increases at initial clearance levels. This indicates that many of our results for GPT models may still likely hold when there is no memory clearance, i.e. prompt is given immediately after relevant context – which is default setting of most previous studies. Performance of GPT-3.5’s and Gemini-pro’s is poor even when the question prompt is provided

### E5　提示编制与评分线索的影响　·　1

叙事由固定简单模板生成并统一作答说明。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> interactions: Reactome [16]; (5) Erdős–Rényi graph: as in [18]. Each dataset comprises of 100 graphs and their corresponding textual descriptions in the domain’s narrative language, which are generated from templates that are intentionally kept simple: Fig.2’s Step 2 shows an example for the DBLP dataset. More examples and details are provided in Appendix B. Graphs in the first four datasets are uniformly sampled as ego-network, with the central node removed so that no graph isomorphism gets excluded by the sampling scheme. Each graph has 5 to 30 nodes.

### E6　天花板与地板效应　·　1

多个域GPT-4近满分，两个系列广度任务均为100%。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> Since both GPT and Gemini are able to perform 100% correctly in the word span test, by design principle we always need to progress to the maximum set of seven sentences. This makes the memory clearance a significant source of noisy context between LLM’s first sight of the graph and the final prompt of the recall question. Therefore, it is natural to wonder if the relatively poor performance of LLMs in this graph recall test could have resulted from too much noisy context. In this mini-study,

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> we investigate how different strengths of memory clearance measured would affect the performance. The strength of memory clearance can be naturally measured by the maximum number of sentences of which the subject proceeds to recite the final words. The number in the standard word span test ranges from 2 to 7, and 0 if the test is dropped. Therefore, we vary this number in our experiment and record the performance of each model on each dataset.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> trends are clear from the three line plots: Gemini-Pro’s performance plunges in the first few clearance levels before it touches the bottom. GPT’s performance, in contrast, remain more stable, or even increases at initial clearance levels. This indicates that many of our results for GPT models may still likely hold when there is no memory clearance, i.e. prompt is given immediately after relevant context – which is default setting of most previous studies. Performance of GPT-3.5’s and Gemini-pro’s is poor even when the question prompt is provided

### F1　统计结论效度　·　1

报95%区间、ERGM估计及逐图相关。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> Steps 1 - 6 are repeated for 100 different graphs uniformly sampled from the same domain to compute confidence intervals.

### F2　内部效度　·　1

同图换叙事，另删去广度测试检查干扰解释。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> Since both GPT and Gemini are able to perform 100% correctly in the word span test, by design principle we always need to progress to the maximum set of seven sentences. This makes the memory clearance a significant source of noisy context between LLM’s first sight of the graph and the final prompt of the recall question. Therefore, it is natural to wonder if the relatively poor performance of LLMs in this graph recall test could have resulted from too much noisy context. In this mini-study,

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> we investigate how different strengths of memory clearance measured would affect the performance. The strength of memory clearance can be naturally measured by the maximum number of sentences of which the subject proceeds to recite the final words. The number in the standard word span test ranges from 2 to 7, and 0 if the test is dropped. Therefore, we vary this number in our experiment and record the performance of each model on each dataset.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　原引保留

> trends are clear from the three line plots: Gemini-Pro’s performance plunges in the first few clearance levels before it touches the bottom. GPT’s performance, in contrast, remain more stable, or even increases at initial clearance levels. This indicates that many of our results for GPT models may still likely hold when there is no memory clearance, i.e. prompt is given immediately after relevant context – which is default setting of most previous studies. Performance of GPT-3.5’s and Gemini-pro’s is poor even when the question prompt is provided

### F3　构念效度　·　1

系统角色启动后询问性别确认生效。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=20)　分页文本　原引保留

> Instead, we send role-playing instructions to LLMs by stating their “sex” in the system message at the beginning of the chat. We further confirm the successful elicitation by asking what their sex is afterwards. We compare the LLM’s graph recall performance under male and female roles.

### F4　外部效度　·　1

跨域跨模型，并限定固定模板到真实文本的推广。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)　分页文本　原引保留

> LLMs Tested: GPT-3.5 [10], GPT-4 [1], Gemini-Pro [46]. We also examined Llama 2 (13B) [47], but they can rarely follow through on our instructions.

### G1　分析单位　·　1

每图分别建模，跨100图汇总，每图贡献一对任务准确率。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> Sec. 2.1 to model both the recalled graph and the ground truth, in order to reveal statistically significant structural patterns, or “microstructures” as termed by [8], in the recalled graphs. Specifically, for each microstructural pattern, we compute the gap between its estimated coefficient on the recalled graph against its estimated coefficient on the ground-truth graph. Steps 1 - 6 are repeated for 100 different graphs uniformly sampled from the same domain to compute confidence intervals.

### G3　材料作为随机效应　·　1

从每域均匀抽100图计算区间，材料变异实际进入推断。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> Sec. 2.1 to model both the recalled graph and the ground truth, in order to reveal statistically significant structural patterns, or “microstructures” as termed by [8], in the recalled graphs. Specifically, for each microstructural pattern, we compute the gap between its estimated coefficient on the recalled graph against its estimated coefficient on the ground-truth graph. Steps 1 - 6 are repeated for 100 different graphs uniformly sampled from the same domain to compute confidence intervals.

### G5　研究者自由度　·　1

Llama遵循失败未进主比较，角色启动失败改方法，相关分析另选GPT-3.5。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)　分页文本　原引保留

> LLMs Tested: GPT-3.5 [10], GPT-4 [1], Gemini-Pro [46]. We also examined Llama 2 (13B) [47], but they can rarely follow through on our instructions.

### J6　提示敏感性　·　1

同一图分别用五种叙述编码并比较，限关系结构等价，情境内容也发生变化。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=6)　分页文本　本轮定位

> To this end, we conduct cross-evaluation over the five different application domains and their corresponding narrative styles as introduced in Sec.3.1. More concretely, for graphs from each domain, we describe it in five different ways, corresponding to the five different domains.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=21)　分页文本　本轮定位

> Table 7: Full graph recall performance metrics with different narrative styles on five datasets.

### J7　长上下文信息位置效应　·　1

改变目标信息与查询的间隔及噪声量，未测精确词元位置。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　本轮定位

> The number in the standard word span test ranges from 2 to 7, and 0 if the test is dropped. Therefore, we vary this number in our experiment and record the performance of each model on each dataset.

### J8　解码采样与随机波动　·　1

Gemini每条候选边重复查询100次。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> • For Gemini-Pro whose token probabilities are not accessible via the API, we conduct Monte Carlo sampling for each potential edge (repeating the query for 100 times), and use the fraction of existence as the edge probability.

### J11　测试集污染与数据泄漏　·　1

针对复述疑虑现场构造关系叙述，仅能降低整段原文重合，原图和部分真名仍公开。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=7)　分页文本　本轮定位

> while the structured graph data comes from the Internet, the narrative descriptions do not; they were generated by us from a simple template for purposes of this experiment, as explained in Sec.3.1.

### J13　指令遵循　·　1

明确发现Llama难以遵循指令并核查角色是否生效。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)　分页文本　原引保留

> LLMs Tested: GPT-3.5 [10], GPT-4 [1], Gemini-Pro [46]. We also examined Llama 2 (13B) [47], but they can rarely follow through on our instructions.

### J14　结构化输出与格式约束　·　1

每条边限0或1。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=4)　分页文本　原引保留

> Step 4: Prompting. We use zero-shot prompting with moderate formatting instructions for answers. This follows both [8]’s protocol and the finding in [18] that simple prompts are the best for simple tasks, which we also empirically observed.

### J16　模型作为被试的范式定位　·　1

使用既有人类图记忆范式和301人数据对照。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=5)　分页文本　原引保留

> Here we report how we build upon this existing result to compare LLMs’ and humans’ behaviors in the social network recall test.

### J19　评估可复现性与版本依赖　·　1

可定位Llama两种公开权重，主API快照不完整。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=14)　分页文本　原引保留

> For Llama Family models, we use the open-sourced models meta-llama/Llama-2-7b-hf and meta-llama/Llama-2-13b-hf on Hugging Face, tuned on two Quadro RTX 8000 GPUs with 48 GB of RAM.

### J20　多轮对话中的一致性变化　·　1

在会话中追加中间回复并测经不同轮数干扰后对早先关系的回忆。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=3)　分页文本　本轮定位

> the LLM’s intermediate response is always appended to the current thread as additional conservation context, before we proceed to the next stage along the pipeline.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_037.pdf#page=8)　分页文本　本轮定位

> The strength of memory clearance can be naturally measured by the maximum number of sentences of which the subject proceeds to recite the final words.

