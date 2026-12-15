# 106　Temperature-scaling surprisal estimates improve fit to human reading times – but does it do so for the “right reasons”?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_106.txt)　·　[历史编码 MD](../../../../../coding/results/article_106_coding.md)

**22 个物理页，30 项有证据，35 项证据不足。** 本轮新增 8 项，撤回 0 项。

## 操作与证据边界

- 对四GPT2和三英语语料按多个T计算词惊奇度及校准
- 混合模型控制词长、频率、前词和材料被试差异，比较增量似然及残差
- 分实体词性、词元数、概率方向核查收益，去协变量、去交互和随机斜率敏感度核验

**与旧记录对照**　旧MD以无人类新实验排除设计及分词项。按同词重算及不同词组补入混合结构、材料位置和前词控制、人类RT参照。语料手调最优温度，未做独立人类分布验证。表9有未收敛，表8不等于最优与原温度之差测试。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 操纵缩放温度比较四种规格 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6) | 阅读时间、校准差、增量对数似然及均方误差变化 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16) | 控制当前及前词长频、人的差异和版面 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16) | 实查子词划分及预测量相关替代解释 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8) | 升温改善随词本来惊奇度与切分而变 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=20) | 对子集及加权贡献作比较，无路径分解 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 负对数条件概率预估加工难度，增量拟合量化 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 四规格与1至10分段步长 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=13) | 自定步速、眼动两种，似然及残差互核 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5) | 不同语料测不同词，未以两独立渠道复评同组模型输出 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=17) | 单与多词元为互斥词项组，限材料属性分组 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=18) | 在同一词观测上对照缩放前后 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=18) | 词间切分组与组内同词前后计算交叉 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5) | 三库四规格各扫温度 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=13) | 表3各规格按全部词类汇总温度收益，附录直接比较平均列 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8) | 温度差随词属性而异，升温后规模差缩小，属差异比较 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 按词性分层统计，无层内处理分派 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 温度网格无拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5) | 既有语料预测无准实验识别 |
| [C1 随机化](../逐组件提取/C1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=18) | 随机猜测线和示意概率分布不属抽题或随机分配 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 等距箱非等量样本，词类及顺序无平衡分配 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 两校准指标保持15箱 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8) | 按词类切分未匹配长度频率相同的不同词 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16) | 把频率、长度、前词和版面位置作为回归调整 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 现成语料分析无条件遮蔽 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 重复计算词概率不跟踪练习反馈 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16) | 对照前一及前二词惊奇度以调整连续阅读残留，仅模型控制 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 变换模型概率分布未操纵读者参照范围 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 剔除行首尾、篇首尾，Dundee控制屏行段位置 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 读时指标无默认赞同 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 时间无中点反应量表 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 已有阅读记录无实验目的线索筛查 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 删除标点数字为词观测预处理，未规范提示或裁判 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=18) | 时长剔除和连续惊奇度分布未显示分数端点堆积 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16) | 相关矩阵查预测量共线，未查共同方法来源 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=17) | 三库小模型目标相对基线检验 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16) | 去基线预测量和交互、核查相关，排查拟合增益来源 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=13)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16) | 实证比较似然增益与残差改善是否吻合，限两测度会聚 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5) | 三英语语料两范式复核 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6) | 逐点似然差、词元校准和词组残差区分 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=17) | 文章人截距及另试人的随机斜率，后者部分未收敛 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16) | 文章材料随机截距，无词项随机截距 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 子集门槛为筛选，未按精度规划 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=22) | 去异常读时及理解题低分，标稀疏格与未收敛 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=9) | 称复现观察为确认性，未交代事前设定与探索区分 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 无候选位置实验 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 词长控制不涉及裁判长答偏好 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 无用户立场 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 无裁判或自评 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 自然语境无作答示范 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 调整概率而未检验同义提示 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14) | 预测时前词和版面位置未操纵长输入检索深度 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5) | 温度只缩放现成logit，未解码或重复采样 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 下一词评估无生成退化 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=17) | 直接比较单多子词缩放前后概率校准和收益 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=9) | 未核对GPT2训练与公开阅读语料 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5) | 对数似然变化非公开基准趋满 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 词概率估计未测遵循指令 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 无答案格式 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 普通语料无安全拒答 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=1)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 模型预测与人类自定步速及眼动实测对照，模型未直接输出读时 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=20) | 四规格校准与拟合趋势及温度缩小规模差，无突变断点 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=9) | 校准与读时拟合不一致，未优化代理奖励 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6) | 列出四款预训练GPT2规格和NER仓库，未锁提交 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4) | 语篇上下文无对话状态 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=1)　问模型校准和类人阅读时间预测是否一致，温度缩放有益可能由多子词驱动。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=2)　三语料乘四模型12设置，说明RT与负对数概率，Maze仅背景。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=3)　分ECE、全类别CECE及代理人类分布的KL。调整logit温度而非解码采样。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　Dundee首遍注视及另两自定步速语料。四GPT2规格，多子词求和，混合模型逐点对数似然差，15箱。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)　1到10温度扫描。T=1小模型较好，升温后差缩小。拟合提高而校准误差增大。Dundee最优有3.25，不能均写2至3内。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)　残差均方差值分20箱及1%门槛。BERT标实体，NLTK标词性，表3按组及平均报告。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=7)　概率增减分别比较，实体方向随语料。多子词乘概率后可能与整词温度效应方向不同。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8)　图4对照全部与单、多词元子集。讨论词表及多次注视解释，全词表重训未做。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=9)　人工调温、非线性和其他眼动指标列局限，广义加性模型尚未实施。文献起始。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=10)　书目含校准、词元划分及阅读语料来源。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=11)　书目含Rényi、Shannon与跨语言研究，未实测11种语言。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=12)　附录A推导熵与温度缩放惊奇度单调性、极限等价及差异界，非新增实验。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=13)　图5实测三语料平均熵和惊奇度相近，附录B比较似然增量和残差改善方向。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)　按语料排除行首尾、标点、异常时长等。回归含词频乘长度、前词、文章和人截距，Dundee再控屏行段。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=15)　图6每库高频实体15个分概率和误差方向，表6是概率分箱范围。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16)　仅惊奇度仍有效，另去交互或加人随机斜率，核查相关矩阵。比较单多词元校准。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=17)　表8检验最优温度目标相对基线，非T等于1对最优直接显著性。表9随机斜率两库未收敛。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=18)　图8分词元数看缩放前后惊奇度分布，标随机猜测线并非随机分派。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=19)　图9与10给Dundee及Natural Stories两温度的预测量相关矩阵。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=20)　Brown矩阵。表10只缩放多词元，Brown的xl增幅5.49并非单调。按类别占比加权实体和切分改善。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=21)　表11三语料四尺寸中多词元组加权改善均大于实体组。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=22)　表12至13再分二三词元和概率方向，标不足1%和约0.1%子集，不据极端值推断。

## 已采纳的英文证据

### A1　自变量　·　1

操纵缩放温度比较四种规格

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　原引保留

> GPT-2 (Radford et al., 2019) surprisals were found to predict human RTs the best. Therefore, we take four variants of pretrained GPT-2 (small, medium, large, xl) as our language models in all experiments. Following prior work, we obtain the surprisal for words composed of more than one subword by summing up the surprisal estimates of the subwords.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)　分页文本　原引保留

> model size and predictive power: At T = 1, GPT-2 small exhibits the best predictive performance, and as the model size increases, ∆llh declines, which is consistent with previous studies (Shain et al., 2022; Oh et al., 2022; Oh and Schuler, 2023b). Secondly, scaling the surprisal with T &gt; 1 can significantly improve the predictive power across all corpora and LLMs. With optimal T ∗ , on Dundee, Natural Stories, and Brown, the ∆llh improvement is 23-43%, 60-89%, and 14-24%, respectively. We

### A2　因变量　·　1

阅读时间、校准差、增量对数似然及均方误差变化

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　本轮定位

> We measure the predictive power of surprisal estimates from different language models, which is denoted as the log-likelihood difference per data point between a linear mixed-effects (LME) regression model using lme4 package (Bates et al., 2015) with a predictor of surprisal estimates (target model) and a model without surprisal (base model), following Goodkind and Bicknell (2018); Wilcox et al. (2020).

### A3　控制变量　·　1

控制当前及前词长频、人的差异和版面

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)　分页文本　本轮定位

> On Dundee corpus, both models also include features of [screenN, lineN, segmentN].

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16)　分页文本　本轮定位

> rt ∼ surprisal + surprisal_prev_1 + surprisal_prev_2 + freq + length + freq_prev_1 + length_prev_1 1146 1147 1148 1149 1150 1151 1152 1153 1154 1155 1156 + (1&#124;article) + (1&#124;subj_id). (32)

### A4　混淆变量　·　1

实查子词划分及预测量相关替代解释

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8)　分页文本　原引保留

> scaling all words (consistent with experiments in Section 5.2) vs. taking into the analysis only the subset of single-token words and multiple-token words. The comparison between the full, dotted, and dashed lines highlights that the benefit of temperature-scaled surprisal comes primarily from the scaling of multiple-token words.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=8)　分页文本　原引保留

> Secondly, it is likely that the beneficial effect of temperature scaling is an artifact of subword tokenization, and that this effect would diminish if all words were composed of only a single subword token (cf. our explanation in Section 6.3). That

### A5　调节变量　·　1

升温改善随词本来惊奇度与切分而变

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)　分页文本　原引保留

> probability gain more from temperature scaling or the other way around. We find that high surprisal words benefit more from temperature scaling than low surprisal words, across all corpora, see Fig. 3.

### A7　操作性定义　·　1

负对数条件概率预估加工难度，增量拟合量化

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　原引保留

> We conduct analyses on two self-paced reading corpora, the Natural Stories Corpus (Futrell et al., 2018) and the Brown Corpus (Smith and Levy, 2013), as well as on the Dundee Corpus (Kennedy et al., 2003), which contains the eye-movement record; our analyses in this paper focus on firstpass times2 from the Dundee corpus. We follow

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　原引保留

> where vtgt is target predictor variables that include baseline predictor variables as well as predictor variables of our interest, such as surprisal or temperature-scaled surprisal. vbase is base predictor variables only including baseline predictor variables. The greater the value of ∆llh , the more valuable the additional surprisal estimates are for predicting human reading times. For the calibration error evaluation, we set the

### A8　水平数与类型　·　1

四规格与1至10分段步长

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　原引保留

> to predict human RTs the best. Therefore, we take four variants of pretrained GPT-2 (small, medium, large, xl) as our language models in all experiments.

### A9　单一操作化的风险　·　1

自定步速、眼动两种，似然及残差互核

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　本轮定位

> We conduct analyses on two self-paced reading corpora, the Natural Stories Corpus (Futrell et al., 2018) and the Brown Corpus (Smith and Levy, 2013), as well as on the Dundee Corpus (Kennedy et al., 2003), which contains the eye-movement record; our analyses in this paper focus on firstpass times2 from the Dundee corpus.

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=13)　分页文本　本轮定位

> This result is consistent with previously observed ∆llh improvement (∆llh +) across the corpus-by-LM reported in Table 1, suggesting a correlation between model likelihood and MSEs of the regression models.

### B1　不同实验单位间的条件比较　·　1

单与多词元为互斥词项组，限材料属性分组

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=17)　分页文本　本轮定位

> Table 7: Expected calibration errors of tokens in single-token (% ECEsingle ) and multiple-token words (% ECEmultiple ) before and after temperature scaling for GPT-2 small on Dundee, Natural Stories and Brown.

### B2　同一实验单位的配对与重复测量　·　1

在同一词观测上对照缩放前后

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=18)　分页文本　本轮定位

> Figure 8: Distribution of negative log actual-word probability (surprisal) before (left side of figure) and after (right side of figure) temperature scaling for single-token and multiple-token words for GPT-2 small on three corpora.

### B3　混合设计　·　1

词间切分组与组内同词前后计算交叉

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=17)　分页文本　本轮定位

> Table 7: Expected calibration errors of tokens in single-token (% ECEsingle ) and multiple-token words (% ECEmultiple ) before and after temperature scaling for GPT-2 small on Dundee, Natural Stories and Brown.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=18)　分页文本　本轮定位

> Figure 8: Distribution of negative log actual-word probability (surprisal) before (left side of figure) and after (right side of figure) temperature scaling for single-token and multiple-token words for GPT-2 small on three corpora.

### B4　因子设计　·　1

三库四规格各扫温度

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=2)　分页文本　本轮定位

> Our experimental results show that scaling probabilities can largely improve the fit to reading times in all 12 settings (3 corpora × 4 neural LMs).

### B5　主效应　·　1

表3各规格按全部词类汇总温度收益，附录直接比较平均列

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=13)　分页文本　本轮定位

> We observe that larger LMs exhibit an increased ∆MSE by utilizing temperature-scaled surprisal, as shown in the average column (Avg.) of Table 3. Specifically, on Dundee, the top 2 models achieving the largest improvement through temperature scaling are GPT-2 medium and xl, while GPT-2 large and xl have the most benefit on Natural Stories and Brown.

### B6　交互作用　·　1

温度差随词属性而异，升温后规模差缩小，属差异比较

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)　分页文本　原引保留

> probability gain more from temperature scaling or the other way around. We find that high surprisal words benefit more from temperature scaling than low surprisal words, across all corpora, see Fig. 3.

### C3　恒定　·　1

两校准指标保持15箱

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　原引保留

> For the calibration error evaluation, we set the number of bins M to 15 for both ECE and CECE, aligning with prior literature, such as works by Guo et al. (2017); Kumar et al. (2019); Rahimi et al.

### C5　纳入为变量　·　1

把频率、长度、前词和版面位置作为回归调整

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16)　分页文本　本轮定位

> rt ∼ surprisal + surprisal_prev_1 + surprisal_prev_2 + freq + length + freq_prev_1 + length_prev_1 1146 1147 1148 1149 1150 1151 1152 1153 1154 1155 1156 + (1&#124;article) + (1&#124;subj_id). (32)

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)　分页文本　本轮定位

> On Dundee corpus, both models also include features of [screenN, lineN, segmentN].

### D3　延滞与迁移效应　·　1

对照前一及前二词惊奇度以调整连续阅读残留，仅模型控制

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)　分页文本　本轮定位

> A target model additionally includes surprisal estimates of current words and previous words: rt ∼ surprisal + surprisal_prev_1 + surprisal_prev_2

### E1　位置与顺序偏差　·　1

剔除行首尾、篇首尾，Dundee控制屏行段位置

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)　分页文本　本轮定位

> Following prior work (Kuribayashi et al., 2022), we remove words containing numbers or punctuation, words that are either the first or the last one in a line, as well as words whose previous words contain numbers or punctuation.

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)　分页文本　本轮定位

> On Dundee corpus, both models also include features of [screenN, lineN, segmentN].

### F1　统计结论效度　·　1

三库小模型目标相对基线检验

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)　分页文本　原引保留

> We assess statistical significance of GPT-2 small in Appendix H, where we report a result of p &lt; 0.001 on three corpora.

### F2　内部效度　·　1

去基线预测量和交互、核查相关，排查拟合增益来源

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16)　分页文本　本轮定位

> We conduct experiments similar to those detailed in Section 5.2 while setting base predictor variables vbase to 0 and target predictor variables vtgt to only temperature-scaled surprisal sT (wt , T ) in Eq. 7. Fig. 7 shows that excluding base predictors decrease but not totally impact the effectiveness of temperature-scaled surprisal.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16)　分页文本　本轮定位

> Removing the interactions among predictors or additionally including random slopes does not influence the effectiveness of temperature-scaled surprisal.

### F3　构念效度　·　1

实证比较似然增益与残差改善是否吻合，限两测度会聚

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=13)　分页文本　本轮定位

> This result is consistent with previously observed ∆llh improvement (∆llh +) across the corpus-by-LM reported in Table 1, suggesting a correlation between model likelihood and MSEs of the regression models. We do not observe a mismatch between them, as posited by Oh and Schuler (2023b) that LME models achieve similar MSEs irrespective of obvious differences in model likelihood.

### F4　外部效度　·　1

三英语语料两范式复核

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　本轮定位

> We conduct analyses on two self-paced reading corpora, the Natural Stories Corpus (Futrell et al., 2018) and the Brown Corpus (Smith and Levy, 2013), as well as on the Dundee Corpus (Kennedy et al., 2003), which contains the eye-movement record; our analyses in this paper focus on firstpass times2 from the Dundee corpus.

### G1　分析单位　·　1

逐点似然差、词元校准和词组残差区分

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)　分页文本　原引保留

> ∆MSE (F ) = MSET =1 (xF ) − MSET =T ∗ (xF ), (8) 421 where MSET =T ′ (xF ) is the MSE calculated by all the data xF under the linguistic factor F . The difference ∆MSE (F ) thus quantifies the impact of scaling relative to the linguistic factor F . A higher ∆MSE (F ) signifies a greater influence of temperature-scaled surprisal of factor F . To ensure sufficient data in each subset, we only consider subsets including more than 1% of the data in each corpus.

### G2　随机效应　·　1

文章人截距及另试人的随机斜率，后者部分未收敛

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16)　分页文本　原引保留

> model that has no interactions between frequency and length as in Eq. 32 (denoted as model 2) and a third model that has no interactions and additionally includes random slopes for subject as in Eq. 33 (denoted as model 3).

### G3　材料作为随机效应　·　1

文章材料随机截距，无词项随机截距

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)　分页文本　原引保留

> + (1&#124;article) + (1&#124;subj_id). (31) On Dundee corpus, both models also include features of [screenN, lineN, segmentN]. We also perform experiments with both models without interactions among predictors in Appendix I.

### G5　研究者自由度　·　1

去异常读时及理解题低分，标稀疏格与未收敛

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=14)　分页文本　本轮定位

> On Natural Stories SPR corpus (Futrell et al., 2018), following Shain et al. (2022), we remove words if the RT is less than 100ms or greater than 3,000ms, if the words are in the first or last position of each story, if participants answered less than 5 out of 8 comprehension questions correctly,

### J10　分词效应　·　1

直接比较单多子词缩放前后概率校准和收益

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=16)　分页文本　原引保留

> F 1122 1123 1124 1125 1126 1127 1128 1129 Calibration error for single-token and multiple-token words In Table 7, we demonstrate the calibration error (%ECE) for single-token and multiple-token words for GPT-2 small.

### J16　模型作为被试的范式定位　·　1

模型预测与人类自定步速及眼动实测对照，模型未直接输出读时

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=1)　分页文本　本轮定位

> In this paper, we test what effect temperature-scaling of large language model (LLM) predictions has on surprisal estimates and their predictive power of reading times of English texts.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　本轮定位

> We conduct analyses on two self-paced reading corpora, the Natural Stories Corpus (Futrell et al., 2018) and the Brown Corpus (Smith and Levy, 2013), as well as on the Dundee Corpus (Kennedy et al., 2003), which contains the eye-movement record; our analyses in this paper focus on firstpass times2 from the Dundee corpus.

### J17　能力变化与指标阈值　·　1

四规格校准与拟合趋势及温度缩小规模差，无突变断点

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　原引保留

> GPT-2 (Radford et al., 2019) surprisals were found to predict human RTs the best. Therefore, we take four variants of pretrained GPT-2 (small, medium, large, xl) as our language models in all experiments. Following prior work, we obtain the surprisal for words composed of more than one subword by summing up the surprisal estimates of the subwords.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=5)　分页文本　原引保留

> model size and predictive power: At T = 1, GPT-2 small exhibits the best predictive performance, and as the model size increases, ∆llh declines, which is consistent with previous studies (Shain et al., 2022; Oh et al., 2022; Oh and Schuler, 2023b). Secondly, scaling the surprisal with T &gt; 1 can significantly improve the predictive power across all corpora and LLMs. With optimal T ∗ , on Dundee, Natural Stories, and Brown, the ∆llh improvement is 23-43%, 60-89%, and 14-24%, respectively. We

### J19　评估可复现性与版本依赖　·　1

列出四款预训练GPT2规格和NER仓库，未锁提交

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=4)　分页文本　本轮定位

> Therefore, we take four variants of pretrained GPT-2 (small, medium, large, xl) as our language models in all experiments.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_106.pdf#page=6)　分页文本　本轮定位

> Link: https://huggingface.co/dslim/bert-base-NER

