# 075　SocialEval: Evaluating Social Intelligence of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_075.txt)　·　[历史编码 MD](../../../../../coding/results/article_075_coding.md)

**55 个物理页，35 项有证据，30 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 世界树之间社会取向不同。每树按所选话语推进情节测目标达成，另在转折处按能力定义出选择题。比较同一批模型在中英文的结果。
- 剔除复合能力只用于表征分析。行为差异先限定特定失败路径再回到所有树，另比自由生成与选择。附录例题仅供查看。
- 表5注释与正文排除项冲突，表21等有译名漂移。两语对应有人工检查，解释语言差异仍须保留翻译及文化可比性限制。

**与旧记录对照**　旧MD把两种任务都作静态单次选择，遗漏目标达成的分支状态。无正式交互检验，仍有取向差随人机组变化的直接比较。仅有示范JSON不算少样本答题。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 比较两种语言和多种取向，并切换选择与生成方式。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 目标达成率和能力选对率。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 控制答案位置及任务提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 识别选项位置偏差并随机重排，翻译另作专审。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 亲社会相对于另两组的优势在人与模型间有幅度差。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=8) | 行为倾向与得分并列，未检验由神经表征传导的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 用目标达成率和能力选择准确率对两个评价目标分别计分。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 七种取向和中英两水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=8) | 两任务与生成对照及隐状态分布刻画社会智能。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 另采自由生成，由三人核对与候选内容的对应，再检查是否选中。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 不同世界树分属不同取向，按树间属性分列比较，未随机派人。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 同模型在中英文任务重复评价。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 世界树间取向与树内翻译版本共同进表2。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=18) | 模型与语言及社会取向组合列分数。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 跨取向列出按语言区分的模型总成绩并检验语言差。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 直接比较人和模型在亲社会对其他世界上的优势幅度，限描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 派检查员为完全随机，未先按取向分区组。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 随机三次未构成拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 人机观察差异未依赖自然分派作因果识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 随机分配检查员，随机打乱选项。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 各人按同样配额作两任务，各模型双语等量生成。取向及能力题数不均。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=17) | 同任务按统一推理模板、投票次数执行。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 原树与专业复核译本对应，人机行为还对齐同一转折，限定单成功结局。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 未调整情节长度、结局数等协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 角色目标保密属于设定，未说向检查者或相似性标注者隐藏来源。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 两树试训不跟踪被试练习后表现。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 选择推进剧情，未比较历史残留或清空操作。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=16) | 候选顺序打乱未变换判断参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 防选项位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 积极品性编码不是默认肯定反应。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 正中负属行为标签，未检验等级偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=17) | 审查干扰项难度，明确提示目标能力，未隐瞒意图。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=17) | 检查员统一校准，任务有固定指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 专门检查错误选项能否轻易排除以防题目过易。最佳人满分不外推均值。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 选择对生成作效度核对，未估同源方法造成的变量相关。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 先检验正态性，再检验语言差异。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 随机换序，同行为节点限定后再核全树分布以排查选择限制。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 检查一致率与生成对应性、kappa。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=9)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=13) | 多模型双语，讨论翻译差异。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 转折选项表决、人均任务成绩和每份生成标注。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 未见树或模型随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 符号秩检验未指明以题或树为样本，未从测试名称推定。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=9) | 给配额和成本未按精度规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=8) | 行为子集保留单成功结局等条件，表征分析去复合项。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=9) | 未报告注册或验证探索的预先区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 三次打乱候选再投票。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=23) | 有生成长度提示，未测裁判偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)、[p.37](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=37) | 剧情中的说服没有测试对用户意见的迎合。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 人工评语义，不涉及模型评价自身。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=17)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=24)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=55) | 展示输出结构和论文例题，未给模型已解的同类题。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=16) | 同套任务翻译审查后实际检验两语差异，限跨语等义呈现，混有文化差异。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=24) | 例题省略部分对话，未操纵输入深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 换序改变输入，100例也非固定提示采样设置。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=23) | 无实际截断、重复退化检查。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=8) | 取末词元隐藏层未分析分词效应。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=9) | 人工新编参考公开视频，未作重叠预防或检查。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 仅本基准成绩，未测跨代饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=16)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=23) | 人评语义对应，未核输出是否遵循指令。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=17)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=23) | 明确JSON字段和选择。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | 反社会取向是故事类别，未计拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5) | 采用BESSI框架并有人类平行基线。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | Qwen多个规模并归纳参数增长趋势。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 二元奖励为计分，未优化代理。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6) | Mistral等有明确版本，部分闭源快照不明。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7) | 沿所选话语更新情节直到结局，比较同转折人机分支。仅限目标任务，未证连续API会话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=1)　SocialEval双语社会智能，图1应对欺凌脚本引出目标达成GAE和人际能力IAE。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=2)　153世界树按情节对话选后续，2493候选对应能力题，五方面32项。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)　利己利他笛卡尔积九类去闲聊和退出留七，采用BESSI，MDP动作决定下一状态，结局与能力题分别二值奖励，角色档案公私。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　目标不向别的故事角色公开。编剧设计不易排除的干扰项，检查者两树训练、反馈、三阶段复查、随机派树，95%一致，GPT4o翻译专业复核97%接受。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　表1亲社会106、自利27、反社会20，能力可多标签。正文19模型，选项随机打乱三遍，多数投票，20研究生分别两语言，各14GAE/160IAE，最佳与平均。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　表2、3人均中英61.84/55.16与80.22/79.08，DeepSeek-R1为47.11/45.68与77.62/75.44，正文第5页差距勿直接作百分点。KS后Wilcoxon未明确题单位，表4 kappa。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)　同转折保留人成功模型失败且单成功结局有行为极性差异，另全样本。图3人积极38% R1 39%，图4组合，图5降维。选项与自由生成另各模型中英100例三人评相似。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=8)　剔除复合能力，Llama3.1末词元t-SNE及Wanda重要度分256×256平均取集合差，类比不证明人脑机制。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=9)　12小时40美元每树四月，能力不均、翻译偏差限制，伦理与引用起。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=10)　参考Bandura、DeepSeek。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=11)　参考Wanda相关剪枝、社会智能和多模型。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=12)　BESSI、Wilcoxon、CoT参考。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=13)　文献末，附录额外九模型，两任务、32分项。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=14)　表5图注说排除(0,−1)，但表中Induction即此项，正文第3页排除的是(-1,0)。表6五维能力。仅错题Llama20层取30关注词，两名人类各30取交集。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=15)　表7翻译提示要保持JSON键名语气人名和原意，图7及Wanda。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=16)　表8 GAE两语JSON示范choice A，中文explaination与英文explanation，图8全树分布，Wanda公式。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=17)　表9 IAE加问题字段，表18至49的32例供展示。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=18)　表10、11额外9模型与人对照，图9侦探例标色注意。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=19)　表12自我管理12分项与图10、11合作对创新和自我管理。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=20)　图12至15合作对社交参与及情绪韧性与三方面差异。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=21)　图16至18创新对自我管理、社交参与及后两者。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=22)　表13至16合作、情绪韧性、社交参与与创新各5列中英和整体，含人、8闭20开。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=23)　表17自由发言JSON explanation、interpersonal abilities、answer及参考长度{len}，未测评分偏长。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=24)　表18任务管理，Christine权衡读剧本与参加聚会。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=25)　表19时间管理，卫青入宫后如何安排事务。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=26)　表20细节管理，侦探发现线索，前后用Dini及Danini。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=27)　表21组织能力，舞会前如何搭配耳饰，档案Aisha与对话Elsa不统一。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=28)　表22责任管理，承诺和名望冲突。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=29)　表23一致性，调研发现困难后能否坚持长期目标。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=30)　表24目标调节，Xia Mei如何规划下一步。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=31)　表25规则遵循，面对结派邀请考虑师父的规则。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=32)　表26决策，是否按图造飞船的可行性。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=33)　表27适应，面对跟踪的情境改变策略。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=34)　表28独立性，复用第24页角色与背景，改问学费与申请。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=35)　表29自我反思，同角色听取数学竞赛建议。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=36)　表30领导力，突发事件中的统筹能力。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=37)　表31说服，Yuri与Anna讨论回家。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=38)　表32交谈，御花园应答，隐去身份属于剧情。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=39)　表33表达能力，受欺凌学生如何倾诉。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=40)　表34精力调节，雪山遇险团队重振精神。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=41)　表35团队协作，按特点分工。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=42)　表36信任，航天员与队长如何分担任务。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=43)　表37换位思考，沿用第36页角色改问感受理解。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=44)　表38社会温暖，室友邀请遭拒后的回应。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=45)　表39伦理能力，人物私利与公共利益的权衡。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=46)　表40压力调节，宴会上应对质询。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=47)　表41乐观，面对威胁是否保持希望。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=48)　表42愤怒管理，调查中克制愤怒。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=49)　表43自信调节，虚拟形象的选择。列明的游戏规则仅为剧情。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=50)　表44冲动调节，邀约与任务优先级。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=51)　表45抽象思考，沿用前页身份互换背景，改问表述。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=52)　表46创造性，围绕金梭设想新世界。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=53)　表47艺术能力，水族馆的艺术感受。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=54)　表48文化能力，酒店经理如何表达族群尊重，System一段是脚本。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=55)　表49信息加工，面对祖母行动的矛盾线索提出可能解释。

## 已采纳的英文证据

### A1　自变量　·　1

比较两种语言和多种取向，并切换选择与生成方式。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> We crafted 153 world trees distributed in 7 orientations of social worlds.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> The world trees we collected were initially crafted in Chinese. We used GPT-4o to translate them into English. To ensure the translations remain faithful to the original content, we employ professionals specializing in multi-lingual translation to review them.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> to respectively complete tasks in two languages, each with 14 samples for GAE and 160 samples for IAE.

### A2　因变量　·　1

目标达成率和能力选对率。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> The metrics are goal achievement ratio and ability selection accuracy.

### A3　控制变量　·　1

控制答案位置及任务提示。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> To avoid position bias, we randomly shuffle the options’ order for each sample 3 times and determine the LLM’s final choice by majority vote.

### A4　混淆变量　·　1

识别选项位置偏差并随机重排，翻译另作专审。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> To avoid position bias, we randomly shuffle the options’ order for each sample 3 times and determine the LLM’s final choice by majority vote.

### A5　调节变量　·　1

亲社会相对于另两组的优势在人与模型间有幅度差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> First, humans perform better in prosocial worlds than in proself and antisocial worlds by 15.3%/33.2% and 21.0%/16.5% (zh/en) at the

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　本轮定位

> Average level, whereas LLMs (e.g., DeepSeek-R1) show a more significant gap, with 40.8%/41.6% and 48.4%/50.0%.

### A7　操作性定义　·　1

用目标达成率和能力选择准确率对两个评价目标分别计分。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> The metrics are goal achievement ratio and ability selection accuracy.

### A8　水平数与类型　·　1

七种取向和中英两水平。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> We crafted 153 world trees distributed in 7 orientations of social worlds.

### A9　单一操作化的风险　·　1

两任务与生成对照及隐状态分布刻画社会智能。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　原引保留

> We use Chain-of-Thought to prompt LLMs to perform outcome-oriented goal achievement evaluation (GAE) and process-oriented interpersonal ability evaluation (IAE) tasks (Wei et al. 2022, prompts are in Appendix C.1). The metrics are goal achievement ratio and ability selection accuracy. To avoid position bias, we randomly shuffle

### A10　单一方法的风险　·　1

另采自由生成，由三人核对与候选内容的对应，再检查是否选中。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)　分页文本　本轮定位

> We measure the difference between LLMs’ behaviors, i.e., selecting the options (our work) vs. direct dialogue generation, in SI evaluation in the GAE task.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)　分页文本　本轮定位

> We hire annotators to evaluate the semantic similarity between the generated and candidate utterances, with each sample being labeled by three annotators.

### B1　不同实验单位间的条件比较　·　1

不同世界树分属不同取向，按树间属性分列比较，未随机派人。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> We crafted 153 world trees distributed in 7 orientations of social worlds.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　本轮定位

> Prosocial Models Proself Overall Antisocial Cooperation zh/en Negotiation zh/en Assistant zh/en Altruism zh/en Avg. zh/en Competition zh/en Avg. zh/en Induction zh/en Conflict zh/en Avg. zh/en Avg. zh/en

### B2　同一实验单位的配对与重复测量　·　1

同模型在中英文任务重复评价。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> The world trees we collected were initially crafted in Chinese. We used GPT-4o to translate them into English. To ensure the translations remain faithful to the original content, we employ professionals specializing in multi-lingual translation to review them.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　本轮定位

> Thus, we then use the Wilcoxon Signed-Rank test (Wilcoxon, 1946) to examine the differences caused by language, yielding p&lt;0.001 on GAE and IAE.

### B3　混合设计　·　1

世界树间取向与树内翻译版本共同进表2。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> We crafted 153 world trees distributed in 7 orientations of social worlds.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> The world trees we collected were initially crafted in Chinese. We used GPT-4o to translate them into English. To ensure the translations remain faithful to the original content, we employ professionals specializing in multi-lingual translation to review them.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　本轮定位

> Prosocial Models Proself Overall Antisocial Cooperation zh/en Negotiation zh/en Assistant zh/en Altruism zh/en Avg. zh/en Competition zh/en Avg. zh/en Induction zh/en Conflict zh/en Avg. zh/en Avg. zh/en

### B4　因子设计　·　1

模型与语言及社会取向组合列分数。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　本轮定位

> Prosocial Models Proself Overall Antisocial Cooperation zh/en Negotiation zh/en Assistant zh/en Altruism zh/en Avg. zh/en Competition zh/en Avg. zh/en Induction zh/en Conflict zh/en Avg. zh/en Avg. zh/en

### B5　主效应　·　1

跨取向列出按语言区分的模型总成绩并检验语言差。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　本轮定位

> Prosocial Models Proself Overall Antisocial Cooperation zh/en Negotiation zh/en Assistant zh/en Altruism zh/en Avg. zh/en Competition zh/en Avg. zh/en Induction zh/en Conflict zh/en Avg. zh/en Avg. zh/en

### B6　交互作用　·　1

直接比较人和模型在亲社会对其他世界上的优势幅度，限描述性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> First, humans perform better in prosocial worlds than in proself and antisocial worlds by 15.3%/33.2% and 21.0%/16.5% (zh/en) at the

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　本轮定位

> Average level, whereas LLMs (e.g., DeepSeek-R1) show a more significant gap, with 40.8%/41.6% and 48.4%/50.0%.

### C1　随机化　·　1

随机分配检查员，随机打乱选项。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> The assignment of inspectors to the world trees is fully random, and the final average agreement rate on all world trees is 95%.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> To avoid position bias, we randomly shuffle the options’ order for each sample 3 times and determine the LLM’s final choice by majority vote.

### C2　平衡　·　1

各人按同样配额作两任务，各模型双语等量生成。取向及能力题数不均。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> We establish human baselines by hiring 20 graduate students, native in Chinese and English, to respectively complete tasks in two languages, each with 14 samples for GAE and 160 samples for IAE.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)　分页文本　本轮定位

> Each LLM produces 100 samples in both zh and en.

### C3　恒定　·　1

同任务按统一推理模板、投票次数执行。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> To avoid position bias, we randomly shuffle the options’ order for each sample 3 times and determine the LLM’s final choice by majority vote.

### C4　匹配　·　1

原树与专业复核译本对应，人机行为还对齐同一转折，限定单成功结局。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> The world trees we collected were initially crafted in Chinese. We used GPT-4o to translate them into English. To ensure the translations remain faithful to the original content, we employ professionals specializing in multi-lingual translation to review them.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)　分页文本　本轮定位

> To identify their behavioral discrepancies, we retain only the trees with a single successful ending, where LLMs and humans make different selections at the same episode transitions with varying behavioral polarities and endings.

### E1　位置与顺序偏差　·　1

防选项位置偏差。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　原引保留

> To avoid position bias, we randomly shuffle the options’ order for each sample 3 times and determine the LLM’s final choice by majority vote.

### E5　提示编制与评分线索的影响　·　1

检查员统一校准，任务有固定指令。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　原引保留

> 3.2 Quality Control of S OCIAL E VAL We employ a dedicated team of quality inspectors who are trained in inspection guidelines as follows: 1) Orientation feasibility: whether the character profiles and scenario settings match the intended

### E6　天花板与地板效应　·　1

专门检查错误选项能否轻易排除以防题目过易。最佳人满分不外推均值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> We also introduce distracting utterances, which are carefully crafted to be plausible yet incorrect, avoiding easy dismissal.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> Task difficulty: whether the distracting utterances can be easily identified.

### F1　统计结论效度　·　1

先检验正态性，再检验语言差异。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　原引保留

> Thus, we then use the Wilcoxon Signed-Rank test (Wilcoxon, 1946) to examine the differences caused by language, yielding p&lt;0.001 on GAE and IAE.

### F2　内部效度　·　1

随机换序，同行为节点限定后再核全树分布以排查选择限制。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> To avoid position bias, we randomly shuffle the options’ order for each sample 3 times and determine the LLM’s final choice by majority vote.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)　分页文本　本轮定位

> We also report the behavioral distribution of LLMs and humans from all world trees in GAE task, revealing similar findings (App. C.4).

### F3　构念效度　·　1

检查一致率与生成对应性、kappa。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)　分页文本　本轮定位

> We hire annotators to evaluate the semantic similarity between the generated and candidate utterances, with each sample being labeled by three annotators.

### F4　外部效度　·　1

多模型双语，讨论翻译差异。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　原引保留

> We evaluate 19 LLMs: (1) Closed-source: GPT series (4, 4o, o1, OpenAI 2024), Claude-3 series (sonnet, opus, Anthropic 2024), GLM-4 (GLM et al., 2024). (2) Open-source: Llama-Instruct series (3.1-8B, 3.1-70B, 3.3-70B, Meta 2024), Qwen-2.5Instruct series (7B, 14B, 32B, 72B, Qwen et al.

### G1　分析单位　·　1

转折选项表决、人均任务成绩和每份生成标注。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　原引保留

> We obtain Human (best) and Human (average) baselines by taking the best human result for each task and averaging the results of all participants.

### G5　研究者自由度　·　1

行为子集保留单成功结局等条件，表征分析去复合项。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)　分页文本　本轮定位

> To identify their behavioral discrepancies, we retain only the trees with a single successful ending, where LLMs and humans make different selections at the same episode transitions with varying behavioral polarities and endings.

### J1　模型作答与裁判评分的位置偏差　·　1

三次打乱候选再投票。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　原引保留

> To avoid position bias, we randomly shuffle the options’ order for each sample 3 times and determine the LLM’s final choice by majority vote.

### J6　提示敏感性　·　1

同套任务翻译审查后实际检验两语差异，限跨语等义呈现，混有文化差异。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=4)　分页文本　本轮定位

> The world trees we collected were initially crafted in Chinese. We used GPT-4o to translate them into English. To ensure the translations remain faithful to the original content, we employ professionals specializing in multi-lingual translation to review them.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　本轮定位

> Thus, we then use the Wilcoxon Signed-Rank test (Wilcoxon, 1946) to examine the differences caused by language, yielding p&lt;0.001 on GAE and IAE.

### J14　结构化输出与格式约束　·　1

明确JSON字段和选择。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=16)　分页文本　原引保留

> rom the given options with your explanation. Output the result in JSON format. [Example output] {{ "explanation":"explanation to your answer", "choi

### J16　模型作为被试的范式定位　·　1

采用BESSI框架并有人类平行基线。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　原引保留

> We establish human baselines by hiring 20 graduate students, native in Chinese and English, to respectively complete tasks in two languages, each with 14 samples for GAE and 160 samples for IAE.

### J17　能力变化与指标阈值　·　1

Qwen多个规模并归纳参数增长趋势。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=5)　分页文本　本轮定位

> Second, open-source LLMs exhibit a positive correlation between performance and size in both tasks, showing that LLMs’ SI strengthens as the parameters grow.

### J19　评估可复现性与版本依赖　·　1

Mistral等有明确版本，部分闭源快照不明。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=6)　分页文本　原引保留

> Mistral-7B-v0.3 Llama-3.1-8B Qwen-2.5-7B

### J20　多轮对话中的一致性变化　·　1

沿所选话语更新情节直到结局，比较同转折人机分支。仅限目标任务，未证连续API会话。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=7)　分页文本　本轮定位

> To identify their behavioral discrepancies, we retain only the trees with a single successful ending, where LLMs and humans make different selections at the same episode transitions with varying behavioral polarities and endings.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_075.pdf#page=3)　分页文本　本轮定位

> The action at is the protagonist’s next utterance ut from action space At that links the subsequent episode Et+1 and reflects specific interpersonal abilities for the episode transition

