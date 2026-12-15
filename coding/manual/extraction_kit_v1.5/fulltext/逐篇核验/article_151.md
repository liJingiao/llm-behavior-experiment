# 151　Large Language Models as Analogical Reasoners

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_151.txt)　·　[历史编码 MD](../../../../../coding/results/article_151_coding.md)

**27 个物理页，32 项有证据，33 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 逐题比较直接、思维链、固定或检索示例与自生成例
- 按四档基座比较方式优劣，另改K、教程次序和多样性
- 数学答对答错各抽50人工查示例，代码50题重复评测

**与旧记录对照**　原MD用人类实验门槛排除了题内比较、跨因素差与随机取样。表4最小模型各法近地板，不能沿用正文跨全部规模均优的概括。模型强弱同时含训练数据等差异，davinci另有示范。原MD所写开源检查点缺正文支持。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 改示例来源、数量、是否加教程及先后 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7) | 数学和推理正确率，代码过全部测试并按k次至少一成计 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5) | 数学和推理逐题温度0，代码每题统一10次与0.7 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 以新发布代码题减记忆污染，用多样指令应对重复例误导 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 不同强度基座下自生成相对检索效应换向 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 按解对与否审查相关例，未联检提示经例质量到答案的中介路径 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=22) | 将类比实现为先回忆问题解法、再解原题，也可在例前加教程 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 四档基座及示例数1至5 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7) | 数学、编程、逻辑等任务及成功率指标验证同一提示收益 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 人工查中间例相关与正确性，未对目标题终答另作独立评分 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8) | 直接比较编程和其他独立任务题组的教程增益，按题型间因素计 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=2)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=27) | 几何、代码、逻辑示例均对同一问题应用不同提示 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8) | 按独立任务题组比较同题加与不加知识的收益；部分任务仅文字报告 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 表4方法交叉四档模型，表6多样性与两题库 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=2) | 作者跨任务基座报告方法平均增益4%，基线与加权口径未逐项交代 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 弱模型检索较好，强模型自生成较好，属描述性反转 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 事后按正误抽取，未组内分配提示 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 两种教程顺序无拉丁方轮换 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 新题按时间筛选不作断点因果比较 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 分析随机抽对错样本，非题干抽球 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 两正确性类别各50，并有题库比例说明 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5) | 各方法在给定任务使用相同温度及采样次数 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 检索相似度是目标示例构造策略，未按干扰特征匹配条件间材料 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 未将难度等观测量作回归校正 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 人工归类未说明遮蔽方法身份，隐藏测试用例非评审盲法 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 改变单次生成例数不追踪多轮练习表现 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 同一提示连续生成，未明确隔离前题残留 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 示例过度依赖归因未操纵量程或锚值 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 交换教程与例块生成顺序并比较代码成绩 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=27) | 有效无效分类未查默认赞同 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 人工分错误类别无等级量表端点检查 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=22) | 直接要求生成类比题，未隐藏或筛除目的线索 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=20) | 固定示例仅是一种方法，davinci还添加示范，未报告统一跨条件提示编制或评分培训 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8) | 表4最小模型五种方法分别2、2、2、3、2%，局部近地板 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 未分析同一评分渠道导致的相关膨胀 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 百分比、平均增益和类别数，重复评测报均值未报离散或推断 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 有无多样要求及教程次序消融，检验具体操作贡献 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 随机抽样人工检查示例是否相关与正确，提供操纵核查 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=10) | GPT与PaLM、多域题，明确弱基座局限 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 区分每题单次与代码十次内成功，另将全套评测重复两遍平均 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 逐格成绩未估计模型或题的层级变异 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 人工随机取题列计数，未按题重抽或进行配对推断 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 50题由长度筛选得来，未按目标精度设计 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 剔除截断用例，题面2000词元以内，评测两次 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 消融和定性分析无事先注册或探索界定 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=26) | 教程顺序非选项位置，valid和invalid未交换 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=10) | 推理词元成本无裁判长答偏好 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=27) | 推理题未注入用户观点或反驳 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 示例人工分析无模型自评偏爱检验 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 数学固定例5，其他3，检索前5，自生成另扫1至5 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 承认措辞敏感，消融改变多样和策略要求，未比较等义表述 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 限题长不测长文证据位置 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 温度0与0.7，代码每题十次 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 明确模型易重复相同例，加入互异指令并消融 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=10)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 统计词元成本和按长度纳入，无分词或长度偏差分析 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 限定2023年1至8月发布A级题防污染，未对其他题库系统检测 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8) | 弱基座低分不算跨代基准饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 明确要求举相关例，并人工统计不相关例，对该约束有核查，未核格式遵循 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=19) | Q/A区分与框出最终答案 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=22) | 代码功能验证无安全拒答评测 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=1)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=16) | 类比作提示设计灵感，无人类行为参照或被试范式测量 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9) | 四档强度比较方法排序反转，规模混有训练数据量，未证明涌现 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 未围绕代理分优化再验真实质量 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8) | 0613、访问月份及curie和davinci版本可定位 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17) | 一次连续生成及独立重复，无会话状态跟踪 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=1)　借人类回想类题的启发，要求模型先举例或生成教程后解原题，主检解题表现。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=2)　图1同一几何题三提示，正文概述跨任务与模型平均准确率增益4%，未说明权重。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=3)　把提示定义为题到文本映射，列零样本、少样本、自生成三例等输入。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　单次连续生成，指令要求多样化，另与独立生成比较。数学温度零，代码限2023年A级减污染并过全部测试。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5)　图2三概率例。代码每题10次、温度0.7，BIG-Bench温度零，报告0613和访问月份。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=6)　图3先生成前缀积教程和例子再写代码。固定示例数学五个，其余三个，另从训练集检索。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)　表1至3列任务、模型、方法得分。检索用余弦前五，MATH自生成三个与固定五个不齐。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)　表4四档模型，自生成相对检索的优势换向。最小模型五方法2%至3%。教程在编程较有用。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)　表5示例数1至5，3后趋稳。数学随机抽答对及答错各50，人工审查相关性、对错及误导原因。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=10)　局限包括输出开销、弱模型生成失败及提示措辞敏感。后为文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=11)　文献列PaLM、GSM8K及类比心理研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=12)　文献列结构映射、MATH、零样本推理。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=13)　文献列数据污染、GPT-4与解题心理来源。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=14)　文献列Sentence-BERT、自洽和类比推理。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=15)　文献列思维树、程序修复及自动思维链。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=16)　相关工作区分人类类比结构迁移和语言模型方法，未另测人类。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17)　Codeforces收2023年1至8月不超2000词元50题，跳过被截测试，评测两次。表6至8含多样性、前后序、自洽消融。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=18)　MATH三道抽球类比后完成餐食题，框出1/5。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=19)　GSM8K要求五道折扣类题，列前四题解。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=20)　第五例及目标书价26，随后为davinci附加示范的收养费用题和先例。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=21)　示范续给首饰、咖啡、糖果解答，算得570后接书价目标题。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=22)　编程完整提示含输入输出约束、算法教程、三例及原题代码。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=23)　输出前缀积教程、固定窗及最长子数组题与代码。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=24)　第三例最小前后积位置，继而解释原题并开始实现。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=25)　续列代码，基线误比数组本身。引出形式谬误亲属关系题。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=26)　逻辑提示要求三道相关例，模型给两有效、一无效后判目标有效。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=27)　零样本CoT基线未正确传递关系，判无效。

## 已采纳的英文证据

### A1　自变量　·　1

改示例来源、数量、是否加教程及先后

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17)　分页文本　原引保留

> C ADDITIONAL RESULTS Prompting Method GSM8K MATH Ours: Non-diverse exemplars Ours: Diverse exemplars 75.9% 77.8% 35.2% 37.3% Table 6: Ablation study on the effect of encouraging diversity in self-generating exemplars (§4.1).

### A2　因变量　·　1

数学和推理正确率，代码过全部测试并按k次至少一成计

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　原引保留

> For each problem, we obtain an output from LLMs using a temperature of 0, and report the accuracy.

### A3　控制变量　·　1

数学和推理逐题温度0，代码每题统一10次与0.7

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　原引保留

> For each problem, we obtain an output from LLMs using a temperature of 0, and report the accuracy.

### A4　混淆变量　·　1

以新发布代码题减记忆污染，用多样指令应对重复例误导

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　原引保留

> • Generating relevant and diverse exemplars is important: To achieve this, we explicitly include an instruction in the prompt, such as “generate problems that are distinct from each other” (e.g., Figure 2). This step is crucial as some LLMs have a tendency to repetitively generate identical problems, which can be misleading when solving the target problem.

### A5　调节变量　·　1

不同强度基座下自生成相对检索效应换向

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)　分页文本　本轮定位

> When using smaller-scale LLMs (text-curie-001 and text-davinci-001), few-shot CoT leveraging labeled exemplars exhibits superior performance compared to ours. However, as the LLMs are scaled up to text-davinci-002 and text-davinci-003, our method outperforms few-shot CoT.

### A7　操作性定义　·　1

将类比实现为先回忆问题解法、再解原题，也可在例前加教程

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　本轮定位

> The LLM first generates several (K) relevant exemplars in the form of question-rationale-answer sequences (“# Relevant problems:” part of the instruction). Then the model proceeds to solve the initial problem, leveraging the recalled exemplars in the context (“# Solve the initial problem:” part of the instruction).

### A8　水平数与类型　·　1

四档基座及示例数1至5

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)　分页文本　原引保留

> 6.4 SCALE OF BASE LLMS: ANALOGICAL PROMPTING EXCELS WITH LARGER MODELS Table 4 presents the result of using varying scales and strengths of base LLMs, ranging from text-curie-001 to text-davinci-001 to text-davinci-002 and text-davinci-003 (more parameters and training data).

### A9　单一操作化的风险　·　1

数学、编程、逻辑等任务及成功率指标验证同一提示收益

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　本轮定位

> We evaluate the proposed approach in diverse reasoning-intensive tasks, including mathematical problem solving, code generation, and other reasoning tasks like logical and temporal reasoning.

### B1　不同实验单位间的条件比较　·　1

直接比较编程和其他独立任务题组的教程增益，按题型间因素计

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)　分页文本　本轮定位

> Generating knowledge alongside exemplars is particularly useful in Codeforces task (Table 2), where LLMs need to apply nontrivial algorithms for code generation.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)　分页文本　本轮定位

> The performance gains achieved by generating knowledge are less significant in other tasks like GSM8K and BIG-Bench, however, likely because these tasks are less complex.

### B2　同一实验单位的配对与重复测量　·　1

几何、代码、逻辑示例均对同一问题应用不同提示

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=25)　分页文本　本轮定位

> Below is a baseline output generated by GPT3.5-turbo-16k using vanilla 0-shot prompt. This output does not recall any relevant exemplars and fails to employ the prefix product algorithm, resulting in an incorrect solution.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=6)　分页文本　本轮定位

> Figure 3: Actual example of our prompt (top) and LLM output (bottom) for the Codeforces task. Top: Our prompt supplements the problem statement with instructions to generate knowledge (e.g., tutorials on core concepts) and relevant exemplars, followed by solving the original problem.

### B3　混合设计　·　1

按独立任务题组比较同题加与不加知识的收益；部分任务仅文字报告

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)　分页文本　本轮定位

> Moreover, self-generating knowledge provides additional performance boost over self-generating exemplars, demonstrating its usefulness for the challenging Codeforces task.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)　分页文本　本轮定位

> The performance gains achieved by generating knowledge are less significant in other tasks like GSM8K and BIG-Bench, however, likely because these tasks are less complex.

### B4　因子设计　·　1

表4方法交叉四档模型，表6多样性与两题库

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　原引保留

> We evaluate the proposed approach in diverse reasoning-intensive tasks, including mathematical problem solving, code generation, and other reasoning tasks like logical and temporal reasoning. Mathematical problem solving. We use popular benchmarks, GSM8K (Cobbe et al., 2021), comprising elementary math word problems, and MATH (Hendrycks et al., 2021b), consisting of advanced math problems from high school math competitions. For each problem, we obtain an output from LLMs using a temperature of 0, and report the accuracy. Code generation. Code generation involves synthesizing programs to solve algorithmic problems. Competitive programming is especially challenging, requiring reasoning about various algorithms like dynamic programming and graphs (Li et al., 2022b; Kulal et al., 2019; Yasunaga & Liang, 2020). As a benchmark, we collected competitive programming problems from codeforces.com (details in §B). We focus on level-A problems published in 2023 to prevent test set contamination (Magar & Schwartz, 2022). Each problem comprises a problem statement, which serves as input to LLMs, and a set of test cases to assess generated code. The correctness of code is determined by whether it passes all test cases.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17)　分页文本　原引保留

> Prompting Method GSM8K MATH Ours: Non-diverse exemplars Ours: Diverse exemplars 75.9% 77.8% 35.2% 37.3% Table 6: Ablation study on the effect of encouraging diversity in self-generating exemplars (§4.1).

### B5　主效应　·　1

作者跨任务基座报告方法平均增益4%，基线与加权口径未逐项交代

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=2)　分页文本　本轮定位

> Experimental results show that our approach outperforms 0-shot CoT and few-shot CoT across a range of tasks and base LLMs, achieving an average accuracy gain of +4%.

### B6　交互作用　·　1

弱模型检索较好，强模型自生成较好，属描述性反转

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)　分页文本　本轮定位

> Self-generated exemplars vs. retrieved exemplars: our method, with self-generated exemplars, performs better with larger-scale LLMs, while few-shot CoT with retrieved exemplars performs better with smaller-scale LLMs.

### C1　随机化　·　1

分析随机抽对错样本，非题干抽球

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)　分页文本　原引保留

> We manually analyzed the performance of our prompting approach, based on a random sample of 50 correctly and 50 incorrectly solved problems from GSM8K + MATH (50%, 50%).

### C2　平衡　·　1

两正确性类别各50，并有题库比例说明

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)　分页文本　原引保留

> We manually analyzed the performance of our prompting approach, based on a random sample of 50 correctly and 50 incorrectly solved problems from GSM8K + MATH (50%, 50%).

### C3　恒定　·　1

各方法在给定任务使用相同温度及采样次数

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　原引保留

> For each problem, we obtain an output from LLMs using a temperature of 0, and report the accuracy.

### E1　位置与顺序偏差　·　1

交换教程与例块生成顺序并比较代码成绩

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17)　分页文本　原引保留

> Ours: Self-generate knowledge after exemplars Ours: Self-generate knowledge before exemplars Acc@1 Acc@10 14% 15% 27% 29% Table 7: Ablation study on the Codeforces task using GPT3.5-turbo. Self-generating knowledge before exemplars performs slightly better than self-generating knowledge after exemplars (§4.2).

### E6　天花板与地板效应　·　1

表4最小模型五种方法分别2、2、2、3、2%，局部近地板

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=8)　分页文本　本轮定位

> Prompting Method (scale up →) (← scale down) text-curie-001 text-davinci-001 text-davinci-002 text-davinci-003 0-shot 0-shot CoT 5-shot (fixed) CoT 5-shot retrieved CoT 2% 2% 2% 3% 6% 6% 10% 11% 13% 22% 43% 47% 14% 50% 54% 57% Ours: Self-generated Exemplars 2% 9% 48% 61%

### F2　内部效度　·　1

有无多样要求及教程次序消融，检验具体操作贡献

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17)　分页文本　原引保留

> Ours: Self-generate knowledge after exemplars Ours: Self-generate knowledge before exemplars Acc@1 Acc@10 14% 15% 27% 29% Table 7: Ablation study on the Codeforces task using GPT3.5-turbo. Self-generating knowledge before exemplars performs slightly better than self-generating knowledge after exemplars (§4.2).

### F3　构念效度　·　1

随机抽样人工检查示例是否相关与正确，提供操纵核查

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)　分页文本　原引保留

> We manually analyzed the performance of our prompting approach, based on a random sample of 50 correctly and 50 incorrectly solved problems from GSM8K + MATH (50%, 50%). 50 correctly solved problems: • (6/50) Generated exemplars are irrelevant • (9/50) Generated exemplars are relevant but contain incorrect solutions • (35/50) Generated exemplars are relevant and correct 50 incorrectly solved problems: • (10/50) Generated exemplars are irrelevant • (12/50) Generated exemplars are relevant but contain incorrect solutions

### F4　外部效度　·　1

GPT与PaLM、多域题，明确弱基座局限

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=2)　分页文本　本轮定位

> We evaluate the proposed approach in various reasoning-intensive tasks, including mathematical problem solving in GSM8K (Cobbe et al., 2021) and MATH (Hendrycks et al., 2021b), code generation in Codeforces, and other reasoning tasks in BIG-Bench (Srivastava et al., 2022). We use several base LLMs: GPT-3.5, GPT-4 (OpenAI, 2023; Ouyang et al., 2022), and PaLM2 (Anil et al., 2023).

### G1　分析单位　·　1

区分每题单次与代码十次内成功，另将全套评测重复两遍平均

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　原引保留

> For each problem, we obtain an output from LLMs using a temperature of 0, and report the accuracy.

### G5　研究者自由度　·　1

剔除截断用例，题面2000词元以内，评测两次

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=17)　分页文本　原引保留

> We retained problems whose problem descriptions were within the length of 2000 tokens in GPT3.5-turbo, resulting in 50 problems.

### J5　少样本示例选择与排列　·　1

数学固定例5，其他3，检索前5，自生成另扫1至5

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=7)　分页文本　本轮定位

> We let LLMs self-generate K = 5 exemplars for GSM8K and K = 3 exemplars for MATH and BIG-Bench tasks. For Codeforces, we self-generate both knowledge and K =3 exemplars.

### J8　解码采样与随机波动　·　1

温度0与0.7，代码每题十次

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5)　分页文本　原引保留

> For each problem, we sample 10 outputs from LLMs, using a temperature of 0.7.

### J9　生成重复与文本退化　·　1

明确模型易重复相同例，加入互异指令并消融

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　原引保留

> • Generating relevant and diverse exemplars is important: To achieve this, we explicitly include an instruction in the prompt, such as “generate problems that are distinct from each other” (e.g., Figure 2). This step is crucial as some LLMs have a tendency to repetitively generate identical problems, which can be misleading when solving the target problem.

### J11　测试集污染与数据泄漏　·　1

限定2023年1至8月发布A级题防污染，未对其他题库系统检测

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=4)　分页文本　原引保留

> We focus on level-A problems published in 2023 to prevent test set contamination (Magar & Schwartz, 2022).

### J13　指令遵循　·　1

明确要求举相关例，并人工统计不相关例，对该约束有核查，未核格式遵循

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=3)　分页文本　本轮定位

> Recall three relevant and distinct problems.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)　分页文本　本轮定位

> We manually analyzed the performance of our prompting approach, based on a random sample of 50 correctly and 50 incorrectly solved problems from GSM8K + MATH (50%, 50%). 50 correctly solved problems: • (6/50) Generated exemplars are irrelevant • (9/50) Generated exemplars are relevant but contain incorrect solutions • (35/50) Generated exemplars are relevant and correct

### J14　结构化输出与格式约束　·　1

Q/A区分与框出最终答案

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=18)　分页文本　原引保留

> ## Solve the Initial Problem : Say " Let ' s solve the following math problem ." Then formulate your response in the following format : Q : Copy and paste the initial problem here .

### J17　能力变化与指标阈值　·　1

四档强度比较方法排序反转，规模混有训练数据量，未证明涌现

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=9)　分页文本　本轮定位

> Table 4 presents the result of using varying scales and strengths of base LLMs, ranging from text-curie-001 to text-davinci-001 to text-davinci-002 and text-davinci-003 (more parameters and training data). Our prompting method surpasses vanilla 0-shot and 0-shot CoT across all scales. When using smaller-scale LLMs (text-curie-001 and text-davinci-001), few-shot CoT leveraging labeled exemplars exhibits superior performance compared to ours. However, as the LLMs are scaled up to text-davinci-002 and text-davinci-003, our method outperforms few-shot CoT.

### J19　评估可复现性与版本依赖　·　1

0613、访问月份及curie和davinci版本可定位

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_151.pdf#page=5)　分页文本　原引保留

> 5.2 MODELS We experiment with several base LLMs: GPT-3.5-turbo, GPT-4 (OpenAI, 2023; Ouyang et al., 2022) (version 0613, accessed in June–September 2023), and PaLM 2-L (Anil et al., 2023).

