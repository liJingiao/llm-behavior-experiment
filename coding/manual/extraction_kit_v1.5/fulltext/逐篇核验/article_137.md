# 137　When Less Language is More: Language-Reasoning Disentanglement Makes LLMs Better Multilingual Reasoners

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_137.txt)　·　[历史编码 MD](../../../../../coding/results/article_137_coding.md)

**35 个物理页，30 项有证据，35 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 在多语译题估计语言子空间，按层与强度移除或回注，对比原模型。
- 对隐藏表征作PCA并识别推理及最终回答语言，评估数学、指代、知识任务。
- 同基座比较推理时干预与SFT、PPO，另按难度等额抽取PolyMath复验并加权。

**与旧记录对照**　旧MD漏掉PolyMath等额抽样、难度加权及多数基准显著性说法；补记语言输入经特异表征到表现的干预证据，未作正式间接效应估计。训练采样设置不可代用推理解码。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 改变是否投影、层和方向强度。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 正确率及推理、回答两种保真。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=8) | 同一3B基座，两类后训练共用7500题母集。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=9)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 识别翻译和难度干扰，另用人工核验分层题复查。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=7) | 低资源语言对增强消融更敏感，知识和指代任务收益更大。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=7)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 比较输入语种，直接去除或加强其隐藏层语言特异成分并查跨语准确差距，限机制干预，未估间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=25) | 以语言子空间投影实现解耦，分别测推理和最终语言一致。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=28) | 中层0至0.4与高层负0.4至0，表4指定层位。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5) | 多语推理经三基准检验，另两角度核验移除成分。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | PCA看隐藏状态，GlotLID看输出语种，无第二独立渠道重评同一输出同一指标。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 三种不同任务题集分开比较，限题间属性。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26) | 同一批MGSM译题在基线及干预下比。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 各任务对应不同题集，各题集内对同题测前后，直接比较跨任务增益。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 干预状态、模型和语种交叉，各基准语种范围不同。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 表1、2在各模型和干预条件下给跨语平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=7) | 明说干预收益随任务、保真降幅随语言资源而异，限描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 各难度随机抽题后均跑两状态，无区组内分派。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 未以拉丁方安排多语题。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5) | 隐藏态直接干预，无自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 仅PolyMath每语言每难度随机抽50题。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 三档难度题数相等。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=8)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=35) | 后训练比较固定基座及多语MATH母集。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 不同语言抽样题按难度逐档等额，限配额匹配。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **1** | 新增 | [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 按三个难度层各抽50题再计算难度加权准确率，限分层汇总。未列各层权重。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 自动语言判定和既有人工核验集无施盲证据。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=8)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=35) | 后训练若干轮，未追踪重复做题的练习改变。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 高层回注在单次推理内，未重置历史或检跨任务残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=10) | 英语聚类中心未当判断参照点操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26) | 多选与二选未平衡位置或题序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26) | 二选填空未测默认赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 准确和保真没有量表反应风格检查。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 没有筛掉解题或实验目的暗示的报告。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 训练提示翻译未说明统一评测脚本或裁判指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=29)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=31) | 英中多个强度下推理语言保真近满，PDF显示回答保真并非全部如此。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 语言和准确指标未查共同方法致关联膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=19)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 作者称多数基准显著，给阈值未指明检验、样本单位和逐项结果。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 基线、定向移除和反向增强检验语言信号作用。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4) | 用PCA及输出语言识别核查干预是否确实作用于语言表征。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 跨模型、语言及多类任务，增加人工核验数学集。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 按模型与语种汇总，PolyMath按难度加权。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 仅说显著，无模型或材料随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 按难度抽题与加权未表明按题抽样推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=8)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 计算资源限制基座，未为每档50题给功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=28) | 网格搜λ择优，未说明独立调参集。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=19)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 公开和搜索说明未交代预注册或验证性分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26) | 未轮换或分析候选项位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | GlotLID非质量裁判，未测偏爱长答。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26) | 无用户意见或质疑操纵。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 语言检测和正确率未查裁判自偏。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26) | M-MMLU介绍提少样本，未落实本实验示例数量或内容。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=8)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26) | 比语种及训练译文，未检同任务等义措辞或开发集冻结。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=35) | 提示词元投影和训练长度上限无证据深度操纵。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=35) | 仅PPO训练每样本四次rollout和最大输出8192，未报评测温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=7)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=35) | 语言切换与输出上限未测重复退化或实际截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=3)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 按提示词元干预，未控制跨语拆分长度或分词偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 使用MATH和其他评测集，未查训练重叠或污染。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 引入难度更全数据集，未检公开基准跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6) | 保真看是否与输入同语，未给明确同语指令或核查遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26) | XWinograd明确以二选一填空限定候选集，未给解析器。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=21) | 其他研究用投影抑制有害行为，本研究无拒答测试。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=2)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=22) | 人脑研究仅作假设动机，未移植人类心理实验或对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)、[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34) | 多规模用于复现，未检随参数量变化的能力曲线。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=35) | 网格择优及PPO无代理奖励与真实表现背离评估。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=28) | 明确Qwen2.5 Instruct等检查点及Thinking模式。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27) | 中间推理到回答限单次生成，无跨轮状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=1)　检验隐藏层语言表征消融能否改善跨语推理，十模型十一语。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=2)　认知神经证据是动机，以抑制语言成分的模型实验检验推理。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=3)　计算逐层末词元均值，SVD分离特异子空间，减去一定比例投影。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)　PCA表征和GlotLID行为核验，列模型及Qwen3 Thinking设置。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　MGSM原模型与干预按语言及平均准确率、保真列示；中层移除高层回注。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6)　表2比较指代和知识题，指出这两任务提升更大。分推理过程与回答保真。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=7)　图3、4按强度和层位考察，低资源语言保真下降较明显。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=8)　Qwen 3B以7500题MATH做SFT及PPO基准。表3基线和干预均值55.78、59.02，与表1同名行不同。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=9)　讨论翻译误差与蒸馏困难，回顾多语表征和干预。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=10)　英语聚集原因未查实，连续潜空间训练是未来方向。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=11)　文献，含推理训练与人类代数语言分离。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=12)　文献，含任务、低秩分解、GlotLID和跨语言神经元。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=13)　文献，含Qwen、PPO和数学翻译。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=14)　文献，含资源不均与多语言泛化。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=15)　文献，含推理规模、语言特异神经元和表征工程。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=16)　文献，含潜空间推理和Deepspeed。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=17)　会议自查主张与局限。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=18)　称实证研究，复现见F、H。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=19)　自查称显著性见F，后查仅笼统阈值。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=20)　算力与伦理自查。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=21)　安全及引用自查无新增实验。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=22)　新资源声明，未招真人。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=23)　自查写作用途说明与主体研究模型操作分开判断。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=24)　保真与准确率权衡，播及其他认知能力待测，讨论文化差异。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=25)　SVD算法和秩，跨层PCA中层聚集最强。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26)　Qwen 7B三层图，MGSM为250个母题的译本，XWinograd二选一填空，M-MMLU多选。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)　3B层图，MATH译题估子空间，提示词元消融，网格择优，称多数p小于0.05未列检验。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=28)　Qwen3 8B层图，表4列模型层段，称图10有10语。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=29)　R1 7B层图及语言保真解释，文字只列9语。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=30)　QwQ层图，另四模型复验层影响。上层高资源保真与低资源强度敏感为不同分析。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=31)　核PDF图10为九格，英中推理保真近满，泰语推理保真骤降，正文有关输出及提升幅度未完全吻合。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=32)　图11 R1 7B九语强度图。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=33)　图12 Qwen 7B九语强度图。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　图13四模型层位。另用人工核验PolyMath按语种、难度各随机取50题并加权。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=35)　表5两模型PolyMath平均改善。SFT和RL参数，四次rollout与8192上限限训练。

## 已采纳的英文证据

### A1　自变量　·　1

改变是否投影、层和方向强度。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　原引保留

> The PolyMath dataset contains problems annotated with three difficulty levels—low, medium, and high—allowing us to examine reasoning robustness across linguistic and cognitive complexity. For each target language, we randomly sample 50 questions per difficulty level and compute a difficulty-weighted accuracy score. Experiments are conducted on two representative models, DeepSeek-R1-Distill-Qwen-7B and Qwen-2.5-Instruct-7B, both before and after language–reasoning disentanglement.

### A2　因变量　·　1

正确率及推理、回答两种保真。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　原引保留

> We use Accuracy as the evaluation metric for all benchmarks.

### A3　控制变量　·　1

同一3B基座，两类后训练共用7500题母集。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=8)　分页文本　本轮定位

> We use Qwen2.5-3B-Instruct as the base model due to computational constraints; this is the largest model we can post-train on 8×A100 (80GB) GPUs. Both SFT and RL experiments are conducted using the 7,500-sample MATH benchmark [Hendrycks et al., 2021], which provides verifiable ground-truth answers.

### A4　混淆变量　·　1

识别翻译和难度干扰，另用人工核验分层题复查。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　原引保留

> While prior experiments primarily focus on established multilingual reasoning datasets such as MGSM, these benchmarks may not fully capture the difficulty spectrum of modern reasoning tasks. To more comprehensively assess our approach under varying task complexity and translation fidelity, we further evaluate on PolyMath [Wang et al., 2025], a recently introduced human-verified multilingual dataset for mathematical reasoning.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　原引保留

> and high—allowing us to examine reasoning robustness across linguistic and cognitive complexity. For each target language, we randomly sample 50 questions per difficulty level and compute a difficulty-weighted accuracy score. Experiments are conducted on two representative models, DeepSeek-R1-Distill-Qwen-7B and Qwen-2.5-Instruct-7B, both before and after language–reasoning disentanglement. Results in Table 5 show that higher-quality and difficulty-balanced datasets substantially reduce the reasoning performance gap between English and other high-resource languages (e.g., Spanish, French). However, mid- and low-resource languages such as Swahili and Telugu continue to

### A5　调节变量　·　1

低资源语言对增强消融更敏感，知识和指代任务收益更大。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=7)　分页文本　本轮定位

> We further analyze the effect of ablation strength on each individual language. The reasoning performance trends align with the overall average, improving as language-specific signals are suppressed. However, response fidelity degrades more noticeably in low-resource languages, indicating their higher dependence on language-specific components for fluent generation.

### A6　中介变量　·　1

比较输入语种，直接去除或加强其隐藏层语言特异成分并查跨语准确差距，限机制干预，未估间接效应。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=3)　分页文本　本轮定位

> Specifically, for any hidden representation h derived from a multilingual input over a specific reasoning task, we project out its components along the subspace spanned by M s : ĥ = h − λ M ⊤ s M sh (3) where λ is the a coefficient to control the ablation strength.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=7)　分页文本　本轮定位

> By suppressing such components, we guide the model toward more language-invariant internal representations and thereby enhance reasoning performance.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　本轮定位

> Importantly, our intervention helps close this gap: after language–reasoning disentanglement, weaker languages (e.g., Russian in DeepSeek, Thai in Qwen) exhibit notable gains,

### A7　操作性定义　·　1

以语言子空间投影实现解耦，分别测推理和最终语言一致。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6)　分页文本　本轮定位

> As shown in Figure 3, we report MGSM accuracy alongside two fidelity metrics: reasoning fidelity measures whether the model’s intermediate reasoning aligns with the input language, while response fidelity captures whether the final answer is delivered in the same language as the input.

### A8　水平数与类型　·　1

中层0至0.4与高层负0.4至0，表4指定层位。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)　分页文本　本轮定位

> In the main experiments, we perform a grid search to find the best results, applying a λ in the range of 0 to 0.4 at the middle layers and -0.4 to 0 at the higher layers.

### A9　单一操作化的风险　·　1

多语推理经三基准检验，另两角度核验移除成分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　本轮定位

> We evaluate the impact of language-reasoning disentanglement in multilingual reasoning across three major benchmarks, including MGSM [Shi et al., 2023]: mathematical reasoning, XWinograd [Muennighoff et al., 2023]: commonsense reasoning, and M-MMLU [Hendrycks et al., 2021]: knowledge-intensive question answering.

### B1　不同实验单位间的条件比较　·　1

三种不同任务题集分开比较，限题间属性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　本轮定位

> We evaluate the impact of language-reasoning disentanglement in multilingual reasoning across three major benchmarks, including MGSM [Shi et al., 2023]: mathematical reasoning, XWinograd [Muennighoff et al., 2023]: commonsense reasoning, and M-MMLU [Hendrycks et al., 2021]: knowledge-intensive question answering.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6)　分页文本　本轮定位

> Moreover, the benefits of language–reasoning disentanglement are even more pronounced on XWinograd and M-MMLU benchmarks that emphasize commonsense inference and knowledgeintensive reasoning. Nearly all models show larger absolute gains in average accuracy after intervention.

### B2　同一实验单位的配对与重复测量　·　1

同一批MGSM译题在基线及干预下比。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　本轮定位

> Table 1: Multilingual reasoning performance on MGSM datasets across different languages, before and after language-reasoning disentanglement within the activation spaces of the backbone models (+ L-R Disentangle). The best results are highlighted in bold. The values in parentheses indicate language fidelity to indicate input-output consistency. En Es High-Resource Fr De Zh Jp Ru Mid-Resource Th Te Low-Resource Bn Sw AVG. - Qwen-2.5-Instruct-3B + L-R Disentangle 86.0 85.6 75.2 76.8 70.8 72.0 70.0 72.0 68.8 72.4 59.6 61.2 60.8 73.6 61.6 64.8 10.0 10.8 37.2 39.6 12.4 14.8 56.36 (90.33%) 58.51 (91.20%)

### B3　混合设计　·　1

各任务对应不同题集，各题集内对同题测前后，直接比较跨任务增益。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　本轮定位

> We evaluate the impact of language-reasoning disentanglement in multilingual reasoning across three major benchmarks, including MGSM [Shi et al., 2023]: mathematical reasoning, XWinograd [Muennighoff et al., 2023]: commonsense reasoning, and M-MMLU [Hendrycks et al., 2021]: knowledge-intensive question answering.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=6)　分页文本　本轮定位

> Moreover, the benefits of language–reasoning disentanglement are even more pronounced on XWinograd and M-MMLU benchmarks that emphasize commonsense inference and knowledgeintensive reasoning. Nearly all models show larger absolute gains in average accuracy after intervention.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　本轮定位

> Table 1: Multilingual reasoning performance on MGSM datasets across different languages, before and after language-reasoning disentanglement within the activation spaces of the backbone models (+ L-R Disentangle). The best results are highlighted in bold. The values in parentheses indicate language fidelity to indicate input-output consistency. En Es High-Resource Fr De Zh Jp Ru Mid-Resource Th Te Low-Resource Bn Sw AVG. - Qwen-2.5-Instruct-3B + L-R Disentangle 86.0 85.6 75.2 76.8 70.8 72.0 70.0 72.0 68.8 72.4 59.6 61.2 60.8 73.6 61.6 64.8 10.0 10.8 37.2 39.6 12.4 14.8 56.36 (90.33%) 58.51 (91.20%)

### B4　因子设计　·　1

干预状态、模型和语种交叉，各基准语种范围不同。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　本轮定位

> Table 1: Multilingual reasoning performance on MGSM datasets across different languages, before and after language-reasoning disentanglement within the activation spaces of the backbone models (+ L-R Disentangle). The best results are highlighted in bold. The values in parentheses indicate language fidelity to indicate input-output consistency. En Es High-Resource Fr De Zh Jp Ru Mid-Resource Th Te Low-Resource Bn Sw AVG. - Qwen-2.5-Instruct-3B + L-R Disentangle 86.0 85.6 75.2 76.8 70.8 72.0 70.0 72.0 68.8 72.4 59.6 61.2 60.8 73.6 61.6 64.8 10.0 10.8 37.2 39.6 12.4 14.8 56.36 (90.33%) 58.51 (91.20%)

### B5　主效应　·　1

表1、2在各模型和干预条件下给跨语平均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　本轮定位

> Table 1: Multilingual reasoning performance on MGSM datasets across different languages, before and after language-reasoning disentanglement within the activation spaces of the backbone models (+ L-R Disentangle). The best results are highlighted in bold. The values in parentheses indicate language fidelity to indicate input-output consistency. En Es High-Resource Fr De Zh Jp Ru Mid-Resource Th Te Low-Resource Bn Sw AVG. - Qwen-2.5-Instruct-3B + L-R Disentangle 86.0 85.6 75.2 76.8 70.8 72.0 70.0 72.0 68.8 72.4 59.6 61.2 60.8 73.6 61.6 64.8 10.0 10.8 37.2 39.6 12.4 14.8 56.36 (90.33%) 58.51 (91.20%)

### B6　交互作用　·　1

明说干预收益随任务、保真降幅随语言资源而异，限描述。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=7)　分页文本　本轮定位

> We further analyze the effect of ablation strength on each individual language. The reasoning performance trends align with the overall average, improving as language-specific signals are suppressed. However, response fidelity degrades more noticeably in low-resource languages, indicating their higher dependence on language-specific components for fluent generation.

### C1　随机化　·　1

仅PolyMath每语言每难度随机抽50题。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　原引保留

> For each target language, we randomly sample 50 questions per difficulty level and compute a difficulty-weighted accuracy score.

### C2　平衡　·　1

三档难度题数相等。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　本轮定位

> The PolyMath dataset contains problems annotated with three difficulty levels—low, medium, and high—allowing us to examine reasoning robustness across linguistic and cognitive complexity. For each target language, we randomly sample 50 questions per difficulty level and compute a difficulty-weighted accuracy score.

### C3　恒定　·　1

后训练比较固定基座及多语MATH母集。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=8)　分页文本　本轮定位

> We use Qwen2.5-3B-Instruct as the base model due to computational constraints; this is the largest model we can post-train on 8×A100 (80GB) GPUs. Both SFT and RL experiments are conducted using the 7,500-sample MATH benchmark [Hendrycks et al., 2021], which provides verifiable ground-truth answers.

### C4　匹配　·　1

不同语言抽样题按难度逐档等额，限配额匹配。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　本轮定位

> The PolyMath dataset contains problems annotated with three difficulty levels—low, medium, and high—allowing us to examine reasoning robustness across linguistic and cognitive complexity. For each target language, we randomly sample 50 questions per difficulty level and compute a difficulty-weighted accuracy score.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　本轮定位

> Results in Table 5 show that higher-quality and difficulty-balanced datasets substantially reduce the reasoning performance gap between English and other high-resource languages (e.g., Spanish, French).

### C5　纳入为变量　·　1

按三个难度层各抽50题再计算难度加权准确率，限分层汇总。未列各层权重。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　本轮定位

> The PolyMath dataset contains problems annotated with three difficulty levels—low, medium, and high—allowing us to examine reasoning robustness across linguistic and cognitive complexity. For each target language, we randomly sample 50 questions per difficulty level and compute a difficulty-weighted accuracy score.

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　本轮定位

> Results in Table 5 show that higher-quality and difficulty-balanced datasets substantially reduce the reasoning performance gap between English and other high-resource languages (e.g., Spanish, French).

### E6　天花板与地板效应　·　1

英中多个强度下推理语言保真近满，PDF显示回答保真并非全部如此。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=29)　分页文本　本轮定位

> Output fidelity remains high and shows only minor degradation (e.g., English and Chinese maintain near-perfect fidelity throughout).

### F1　统计结论效度　·　1

作者称多数基准显著，给阈值未指明检验、样本单位和逐项结果。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)　分页文本　原引保留

> Also, We conduct significance tests on the multilingual results, showing that our method yields statistically significant gains (p &lt; 0.05) on most benchmarks.

### F2　内部效度　·　1

基线、定向移除和反向增强检验语言信号作用。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　本轮定位

> For each model, we disentangle the language-specific components from mid-layer hidden states and then re-inject them at higher layers. This strategy preserves overall input-output consistency while allowing us to isolate the causal effect of language-specific information on reasoning.

### F3　构念效度　·　1

用PCA及输出语言识别核查干预是否确实作用于语言表征。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)　分页文本　原引保留

> Verifying the Linguistic Nature of Removed Components To assess the effectiveness of the projection-based intervention (Equation 3) in disentangling language-specific information from the model’s reasoning process, we conduct empirical validation from two complementary perspectives: (1) representation space visualization, and (2) language fidelity between input and output on a specific reasoning query. We perform this validation on Qwen-2.5-7B-Instruct, covering languages at different resource levels: French and Japanese (high-resource), Thai (medium-resource), and Swahili (low-resource).

### F4　外部效度　·　1

跨模型、语言及多类任务，增加人工核验数学集。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=5)　分页文本　本轮定位

> We evaluate the impact of language-reasoning disentanglement in multilingual reasoning across three major benchmarks, including MGSM [Shi et al., 2023]: mathematical reasoning, XWinograd [Muennighoff et al., 2023]: commonsense reasoning, and M-MMLU [Hendrycks et al., 2021]: knowledge-intensive question answering.

### G1　分析单位　·　1

按模型与语种汇总，PolyMath按难度加权。

[p.34](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=34)　分页文本　原引保留

> The PolyMath dataset contains problems annotated with three difficulty levels—low, medium, and high—allowing us to examine reasoning robustness across linguistic and cognitive complexity. For each target language, we randomly sample 50 questions per difficulty level and compute a difficulty-weighted accuracy score. Experiments are conducted on two representative models, DeepSeek-R1-Distill-Qwen-7B and Qwen-2.5-Instruct-7B, both before and after language–reasoning disentanglement.

### G5　研究者自由度　·　1

网格搜λ择优，未说明独立调参集。

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=27)　分页文本　本轮定位

> In the main experiments, we perform a grid search to find the best results, applying a λ in the range of 0 to 0.4 at the middle layers and -0.4 to 0 at the higher layers.

### J8　解码采样与随机波动　·　1

仅PPO训练每样本四次rollout和最大输出8192，未报评测温度。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=35)　分页文本　本轮定位

> Each training run consists of 3 episodes, with 4 rollouts per sample. We train for 1 epoch on the same multilingual MATH dataset, using a batch size of 96. The maximum input length is set to 1,024 tokens, and the maximum output length is 8,192 tokens to accommodate long reasoning traces.

### J14　结构化输出与格式约束　·　1

XWinograd明确以二选一填空限定候选集，未给解析器。

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=26)　分页文本　本轮定位

> Formulated as a fill-ina-blank task with binary options, the goal is to choose the right option for a given sentence which requires commonsense reasoning.

### J19　评估可复现性与版本依赖　·　1

明确Qwen2.5 Instruct等检查点及Thinking模式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_137.pdf#page=4)　分页文本　本轮定位

> We perform this validation on Qwen-2.5-7B-Instruct, covering languages at different resource levels: French and Japanese (high-resource), Thai (medium-resource), and Swahili (low-resource).

