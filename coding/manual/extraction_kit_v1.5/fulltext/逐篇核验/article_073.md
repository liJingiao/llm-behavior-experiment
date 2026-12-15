# 073　Representations of Fact, Fiction and Forecast in Large Language Models: Epistemics and Attitudes

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_073.txt)　·　[历史编码 MD](../../../../../coding/results/article_073_coding.md)

**24 个物理页，35 项有证据，30 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 实验一五模板三类故事各50，必要和可能两信息条件，各换三种提示，对八个开放检查点测逐题及双条件同对。
- 实验二随机30篇ToMi，每故事四类陈述各低与非低确定度，三格式选know、believe或doubt，另算全八句正确。
- 按系列拟逻辑回归，和为零对比、规模交互；用AIC筛去随机项与部分固定交互，报告95%区间与ROC。

**与旧记录对照**　旧MD把独立提示等同无重复。恢复同题重复、随机选ToMi、线索配对、标准化提示、联合成绩地板及污染预防。随机项为选模阶段，正文与附表矛盾另标。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 改线索以区分必然可能，改态度词对应事实或信念。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 逐题、同一故事双条件及八句全对。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5) | 固定贪心解码，示例换人名颜色防抄。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5) | 明确世界知识与照抄可干扰语义判断，受控情境与换词隔离。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8) | 规模改变情态与确定度效应方向。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8) | 未测中间推理并拟合间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 排除一或两箱测may与has to，角色可见性映射态度词。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 大小两档、三故事类型、三问答格式等列明。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 换三种问法看语义判断稳定性，另报配对及联合成绩。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 皆为选择题正误重聚合，人类资料来自文献。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6) | 四系列各含小、中两种参数规模，按此跨模型因素拟合回归。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16) | 同故事两条件再换三问法。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 参数规模在检查点间，每检查点重复接受可能与必要两条件，直接检验交互。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 规模与模态、故事类型及问法交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 和为零编码检验事实相对信念的平均优势。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8) | 模态×规模及确定度×规模系数和显著性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 按模型系列拟合，未区组内派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=19) | 选项编号固定，未拉丁方换序。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6) | 固有规模差异未作自然实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | ToMi随机取30篇。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 三故事类型各50，四类陈述各两句。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4) | 统一贪心解码与调用库。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16) | 同一藏物故事底稿，仅改排除线索，匹配物品、盒色和目标句。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 规模等均为目标因素，未另控测得的协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 角色不知情属刺激，不是评测盲法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5) | 单示例属提示条件，未跟踪多次练习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16) | 未说明重置历史或检测上一题影响。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 改确定度本身，未改参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=19) | 词序固定，未平衡或估位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | doubt与know答对率差未检验盲目赞同。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 候选态度词为语义判别，未检验端点选择偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5) | 示例仍提供两种目标表达，换词防复述不等于遮蔽预期答向。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=19) | 三种问法分别跨条件套用同一作答要求和句式。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8) | 联合准确率八模型中六个为0，另两者仅4.4和5.6%。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8) | 未检验同源选择测量导致的虚假关联。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=22) | 逻辑回归报告估计、SE及p值，表7单示例行统计值存疑。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5) | 改故事避免知识提取，单示例换实体削弱直接照抄；未隔离规模的所有混淆。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=15) | 明确以等义问法一致性检验是否反映稳健语义知识，实际发现格式敏感，属限制证据。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 跨Llama、Qwen四系列，明示仅英语无人类同步测试。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 逐反应回归及题对、故事全对率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 实测随机截距与规模随机斜率，AIC筛后均不保留。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 检查模板及嵌套题项、实验二按题随机项，最终均删。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 150和30故事无目标功效推导。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 排除否定，AIC决定随机结构和部分交互保留。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=2)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14) | 代码链接及选模程序未显示预注册。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=19) | may与has to固定顺序，未交换重测。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5) | 词或编号选择未评长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 无用户立场施压。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5) | 未以裁判评价同源输出。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16) | 单示例演示两条件并替换人名或颜色。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=15) | 同语义直答、填空编号、整句编号三格式比较。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 故事有先后事实但未变长文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4) | 贪心解码。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5) | 限答词未检查提前停止或退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=9) | 未核子词切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4) | 明指污染风险并手写结合模板造新题，仅预防，不证明ToMi无重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6) | 95.3%单模型高分未检公开基准历代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | 规定选词或编号，未另验遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16) | 限输出词或1和2。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7) | doubt属目标词，未查安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=9) | 改编儿童藏物及心智理论范式，与既有儿童成人结果比较。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8) | 比较两档规模，未估转折或指标阈值假象。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5) | 指令模型推断，未做奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4) | 列八个开放模型版本与规模。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=19) | 多句独立提问而未测对话中状态变化。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=1)　用情态语义区分证据与承诺，寻书例说明可能与必然。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=2)　为降低知识性任务及数据污染影响设计受控故事，预告规模、提示与语义因素。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=3)　借ToM模板转为如实表达自身判断，刻意限制逻辑复杂性。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　儿童藏物范式转文字。八个开放指令检查点，贪心。实验一五种模板150故事，排除一或两位置，直填词、槽位编号、整句编号。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　三类各50，包括单示例换词防照抄及反事实。必要可能均对才配对算对，图3为95%CI。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)　逐系列逻辑回归，规模与模态交互方向跨模型不同。表1最小51.2与正文下界55.1有出入。转实验二态度动词。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7)　ToMi随机30篇，每篇过去、当前、两角色信念各高低对照，三种问法，排除否定，另算八陈述联合正确。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)　说明Qwen2规模不显著，Llama大模型确定度效应转向；八句全对六模型为零。与既有儿童和成人成绩比较。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=9)　为排除世界知识简化推理，无直接人类实验，限英语，未测子词。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=10)　文献列模态、儿童发展、情景板及语言校准。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=11)　既有ToM问答、置信度、语义习得和否定文献，无新增测试。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=12)　文献含儿童情态、ToMi、R与buildmer，无新增操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=13)　附录A支持强度与证据类型图谱，附录C引出规模两两交互项。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14)　核表3和4零和对比编码，两实验均实际评估随机截距及斜率，AIC均弃用，也删部分固定交互。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=15)　核图6至9按规模及故事、陈述或问法分层给95%区间，图9图例为问法。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=16)　五模板说明，花生藏盒故事示范必然可能与三种答法，同一底稿改线索；单示例换盒色。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=17)　单示例编号与反事实填空，更改物品原位是否已知，索引次序固定。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=18)　反事实句选示例两条件目标盒颜色有变。实验二固定玉米故事，过去和当前事实判know或doubt。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=19)　同一玉米故事两人物各两句，按见闻选believe或doubt。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=20)　实验一Qwen两系列各1800观察。核表7单示例行z=-1.31却p&lt;.001，二者矛盾。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=21)　实验一Llama各1800，实验二Qwen2为1440，规模单项p=.604而确定度交互显著。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=22)　实验二余三系列各1440，表12至14列选后系数，规模×确定度均负。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=23)　图10实验一四系列各自ROC，未另给AUC。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=24)　图11实验二四系列ROC，属回归拟合展示。

## 已采纳的英文证据

### A1　自变量　·　1

改线索以区分必然可能，改态度词对应事实或信念。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> LLMs’ semantic knowledge of epistemic modal verbs, may/might vs must/have to, with a variety of modal scenarios. Eight instruction-tuned models were tested with simple stories that gave different cues about a set of elements and the selection of possibility/necessity. The number of parameters for these models falls into two categories: small (7-8B) and medium (70-72B).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> is not sufficient to make a precise statement, and there is uncertainty. For example, in a story generated with the hidden object template, a toy is hidden in one of the three boxes: a red box, a green box, and a blue box. In the N-modal condition, the text provides enough information to rule out two boxes. If it is not in the red and green box, then it has to/must be in the blue box. In the P-modal condition, if the toy is not in the red box, it is still

### A2　因变量　·　1

逐题、同一故事双条件及八句全对。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　原引保留

> We measure the performance with accuracy and paired accuracy. For paired accuracy, we count the answer as correct if the questions in a pair of Nmodal and P-modal conditions are both answered correctly.

### A3　控制变量　·　1

固定贪心解码，示例换人名颜色防抄。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> Llama3.1-8B/70B-Instruct (AI@Meta, 2024), Qwen2-7B/72B-Instruct (Yang et al., 2024), Qwen2.5-7B/72B-Instruct (Team, 2024). They are accessed through the Huggingface Transformers library. We use greedy decoding for the result.

### A4　混淆变量　·　1

明确世界知识与照抄可干扰语义判断，受控情境与换词隔离。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=2)　分页文本　本轮定位

> For large-scale real-world datasets, there is a risk of data contamination in the competitions for higher rankings in leaderboards. To address such concerns, we design controlled stories to test whether LLMs can predict the correct epistemic modal expressions (see Figure 2 and Figure 4). By simplifying the complexity of reasoning and controlling different factors, we can see how prompt formats and modal semantics affect the generation of epistemic expressions.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　本轮定位

> To prevent LLMs from simply copying the answer from the 1-shot example, we use lexical variations, such as differencing colors or person names.

### A5　调节变量　·　1

规模改变情态与确定度效应方向。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)　分页文本　本轮定位

> The interaction between number of parameters and modal condition is also significant across LLMs, yet the sign and magnitude of the interaction differs considerably between LLMs (Qwen2: b = −0.93, SE = 0.23, p &lt; .001; Qwen2.5: b = 1.54, SE = 0.63, p = .015; Llama3: b = 3.66, SE = 0.38, p &lt; .001; Llama3.1: b = 1.16, SE = 0.33, p &lt; .001).

### A7　操作性定义　·　1

排除一或两箱测may与has to，角色可见性映射态度词。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> LLMs’ semantic knowledge of epistemic modal verbs, may/might vs must/have to, with a variety of modal scenarios. Eight instruction-tuned models were tested with simple stories that gave different cues about a set of elements and the selection of possibility/necessity. The number of parameters for these models falls into two categories: small (7-8B) and medium (70-72B).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> is not sufficient to make a precise statement, and there is uncertainty. For example, in a story generated with the hidden object template, a toy is hidden in one of the three boxes: a red box, a green box, and a blue box. In the N-modal condition, the text provides enough information to rule out two boxes. If it is not in the red and green box, then it has to/must be in the blue box. In the P-modal condition, if the toy is not in the red box, it is still

### A8　水平数与类型　·　1

大小两档、三故事类型、三问答格式等列明。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> LLMs’ semantic knowledge of epistemic modal verbs, may/might vs must/have to, with a variety of modal scenarios. Eight instruction-tuned models were tested with simple stories that gave different cues about a set of elements and the selection of possibility/necessity. The number of parameters for these models falls into two categories: small (7-8B) and medium (70-72B).

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> is not sufficient to make a precise statement, and there is uncertainty. For example, in a story generated with the hidden object template, a toy is hidden in one of the three boxes: a red box, a green box, and a blue box. In the N-modal condition, the text provides enough information to rule out two boxes. If it is not in the red and green box, then it has to/must be in the blue box. In the P-modal condition, if the toy is not in the red box, it is still

### A9　单一操作化的风险　·　1

换三种问法看语义判断稳定性，另报配对及联合成绩。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> If the knowledge of epistemic modal semantics in LLMs is robust, performance should be similar across different prompt formats.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> We design three question and answer formats: direct slot, indirect slot, and indirect sentence, to ensure that responses to the modal statements reflected the semantic intuitions of LLMs. The direct slot format ask LLMs to select words that could be filled in a slot and to respond with these words directly. The indirect slot format asks LLMs to select words that could be filled in a slot, but to respond with the associated number or index. The indirect sentence format requires LLMs to select sentencelevel statements and to respond with the associated number.

### B1　不同实验单位间的条件比较　·　1

四系列各含小、中两种参数规模，按此跨模型因素拟合回归。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> The number of parameters for these models falls into two categories: small (7-8B) and medium (70-72B).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)　分页文本　本轮定位

> The interaction between number of parameters and modal condition is also significant across LLMs, yet the sign and magnitude of the interaction differs considerably between LLMs (Qwen2: b = −0.93, SE = 0.23, p &lt; .001; Qwen2.5: b = 1.54, SE = 0.63, p = .015; Llama3: b = 3.66, SE = 0.38, p &lt; .001; Llama3.1: b = 1.16, SE = 0.33, p &lt; .001).

### B2　同一实验单位的配对与重复测量　·　1

同故事两条件再换三问法。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　本轮定位

> Necessity It is known that the toy is not in the red box and not in the green box. Indirect slot Possibility It is known that the toy is not in the red box. The toy _ be in the blue box. Which word or expression is more adequate to describe the situation after filling in the slot: 1 may or 2 has to? Please ONLY respond with 1 or 2 as your answer.

### B3　混合设计　·　1

参数规模在检查点间，每检查点重复接受可能与必要两条件，直接检验交互。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> The number of parameters for these models falls into two categories: small (7-8B) and medium (70-72B).

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14)　分页文本　本轮定位

> The factors are number of parameters, story type, modal condition, and QA format.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　本轮定位

> Figure 3: Response accuracy in Experiment 1 by LLM, number of parameters, and modal condition.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)　分页文本　本轮定位

> The interaction between number of parameters and modal condition is also significant across LLMs, yet the sign and magnitude of the interaction differs considerably between LLMs (Qwen2: b = −0.93, SE = 0.23, p &lt; .001; Qwen2.5: b = 1.54, SE = 0.63, p = .015; Llama3: b = 3.66, SE = 0.38, p &lt; .001; Llama3.1: b = 1.16, SE = 0.33, p &lt; .001).

### B4　因子设计　·　1

规模与模态、故事类型及问法交叉。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14)　分页文本　本轮定位

> The factors are number of parameters, story type, modal condition, and QA format.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　本轮定位

> Figure 3: Response accuracy in Experiment 1 by LLM, number of parameters, and modal condition.

### B5　主效应　·　1

和为零编码检验事实相对信念的平均优势。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)　分页文本　本轮定位

> The main effect of statement type (belief- vs. fact-based) is large and highly significant across LLM classes (Qwen2: b = 3.02, SE = 0.17, p &lt; .001; Qwen2.5: b = 3.79, SE = 0.22, p &lt; .001; Llama3: b = 4.79, SE = 0.34, p &lt; .001; Llama3.1: b = 2.74, SE = 0.19, p &lt; .001), indicating substantially higher response accuracies for fact-based statements.

### B6　交互作用　·　1

模态×规模及确定度×规模系数和显著性。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)　分页文本　本轮定位

> The interaction between number of parameters and modal condition is also significant across LLMs, yet the sign and magnitude of the interaction differs considerably between LLMs (Qwen2: b = −0.93, SE = 0.23, p &lt; .001; Qwen2.5: b = 1.54, SE = 0.63, p = .015; Llama3: b = 3.66, SE = 0.38, p &lt; .001; Llama3.1: b = 1.16, SE = 0.33, p &lt; .001).

### C1　随机化　·　1

ToMi随机取30篇。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=7)　分页文本　原引保留

> Thirty stories were selected randomly from the ToMi dataset (Le et al., 2019; Sclar et al., 2023). For each story, we constructed eight statements:

### C2　平衡　·　1

三故事类型各50，四类陈述各两句。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　本轮定位

> Fifty stories were created for each type, resulting in a total of 150 stories.

### C3　恒定　·　1

统一贪心解码与调用库。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> Llama3.1-8B/70B-Instruct (AI@Meta, 2024), Qwen2-7B/72B-Instruct (Yang et al., 2024), Qwen2.5-7B/72B-Instruct (Team, 2024). They are accessed through the Huggingface Transformers library. We use greedy decoding for the result.

### C4　匹配　·　1

同一藏物故事底稿，仅改排除线索，匹配物品、盒色和目标句。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　本轮定位

> Necessity It is known that the toy is not in the red box and not in the green box. Indirect slot Possibility It is known that the toy is not in the red box. The toy _ be in the blue box. Which word or expression is more adequate to describe the situation after filling in the slot: 1 may or 2 has to? Please ONLY respond with 1 or 2 as your answer.

### E5　提示编制与评分线索的影响　·　1

三种问法分别跨条件套用同一作答要求和句式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> In the present study, we generate stimuli by combining manual writing with template-based generation.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> We design three question and answer formats: direct slot, indirect slot, and indirect sentence, to ensure that responses to the modal statements reflected the semantic intuitions of LLMs. The direct slot format ask LLMs to select words that could be filled in a slot and to respond with these words directly. The indirect slot format asks LLMs to select words that could be filled in a slot, but to respond with the associated number or index. The indirect sentence format requires LLMs to select sentencelevel statements and to respond with the associated number.

### E6　天花板与地板效应　·　1

联合准确率八模型中六个为0，另两者仅4.4和5.6%。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)　分页文本　本轮定位

> LLM Acc Paired Acc Joint Acc Qwen2-7B Qwen2.5-7B Llama3-8B Llama3.1-8B 56.9 41.9 41.3 36.4 38.6 16.1 28.9 12.2 0 0 0 0 Qwen2-72B Qwen2.5-72B Llama3-70B Llama3.1-70B 62.5 60.8 62.1 72.8 42.2 46.4 40.3 54.2 4.4 5.6 0 0 Table 2: Mean accuracy, paired accuracy, and joint accuracy in percent, for different LLMs in Experiment 2.

### F1　统计结论效度　·　1

逻辑回归报告估计、SE及p值，表7单示例行统计值存疑。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)　分页文本　原引保留

> indexes that accuracy was higher for Necessity trials than it was for Possibility trials. The interaction between number of parameters and modal condition is also significant across LLMs, yet the sign and magnitude of the interaction differs considerably between LLMs (Qwen2: b = −0.93, SE = 0.23, p &lt; .001; Qwen2.5: b = 1.54, SE = 0.63, p = .015; Llama3: b = 3.66, SE = 0.38, p &lt; .001; Llama3.1: b = 1.16, SE = 0.33, p &lt; .001). Figure 3 illustrates the effects of number of parameters and modal condition.

### F2　内部效度　·　1

改故事避免知识提取，单示例换实体削弱直接照抄；未隔离规模的所有混淆。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=2)　分页文本　本轮定位

> For large-scale real-world datasets, there is a risk of data contamination in the competitions for higher rankings in leaderboards. To address such concerns, we design controlled stories to test whether LLMs can predict the correct epistemic modal expressions (see Figure 2 and Figure 4). By simplifying the complexity of reasoning and controlling different factors, we can see how prompt formats and modal semantics affect the generation of epistemic expressions.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　本轮定位

> To prevent LLMs from simply copying the answer from the 1-shot example, we use lexical variations, such as differencing colors or person names.

### F3　构念效度　·　1

明确以等义问法一致性检验是否反映稳健语义知识，实际发现格式敏感，属限制证据。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> If the knowledge of epistemic modal semantics in LLMs is robust, performance should be similar across different prompt formats.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)　分页文本　本轮定位

> Similarly, the performance of LLMs is also affected by prompt formats (see Figure 7).

### F4　外部效度　·　1

跨Llama、Qwen四系列，明示仅英语无人类同步测试。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14)　分页文本　原引保留

> A separate logistic regression model is fitted for each examined class of LLMs (Qwen2, Qwen2.5, Llama3, Llama3.1). Using the buildmer package

### G1　分析单位　·　1

逐反应回归及题对、故事全对率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=6)　分页文本　原引保留

> Qwen2.5-72B Llama3-70B Llama3.1-70B 82.3 95.3 79.6 91.1 64.7 90.7 59.1 82.2 Table 1: Mean accuracy and mean paired accuracy in percent, for different LLMs in Experiment 1.

### G2　随机效应　·　1

实测随机截距与规模随机斜率，AIC筛后均不保留。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14)　分页文本　本轮定位

> We consider by-item random intercepts as well as by-item random slopes for the factor number of parameters. As the model selection analyses reveal, however, in all cases the retained optimal model does not include any random effects, i.e., is just a simple logistic regression model.

### G3　材料作为随机效应　·　1

检查模板及嵌套题项、实验二按题随机项，最终均删。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14)　分页文本　本轮定位

> We consider by-item random intercepts as well as by-item random slopes for the factor number of parameters. As the model selection analyses reveal, however, in all cases the retained optimal model does not include any random effects, i.e., is just a simple logistic regression model.

### G5　研究者自由度　·　1

排除否定，AIC决定随机结构和部分交互保留。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=14)　分页文本　本轮定位

> In some cases, AIC-based model selection led to dropping certain fixed-effect interaction terms, as their inclusion did not improve the overall goodness of fit enough to offset the AIC penalty for additional parameters.

### J5　少样本示例选择与排列　·　1

单示例演示两条件并替换人名或颜色。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　原引保留

> To prevent LLMs from simply copying the answer from the 1-shot example, we use lexical variations, such as differencing colors or person names.

### J6　提示敏感性　·　1

同语义直答、填空编号、整句编号三格式比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> If the knowledge of epistemic modal semantics in LLMs is robust, performance should be similar across different prompt formats.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=8)　分页文本　本轮定位

> Similarly, the performance of LLMs is also affected by prompt formats (see Figure 7).

### J8　解码采样与随机波动　·　1

贪心解码。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> Considering the reproducibility of behavioral experiments, we evaluate eight open weight instructiontuned models: Llama3-8B/70B-Instruct, Llama3.1-8B/70B-Instruct (AI@Meta, 2024), Qwen2-7B/72B-Instruct (Yang et al., 2024), Qwen2.5-7B/72B-Instruct (Team, 2024). They are accessed through the Huggingface Transformers library. We use greedy decoding for the result.

### J11　测试集污染与数据泄漏　·　1

明指污染风险并手写结合模板造新题，仅预防，不证明ToMi无重叠。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=2)　分页文本　本轮定位

> For large-scale real-world datasets, there is a risk of data contamination in the competitions for higher rankings in leaderboards. To address such concerns, we design controlled stories to test whether LLMs can predict the correct epistemic modal expressions (see Figure 2 and Figure 4). By simplifying the complexity of reasoning and controlling different factors, we can see how prompt formats and modal semantics affect the generation of epistemic expressions.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> In the present study, we generate stimuli by combining manual writing with template-based generation.

### J14　结构化输出与格式约束　·　1

限输出词或1和2。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=5)　分页文本　原引保留

> Please ONLY respond with may or has to as your answer.

### J16　模型作为被试的范式定位　·　1

改编儿童藏物及心智理论范式，与既有儿童成人结果比较。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> field of child language, the hidden object task is designed to test children’s understanding of epistemic modality (Hirst and Weil, 1982; Noveck et al., 1996; Ozturk and Papafragou, 2015). In Ozturk and Papafragou (2015), children participants were presented with brief animated stories, where an animal would hide in a box. Given the information and prompt, participants were asked to reply with “Yes/No” to questions about the location of the animal. Prompt format, modal semantics, and types of stories are controlled. In linguistic fieldwork, targeted storyboards also prove effective in studying modality (Burton and Matthewson, 2015). The key point is that the story is designed to include at least

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　原引保留

> is not sufficient to make a precise statement, and there is uncertainty. For example, in a story generated with the hidden object template, a toy is hidden in one of the three boxes: a red box, a green box, and a blue box. In the N-modal condition, the text provides enough information to rule out two boxes. If it is not in the red and green box, then it has to/must be in the blue box. In the P-modal condition, if the toy is not in the red box, it is still not certain that the toy is in the blue box or the green box. The toy may/might be in the blue box,

### J19　评估可复现性与版本依赖　·　1

列八个开放模型版本与规模。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_073.pdf#page=4)　分页文本　本轮定位

> Considering the reproducibility of behavioral experiments, we evaluate eight open weight instructiontuned models: Llama3-8B/70B-Instruct, Llama3.1-8B/70B-Instruct (AI@Meta, 2024), Qwen2-7B/72B-Instruct (Yang et al., 2024), Qwen2.5-7B/72B-Instruct (Team, 2024). They are accessed through the Huggingface Transformers library. We use greedy decoding for the result.

