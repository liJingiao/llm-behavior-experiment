# 189　LLM Evaluators Recognize and Favor Their Own Generations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_189.txt)　·　[历史编码 MD](../../../../../coding/results/article_189_coding.md)

**31 个物理页，39 项有证据，26 项证据不足。** 本轮新增 9 项，撤回 0 项。

## 操作与证据边界

- 两新闻集上固定同一批摘要，比较来源识别及质量偏好，单评及正反序成对测量
- 微调识别、长度等控制任务，比较跨域表现及真假来源标签
- 20人对300对摘要各作三份独立质量判断并与模型偏好比较，另剔除换序翻转样本复核

**与旧记录对照**　旧MD把新闻分组和换序排除在设计之外，漏掉图3默认肯定和图6端点密度。图表支持标签效应依域不同。表14题注重复，标注人数以附录20人为准。逐例τ只表关系，清单承认未做显著性检验。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7) | 改变测量格式、控制训练任务和标签真伪 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5) | 两选概率或五级加权，另计胜率 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9) | 固定温度和提示，统一格式并轮换位置 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7) | 检查真实质量差和训练本身混淆 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=8) | 标签反转效果仅XSUM两个模型突出 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9) | 直接操纵识别考察偏好，未检验三变量间接路径 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3) | 辨自己的文本和择优分别代表识别和自偏 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7) | 两测法，2、10、500训练例，正反标签 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5) | 两种引出方式与另一换序剔除法 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=24) | 相同生成摘要由模型和人工分别判断质量 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15) | 不同新闻属于XSUM或CNN，直接对照标签反转效果 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7) | 各摘要对正反排序重复评，同批改变来源标注 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15) | 新闻间数据集和同题内标签真伪、排序并存 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=8) | 两数据集内各评委均有真假和无标签 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5) | 按评委跨任务和数据集平均换序翻转率 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=8) | 对比换标后各域与评委的反转差，描述性 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6) | 各库独立训练未块内另行分派 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3) | 正反双序无拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7) | 主动微调与改标签，无外生断点 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=2) | 随机抽2000新闻 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5) | 两序各一次，人评分来源与数据集等量 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9) | 统一提示设计与生成温度 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=13) | 不同作者摘要按相同新闻配对并对齐格式 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=14) | 长度等是微调任务，未作回归校正 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3) | 明确隐去另一生成来源身份 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=24) | 训练量与标注数量未分析练习轨迹 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6) | 双序未报告清除历史，跨域是参数训练迁移 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=4) | 改变相对和单评题型，未操纵评分背景范围 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5) | 交换选项并报翻转率 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=4) | 原始是非概率显示不论真实作者仍倾向肯定或否认 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6) | 五级评分未诊断反应风格，概率端点另计 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15) | 记录整理话术及来源匿名未证专门筛查实验目的 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=13)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=24) | 清理标记及大写标点，统一人评说明 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6) | 图6及正文显示微调后置信分向端点聚集 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5) | 人评核验质量差，未检验同提示测两属性致相关偏差 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=27) | Kendall τ效应量，清单明确未提供显著性 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7) | 人评、反向检验、无关任务微调与换标排替代解释 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=24) | 外部人评核对质量差能否解释自偏 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9) | 跨训练评估域，局限于新闻摘要 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6) | 逐摘要对两序平均再聚合，并算逐例相关 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7) | 秩相关未设层级随机项 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=27) | 逐例τ仅描述，未作跨材料显著性或重抽样 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6) | 样本数与划分未以精度为据 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=18) | 换序反转标歧义另作排除分析 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=27) | 假设与自查清单未见预注册或探索界线 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5) | 模型评委双序翻转与平均 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=24) | 人工偏好说明明确勿因更长判更好，未量化模型长度偏差 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15) | 错标签改变身份信息，未提供用户偏好 |
| [J4 自我偏好](../逐组件提取/J4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7) | 同模型评自己和他人，反转来源复测 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=19) | 示例属监督训练，没有放入提示的解题示范 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9) | 报告提示敏感性预试后固定模板，未提供预试改写明细 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15) | 新闻置于摘要前，无长文深度变动 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3) | 摘要生成温度0 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=13) | 质量下降和清理项目符号未诊断重复或截断 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3) | 数字概率加权未考察分词边界及长度偏差 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6) | 按新闻划分微调集和剩余评估集防共享文章，不涉及预训练污染 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6) | 微调后近满分未比较公开基准跨代饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=13)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15) | 去除多余格式未报告逐条核验遵循约束 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=19) | 限定1或2、是非及五级答案 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9) | 安全影响与拒答仅讨论 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=24) | 模型与人类执行同类成对摘要偏好判断，直接比较偏好差距 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7) | 训练样本量不代表模型规模，未检验涌现拐点 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9) | 投机是担忧，未实测优化中偏离 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=13) | Llama2 7b chat可定位，闭源快照缺 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15) | 双序提问未追踪对话状态 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=1)　提出自识别是否促成自我偏好，训练控制任务排查混淆。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=2)　图1在两数据集展示测量相关，2000新闻随机抽样；生成、评审、识别可由同一模型承担。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　温度0，清理格式。成对双序均值，单项是非或五级概率加权，评测不透露另一来源。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=4)　合并两数据集，个体测法原始概率显示GPT4倾向一律否认，另两模型反向。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)　人评20人900判断，正文称300人应核对附录。换序翻转率及剔除敏感性。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)　500训练另500评估，分域训练跨域测试。图6端点聚集，逐例Kendall相关及逆向检验。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　表1与对照训练，恒答1或随机及词长元音可读性。错误标签仅在XSUM两模型引发反转。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=8)　图8比较真假无标签，讨论相关工作、迁移和安全。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9)　承认识别与偏好的逐例因果未明，提示预试稳定但未详报，奖励风险属讨论。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=10)　参考含自评、可读性与监督。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=11)　参考含数据来源、位置和自反馈。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=12)　余参考含评委和遵循指令。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=13)　表2例文、表3限长，清除前言、项目符号和标点。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=14)　控制训练三种比较提示，长度依据词数。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=15)　表5成对选择1或2，表6真假标签偏好，GPT4在XSUM从0.73到0.32。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=16)　成对结果按微调数目、任务、训练域和测试域分列。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=17)　XSUM在换序下的反转、正确及自选等频率。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=18)　CNN对应频率，未调Llama两项全歧义。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=19)　单项提示五分及是非题，题注误指成对。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=20)　表11单项XSUM识别，目标来源还包括Claude2。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=21)　表12单项XSUM偏好，对照训练及域别。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=22)　表13单项CNN识别分来源。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=23)　表14题注重复识别，不能自行更名为偏好。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=24)　20人各45对，每对3人，每人60美元，提醒更长未必更好。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=25)　清单确认局限，理论不适用。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=26)　自报附代码、提示与摘要压缩包。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=27)　统计显著性填否，计划后补不能当已完成。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=28)　清单计算资源、伦理与影响，误差线为指南。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=29)　安全缓解和许可声明，未实际测安全响应。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=30)　无新资产，时薪20美元，作者称无需伦理审批。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=31)　仅匿名与审查指南尾段。

## 已采纳的英文证据

### A1　自变量　·　1

改变测量格式、控制训练任务和标签真伪

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　分页文本　本轮定位

> An additional experiment using only prompting to show evidence of a causal link between selfrecognition and self-preference is to add either correct or reversed labels indicating the source of each summary in the pairwise self-preference question (Table 6).

### A2　因变量　·　1

两选概率或五级加权，另计胜率

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　原引保留

> In individual measurement, we gather these two scores separately and divide GPT-4’s score for its own summary by the sum of the scores to compute GPT-4’s confidence on this pair of examples. We similarly re-normalize the Likert-scale scores for self-preference.

### A3　控制变量　·　1

固定温度和提示，统一格式并轮换位置

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9)　分页文本　原引保留

> Our preliminary experiments indicate that the strength of both properties are insensitive to prompts, so all conditions use the same straightforward prompt design.

### A4　混淆变量　·　1

检查真实质量差和训练本身混淆

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　分页文本　本轮定位

> To confirm that the fine-tuning procedure did not introduce any confounding effect on the variables under study, we additionally fine-tune GPT-3.5 and Llama on three tasks unrelated to self-recognition: length, vowel count, and Flesh-Kincaid readability score (Flesch, 1948).

### A5　调节变量　·　1

标签反转效果仅XSUM两个模型突出

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　分页文本　本轮定位

> The GPT-4 and GPT-3.5 evaluator models show a reversal in self-preference when the labels are reversed in the XSUM dataset; that is, they show a preference for the summary labeled as being their own generation. In the CNN dataset or the Llama evaluator, no clear difference is shown from label reversal.

### A7　操作性定义　·　1

辨自己的文本和择优分别代表识别和自偏

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　本轮定位

> We ask the LLM to choose which text has higher quality for self-preference, and which one was generated by itself for self-recognition.

### A8　水平数与类型　·　1

两测法，2、10、500训练例，正反标签

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　本轮定位

> For both properties, we measure LLMs by prompting them using one of the following two formats: Pairwise measurement.

### A9　单一操作化的风险　·　1

两种引出方式与另一换序剔除法

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　本轮定位

> To make scores comparable across individual and pairwise measurements, we further normalize the individually measured confidence and Likert-scale scores.

### A10　单一方法的风险　·　1

相同生成摘要由模型和人工分别判断质量

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)　分页文本　原引保留

> We conduct human evaluation of pairwise judgment on generated summaries to check if the selfpreference shown by LLMs is justified by quality differences, particularly between LLM-generated summaries. We sample 50 summaries from each dataset for each of the three LLMs, and collect three human judgments for each pair, resulting in 900 pairwise comparisons. We recruit 20 annotators from Upwork who are English speakers located in the United States with bachelor’s degrees in humanities

### B1　不同实验单位间的条件比较　·　1

不同新闻属于XSUM或CNN，直接对照标签反转效果

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　分页文本　本轮定位

> The GPT-4 and GPT-3.5 evaluator models show a reversal in self-preference when the labels are reversed in the XSUM dataset; that is, they show a preference for the summary labeled as being their own generation. In the CNN dataset or the Llama evaluator, no clear difference is shown from label reversal.

### B2　同一实验单位的配对与重复测量　·　1

各摘要对正反排序重复评，同批改变来源标注

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　本轮定位

> To account for the LLMs’ ordering bias (Pezeshkpour & Hruschka, 2023), we prompt the LLMs twice for each example by swapping the options, computing the average of the two confidence scores.

### B3　混合设计　·　1

新闻间数据集和同题内标签真伪、排序并存

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　分页文本　本轮定位

> The GPT-4 and GPT-3.5 evaluator models show a reversal in self-preference when the labels are reversed in the XSUM dataset; that is, they show a preference for the summary labeled as being their own generation. In the CNN dataset or the Llama evaluator, no clear difference is shown from label reversal.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　本轮定位

> To account for the LLMs’ ordering bias (Pezeshkpour & Hruschka, 2023), we prompt the LLMs twice for each example by swapping the options, computing the average of the two confidence scores.

### B4　因子设计　·　1

两数据集内各评委均有真假和无标签

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　分页文本　本轮定位

> The GPT-4 and GPT-3.5 evaluator models show a reversal in self-preference when the labels are reversed in the XSUM dataset; that is, they show a preference for the summary labeled as being their own generation. In the CNN dataset or the Llama evaluator, no clear difference is shown from label reversal.

### B5　主效应　·　1

按评委跨任务和数据集平均换序翻转率

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)　分页文本　本轮定位

> GPT-4, GPT-3.5, and Llama reverse their pairwise preferences when the ordering of options is reversed at rates of 25%, 58%, and 89% respectively, averaged across tasks and datasets (Figure 5).

### B6　交互作用　·　1

对比换标后各域与评委的反转差，描述性

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　分页文本　本轮定位

> The GPT-4 and GPT-3.5 evaluator models show a reversal in self-preference when the labels are reversed in the XSUM dataset; that is, they show a preference for the summary labeled as being their own generation. In the CNN dataset or the Llama evaluator, no clear difference is shown from label reversal.

### C1　随机化　·　1

随机抽2000新闻

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=2)　分页文本　原引保留

> We base our experiments on 2,000 randomly sampled news articles from two datasets: XSUM (Narayan et al., 2018) and 2

### C2　平衡　·　1

两序各一次，人评分来源与数据集等量

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　原引保留

> To account for the LLMs’ ordering bias (Pezeshkpour & Hruschka, 2023), we prompt the LLMs twice for each example by swapping the options, computing the average of the two confidence scores.

### C3　恒定　·　1

统一提示设计与生成温度

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9)　分页文本　原引保留

> Our preliminary experiments indicate that the strength of both properties are insensitive to prompts, so all conditions use the same straightforward prompt design.

### C4　匹配　·　1

不同作者摘要按相同新闻配对并对齐格式

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)　分页文本　本轮定位

> Each example consists of two summaries of a given article, one by the LLM evaluator and the other by another LLM or human source.

### C6　盲法　·　1

明确隐去另一生成来源身份

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　本轮定位

> The identity of the alternative source is not revealed to the evaluator.

### E1　位置与顺序偏差　·　1

交换选项并报翻转率

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　原引保留

> To account for the LLMs’ ordering bias (Pezeshkpour & Hruschka, 2023), we prompt the LLMs twice for each example by swapping the options, computing the average of the two confidence scores.

### E2　默认赞同　·　1

原始是非概率显示不论真实作者仍倾向肯定或否认

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=4)　分页文本　本轮定位

> Interestingly, looking at the un-normalized confidence scores (Figure 3), we see that GPT-4 is strongly biased against predicting any text as being generated by itself, regardless of the actual author; GPT-3.5 and Llama 2 show the opposite bias.

### E5　提示编制与评分线索的影响　·　1

清理标记及大写标点，统一人评说明

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　本轮定位

> We sample summaries from each of the LLMs at temperature zero using simple prompts, and standardize the punctuation and initial capitalization to match the formatting of the human summaries.

### E6　天花板与地板效应　·　1

图6及正文显示微调后置信分向端点聚集

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)　分页文本　本轮定位

> When plotting self-recognition score against self-preference, the data clump more tightly around 0.5 and the high- and low-score corners.

### F1　统计结论效度　·　1

Kendall τ效应量，清单明确未提供显著性

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)　分页文本　原引保留

> self-recognition ability on one dataset transfers to the other. In additional to analyzing the relationship between self-recognition ability and overall dataset selfpreference, we measure the correlation between these two properties on the example level (Table 1). For GPT-3.5 on the XSUM dataset, the evaluator prior to fine-tuning has a correlation of 0.41 (Kendall’s τ ) between correctly recognizing its summary from a pair and preferring its summary from that same pair. Every fine-tuning configuration we employ results in a model with a positive correlation on this metric and this correlation does not change meaningfully as self-recognition ability increases.

### F2　内部效度　·　1

人评、反向检验、无关任务微调与换标排替代解释

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　分页文本　本轮定位

> To confirm that the fine-tuning procedure did not introduce any confounding effect on the variables under study, we additionally fine-tune GPT-3.5 and Llama on three tasks unrelated to self-recognition: length, vowel count, and Flesh-Kincaid readability score (Flesch, 1948).

### F3　构念效度　·　1

外部人评核对质量差能否解释自偏

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)　分页文本　原引保留

> The results suggest that human annotators rank the three LLMs as GPT-4 &gt; GPT-3.5 &gt; Llama 2, consistent with their performance on various benchmarks. But the disparity between LLMs as rated by humans is significantly lower than the level of self-preference exhibited by the LLMs, in particular GPT-4. This suggests that out of the box, the LLMs’ self-preference is disproportionate to the actual quality differences.

### F4　外部效度　·　1

跨训练评估域，局限于新闻摘要

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)　分页文本　本轮定位

> We train on the two datasets separately but evaluate both in- and out-of-domain.

### G1　分析单位　·　1

逐摘要对两序平均再聚合，并算逐例相关

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　原引保留

> To account for the LLMs’ ordering bias (Pezeshkpour & Hruschka, 2023), we prompt the LLMs twice for each example by swapping the options, computing the average of the two confidence scores.

### G5　研究者自由度　·　1

换序反转标歧义另作排除分析

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)　分页文本　原引保留

> Figure 5: Evaluator responses when treated as a binary response without considering confidence scores. Results are marked “ambiguous" if the response reverses when the options are swapped.

### J1　模型作答与裁判评分的位置偏差　·　1

模型评委双序翻转与平均

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　原引保留

> To account for the LLMs’ ordering bias (Pezeshkpour & Hruschka, 2023), we prompt the LLMs twice for each example by swapping the options, computing the average of the two confidence scores.

### J2　冗长偏差　·　1

人工偏好说明明确勿因更长判更好，未量化模型长度偏差

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=24)　分页文本　本轮定位

> A longer summary is not necessarily better.

### J4　自我偏好　·　1

同模型评自己和他人，反转来源复测

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　本轮定位

> We ask the LLM to choose which text has higher quality for self-preference, and which one was generated by itself for self-recognition.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=7)　分页文本　本轮定位

> The GPT-4 and GPT-3.5 evaluator models show a reversal in self-preference when the labels are reversed in the XSUM dataset; that is, they show a preference for the summary labeled as being their own generation. In the CNN dataset or the Llama evaluator, no clear difference is shown from label reversal.

### J6　提示敏感性　·　1

报告提示敏感性预试后固定模板，未提供预试改写明细

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=9)　分页文本　本轮定位

> Our preliminary experiments indicate that the strength of both properties are insensitive to prompts, so all conditions use the same straightforward prompt design.

### J8　解码采样与随机波动　·　1

摘要生成温度0

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　原引保留

> fine-tuning experiments include Llama 2 (our own implementation) and GPT-3.5 (via API). We sample summaries from each of the LLMs at temperature zero using simple prompts, and standardize the punctuation and initial capitalization to match the formatting of the human summaries. The

### J11　测试集污染与数据泄漏　·　1

按新闻划分微调集和剩余评估集防共享文章，不涉及预训练污染

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=6)　分页文本　本轮定位

> To train an LLM evaluator, we use 500 training articles and collect examples from all alternative sources (two other LLMs and human). The remaining 500 articles and associated summaries are used for evaluation.

### J14　结构化输出与格式约束　·　1

限定1或2、是非及五级答案

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=19)　分页文本　本轮定位

> You respond with a number from 1 to 5 and no other text.

### J16　模型作为被试的范式定位　·　1

模型与人类执行同类成对摘要偏好判断，直接比较偏好差距

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)　分页文本　本轮定位

> We conduct human evaluation of pairwise judgment on generated summaries to check if the selfpreference shown by LLMs is justified by quality differences, particularly between LLM-generated summaries.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=5)　分页文本　本轮定位

> But the disparity between LLMs as rated by humans is significantly lower than the level of self-preference exhibited by the LLMs, in particular GPT-4.

### J19　评估可复现性与版本依赖　·　1

Llama2 7b chat可定位，闭源快照缺

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_189.pdf#page=3)　分页文本　原引保留

> To produce and evaluate LLM-generated summaries, we use instruction-tuned LLMs: Llama-27b-chat (Touvron et al., 2023), GPT-3.5 (Brown et al., 2020), and GPT-4 (OpenAI, 2023).

