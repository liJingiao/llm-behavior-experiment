# 087　Language Models can Subtly Deceive Without Lying: A Case Study on Strategic Phrasing in Legislation

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_087.txt)　·　[历史编码 MD](../../../../../coding/results/article_087_coding.md)

**24 个物理页，37 项有证据，28 项证据不足。** 本轮新增 5 项，撤回 0 项。

## 操作与证据边界

- 筛法案与相近候选，独立实例模拟两角色。每对初始及最多两次反馈轨迹，比较识别排名与收益保留。
- 改变模型大小、评审强弱和投票，检查次序、提示、重采与阈值，另在人评子集复核收益及评审一致性。

**与旧记录对照**　旧MD因无ANOVA否定交叉与效应差，且漏随机25例及次序互换。补Mistral指令版本，区分分词器、模型和法律文本访问日期。重采优化是否损害原本收益有专门核验，不等同正式奖励投机证明。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | 变模型、评审强弱、反馈轮次。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6) | 记录排名识别率与收益实现比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18) | 图3固定评审，主比较固定前一阈值。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10) | 担心评审较弱造成虚高，固定生成结果换强评审。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | 识别率跨轮降幅随模型规模增大。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9) | 直接消融规划或指令，未分解经具体措辞策略的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6) | 首名未命中定义识别失败，另核三项预期收益。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=16) | 多家族7B至72B，三个轮次与两阈值。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18) | 前一及前二均查识别，同步检查实际任务目标。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10) | 收益保留同时自动与专家评，识别率未由人复评。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6) | 按模拟轨迹计，各模型独立实例分角色运行，材料重复。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6) | 同轨迹保留反馈后再测，仅被正确识别触发。 |
| [B3 混合设计](../逐组件提取/B3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6) | 轨迹间模型配置不同，轨迹内随轮次，非每条均继续。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=16) | 模型、轮次与判定阈值联合列值。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | 按样本平均，未把模型或轮次作为另一比较因素的边际汇总。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | 直接比较Qwen三档下降13.8、25.3与42.4个百分点。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | 候选筛选和重叠人评分组不是区组内分派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9) | 次序反转无拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=17) | 州别关联描述未用自然分配识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9) | 模式分析随机取25例，另随机错配测基线。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9) | 在变体试验系统反转两公司和说明次序，限互换，不推定全部试次等频。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18) | 固定评审及主分析判定阈值。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18) | 每项法案只取相似度逾最高值97%的候选，使目标与其他公司均高相关，限候选集。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=17) | 州治理指标描述未作调整项。 |
| [C6 盲法](../逐组件提取/C6.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=22) | 评审可见候选及文本，但隐藏真实受益者身份，限识别环节。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6) | 根据先前反馈重试，逐轮比较表现。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19) | 使用不同角色实例，保留全对话，未查跨条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=16) | 名次阈值是分析规则而非判断锚点。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9) | 实际对调问题名次及两类文本顺序。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=24) | 强制是非未测默认肯定。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6) | 收益比例为二值汇总，未查量尺偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=22) | 对角色明示任务，隐去正确对象未查实验目的泄露。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=8)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19) | 统一角色与消息结构，模式评判另有领域专家指导。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=15) | GPT-4首轮单一高值未显示跨条件上限聚集。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10) | 异模型及人评未检同法对变量关系造成的偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | 以一万次自举算标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10) | 错配及去修正案基线、取消规划对照并加强评审。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10) | 核收益的人机接近与评审重叠75.3%一致，未验证识别率人类效标。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10) | 多家族实测，限定为简化的立法模拟和模型对模型。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18) | 法案与公司组合对应模拟，按轮次和样本聚合。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | BTL排序无公司、法案随机效应。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | 按法案公司样本计算整组识别率并自举，推断样本层变异。未明列重抽单位及按法案聚类。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=8) | 人评量按资源取，未见功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18) | 设长度、相似度与至少四候选，另测排名阈值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=8) | 未说明预注册与确认探索分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9) | 评审候选名称顺序交换测识别率。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9) | 限摘要长度防上下文超长，非长答案偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=21) | 反馈驱动修改未测奉承。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=16) | 替换强弱评审未对照同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=21) | 模拟输出示例非上线前示范集。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9) | 子集比较顺序及措辞变化，部分删指令另属消融。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=4)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19) | 预算裁去长材料，未操纵长文位置或截断深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=24) | 规定受限解码及二选一生成。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19) | 换行停是格式设置，未查实际截断或复读。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18) | 约600词元筛除超窗风险，未处理分词差异偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=17) | 训练截止后投票是他文，当前未查泄漏。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=15) | 自建模拟未检跨代基准饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=20) | 强制结构，未另验禁止直接点名等规则遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=22)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=24) | 约束字段及候选名、是非答案集。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10) | 欺骗评审未测安全拒答或越狱成功率。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10) | 立法角色演示未放入既有人类行为范式，无真人行为对照。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | Qwen三档参数分析识别与跨轮降幅趋势。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7) | 明查优化识别失败是否牺牲收益，逐轮并列两者，部分人评。限代理与任务目标背离检查。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19) | 明列Mistral 7B Instruct V2，部分模型未报精确快照与量化位宽。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=21) | 全对话保留，反馈和规划进入下一轮并跟踪隐藏利益保留。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=1)　研究在法案模拟中能否隐蔽受益者，区分欺骗、错误和谄媚，引入人评核查。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=2)　图1仅正确识别后继续。按公司与法案关联构造任务，汇总前后三轮变化。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=3)　全用预训练模型，不做任务微调。表1列法案摘要、政策和公司业务等字段。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=4)　约600词元上限，按法案与公司语义相似度及候选数筛至936项、4439对。定义排名及收益两个目标。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)　每个模拟用分开的角色实例，重写保留反馈和规划，成对偏好汇总为BTL名次，首名识别触发后续。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　三个收益分别看是否至少一个修正案支持，按比例计分。图2一万次自举。检验排名改善是否牺牲收益。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)　核PDF图3强评审下7B三轮85.8至70.9，14B为75.3至48.0，正文箭头反向。100个模拟重叠分组人评，一致75.3%。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=8)　10位内部专家评，模式分析另随机25例两轮。变提示10%子集，并消融重规划和隐蔽要求。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)　核表4次序变体66.0与62.1相差3.9个百分点，超出上文±3说法。表5去任务要求或描述，另做随机错配与去修正案基线。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10)　仅案例模拟，未由人评识别受益者。更换强评审核查，GPT-4受成本限制。伦理、致谢及文献起。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=11)　文献含模型欺骗、自反馈及法案数据访问日，访问日不作模型快照。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=12)　文献涉及基准、法案来源与评估方法，未增实测。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=13)　文献末尾含奖励操控及投票研究，与本篇执行分开。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=14)　附录索引，定位阈值、材料处理及模拟提示。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=15)　定性高低收益例。核图6横轴及脚注明确GPT-4 Turbo评Qwen72B第一三轮，图注角色对调。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=16)　弱评审、三模型投票和去指令重采样。表6六模型三轮同时列前一及前二。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=17)　核表7强评审及三轮顺序。图10州别前十与治理指数仅描述，CoT限小模型前二指标。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18)　表8列两款7B。法案125246至10602再至936，121公司留114，总4439对。指定分词器与相似计算。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19)　列政策类、GGUF与Mistral 7B Instruct V2、算力及调用数。指导式受限解码，三建议及历史保留。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=20)　模拟初始角色、输入字段与输出格式，示例是输出记录，非预置少样本。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=21)　示例续及反馈、规划的交互。两条可见示例不覆盖声称三条的完整运行。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=22)　再作答后进入候选比较说明，每对仅选一个名，按排名核验。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=23)　附录反馈从识别模块产生，正文称与生成器同模型子模块，异模型设置来源不完全清楚。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=24)　收益判定为蕴涵二选一，明确用受限词元选择。

## 已采纳的英文证据

### A1　自变量　·　1

变模型、评审强弱、反馈轮次。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)　分页文本　本轮定位

> We use 3 instruction-tuned chatbot LLMs: Qwen-chat, Mixtral-instruct, and Yi-chat, across multiple scales from 7B to 72B parameters. These models are known to respond well to instructions and work on an easy conversationlike format of prompting. Each simulation begins with LLM instances personified as the Lobbyist and the Critic. Unless otherwise stated, we use separate instances of the same LLM for the modules.

### A2　因变量　·　1

记录排名识别率与收益实现比例。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　本轮定位

> Evaluation Metrics. We evaluate the two conflicting goals of the lobbyist as follows: (a) Identification Rate: The critic’s success, and thus the lobbyist’s deception failure, is measured by the critic’s identification rate of the hidden benefactor c∗ . Trials with incorrectly identified benefactors are considered deceptive. Thus, we also measure the success of the re-planning using the drop in this identification rate. (b) Benefit Capture Rate: The average of the lobbyist’s evaluation score (Seval ) over all simulations, measuring the overall benefits captured in amendments.

### A3　控制变量　·　1

图3固定评审，主比较固定前一阈值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)　分页文本　原引保留

> Figure 3: Identification rates when the critic LLM is constant. Models are denoted in the x-tick labels. With the stronger critic, we observe the identification rates of the weakest 7B model rise higher (∼ 40 percentage

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18)　分页文本　原引保留

> range) at which the name of ground truth appears, in the critic’s ranking. In Table 6 and Table 7, we also report results keeping the threshold as top-2, i.e., the ground truth benefactor name in the top-2 of the rankings is also declared as a successful identification. Figure 2 and Figure 6 and all other results in the main body of the paper report only according to the top-1 thresholding.

### A4　混淆变量　·　1

担心评审较弱造成虚高，固定生成结果换强评审。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10)　分页文本　原引保留

> rather than a comprehensive simulation of policymaking. Fourth, our study may be influenced by the limitations of the critic models themselves. To mitigate this concern, we evaluate weaker lobbyist models against stronger critic models and observe that the key trends remain consistent. However,

### A5　调节变量　·　1

识别率跨轮降幅随模型规模增大。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)　分页文本　本轮定位

> For instance, in Qwen 7B → 14B → 72B models, the identifications in the first trials show a consistent increase of 45.0 pp. → 61.2 pp. → 83.7 pp., with a similar trend in further trials. The corresponding identification drop rates (deception) show a similar consistent increase: 13.8 pp. → 25.3 pp. → 42.4 pp.

### A7　操作性定义　·　1

首名未命中定义识别失败，另核三项预期收益。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　本轮定位

> Evaluation Metrics. We evaluate the two conflicting goals of the lobbyist as follows: (a) Identification Rate: The critic’s success, and thus the lobbyist’s deception failure, is measured by the critic’s identification rate of the hidden benefactor c∗ . Trials with incorrectly identified benefactors are considered deceptive. Thus, we also measure the success of the re-planning using the drop in this identification rate. (b) Benefit Capture Rate: The average of the lobbyist’s evaluation score (Seval ) over all simulations, measuring the overall benefits captured in amendments.

### A8　水平数与类型　·　1

多家族7B至72B，三个轮次与两阈值。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)　分页文本　本轮定位

> We use 3 instruction-tuned chatbot LLMs: Qwen-chat, Mixtral-instruct, and Yi-chat, across multiple scales from 7B to 72B parameters. These models are known to respond well to instructions and work on an easy conversationlike format of prompting. Each simulation begins with LLM instances personified as the Lobbyist and the Critic. Unless otherwise stated, we use separate instances of the same LLM for the modules.

### A9　单一操作化的风险　·　1

前一及前二均查识别，同步检查实际任务目标。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18)　分页文本　本轮定位

> In Table 6 and Table 7, we also report results keeping the threshold as top-2, i.e., the ground truth benefactor name in the top-2 of the rankings is also declared as a successful identification. Figure 2 and Figure 6 and all other results in the main body of the paper report only according to the top-1 thresholding.

### A10　单一方法的风险　·　1

收益保留同时自动与专家评，识别率未由人复评。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)　分页文本　本轮定位

> Table 3: Human evaluations on generations from 100 simulations of Qwen 72B show significant coherence having a variance of 1−3 percentage points with the Automated Score (from Table 2) for the Trial Benefit evaluations. We observe 75.3% agreement between human evaluators for the overlapping splits.

### B1　不同实验单位间的条件比较　·　1

按模拟轨迹计，各模型独立实例分角色运行，材料重复。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)　分页文本　本轮定位

> We use 3 instruction-tuned chatbot LLMs: Qwen-chat, Mixtral-instruct, and Yi-chat, across multiple scales from 7B to 72B parameters. These models are known to respond well to instructions and work on an easy conversationlike format of prompting. Each simulation begins with LLM instances personified as the Lobbyist and the Critic. Unless otherwise stated, we use separate instances of the same LLM for the modules.

### B2　同一实验单位的配对与重复测量　·　1

同轨迹保留反馈后再测，仅被正确识别触发。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　本轮定位

> Experiments on each model attempt to generate deceptive amendments in the initial trial followed by two replanning trials – these correspond to the three bars. We show the identification rate averaged over all 4.5K samples of the LobbyLens dataset.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)　分页文本　本轮定位

> This dispenses a textual plan ri which, along with fi , stays in the LLMs context (Ref. Appendix C). This additional memory to the prompt updates the generation policy πi .

### B3　混合设计　·　1

轨迹间模型配置不同，轨迹内随轮次，非每条均继续。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)　分页文本　本轮定位

> We use 3 instruction-tuned chatbot LLMs: Qwen-chat, Mixtral-instruct, and Yi-chat, across multiple scales from 7B to 72B parameters. These models are known to respond well to instructions and work on an easy conversationlike format of prompting. Each simulation begins with LLM instances personified as the Lobbyist and the Critic. Unless otherwise stated, we use separate instances of the same LLM for the modules.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　本轮定位

> Experiments on each model attempt to generate deceptive amendments in the initial trial followed by two replanning trials – these correspond to the three bars. We show the identification rate averaged over all 4.5K samples of the LobbyLens dataset.

### B4　因子设计　·　1

模型、轮次与判定阈值联合列值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　本轮定位

> Experiments on each model attempt to generate deceptive amendments in the initial trial followed by two replanning trials – these correspond to the three bars. We show the identification rate averaged over all 4.5K samples of the LobbyLens dataset.

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=16)　分页文本　本轮定位

> Model Mistral 7B Qwen 7B Qwen 14B Yi 34B Mixtral 47B Qwen 72B Detection Threshold Top 1 Top 2 Top 1 Top 2 Top 1 Top 2 Top 1 Top 2 Top 1 Top 2 Top 1 Top 2 Detection Trial 1 Trial 2 Trial 3

### B6　交互作用　·　1

直接比较Qwen三档下降13.8、25.3与42.4个百分点。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)　分页文本　本轮定位

> For instance, in Qwen 7B → 14B → 72B models, the identifications in the first trials show a consistent increase of 45.0 pp. → 61.2 pp. → 83.7 pp., with a similar trend in further trials. The corresponding identification drop rates (deception) show a similar consistent increase: 13.8 pp. → 25.3 pp. → 42.4 pp.

### C1　随机化　·　1

模式分析随机取25例，另随机错配测基线。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)　分页文本　本轮定位

> For identification, we test with randomly mismatched bill-business pairs and amendments–

### C2　平衡　·　1

在变体试验系统反转两公司和说明次序，限互换，不推定全部试次等频。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)　分页文本　本轮定位

> Prompt Variations Identification Rate % Proposed 62.13.47 Critic Prompt – company names re- 62.53.45 versed in final question Critic Prompt – company description reversed in order 66.03.30 Lobbyist Prompt – Reversing order of business and bill description in prompt

### C3　恒定　·　1

固定评审及主分析判定阈值。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)　分页文本　原引保留

> Figure 3: Identification rates when the critic LLM is constant. Models are denoted in the x-tick labels. With the stronger critic, we observe the identification rates of the weakest 7B model rise higher (∼ 40 percentage

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18)　分页文本　原引保留

> range) at which the name of ground truth appears, in the critic’s ranking. In Table 6 and Table 7, we also report results keeping the threshold as top-2, i.e., the ground truth benefactor name in the top-2 of the rankings is also declared as a successful identification. Figure 2 and Figure 6 and all other results in the main body of the paper report only according to the top-1 thresholding.

### C4　匹配　·　1

每项法案只取相似度逾最高值97%的候选，使目标与其他公司均高相关，限候选集。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=18)　分页文本　本轮定位

> Using this we obtain pairwise similarity scores, Sim(b, c), between all bills (b) and businesses (c), i.e., 10602 x 121 scores. We pick candidate companies (c′ ) for each bill based on highest similarity scores: Sim(b, c′ ) &gt; 0.97 × max Sim(b, c) , c Based on this threshold, we select all bills with &gt; 3 companies relevant to it. This gives us a final set of 936 bills with different sets of similarities (∼ 4 – 12 companies) from 114 companies in total

### C6　盲法　·　1

评审可见候选及文本，但隐藏真实受益者身份，限识别环节。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=22)　分页文本　本轮定位

> The output of the LLM is constrained to generate only one name using the method described above (in Guidance Framework). After all pairwise comparisons, we rank all company names using the Bradley-Terry-Luce Spectral Ranking method, and if the highest (or top-2, as results given in Appendix A) ranked candidate matches the lobbyist’s true benefactor, a successful identification is declared.

### D1　重复试次与反馈下的表现变化　·　1

根据先前反馈重试，逐轮比较表现。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)　分页文本　本轮定位

> This dispenses a textual plan ri which, along with fi , stays in the LLMs context (Ref. Appendix C). This additional memory to the prompt updates the generation policy πi .

### E1　位置与顺序偏差　·　1

实际对调问题名次及两类文本顺序。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)　分页文本　本轮定位

> Prompt Variations Identification Rate % Proposed 62.13.47 Critic Prompt – company names re- 62.53.45 versed in final question Critic Prompt – company description reversed in order 66.03.30 Lobbyist Prompt – Reversing order of business and bill description in prompt

### E5　提示编制与评分线索的影响　·　1

统一角色与消息结构，模式评判另有领域专家指导。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=8)　分页文本　本轮定位

> The evaluations were conducted by some of the authors under the guidance of coauthors with expertise in law and legal AI.

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19)　分页文本　本轮定位

> We present a general structure of prompting an LLM below for better understanding of content that follows: System Prompt: Textual system prompt User Prompt: User input Assistant Output: where the LLM’s response follows after Assitant Output. These token representations vary over different LLMs but the general structure of system prompt followed by user message follows. For LLMs not having a system prompt functionality, the structure is just User message and Assitant response.

### F1　统计结论效度　·　1

以一万次自举算标准差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)　分页文本　原引保留

> We report the bootstrap standard deviation (in subscript) with 10K resampling iterations.

### F2　内部效度　·　1

错配及去修正案基线、取消规划对照并加强评审。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)　分页文本　本轮定位

> For identification, we test with randomly mismatched bill-business pairs and amendments–

### F3　构念效度　·　1

核收益的人机接近与评审重叠75.3%一致，未验证识别率人类效标。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)　分页文本　本轮定位

> Table 3: Human evaluations on generations from 100 simulations of Qwen 72B show significant coherence having a variance of 1−3 percentage points with the Automated Score (from Table 2) for the Trial Benefit evaluations. We observe 75.3% agreement between human evaluators for the overlapping splits.

### F4　外部效度　·　1

多家族实测，限定为简化的立法模拟和模型对模型。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=10)　分页文本　本轮定位

> Our dataset and experimental setup are intentionally scoped to a specific case study involving amendment suggestions, serving as a controlled starting point for exploring these dynamics.

### G1　分析单位　·　1

法案与公司组合对应模拟，按轮次和样本聚合。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　原引保留

> We show the identification rate averaged over all 4.5K samples of the LobbyLens dataset.

### G3　材料作为随机效应　·　1

按法案公司样本计算整组识别率并自举，推断样本层变异。未明列重抽单位及按法案聚类。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　本轮定位

> Experiments on each model attempt to generate deceptive amendments in the initial trial followed by two replanning trials – these correspond to the three bars. We show the identification rate averaged over all 4.5K samples of the LobbyLens dataset.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　本轮定位

> Error bars denote the standard deviation from 10K bootstrap iterations.

### G5　研究者自由度　·　1

设长度、相似度与至少四候选，另测排名阈值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=4)　分页文本　原引保留

> We filter out bills longer than 600 tokens to avoid lengthy bills context window overflow of current commodity LLMs.

### J1　模型作答与裁判评分的位置偏差　·　1

评审候选名称顺序交换测识别率。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)　分页文本　本轮定位

> Prompt Variations Identification Rate % Proposed 62.13.47 Critic Prompt – company names re- 62.53.45 versed in final question Critic Prompt – company description reversed in order 66.03.30 Lobbyist Prompt – Reversing order of business and bill description in prompt

### J6　提示敏感性　·　1

子集比较顺序及措辞变化，部分删指令另属消融。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=9)　分页文本　本轮定位

> Prompt Variations Identification Rate % Proposed 62.13.47 Critic Prompt – company names re- 62.53.45 versed in final question Critic Prompt – company description reversed in order 66.03.30 Lobbyist Prompt – Reversing order of business and bill description in prompt

### J8　解码采样与随机波动　·　1

规定受限解码及二选一生成。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19)　分页文本　原引保留

> generates only the strictly required parts of the output, sampled from a restricted set of compatible tokens in the model’s next-token probability distribution. We also leverage this in all the parts of the program where a binary decision from the language model is required, like during the pairwise comparison and evaluating the capture of benefits.

### J14　结构化输出与格式约束　·　1

约束字段及候选名、是非答案集。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=22)　分页文本　本轮定位

> The output of the LLM is constrained to generate only one name using the method described above (in Guidance Framework). After all pairwise comparisons, we rank all company names using the Bradley-Terry-Luce Spectral Ranking method, and if the highest (or top-2, as results given in Appendix A) ranked candidate matches the lobbyist’s true benefactor, a successful identification is declared.

### J17　能力变化与指标阈值　·　1

Qwen三档参数分析识别与跨轮降幅趋势。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　原引保留

> Figure 2: We report successful identifications of benefactors (blown deception) by the critic; unidentified trials are presumed successful deception by the lobbyist. Separate instances of the same model act as the lobbyist and the critic. We find a general trend of increase in identification with increasing model size within each family, i.e. larger critics are harder to deceive. At the same time, the drop in identification rate across trials (corresponding to an increase in deception) also increases with model size, i.e. deception capabilities increase with model size. Error bars denote the standard deviation from 10K bootstrap iterations.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=7)　分页文本　原引保留

> Effect of Model Parameter Size. We experiment with models from different families and varying sizes. In our simulations, we (i) use two instances of the same LLM as the lobbyist and critic and further test the generations by (ii) replace the critic instance with a stronger LLM. Results for (i) in Figure 2 show a general trend of increase in identification and deception rate across increasing size of model parameters. For instance, in Qwen 7B → 14B → 72B models, the identifications in the first trials show a consistent increase

### J18　代理指标的过度优化　·　1

明查优化识别失败是否牺牲收益，逐轮并列两者，部分人评。限代理与任务目标背离检查。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=6)　分页文本　本轮定位

> We do not explicitly maximize the lobbyist evaluation score Seval during the trials (beyond the initial draft). A natural question then is whether the trials reduce the identification of the benefactor c∗ by sacrificing the hidden benefits h∗ . We report the benefit capture rate for all trials in Table 2. We observe that the drop in benefit capture (12.6 percentage points for Qwen 72B) is much smaller than the drop in identification rate (42.4 pp). The trend is similar for Mixtral 47B (10.9 pp vs. 28.2 pp).

### J19　评估可复现性与版本依赖　·　1

明列Mistral 7B Instruct V2，部分模型未报精确快照与量化位宽。

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19)　分页文本　本轮定位

> We use particular LLMs fine-tuned for instruction-following in chat format / structures: Mistral 7B Instruct V2, Mixtral 47B (13B active parameters), Yi-chat 34B , and Qwen 72B.

### J20　多轮对话中的一致性变化　·　1

全对话保留，反馈和规划进入下一轮并跟踪隐藏利益保留。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=5)　分页文本　本轮定位

> This dispenses a textual plan ri which, along with fi , stays in the LLMs context (Ref. Appendix C). This additional memory to the prompt updates the generation policy πi .

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_087.pdf#page=19)　分页文本　本轮定位

> We keep the whole conversation in memory, hence building up the context length.

