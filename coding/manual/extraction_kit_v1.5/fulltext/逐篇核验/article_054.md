# 054　Metaphor Understanding Challenge Dataset for LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_054.txt)　·　[历史编码 MD](../../../../../coding/results/article_054_coding.md)

**20 个物理页，36 项有证据，29 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 抽取VUA间接隐喻，收集人类替换词，另选来源于基本义的语法合法干扰词
- 词与句判断交叉三个提示层级及模板，记录ABCD选择
- 生成任务按首词元补全核对人工答案，另比较体裁词性和新颖度

**与旧记录对照**　旧MD低估单词替换的控制、专家复核和固定槽位。对A/B频数有直接描述，未控制次序。首词元查询计实际解码长度，不推定温度。最佳条件下的材料检验仅报显著性，解释受限。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 比较提示层级及任务。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 准确率、MRR及召回。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=9) | 对照候选句只替换目标隐喻词，其余句子框架保持原样。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 用干扰词及相似度检查浅层词义捷径。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8) | 小说体裁效应随模型和任务反转。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8) | 未检验跨域推理中介。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 隐喻理解化为选词或生成替换词。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 两种判断和三种显式程度。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 判断与生成并测。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8) | 机器匹配另加对最高排名模型输出的人工语义归类，限质性检查。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19) | 原句按来源体裁分组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 固定三元组在各模型和提示上施测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19) | 原句体裁在题间、不同模型在题内。两任务语料不完全相同。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 判断单位和提示层级交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 每组准确率跨三种模板求均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8) | 明确比较小说在不同模型上的排序逆转。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=17) | 拆分问卷未做区组内条件分配。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19) | 三模板未排拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 主动设问，无自然干预。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5) | 随机抽200句复标。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 三种正确选项组合不等，未按位置配平。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2) | 语境除一个词外保持原样。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5) | 不同候选仅改一个词并同样保证语法成立。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=20) | 词性和体裁是分析目标，未调整其他条件。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=17) | 匿名保护未隐藏条件或来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=4) | 入门题是门槛，未测练习轨迹。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 未交代跨提示历史清除。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 候选释义无数量锚点操纵。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 描述A/B位置选取频数近似，未作位置交换。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19) | 选择两者均对与语义混淆相关，未分离无条件同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 选项分类无中点反应分析。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 隐含与明示隐喻条件专查任务线索。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=17) | 共用标注说明并培训第二位专家。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 明确检查机会基线，多数判断条件低于机会水平。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 未估共同方法误差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=20) | 标准差与显著性标记，未给完整检验说明。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 构造对应源域干扰以排除字面相似替代解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5) | 众包重复、专家验证与γ。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=9) | 不同家族，限间接单词隐喻。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 按三元组及原句区分任务，按模板取均值。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19) | 未估题或模板随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19) | 表10按正确和错误的隐喻样本检验新颖度差异，材料层推断但未说明嵌套。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5) | 给采集量未按精度估算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=20) | 排词表外词与稀疏类，选最优配置做误差分析。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=9) | 伦理审批无预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19) | 直接核查模型A/B预测数相近，未旋转候选，不能分离内容影响。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 无模型裁判长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 无用户立场反驳。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 按人工词表核分，无模型自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=16) | 模型零样本，示例给众包人员。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=18) | 每条件等义提示三种并比较波动。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 句级任务不涉及长文深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 首步明确只生成一个词元，再补全，无温度等报告。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8) | 单词误重复非解码退化诊断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 首词元与完整词分两步核对。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=9) | 检查污染只为新版建议。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 基准困难非跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8) | 考察语法错误，未单独核查指令约束。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19) | ABCD槽和不同模型的单词填空位置。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=9) | 敏感语料警告不测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8) | 对照人机同义替换偏好及解释。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | 两种规模未分析转折。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=18) | 选择最好模板分析错误未测代理优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6) | GPT使用text-davinci-003。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7) | 两步补全无对话状态。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=1)　介绍MUNCH，用源域相关干扰词区分隐喻理解和词汇相似。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)　原句每次只换一词。三模型零例判断及生成。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=3)　从VUA筛间接隐喻，新颖度低于−0.3的剔除。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=4)　另排直接、复合与专名。预筛英语母语成人、试填合格后每组30句，2970句各收5份。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5)　同票由专家选目标域词。WordNet构造干扰，991句随机200句复标，γ为0.84。728句形成1492组三元组。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　排词表外词后1006组测余弦。判断分词和句两种形式、三个提示层级，每格三个模板。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　图5先取一个token再补全，核对人工答案排名。正确率多低于0.25，附条件均值与标准差。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8)　错误区分无意义、脱离语境、语病、偏好。小说题难易随模型与任务反转。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=9)　单词法不能评直喻和多词隐喻。污染检测仅建议今后执行。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=10)　文献涵盖语料与类比推理，未新增实测。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=11)　参考文献及大型基准署名，无本研究程序。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=12)　附录A开始比较既有数据集，MPEC只作说明。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=13)　表4报MUNCH有2953句、10261个正确释义。旧基准成绩不作本研究结果。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=14)　众包知情同意、入门题与可接受答案，缺答原因含固定短语。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=15)　列出17句未获单词替换的刺激，不作为模型漏答。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=16)　图6指导正确时态、语义和不能填时说明理由，允许查词典。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=17)　图7不当释义专家培训，须语法可接受且误用基本义，20份问卷各10句。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=18)　表6词判断各条件三模板，误差分析按各模型最佳组合。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19)　表7至11列句判断与生成提示、选项混淆和题材检验。判断无会话体。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=20)　表12按词性比较，判断任务副词仅10题，排除其比较。

## 已采纳的英文证据

### A1　自变量　·　1

比较提示层级及任务。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　原引保留

> We tested LLaMA-13B and 30B, and GPT-3.5 in each of the 6 conditions, using 3 prompts for each condition (the prompts are listed in Appendix E).

### A2　因变量　·　1

准确率、MRR及召回。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　原引保留

> Table 2 shows the mean accuracy and standard deviation for each model in each condition.

### A3　控制变量　·　1

对照候选句只替换目标隐喻词，其余句子框架保持原样。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)　分页文本　原引保留

> A candidate paraphrase replaces the metaphorical word with another word, so that the resulting sentence is the same as the reference sentence except for that one word, therefore representing a lexical substitution task. An apt paraphrase shows correct

### A4　混淆变量　·　1

用干扰词及相似度检查浅层词义捷径。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=9)　分页文本　原引保留

> metaphorical word is the only difference between a reference sentence and a candidate paraphrase. This setup makes it possible to examine whether LLMs indeed perform metaphor interpretation or resort to lexical similarity when they encounter

### A5　调节变量　·　1

小说体裁效应随模型和任务反转。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8)　分页文本　本轮定位

> The association between genre or POS and model performance tends to differ per model and task. The fiction genre, for example, is the easiest for the LLaMA models in paraphrase generation; yet it is the most difficult for GPT-3.5 in the generation task and for LLaMA-30B in the judgement task.

### A7　操作性定义　·　1

隐喻理解化为选词或生成替换词。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　本轮定位

> We evaluated LLaMA-13B, LLaMA-30B, and GPT-3.5 (text-davinci-003) on two tasks: (Task 1) paraphrase judgement, which requires a model to select correct paraphrases for a given reference sentence from given candidates; and (Task 2) paraphrase generation, which asks a model to generate correct paraphrases for a given reference sentence.

### A8　水平数与类型　·　1

两种判断和三种显式程度。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　本轮定位

> This results in three further conditions: Implicit (not mentioning metaphor in the prompt), Metaphor-Sent (revealing that the reference sentence contains a metaphor), and Metaphor-Word (revealing that the specific highlighted word in the sentence is metaphorically used).

### A9　单一操作化的风险　·　1

判断与生成并测。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)　分页文本　原引保留

> Using this dataset, we tested the metaphor understanding capabilities of LLaMA-13B, 30B, and GPT-3.5 zero-shot in two tasks: paraphrase judgement and paraphrase generation, as illustrated in Figure 2.

### A10　单一方法的风险　·　1

机器匹配另加对最高排名模型输出的人工语义归类，限质性检查。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　本轮定位

> The completions were then compared with human annotations to determine the rank of each expected answer.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　本轮定位

> We examined the topranked answers of the models and found 4 cate-

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8)　分页文本　本轮定位

> Finally, the disagreement between the models and human annotators may simply be a matter of preference.

### B1　不同实验单位间的条件比较　·　1

原句按来源体裁分组。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5)　分页文本　本轮定位

> The dataset contains approximately the same number of samples from academic and news genres, and fewer samples from fiction and conversation, as shown in Table 1.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19)　分页文本　本轮定位

> Table 11: Model accuracy in different genres when the models achieve their best performance in the paraphrase judgement and paraphrase generation tasks.

### B2　同一实验单位的配对与重复测量　·　1

固定三元组在各模型和提示上施测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　本轮定位

> We tested LLaMA-13B and 30B, and GPT-3.5 in each of the 6 conditions, using 3 prompts for each condition (the prompts are listed in Appendix E).

### B3　混合设计　·　1

原句体裁在题间、不同模型在题内。两任务语料不完全相同。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　本轮定位

> We tested LLaMA-13B and 30B, and GPT-3.5 in each of the 6 conditions, using 3 prompts for each condition (the prompts are listed in Appendix E).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8)　分页文本　本轮定位

> The association between genre or POS and model performance tends to differ per model and task. The fiction genre, for example, is the easiest for the LLaMA models in paraphrase generation; yet it is the most difficult for GPT-3.5 in the generation task and for LLaMA-30B in the judgement task.

### B4　因子设计　·　1

判断单位和提示层级交叉。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　本轮定位

> For both Word-judgement and Sentencejudgement setups, we further investigate whether it makes a difference if the model is explicitly “told” that the task is to paraphrase a metaphor or not. This results in three further conditions: Implicit (not mentioning metaphor in the prompt), Metaphor-Sent (revealing that the reference sentence contains a metaphor), and Metaphor-Word (revealing that the specific highlighted word in the sentence is metaphorically used).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　本轮定位

> We tested LLaMA-13B and 30B, and GPT-3.5 in each of the 6 conditions, using 3 prompts for each condition (the prompts are listed in Appendix E).

### B5　主效应　·　1

每组准确率跨三种模板求均值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　本轮定位

> Table 2: Mean (SD) accuracies across 3 prompts for each paraphrase judgement condition.

### B6　交互作用　·　1

明确比较小说在不同模型上的排序逆转。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=8)　分页文本　本轮定位

> The association between genre or POS and model performance tends to differ per model and task. The fiction genre, for example, is the easiest for the LLaMA models in paraphrase generation; yet it is the most difficult for GPT-3.5 in the generation task and for LLaMA-30B in the judgement task.

### C1　随机化　·　1

随机抽200句复标。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5)　分页文本　原引保留

> From the 991 sentences for which inapt paraphrases were identified, we randomly selected 200 to be annotated by a second annotator.

### C3　恒定　·　1

语境除一个词外保持原样。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)　分页文本　原引保留

> A candidate paraphrase replaces the metaphorical word with another word, so that the resulting sentence is the same as the reference sentence except for that one word, therefore representing a lexical substitution task. An apt paraphrase shows correct

### C4　匹配　·　1

不同候选仅改一个词并同样保证语法成立。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=9)　分页文本　原引保留

> metaphorical word is the only difference between a reference sentence and a candidate paraphrase. This setup makes it possible to examine whether LLMs indeed perform metaphor interpretation or resort to lexical similarity when they encounter

### E1　位置与顺序偏差　·　1

描述A/B位置选取频数近似，未作位置交换。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　本轮定位

> LLaMA-13B, on the other hand, tends to assume that the two given candidates always contain one apt and one inapt paraphrase. Nonetheless, it did not seem capable of distinguishing the two, as it made a similar number of Option A and Option B predictions.

### E4　任务目的线索对回答的影响　·　1

隐含与明示隐喻条件专查任务线索。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　原引保留

> it makes a difference if the model is explicitly “told” that the task is to paraphrase a metaphor or not. This results in three further conditions: Implicit (not mentioning metaphor in the prompt), Metaphor-Sent (revealing that the reference sentence contains a metaphor), and Metaphor-Word (revealing that the specific highlighted word in the sentence is metaphorically used). The Implicit condition corresponds best to the real-life

### E5　提示编制与评分线索的影响　·　1

共用标注说明并培训第二位专家。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5)　分页文本　本轮定位

> We explained the annotation process to the second annotator through a meeting and the guidelines in Appendix C.

### E6　天花板与地板效应　·　1

明确检查机会基线，多数判断条件低于机会水平。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　原引保留

> random baseline achieves an accuracy of 0.25, as there is always only one correct option out of the given four. The performance of all three models was below the random baseline in most cases, except for LLaMA-13B in the Word-judgement tasks and LLaMA-30B in the Metaphor-Word condition of the Sentence-judgement task. Meanwhile, the

### F1　统计结论效度　·　1

标准差与显著性标记，未给完整检验说明。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　原引保留

> Table 2 shows the mean accuracy and standard deviation for each model in each condition.

### F2　内部效度　·　1

构造对应源域干扰以排除字面相似替代解释。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=9)　分页文本　原引保留

> metaphorical word is the only difference between a reference sentence and a candidate paraphrase. This setup makes it possible to examine whether LLMs indeed perform metaphor interpretation or resort to lexical similarity when they encounter

### F3　构念效度　·　1

众包重复、专家验证与γ。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=5)　分页文本　本轮定位

> The Gwet’s gamma coefficient for the agreement between the two expert annotators is 0.84.

### F4　外部效度　·　1

不同家族，限间接单词隐喻。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=2)　分页文本　原引保留

> Using this dataset, we tested the metaphor understanding capabilities of LLaMA-13B, 30B, and GPT-3.5 zero-shot in two tasks: paraphrase judgement and paraphrase generation, as illustrated in Figure 2. Our results show that both tasks are challenging for the models. In particular, the models are

### G1　分析单位　·　1

按三元组及原句区分任务，按模板取均值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　原引保留

> We tested LLaMA-13B and 30B, and GPT-3.5 in each of the 6 conditions, using 3 prompts for each condition (the prompts are listed in Appendix E).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　原引保留

> Table 2 shows the mean accuracy and standard deviation for each model in each condition. The random baseline achieves an accuracy of 0.25, as

### G3　材料作为随机效应　·　1

表10按正确和错误的隐喻样本检验新颖度差异，材料层推断但未说明嵌套。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19)　分页文本　本轮定位

> Table 10: Mean novelty scores of metaphor samples that each model gives correct/incorrect answers when it achieves its respective highest performance in the paraphrase judgement and paraphrase generation tasks. All standard deviations are 0.20 ± 0.01. Boldface denotes that the difference between correct and incorrect answers is statistically significant.

### G5　研究者自由度　·　1

排词表外词与稀疏类，选最优配置做误差分析。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=18)　分页文本　本轮定位

> Like in F.1, the statistics are based on the best performance of each model.

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=20)　分页文本　本轮定位

> Accuracies for adverb metaphors in the paraphrase judgement task are disregarded as the task only includes 10 adverb samples.

### J1　模型作答与裁判评分的位置偏差　·　1

直接核查模型A/B预测数相近，未旋转候选，不能分离内容影响。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　本轮定位

> LLaMA-13B, on the other hand, tends to assume that the two given candidates always contain one apt and one inapt paraphrase. Nonetheless, it did not seem capable of distinguishing the two, as it made a similar number of Option A and Option B predictions.

### J6　提示敏感性　·　1

每条件等义提示三种并比较波动。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　原引保留

> We tested LLaMA-13B and 30B, and GPT-3.5 in each of the 6 conditions, using 3 prompts for each condition (the prompts are listed in Appendix E).

### J8　解码采样与随机波动　·　1

首步明确只生成一个词元，再补全，无温度等报告。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　本轮定位

> We first let the models generate a single token— this allowed us to access the models’ ranking of all tokens in their vocabulary. Of these, we selected the ones that match human annotations and let the models complete them into words. The completions were then compared with human annotations to determine the rank of each expected answer.

### J10　分词效应　·　1

首词元与完整词分两步核对。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　本轮定位

> We first let the models generate a single token— this allowed us to access the models’ ranking of all tokens in their vocabulary. Of these, we selected the ones that match human annotations and let the models complete them into words. The completions were then compared with human annotations to determine the rank of each expected answer.

### J14　结构化输出与格式约束　·　1

ABCD槽和不同模型的单词填空位置。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=19)　分页文本　本轮定位

> Table 8: Prompts for the paraphrase generation task. The blank (___) denotes the place where models are asked to provide their answers: The LLaMA models append answer after the left quotation mark (“) while GPT-3.5 inserts answer between the two asterisks (∗). The blank itself is not part of the prompts.

### J16　模型作为被试的范式定位　·　1

对照人机同义替换偏好及解释。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=7)　分页文本　原引保留

> The purpose of this task is to compare model and human performance in paraphrasing metaphorically used words. The prompts were thus designed to be semantically close to the instructions in our crowdsourcing task (Section 4). The model answers were generated in two steps (see Figure 5). We first let the models generate a single token— this allowed us to access the models’ ranking of all tokens in their vocabulary. Of these, we selected the ones that match human annotations and let the

### J19　评估可复现性与版本依赖　·　1

GPT使用text-davinci-003。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_054.pdf#page=6)　分页文本　原引保留

> We evaluated LLaMA-13B, LLaMA-30B, and GPT-3.5 (text-davinci-003) on two tasks: (Task 1) paraphrase judgement, which requires

