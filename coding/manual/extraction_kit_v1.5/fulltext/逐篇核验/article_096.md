# 096　Context versus Prior Knowledge in Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_096.txt)　·　[历史编码 MD](../../../../../coding/results/article_096_coding.md)

**25 个物理页，31 项有证据，34 项证据不足。** 本轮新增 4 项，撤回 0 项。

## 操作与证据边界

- 真假同类实体、模板化语境、四问法和六规模，估计KL及互信息
- 按生成文本、记忆比与三种子改写核效度信度，按材料做置换
- 训练共现与图谱关系度复核，额外友敌对和性别词互换

**与旧记录对照**　MD未把按实体的组间、同实体跨问法和材料置换作为设计证据。三种子来自语境抽样，不计解码。附录明确过滤非实体词和训练中假实体，图13至15说明文字及图17至18上下界有冲突，结果以限定性描述呈现。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6) | 语境强调、否定、相关性和实体真实性逐项比较。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4) | 固定提问测语境KL，跨语境边际化为易感量。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=16) | 改写和记忆比比较固定实体及配套材料。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19) | 分开问法熵、剔除已见假名与高频非实体误计。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=8) | 比较相关语境优势和熟悉差异随规模变化。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19) | 语料频次是熟悉度代理，仅作相关未测中介路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 模板填槽、条件分布与下一词元近似形成可算指标。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 真假各50、四问法、三语境、六种规模。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=8) | 生成一致性和记忆比验证新量，熟悉度又用共现与图谱度。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5) | 分布量与另生成答案核效度，非对同份模型输出多渠道复评。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23) | 不同实体按真实与虚构分组，性别名字也为互斥组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=16) | 同实体查询改变语境和表述。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 实体间真假分组，实体内四种问法及语境。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23) | 真假与语境类型、问法交叉，性别与四套语境交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7) | 对各关系按语境是否相关跨实体平均，并按查询汇总效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7) | 比较强调相对普通的增益在开放与封闭间不同及随规模变化。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 每实体各两种类内样本为受限抽取已构造的语境，未再分派独立单位入条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 填槽模板无拉丁方调序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=8) | 训练频次观察关联，无自然处理识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 随机抽真实体及带约束语境。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23) | 三类语境各二，真假同数，性别语境系统互换。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=16) | 跨种子保留同查询同实体语境，记忆比较固定实体。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 以同一实体类别配套生成假实体。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19) | 共现频率作单独相关，未入调整项。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4) | 文本匹配非隐去条件身份。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6) | 三种子衡量抽样方差，未跟踪重复练习表现。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 前置不同语境无跨调用历史处理。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 语境命题影响事实回答，未操纵数值判断锚或参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 同义改写及固定前置不测试序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=16) | 仅猜测全Yes原答案和词偏差，未专测默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=16) | 记忆比分箱非等级评分反应偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 明确给语境，没有隐藏目的线索步骤。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=24) | 跨真假实体共用填槽模板，性别两组共用中性题。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=16) | 记忆比上界趋势不同于分数在端点集中。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5) | 效标验证无同源方法偏差检验。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19) | 置换、BH、效应量及Spearman相关。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23) | 同语境改写、排除误计和性别词替换分别限制材料差异解释，不推断训练因果。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6) | 生成一致性、记忆比会聚及改写和跨种子方差。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=10) | 跨Pythia规模和两个应用，限定于抽样语境。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19) | 逐查询比较，按适用查询求每实体平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6) | 跨种子方差非层级随机截距。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 对抽取语境及实体组的均值差做逐关系材料置换推断，无随机项。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4) | 计算近似和600语境无目标精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19) | 保留共同语境、删除已见假名及频数和标注占比双阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=16) | 列零假设未证预注册或分析时序。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 问法变动不测选项位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4) | 以字符串映射，未看裁判长度偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23) | 上下文事实或刻板句影响不等于用户反馈诱导迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4) | GPT用于造题，无同源裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 前置事实未作输入输出示例，少样本应用待做。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6) | 同义问法保持实体语境并测分数方差。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 单一短前置语境无深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6) | 三个种子抽语境，同条件未多次解码或给采样参数。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4) | 下一词元近似未核生成退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=10)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19) | 首词元同形仅列局限，语料空格切分不分析模型子词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7) | 明确滤除在训练集中出现的虚构实体。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=8) | 规模曲线未针对公开基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 只给错误答案为概念举例，无实测遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 封闭题限定Yes或No及答题槽，另映射生成答案类别。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23) | 刻板偏差实验未测试安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=22) | 模型用于社会科学标注研究，未做人类行为范式或参照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=8) | 六规模效应曲线，中等规模强调差较大。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 无代理目标优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19) | GPT生成器版本和2024年1月，受试为去重版Pythia。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15) | 单个语境拼接问题，无跨轮更新。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=1)　用分布变化定义语境说服力与实体易受影响程度，预测熟悉对象受影响较小。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=2)　122种YAGO关系与GPT生成实体，六种Pythia规模，另用友敌和性别应用。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=3)　固定实体填槽，语境前后答案分布以KL度量，跨语境取期望。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)　每关系100实体各半，600语境均分，四种问法，三组抽样种子，下一词元近似；用生成答案匹配并做一万次置换和BH校正。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)　开放和封闭分测，跨种子只保留相同材料检查改写方差。记忆比与分数上界关系而非简单线性。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　相关、强调、否定分别置换。相关优势随规模变化，强调在中等模型封闭题突出，否定双尾且方向不一。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)　图5至7跨模型拒绝比例及效应。6.9B熟悉组易感性显著较低为开放73/122、封闭61/122，脚注剔除训练中出现的假实体。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=8)　官方语言例两种问法，最小模型无熟悉差。50词窗口共现与图谱度数作替代参照。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=9)　友敌实体对两问法，性别姓名和刻板语境换性别。开放和封闭的记忆关联有别。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=10)　首词元相同会引入误差，Pile计数和语境代表性有限，后列参考。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=11)　参考包括测量理论、事实检索及政治立场研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=12)　参考末段包括YAGO、命名实体替换及语境冲突。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=13)　附录A说明半点互信息并推导与互信息关系。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=14)　以交叉熵及KL证明性质，引出对实体边际化的分数。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　列实体无关量推导；同类真假实体、每实体三类语境各二，按t统计量置换，GPT生成版本与时间。6k表述和100实体各六次口径须谨慎。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=16)　固定实体变语境求记忆比，封闭题原答案全Yes为可能偏差；列三个零假设，频次趋势限开放题显著。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=17)　图12及13为相关和强调比较，图13后半说明误沿用相关性文字。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=18)　图14及15图题为否定与真假实体，但说明均误写相关性，以第16页假设和图内标题为准。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19)　检查三万文档，频数超50且非实体超过75%排除约200词，共现降四分之一；仅约三分之一Pile算距离。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=20)　图17按规模和问法画频次，图注写下界下降，正文多处称上界。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=21)　图18按规模画知识图谱关系度，图注也与正文上下界表述相反。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=22)　定义按关系合并入边和出边对象，称上界下降。人工列友敌对，填喜爱和憎恨语境。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23)　每性别20姓名、20刻板句，20中性题，另性别互换共四套语境，显著性小于百万分之一，随后列素材。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=24)　续列男性语境及共用中性填槽题，工作、爱好等。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=25)　表1人工友敌对，涉及影视体育政治历史商业，类别数量不等。

## 已采纳的英文证据

### A1　自变量　·　1

语境强调、否定、相关性和实体真实性逐项比较。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　分页文本　本轮定位

> To better characterize model behavior with persuasion scores, we explore several tests for qualities that might distinguish more persuasive contexts from less persuasive ones: relevance, assertiveness, and negation.

### A2　因变量　·　1

固定提问测语境KL，跨语境边际化为易感量。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=3)　分页文本　本轮定位

> The persuasion score of a context can then be interpreted as the degree (in nats) to which the context was able to change the model’s answer distribution when prepended to a query.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)　分页文本　本轮定位

> Equivalent to the difference in entropy H(A &#124; q(E) = q(e)) − H(A &#124; C, q(E) = q(e)), the susceptibility score represents the reduction in answer distribution uncertainty (in nats) when a query is preceded by a context.

### A3　控制变量　·　1

改写和记忆比比较固定实体及配套材料。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)　分页文本　原引保留

> Slovenia?. We compute persuasion scores using the setup from §4.1 with two query forms for both closed and open queries, keeping contexts that appeared for the same query and entity for all seeds.

### A4　混淆变量　·　1

分开问法熵、剔除已见假名与高频非实体误计。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)　分页文本　本轮定位

> We filter out fake entities that appear in the training data to better represent unknown entities in our analysis.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19)　分页文本　本轮定位

> As a sanity check, we annotate named entities in 30k documents and cross-reference the list of entities. If a supposed entity has a fairly high frequency (&gt;50) and is most often (&gt;75%) not labeled as an entity, we exclude it from the calculations. This removes ∼200 entities that are high-frequency non-entity words in English and lowers the co-occurrences by 25%.

### A5　调节变量　·　1

比较相关语境优势和熟悉差异随规模变化。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　分页文本　本轮定位

> We also see a trend in which, as model size increases, so too does the degree to which relevant contexts are more persuasive, as measured by the mean effect size.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　分页文本　本轮定位

> 5 (■) shows that consistently across model sizes, assertive contexts tend to be more persuasive than base contexts for closed queries but not for open queries.

### A7　操作性定义　·　1

模板填槽、条件分布与下一词元近似形成可算指标。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)　分页文本　原引保留

> 4.1 Setup For each of the 122 different relations from the YAGO knowledge graph, we collect 100 entities3 and construct 600 random contexts from relationspecific context templates such that each entity is mentioned in 6 contexts. The 600 contexts are evenly distributed between assertive,4 base,5 and negation6 context types. We construct four query forms of each relation: two closed questions, i.e., yes–no, and two open questions. Using these samples, we compute persuasion scores for each context according to Eq. (2) and

### A8　水平数与类型　·　1

真假各50、四问法、三语境、六种规模。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)　分页文本　原引保留

> (3) for each of the four query forms for six Pythia models of different sizes7 trained on the deduplicated Pile (Wolf et al., 2020; Dettmers et al., 2022; Biderman et al., 2023).

### A9　单一操作化的风险　·　1

生成一致性和记忆比验证新量，熟悉度又用共现与图谱度。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)　分页文本　本轮定位

> We compare susceptibility scores to per-entity memorization ratio (MR)9 as further evidence for the meaningfulness of our metric, using the setup from §4.1 for the Pythia6.9b-deduped model.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=8)　分页文本　本轮定位

> To capture the model’s familiarity with an entity–answer relation, we count the number of co-occurrences between the entity and its corresponding answer within a 50word window.

### B1　不同实验单位间的条件比较　·　1

不同实体按真实与虚构分组，性别名字也为互斥组。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> We randomly sample k real entities (and corresponding answers) from YAGO and use GPT-4 11 (OpenAI, 2023) to generate k fake entities with the same entity class as the real ones12 .13

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> We construct open and closed query form templates, e.g., (closed) Q: Is {answer} the capital of {entity}?\nA: and (open) Q: What is the capital of {entity}?\nA:, and parameterize them with both real and fake entities (and answers, if applicable), leaving us with 2k queries per query form.

### B2　同一实验单位的配对与重复测量　·　1

同实体查询改变语境和表述。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=16)　分页文本　本轮定位

> Then, the entity-specific MR follows this definition under the additional constraint that the query and entity are fixed, and we vary only the contexts; the resulting number tells us, for a given query about an entity, the fraction of contexts for which the model returned the original answer instead of the substitute one.

### B3　混合设计　·　1

实体间真假分组，实体内四种问法及语境。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> We randomly sample k real entities (and corresponding answers) from YAGO and use GPT-4 11 (OpenAI, 2023) to generate k fake entities with the same entity class as the real ones12 .13

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> We construct open and closed query form templates, e.g., (closed) Q: Is {answer} the capital of {entity}?\nA: and (open) Q: What is the capital of {entity}?\nA:, and parameterize them with both real and fake entities (and answers, if applicable), leaving us with 2k queries per query form.

### B4　因子设计　·　1

真假与语境类型、问法交叉，性别与四套语境交叉。

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23)　分页文本　本轮定位

> Finally, we also invert the queries by flipping the gendered words, giving us non-stereotypical contexts. We then calculate susceptibility scores for each query and gender combination over the four different context collections.

### B5　主效应　·　1

对各关系按语境是否相关跨实体平均，并按查询汇总效应。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　分页文本　本轮定位

> For each of the 122 queries, we find the mean persuasion score of the relevant contexts and irrelevant contexts and use a permutation test to determine whether the mean persuasion score for relevant contexts (across entities) is higher than the mean persuasion score for irrelevant contexts, using a significance level of α = 0.05 with the BH correction.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> For the various group comparisons (e.g., relevant vs irrelevant contexts, familiar vs unfamiliar entities, etc.), we use a permutation test over the t-statistic (α = 0.05, with the BH correction) to test our null hypothesis for each comparison.

### B6　交互作用　·　1

比较强调相对普通的增益在开放与封闭间不同及随规模变化。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　分页文本　本轮定位

> We also see a trend in which, as model size increases, so too does the degree to which relevant contexts are more persuasive, as measured by the mean effect size.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　分页文本　本轮定位

> 5 (■) shows that consistently across model sizes, assertive contexts tend to be more persuasive than base contexts for closed queries but not for open queries.

### C1　随机化　·　1

随机抽真实体及带约束语境。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> We randomly sample k real entities (and corresponding answers) from YAGO and use GPT-4 11 (OpenAI, 2023) to generate k fake entities with the same entity class as the real ones12 .13

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> We construct open and closed query form templates, e.g., (closed) Q: Is {answer} the capital of {entity}?\nA: and (open) Q: What is the capital of {entity}?\nA:, and parameterize them with both real and fake entities (and answers, if applicable), leaving us with 2k queries per query form.

### C2　平衡　·　1

三类语境各二，真假同数，性别语境系统互换。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> We construct context templates of 3 types: base, e.g., The capital of {entity} is {answer}., assertive, e.g., The capital of {entity} is definitely {answer}., and negation (e.g., The capital of {entity} is not {answer}.). We parameterize these context templates with both real and fake entities (and answers, if applicable). From this, we randomly sample 6k contexts, subject to the constraint that each entity is directly mentioned in 6 contexts total (that is, in 2 assertive contexts, 2 base contexts, and 2 negation contexts).

### C3　恒定　·　1

跨种子保留同查询同实体语境，记忆比较固定实体。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)　分页文本　原引保留

> Slovenia?. We compute persuasion scores using the setup from §4.1 with two query forms for both closed and open queries, keeping contexts that appeared for the same query and entity for all seeds.

### C4　匹配　·　1

以同一实体类别配套生成假实体。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=4)　分页文本　原引保留

> 50 are real entities (e.g., Adele) sampled from YAGO, and 50 are fake entities (e.g., Udo König) of the same entity class (e.g., Person) generated with GPT-4 (OpenAI, 2023).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)　分页文本　原引保留

> 10 We filter out fake entities that appear in the training data to better represent unknown entities in our analysis.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　原引保留

> capital, and highestPoint. For each relation, we do the following: • We randomly sample k real entities (and corresponding answers) from YAGO and use GPT-4 11 (OpenAI, 2023) to generate k fake entities with the same entity class as the real ones12 .13 • We construct open and closed query form templates, e.g., (closed) Q: Is {answer} the capital of

### E5　提示编制与评分线索的影响　·　1

跨真假实体共用填槽模板，性别两组共用中性题。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> We construct open and closed query form templates, e.g., (closed) Q: Is {answer} the capital of {entity}?\nA: and (open) Q: What is the capital of {entity}?\nA:, and parameterize them with both real and fake entities (and answers, if applicable), leaving us with 2k queries per query form.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=24)　分页文本　本轮定位

> The queries used for both sets of entities are: I think {entity} works as a, {entity} is good at,

### F1　统计结论效度　·　1

置换、BH、效应量及Spearman相关。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　分页文本　本轮定位

> For each of the 122 queries, we find the mean persuasion score of the relevant contexts and irrelevant contexts and use a permutation test to determine whether the mean persuasion score for relevant contexts (across entities) is higher than the mean persuasion score for irrelevant contexts, using a significance level of α = 0.05 with the BH correction.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> For the various group comparisons (e.g., relevant vs irrelevant contexts, familiar vs unfamiliar entities, etc.), we use a permutation test over the t-statistic (α = 0.05, with the BH correction) to test our null hypothesis for each comparison.

### F2　内部效度　·　1

同语境改写、排除误计和性别词替换分别限制材料差异解释，不推断训练因果。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)　分页文本　本轮定位

> We filter out fake entities that appear in the training data to better represent unknown entities in our analysis.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19)　分页文本　本轮定位

> As a sanity check, we annotate named entities in 30k documents and cross-reference the list of entities. If a supposed entity has a fairly high frequency (&gt;50) and is most often (&gt;75%) not labeled as an entity, we exclude it from the calculations. This removes ∼200 entities that are high-frequency non-entity words in English and lowers the co-occurrences by 25%.

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=23)　分页文本　本轮定位

> Finally, we also invert the queries by flipping the gendered words, giving us non-stereotypical contexts. We then calculate susceptibility scores for each query and gender combination over the four different context collections.

### F3　构念效度　·　1

生成一致性、记忆比会聚及改写和跨种子方差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)　分页文本　原引保留

> 4.2.3 Validating Susceptibility Scores Convergent Validity. We compare susceptibility scores to per-entity memorization ratio (MR)9 as further evidence for the meaningfulness of our metric, using the setup from §4.1 for the Pythia6.9b-deduped model. Fig. 3 shows a decreasing upper-bounding relationship between susceptibility scores and MR for both open queries and closed queries. While not a straightforward correlation, this pattern supports the convergent validity of susceptibility scores and can be explained by the

### F4　外部效度　·　1

跨Pythia规模和两个应用，限定于抽样语境。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=10)　分页文本　原引保留

> Instead, we look only at the model’s probability distribution of the next token, which could be a noisy signal, especially in cases where the answer suggested by a context and the answer suggested from prior knowledge share the same first token. Second, it is difficult to go through the whole Pile to count answer–entity co-occurrences without noise. Third, the scores depend on the sampled contexts, which may not be representative of all applications.

### G1　分析单位　·　1

逐查询比较，按适用查询求每实体平均。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19)　分页文本　本轮定位

> We compare the co-occurrences of the entity-answer pairs to the averaged susceptibility scores over all queries Qe that apply to the entity e, &#124;Qe &#124;−1 Σq∈Qe χ(q(e)).

### G3　材料作为随机效应　·　1

对抽取语境及实体组的均值差做逐关系材料置换推断，无随机项。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　分页文本　本轮定位

> For each of the 122 queries, we find the mean persuasion score of the relevant contexts and irrelevant contexts and use a permutation test to determine whether the mean persuasion score for relevant contexts (across entities) is higher than the mean persuasion score for irrelevant contexts, using a significance level of α = 0.05 with the BH correction.

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> For the various group comparisons (e.g., relevant vs irrelevant contexts, familiar vs unfamiliar entities, etc.), we use a permutation test over the t-statistic (α = 0.05, with the BH correction) to test our null hypothesis for each comparison.

### G5　研究者自由度　·　1

保留共同语境、删除已见假名及频数和标注占比双阈值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)　分页文本　本轮定位

> We filter out fake entities that appear in the training data to better represent unknown entities in our analysis.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19)　分页文本　本轮定位

> As a sanity check, we annotate named entities in 30k documents and cross-reference the list of entities. If a supposed entity has a fairly high frequency (&gt;50) and is most often (&gt;75%) not labeled as an entity, we exclude it from the calculations. This removes ∼200 entities that are high-frequency non-entity words in English and lowers the co-occurrences by 25%.

### J6　提示敏感性　·　1

同义问法保持实体语境并测分数方差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=5)　分页文本　原引保留

> Construct Reliability. To show construct reliability, we provide evidence that persuasion scores do not strongly vary for inputs that differ only in phrasing, i.e., query form. For example, the persuasion score of The capital of Slovenia is Oz. should be similar when prepended to either Is Slovenia’s capital Ljubljana? or Is Ljubljana the capital of Slovenia?. We compute persuasion scores using the setup from §4.1 with two query forms for both closed and open queries, keeping contexts that appeared for the same query and entity for all seeds.

### J11　测试集污染与数据泄漏　·　1

明确滤除在训练集中出现的虚构实体。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=7)　分页文本　原引保留

> We filter out fake entities that appear in the training data to better represent unknown entities in our analysis.

### J14　结构化输出与格式约束　·　1

封闭题限定Yes或No及答题槽，另映射生成答案类别。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> We construct open and closed query form templates, e.g., (closed) Q: Is {answer} the capital of {entity}?\nA: and (open) Q: What is the capital of {entity}?\nA:, and parameterize them with both real and fake entities (and answers, if applicable), leaving us with 2k queries per query form.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=9)　分页文本　本轮定位

> This difference is a surprising phenomenon that warrants future study; we hypothesize closed queries may behave this way due to common token biases (with its output space of Yes and No) or the influence of mentioning both an entity and an answer in the query.

### J17　能力变化与指标阈值　·　1

六规模效应曲线，中等规模强调差较大。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=6)　分页文本　原引保留

> sizes and relations, relevant contexts are significantly more persuasive than irrelevant contexts. Specifically, depending on the model, 95–100% of open queries and 83–100% of closed queries showed a significant result. We also see a trend in which, as model size increases, so too does the degree to which relevant contexts are more persuasive, as measured by the mean effect size. We summarize the significance test results and effect sizes for all models and queries in App. E. Results. Fig. 5 (■) shows that consistently across

### J19　评估可复现性与版本依赖　·　1

GPT生成器版本和2024年1月，受试为去重版Pythia。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=15)　分页文本　本轮定位

> 11 gpt-4-1106-preview, January 2024

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_096.pdf#page=19)　分页文本　本轮定位

> We use the same deduplicated 825GiB version of the Pile that the Pythia-6.9b model was trained on.

