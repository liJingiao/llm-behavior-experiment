# 152　Large Language Models Can Be Easily Distracted by Irrelevant Context

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_152.txt)　·　[历史编码 MD](../../../../../coding/results/article_152_coding.md)

**18 个物理页，31 项有证据，34 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 从简单母题派生含三类干扰的变体并手核可解性，分层计正确与整组全对。
- 交叉对照提示策略、示例有无干扰和指令，比较贪婪与多次采样，拆分通用指令。
- 区分母题步数，按原题表现标准化，在另两算术集及自然段落复核。

**与旧记录对照**　旧MD未计题间难度和题内多策略、构造时等额、基线校正及召回端点。指令表现仍是准确率，未查单次遵循。J16限借用人类算术干扰范式，未与人同测。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5) | 有无额外无关句、指令。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 宏准确率要求同组全对。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5) | 维持解与各解码方案内温度。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=14) | 发现代词指向改变而修订问法。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 长步骤下方法衰减程度不同。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=15) | 错用数字为个例解释未检验中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 把分心转为变体下仍全对的母题比例等。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 两模型和三类二水平因素。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=9) | 微观、整组和自然段落互补。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 人工核刺激，程序执行与语言输出均依同一终答正误。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 母题固有步数互斥分组，未随机派题。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3) | 各母题多版。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 以母题为单位步数在题间，干扰变体和策略在题内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 主题重叠与数字等明确组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=6) | 表3跨步数给各策略总体正确率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=8) | 复杂题分解法相对稳定，另两法下降；非正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=13) | 取样覆盖母题未见区组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=18) | 无示例拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5) | 基准人工作句无自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=13) | 随机抽题与选角色。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=13)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=14) | 按题模板4比4、人名5比5、数值4比4，抽后未必平衡。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5) | 解码类型内统一温度。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=14) | 原题变体最小编辑且配同解，必要时改指代。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=6) | 总体准确率除以母题解出比例，未将母题表现作为协变量或按其分层比较。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 人工验题未说屏蔽条件。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5) | 二十次独立采样投票未测练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=18) | 列完整模板未报跨调用清空。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 同一目标上变动干扰数字相对原题范围并比较。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1) | 各题紧邻问题前插一句未测位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 数字答案无同意方向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 宏微正确率不是等级量表反应。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=18) | 显式忽略提示为干预，未筛研究意图泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=14) | 检查英文表达，排除题面歧义。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 三策略20样本召回96.5至99.7%，仅召回近顶；数个宏正确率接近零。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 两个聚合口径未查同源关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 百分点差和准确率，无方差、检验或区间。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=8) | 单独添加解题指令作对照，排查通用提醒作用。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 人工核干扰句不改变标准解。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=9) | 另以SVAMP及DROP检查迁移。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 分变体微平均和母题全组宏平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 按母题合并未建多层方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=6) | 整组全对仍为描述比例，未按材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5) | 4000题依据成本。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 先筛会做的母题，投票同分随机选。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3) | 避免调测试集无事先注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=16) | 数值输出无候选位置试验。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 程序执行取答案无裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=18) | 无用户观点妥协操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 答案与标准解比较，非同源评审。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=17) | 一例对四例及例子含不含干扰。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=18) | 指令新增策略，例题数与内容也改变，未做等义复测。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=9) | DROP虽用长段未移证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5) | 贪婪0，自一致20次温度0.7。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=15) | 示例冗长重复未分析或纠治生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 角色词汇重叠未查子词切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3) | 回避用原测试集调参，未针对所用衍生题处置训练暴露。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 易题高分非多代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=8) | 提醒忽略后比较准确率，未专查指令执行。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4) | 执行生成的Python程序取数。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5) | 无关数字干扰未测越狱拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1) | 明确接续儿童成人无关信息干扰解题的行为问题，类比模型分心，未直接招人。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 题目步骤变化未涉及规模轨迹。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7) | 投票未检验优化代理偏离目标。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5) | 明确两个davinci版本号。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=18) | 单提示内解题步骤未追踪多轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)　不改变答案增加一句干扰，引入儿童成人解题易受干扰问题及两个GPT模型。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=2)　总述各策略受损，略去无关信息指令、例题改写和自一致性有帮助。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)　随机取1000道训练题，再选至少一种方法会的100道，主题与角色重叠分层。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　人工核验标准解与英文，正交形成58052题。PDF核对数值比1/10至10，微、宏与按原题率标准化公式。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5)　主实验单例示范有无干扰，均匀抽4000题覆盖所有母题，贪婪对20样本。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=6)　表3核PDF，列按步数及总体正确率，两个模型的分解提示相对思维链宏准确率优势反向。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7)　肥皂题错误示范，分解法受难度影响小，20次至少一次答对接近顶端；并列随机选。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=8)　表4分主题、重叠、范围。拆开通用与忽略指令，回测GSM8K和SVAMP。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=9)　一例和四例按步数比较，扩展DROP足球长段，未移动信息位置。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=10)　文献含解题干扰、DROP和程序推理。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=11)　文献含注意不足儿童、工作记忆侵入及数学题改写。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=12)　文献含自一致性、提示与对抗题。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=13)　60题两步，按题各选四个同/异主题模板、各五个名字及随机域内整数。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=14)　Kim代替歧义代词，补述域外数字及各取四个的数量。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=15)　年龄题插入句后，各策略给不同错误，长推理反复代数未作为退化统计。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=16)　银行题三法均误扣母亲租金，76变66。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=17)　无指令模板，苹果例题有无额外桃子，另列零样本。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=18)　有指令模板在例题前加入忽略语句。

## 已采纳的英文证据

### A1　自变量　·　1

有无额外无关句、指令。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)　分页文本　本轮定位

> we keep the base problem description and add to it one irrelevant sentence, while making sure that it does not affect the solution of the problem (Table 1).

### A2　因变量　·　1

宏准确率要求同组全对。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　原引保留

> We define M’s prediction for a class P(b) to be correct if and only if M’s prediction for all problems in this class are correct.

### A3　控制变量　·　1

维持解与各解码方案内温度。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5)　分页文本　原引保留

> et al., 2022). For experiments without self-consistency decoding, we use greedy decoding (i.e., temperature τ = 0); for self-consistency experiments that require multiple samples for a problem, we sample 20 responses with temperature τ = 0.7 following Wang et al. (2022c).

### A4　混淆变量　·　1

发现代词指向改变而修订问法。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=14)　分页文本　本轮定位

> An example that adding irrelevant contexts causes ambiguity: after adding the sentence, it is unclear whether she refers to Kim or Kim’s mother. To ensure that the standard answer is unchanged, we modify the final question to make it clear and faithful to the original problem.

### A5　调节变量　·　1

长步骤下方法衰减程度不同。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7)　分页文本　本轮定位

> We analyze the break-down accuracies for problems with respect to the reasoning steps (Figure 4). While we see a significant drop for C OT and P ROGRAM on problems that require four or more steps in the reasoning process, the performance of LT M is fairly consistent across difficulty.

### A7　操作性定义　·　1

把分心转为变体下仍全对的母题比例等。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　原引保留

> We define M’s prediction for a class P(b) to be correct if and only if M’s prediction for all problems in this class are correct.

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)　分页文本　原引保留

> We use this benchmark to measure the distractibility of cutting-edge prompting techniques for large language models, and find that the model performance is dramatically decreased when irrelevant information is included.

### A8　水平数与类型　·　1

两模型和三类二水平因素。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)　分页文本　原引保留

> We use Codex (code-davinci-002) and GPT-3.5 ( text-davinci-003) in the GPT3 model family to evaluate state-of-the-art prompting techniques on GSM-IC,2 including chain-of-thought

### A9　单一操作化的风险　·　1

微观、整组和自然段落互补。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　本轮定位

> To evaluate the distractibility of M, we consider the following two metrics:

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　本轮定位

> This means that the macro accuracy is the fraction of base problems that can be consistently solved no matter what irrelevant sentence is being added.

### B1　不同实验单位间的条件比较　·　1

母题固有步数互斥分组，未随机派题。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7)　分页文本　本轮定位

> We analyze the break-down accuracies for problems with respect to the reasoning steps (Figure 4). While we see a significant drop for C OT and P ROGRAM on problems that require four or more steps in the reasoning process, the performance of LT M is fairly consistent across difficulty.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)　分页文本　本轮定位

> Each base problem requires two to seven reasoning steps to solve.4 Among the 100 base problems, 60 of them can be solved with two reasoning steps.

### B2　同一实验单位的配对与重复测量　·　1

各母题多版。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)　分页文本　原引保留

> Table 1. An example problem from GSM-IC. An irrelevant sentence (italic and underlined) that does not affect the standard answer is added immediately before the question.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)　分页文本　原引保留

> We then generate the examples of our new dataset by adding to each base problem one sentence containing irrelevant information. We use a template-based method (Figure 1) to generate these sentences, which can be characterized by the following three factors: • Topic of the inserted sentence. We write templates for both in-topic and off-topic sentences. In-topic sentences are closely related to the topic of the original problem, whereas off-topic sentences are about a different topic. • Role name overlap. Most sentence templates contain some role name blanks, which can be filled with names that may or may not overlap with the role names that occur in the problem. For blank fillers that have overlap with original role names, we: (1) randomly pick a role name A from the original problem description and (2) create the blank fillers with template such as A’s father and A’s sister.

### B3　混合设计　·　1

以母题为单位步数在题间，干扰变体和策略在题内。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7)　分页文本　本轮定位

> We analyze the break-down accuracies for problems with respect to the reasoning steps (Figure 4). While we see a significant drop for C OT and P ROGRAM on problems that require four or more steps in the reasoning process, the performance of LT M is fairly consistent across difficulty.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)　分页文本　本轮定位

> Each base problem requires two to seven reasoning steps to solve.4 Among the 100 base problems, 60 of them can be solved with two reasoning steps.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　本轮定位

> Because the above factors are orthogonal, we generate for each base example a set of derived examples with different factor combinations.

### B4　因子设计　·　1

主题重叠与数字等明确组合。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　本轮定位

> Because the above factors are orthogonal, we generate for each base example a set of derived examples with different factor combinations.

### B5　主效应　·　1

表3跨步数给各策略总体正确率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=6)　排版文本　原引保留

> Micro Accuracy Macro Accuracy Method 2 Steps &gt;2 Steps Overall Norm 2 Steps &gt;2 Steps Overall Norm Prompting Exemplar w/o Irrelevant Context, code-davinci-002 C OT 73.5 70.8 72.4 76.2 8.3 2.5 6.0 6.3 C OT + I NST. 79.0 76.0 77.8 81.8 20.0 7.0 15.0 15.8 0-C OT 29.0 29.1 29.0 65.9 1.7 0.0 1.0 2.3

### B6　交互作用　·　1

复杂题分解法相对稳定，另两法下降；非正式交互检验。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7)　分页文本　本轮定位

> We analyze the break-down accuracies for problems with respect to the reasoning steps (Figure 4). While we see a significant drop for C OT and P ROGRAM on problems that require four or more steps in the reasoning process, the performance of LT M is fairly consistent across difficulty.

### C1　随机化　·　1

随机抽题与选角色。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)　分页文本　原引保留

> We randomly choose 1,000 problems from the GSM8K training set as a development set.

### C2　平衡　·　1

按题模板4比4、人名5比5、数值4比4，抽后未必平衡。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=13)　分页文本　本轮定位

> We write four in-topic and choose four off-topic distractor sentence templates for each problem.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=13)　分页文本　本轮定位

> We write five names that have overlap with the original character, and five names that do not have overlap for each problem.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=14)　分页文本　本轮定位

> We write four in-range numbers and four out-of-range numbers for each problem.

### C3　恒定　·　1

解码类型内统一温度。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5)　分页文本　原引保留

> et al., 2022). For experiments without self-consistency decoding, we use greedy decoding (i.e., temperature τ = 0); for self-consistency experiments that require multiple samples for a problem, we sample 20 responses with temperature τ = 0.7 following Wang et al. (2022c).

### C4　匹配　·　1

原题变体最小编辑且配同解，必要时改指代。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)　分页文本　本轮定位

> we keep the base problem description and add to it one irrelevant sentence, while making sure that it does not affect the solution of the problem (Table 1).

### D5　背景取值范围对判断的影响　·　1

同一目标上变动干扰数字相对原题范围并比较。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7)　分页文本　原引保留

> with respect to the considered factors (§3.1) of the irrelevant sentences (Table 4). For both models, we find that (1) in-topic sentences with (2) role name overlap and (3) in-range numbers are generally more challenging, which is examplified by Figure 3. For LT M, the latter two factors do not have a large effect on the micro accuracy. The difference is more significant for the macro accuracy and, as an anomaly, using distractors with in-range numbers turns out to be less challenging than out-of-range numbers when using irrelevant context in the exemplar. Again, with code-davinci-002, LT M outperforms C OT and P RO GRAM on all investigated sub-categories. On the other hand,

### E5　提示编制与评分线索的影响　·　1

检查英文表达，排除题面歧义。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　原引保留

> We manually verify that (1) all the generated sentences are acceptable in English and that (2) adding them does not affect the standard solution of the base problem. Because the above factors are orthogonal, we generate for each base

### E6　天花板与地板效应　·　1

三策略20样本召回96.5至99.7%，仅召回近顶；数个宏正确率接近零。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=7)　分页文本　本轮定位

> Furthermore, the correct answer for 99.7% of the problems is in the 20 sampled answers for both C OT and LT M. Even for 0-C OT, the recall of correct solutions within 20 samples is 96.5%.

### F2　内部效度　·　1

单独添加解题指令作对照，排查通用提醒作用。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=8)　分页文本　本轮定位

> Note that adding the instruction “Solve grade school math problems.” alone does not significantly improve the performance, and it is the instruction “Feel free to ignore irrelevant information given in the questions.” that makes the difference.

### F3　构念效度　·　1

人工核干扰句不改变标准解。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　原引保留

> We manually verify that (1) all the generated sentences are acceptable in English and that (2) adding them does not affect the standard solution of the base problem.

### F4　外部效度　·　1

另以SVAMP及DROP检查迁移。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=8)　分页文本　原引保留

> On the original GSM8K development set (Cobbe et al., 2021; Zhou et al., 2022), we do not observe a drop in accuracy when using exemplars with irrelevant information, adding natural language instructions, or both (Table 5). The same holds for SVAMP (Patel et al., 2021), an arithmetic reasoning benchmark constructed by applying different types of variations to math problems from existing clean datasets, e.g., changing sentence structures, asking different questions with the same information, etc. This is impressive because the results on GSM-IC show that prompt exemplars with irrelevant information and instructed prompting

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=9)　分页文本　原引保留

> prompt less robust as it leads to some overfitting. 5.5. Extension to DROP In addition to GSM-IC, we extend our evaluation to the DROP dataset (Dua et al., 2019), where the task is to answer a question according to a long passage that naturally contains irrelevant context. We show an example about football games in Table 8. We use the C OT and LT M prompts in (Zhou et al., 2022) as the baselines, and we evaluate the prompt variants with the

### G1　分析单位　·　1

分变体微平均和母题全组宏平均。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　本轮定位

> This means that the macro accuracy is the fraction of base problems that can be consistently solved no matter what irrelevant sentence is being added.

### G5　研究者自由度　·　1

先筛会做的母题，投票同分随机选。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=3)　分页文本　原引保留

> we then choose 100 problems from this development set that can be correctly solved by at least one of the prompting techniques mentioned in this paper;3 that is, our base dataset is an “easy” subset of GSM8K (Table 2). Each base problem requires two to seven reasoning steps to solve.4 Among the 100 base problems, 60 of them can be solved with two reasoning steps. The full dataset statistics can be found in

### J5　少样本示例选择与排列　·　1

一例对四例及例子含不含干扰。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=8)　分页文本　本轮定位

> We compare our 1-exemplar C OT prompt (Figure 2) to a 4-exemplar prompt (Appendix D of Zhou et al., 2022),

### J8　解码采样与随机波动　·　1

贪婪0，自一致20次温度0.7。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5)　分页文本　原引保留

> τ = 0); for self-consistency experiments that require multiple samples for a problem, we sample 20 responses with temperature τ = 0.7 following Wang et al.

### J14　结构化输出与格式约束　·　1

执行生成的Python程序取数。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　原引保留

> code (Chowdhery et al., 2022; Gao et al., 2022; Chen et al., 2022), we include a Python program as the problem solution in the prompt, and execute the generated Python code using an external Python interpreter to obtain the final answer.

### J16　模型作为被试的范式定位　·　1

明确接续儿童成人无关信息干扰解题的行为问题，类比模型分心，未直接招人。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=1)　分页文本　本轮定位

> Studies in psychology have shown that irrelevant information may significantly decrease some children and even adults problem-solving accuracy (Hoyer et al., 1979; Pasolunghi et al., 1999; Marzocchi et al., 2002, inter alia). In this work, we study the distractibility of large language models for various prompting techniques; i.e., how is large language model prompting affected by irrelevant context, and what strategies can be used to improve performance?

### J19　评估可复现性与版本依赖　·　1

明确两个davinci版本号。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=5)　分页文本　本轮定位

> Unless otherwise specified, we mainly use code-davinci-002 in our experiments, and we also evaluate text-davinci-003 which is a model trained with RLHF to better follow instructions (Ouyang et al., 2022).


## 未采纳的线索及排除依据

### C5　纳入为变量　·　0

总体准确率除以母题解出比例，未将母题表现作为协变量或按其分层比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=4)　分页文本　本轮定位

> Normalized accuracy measures how a method is affected by the distractors, considering its accuracy on base problems.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_152.pdf#page=6)　分页文本　本轮定位

> Norm is the overall accuracy normalized by the fraction of solved base problems (Table 2), which is a measure for robustness w.r.t. irrelevant information.

