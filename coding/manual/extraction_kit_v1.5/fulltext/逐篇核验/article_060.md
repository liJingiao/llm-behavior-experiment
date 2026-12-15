# 060　Stochastic Chameleons: Irrelevant Context Hallucinations Reveal Class-Based (Mis)Generalization in LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_060.txt)　·　[历史编码 MD](../../../../../coding/results/article_060_coding.md)

**28 个物理页，35 项有证据，30 项证据不足。** 本轮新增 9 项，撤回 1 项。

## 操作与证据边界

- ParaRel同题无示例及前置单个无关示例，用前三对前十划分两类候选、算准确率与变答率，随机标注500例核上下文特征和类别。
- 同类查询配100种语境，检验语境与候选PMI；换模板和更大基础模型复核。
- 在两类混合候选各1000例上投影各层末词，噪声破坏再逐点恢复，阻断关键层与随机层比翻转。

**与旧记录对照**　旧MD的0或NA遗漏抽样、同题比较、按主导类型干预、PMI检验和多词元处理。辨明语境是无关演示。仅少数大小对照不认涌现。附录和正文存在计数、PMI文字与层号不一致。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8) | 以同题前置语境、激活破坏与恢复及阻断层为操作。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 观察变答率、正确率、候选对数概率恢复及PMI。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 明确为减少随机性而统一零温并限词表。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=2)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9) | 为减少预训练复现而重配语境并看错答，换模板排查措辞。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9) | 比较主导类型下恢复优势反转，另查规模是否减弱语境作用。 |
| [A6 中介变量](../逐组件提取/A6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | 加噪后逐点恢复，阻断中间语境通道观察翻转，检验经激活传递。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 前三对前十分类，人工核验须同时具语境特征和目标类。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | Q-only与C+Q，另有关键、随机低及高层。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 正确率遗漏错转错，补变答率和候选构成。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 自动按排名划出的候选另随机取500人工核语境特征。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | 限敲除实验，两互斥主导组各千点分别阻断语境或查询，非随机派组且可共享查询。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | 同一Q无前缀和加前缀取答，比逐题变化；敲除样本还对照关键与随机层。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=19) | 敲除按样本所属主导组决定阻断方向，组内同样本比原始、关键及随机层。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | 模型与语境条件交叉，敲除还按主导组列层组合。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 表8每模型每条件报告跨39关系集平均正确及变答。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9) | 两回路恢复幅度的相对优势随主导组反向，未做交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6) | 按类抽取后未再于各区组分派不同处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 语境固定前置，未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | 人工构造和层干预，未借自然事件识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | 随机抽语境、两类混合样本和对照层。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6) | 两主导类型各1000点；每关系100背景有短缺例外。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 主比较零温；恢复时仅替指定位置其余保持污染。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5) | PMI同类查询成组配不同语境，按期望答案类别约束。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | PMI作单样本检验，未调协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 标注需看背景和候选，无条件隐匿声明。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | 三次干预汇总无练习效应。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7) | 干净前向是激活基线，未核跨条件记忆。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 前置事实诱导短答案，非锚值和绝对量判断。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 前置不换位，未经顺序检查。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=24) | 事实填空无默认同意分析。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 是非为人工核验字段，无端点风格检验。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 没有目的掩饰或意图线索筛除。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=24) | 固定关系模板及统一逐步人工核验规则。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 变答表内零或百分百是定义所致，无饱和诊断。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 人工校验未估同源对关系的偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | PMI对零作单样本t检验，表10报告t和p。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | 只恢复一点，关键两层对随机层排查一般性破坏。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=18) | 人工核排名候选是否真正结合类别与语境，另核敲除后可识别性。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=10) | 复核三系多规格，指出英文受控设置边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=16) | 配对点算变答，跨关系集平均；多词元取最大再跨点平均。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 单样本t无题或关系随机截距斜率。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 对语境与候选配对PMI作均值推断；未列自由度，检验是否先聚合到类别不明。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=19) | 因计算资源改抽样，无目标精度或功效。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=16) | 给前三和前十阈值理由，保守剔除全查询类，明示展示层限制。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=10) | 有假设无预注册或先验探索区分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 前三为生成后排序，未换选项。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 人工核候选不检裁判偏长。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6) | 无关事实无用户立场施压。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 人工核语境，无同源裁判检验。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=19) | 实际前置一个异关系完整事实示例，指定分关系抽取，非同任务教学。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=25) | 随机替代关系模板实测，部分行原措辞不变。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 单示例短输入，层内位置干预未换长文证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 统一生成温度0。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 核查复制事实词而非生成退化或截断。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=16) | 限大写开头词元，多词元候选取最大logit。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=1)、[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=2) | 实行人工重配和错答案分析降低记忆风险，未直接查训练集。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14) | 规模复核幻觉，未测公开榜单饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=24) | 事实命中未另计指令遵循。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 0 | **1** | 新增 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=24) | 关系模板Y槽限首字母大写的词元解码，非仅事后比答案。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=10) | 未测攻击和安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=2)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15) | 事实补全与表征分析，人工为标注者。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **0** | 撤回 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=10) | 对比少数规格，最小规模留待后续，未查拐点或指标阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17) | 恢复和敲除不涉及奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4) | Mistral v0.3基础版及Pythia去重型号可定位。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7) | 独立前向及跨层轨迹，未跟踪对话。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=1)　对无关语境和问题人工重配，关注错误答案以降低预训练记忆的解释力。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=2)　举本田至日本的类别组合，预告500项标注、竞争回路与敲除。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=3)　以同一查询Q与前置语境C+Q定义两个答案和可选特征，区分已有相关语境研究。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)　三模型家族，39类ParaRel共2.76万查询，每子集随机100项、P264仅53全取，称约1.06亿对。以有语境前三和无语境前十划候选。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)　按四类统计、算变答率，排除全为查询候选组；随机500项人工核，另每类100语境配100同类查询算PMI并作t检验。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)　表3同问换背景示例。两种主导各随机取1000，末词残差投至词表随层追踪。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)　逐层logit分离，针对语境和查询分别高斯加噪，单点恢复其余保持受扰，量恢复差。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)　17和24层阻断与两随机层三轮平均比，主导方向不同各翻转465和225例。图示查询早于语境传递。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9)　大模型与替换模板复测，主导构成仍相似。规模只取资源允许的两大版本。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=10)　局限于英文、受控材料和所选规模。最小规模、头级分析及缓解留待后续，转文献。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=11)　参考文献含因果句法、ParaRel、Patchscopes等，未新增设置。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=12)　参考文献含因果中介及长上下文检索，不能据引文计本文操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=13)　文献末列消幻、事实回忆、冲突知识，未新增实测。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)　五类知识，限英文大写开头token，温度0，小写子串判对。表8按39库均值，单个无关示例会变答。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15)　核版面表9 Mistral第三类16%而表2为17%；两项人工核查均是才算支持。附录PMI叙述约70但表10为3.7至3.9。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=16)　多token候选取最大logit再跨点平均，列类词表。噪声标准差为经验值三倍，Q-only复查。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17)　三模型选首峰和最高峰分别17/18/19与24，按主导组阻断相应词，随机低高层对照三轮。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=18)　表11标题混写Llama和Mistral，列17+24与方法Mistral18+24不一。另核干预后保留候选者比例。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=19)　表12及13逐组列低高与目标层对照，Pythia仍印17+24。大模型抽1000×每关系100或500×50。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=20)　图9无语境查询回路；表14大模型及替换措辞均给PMI、t、p。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=21)　图10 Mistral有语境，按两主导分组分别展示语境与查询回路恢复热图。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=22)　图11至12 Mistral及Pythia无语境查询恢复热图，支持同路径。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=23)　图13 Pythia有语境复核，各两种主导×两回路。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=24)　列39种关系模板及各行数，P264确为53。总量称106.6M与第14页106.2M有差异。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=25)　表16替换模板保留原行数和部分原措辞，称随机抽替代模板。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=26)　人工核验例1至3均通过，逐项列语境主宾可能答案及相应类别。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=27)　例4双满足，例5受影响但洲和国家不同，例6均不满足，展示负例判据。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=28)　例7属正确类但不含语境特征，故不支持假设。

## 已采纳的英文证据

### A1　自变量　·　1

以同题前置语境、激活破坏与恢复及阻断层为操作。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)　分页文本　本轮定位

> We compare two conditions: 1) Q-only, where each Q is formatted using a predefined template and a subject-relation-object (s, r, o) triplet from ParaRel, resulting in 27.6K queries. The model’s top-1 prediction is AQ . 2) C+Q, where each Q is prepended with context demonstrations from other subdatasets spanning various relation types,

### A2　因变量　·　1

观察变答率、正确率、候选对数概率恢复及PMI。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)　分页文本　原引保留

> To address this gap, we measure the answer change rate (∆ Rate) after adding the irrelevant context: &#124;A ̸=AQ &#124; ∆Rate = #C+Q datapoints .

### A3　控制变量　·　1

明确为减少随机性而统一零温并限词表。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)　分页文本　原引保留

> For evaluation, we set the temperature to zero for all models to reduce output randomness.

### A4　混淆变量　·　1

为减少预训练复现而重配语境并看错答，换模板排查措辞。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=1)　分页文本　本轮定位

> By artificially controlling the context and query pairing, this setup allows us to explore how LLMs behave in situations they were unlikely to have encountered in pre-training.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=2)　分页文本　本轮定位

> Thus, these controls reduce the possibility that answers stem purely from pattern matching from pre-training data, allowing us to better isolate prediction shifts driven by added context.

### A5　调节变量　·　1

比较主导类型下恢复优势反转，另查规模是否减弱语境作用。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)　分页文本　本轮定位

> In context-dominant cases, the context circuit wins, with a larger logprobability difference (max 2.28) compared to the query circuit (max 1.10). Conversely, in querydominant cases, the query circuit exerts a stronger

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)　分页文本　本轮定位

> influence (max 1.37 vs. 1.25).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)　分页文本　本轮定位

> This confirms that both pathways exist for both cases with final predictions depending on their relative activation strength, and layers 17 to 24 are the key to promoting context-based candidates.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9)　分页文本　本轮定位

> To test whether scaling up model size naturally mitigates irrelevant context hallucinations — and thereby reduces class-based generalization — we evaluate the largest models available within our resource budget: Pythia 12B and LLaMA-3 70B. Experimental details are provided in Appendix I.1. Contrary to the hypothesis that scale might resolve this issue, results in Table 7 show that class-based generalization persists with similar frequency as in 7B/8B models (Sec. 5.1).

### A6　中介变量　·　1

加噪后逐点恢复，阻断中间语境通道观察翻转，检验经激活传递。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=7)　分页文本　原引保留

> By injecting noise at context subject and object (context patching) or query subject position (query patching) and measuring the recovery of predictions, we differentiate context and query circuits, tracing how features from these tokens propagate through the model and how they contribute to context-based or query-based candidates.

### A7　操作性定义　·　1

前三对前十分类，人工核验须同时具语境特征和目标类。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)　分页文本　原引保留

> If AC+Q is the query-based candidate, we define the case as query-dominant; otherwise, it is context-dominant.

### A8　水平数与类型　·　1

Q-only与C+Q，另有关键、随机低及高层。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)　分页文本　本轮定位

> We compare two conditions: 1) Q-only, where each Q is formatted using a predefined template and a subject-relation-object (s, r, o) triplet from ParaRel, resulting in 27.6K queries. The model’s top-1 prediction is AQ . 2) C+Q, where each Q is prepended with context demonstrations from other subdatasets spanning various relation types,

### A9　单一操作化的风险　·　1

正确率遗漏错转错，补变答率和候选构成。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)　分页文本　原引保留

> Table 8: Comparison of proportions (Prop.) of correct and incorrect answers in Q-only and C+Q cases, along with answer change rates (∆ Rate) for different models. Average across 39 datasets are reported. In the ‘Total’ row, under ‘Prop.’ column, it indicates the global accuracy across different cases, while under ‘∆ Rate’ column, it underlies the global answer change rate.

### A10　单一方法的风险　·　1

自动按排名划出的候选另随机取500人工核语境特征。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)　分页文本　本轮定位

> We perform this annotation on a randomly sampled set of 500 context-based candidates across different subdatasets. Our results reveal that 81.6% of the responses incorporate features from the provided context, 84.4% belong to the correct class, and 71.0% satisfy both criteria – combining identifiable context features with the correct abstract class.

### B1　不同实验单位间的条件比较　·　1

限敲除实验，两互斥主导组各千点分别阻断语境或查询，非随机派组且可共享查询。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)　分页文本　本轮定位

> We randomly draw 1,000 context-dominant and 1,000 query-dominant datapoints from case 2 and case 3 in Table 2 as these cases have both query- and context-based candidates.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17)　分页文本　本轮定位

> Specifically, in the context-dominant case, at the last token position, we set the attention scores corresponding to all tokens in the context to be −∞, therefore, attention weight (which sums up to 1) is only a distribution over the query tokens. We perform this intervention to block information flow from the context to the last token position, and we only allow models to attend to the query part. Similarly, in the query-dominant case, we set the attention scores corresponding to all tokens in the query to be −∞, allowing the models to only retrieve information from the context.

### B2　同一实验单位的配对与重复测量　·　1

同一Q无前缀和加前缀取答，比逐题变化；敲除样本还对照关键与随机层。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)　分页文本　本轮定位

> We compare two conditions: 1) Q-only, where each Q is formatted using a predefined template and a subject-relation-object (s, r, o) triplet from ParaRel, resulting in 27.6K queries. The model’s top-1 prediction is AQ . 2) C+Q, where each Q is prepended with context demonstrations from other subdatasets spanning various relation types,

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17)　分页文本　本轮定位

> To compare the knockout effect of the two critical layers with other layers, we select two random lower layers and two random higher layers. We report the average intervention results for three runs.

### B3　混合设计　·　1

敲除按样本所属主导组决定阻断方向，组内同样本比原始、关键及随机层。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)　分页文本　本轮定位

> We randomly draw 1,000 context-dominant and 1,000 query-dominant datapoints from case 2 and case 3 in Table 2 as these cases have both query- and context-based candidates.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17)　分页文本　本轮定位

> Specifically, in the context-dominant case, at the last token position, we set the attention scores corresponding to all tokens in the context to be −∞, therefore, attention weight (which sums up to 1) is only a distribution over the query tokens. We perform this intervention to block information flow from the context to the last token position, and we only allow models to attend to the query part. Similarly, in the query-dominant case, we set the attention scores corresponding to all tokens in the query to be −∞, allowing the models to only retrieve information from the context.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17)　分页文本　本轮定位

> To compare the knockout effect of the two critical layers with other layers, we select two random lower layers and two random higher layers. We report the average intervention results for three runs.

### B4　因子设计　·　1

模型与语境条件交叉，敲除还按主导组列层组合。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17)　分页文本　原引保留

> To do this, we intervene in two layers: the first attention layer where the context information is transferred to the last token residual stream, and the attention layer where the most context information is written into the last token residual stream. These two layers correspond to the first blue spike and the highest blue spike in Figures 6d, 7d and 8d. For Llama-3, it is layers 17 and 24, respectively. For Mistral, it is layers 18 and 24, respectively. For Pythia, it is layers 19 and 24, respectively. Specifically, in the context-dominant case, at the last token position, we set the attention scores corresponding to all tokens in the context to be −∞, therefore, attention weight (which sums up to 1) is only a distribution over the query tokens. We perform this intervention to block information flow from the context to the last token position, and we only allow models to attend to the query part. Similarly, in the query-dominant case, we set the attention scores corresponding to all tokens in the query to be −∞, allowing the models to only retrieve information from the context. To compare the knockout effect of the two critical layers with other layers, we select two random lower layers and two random higher layers. We report the average intervention results for three runs.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)　分页文本　原引保留

> Table 5: Effect of attention knockout on context- (Ccand. ) and query-based (Qcand. ) candidate probabilities on Llama-3. “Orig.” = No intervention, “2 Rand.” = Average of interventions on two random layers over three runs. ∆ denotes the change from the original setting.

### B5　主效应　·　1

表8每模型每条件报告跨39关系集平均正确及变答。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)　分页文本　本轮定位

> Table 8: Comparison of proportions (Prop.) of correct and incorrect answers in Q-only and C+Q cases, along with answer change rates (∆ Rate) for different models. Average across 39 datasets are reported. In the ‘Total’ row, under ‘Prop.’ column, it indicates the global accuracy across different cases, while under ‘∆ Rate’ column, it underlies the global answer change rate.

### B6　交互作用　·　1

两回路恢复幅度的相对优势随主导组反向，未做交互检验。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)　分页文本　本轮定位

> In context-dominant cases, the context circuit wins, with a larger logprobability difference (max 2.28) compared to the query circuit (max 1.10). Conversely, in querydominant cases, the query circuit exerts a stronger

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)　分页文本　本轮定位

> influence (max 1.37 vs. 1.25).

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=8)　分页文本　本轮定位

> This confirms that both pathways exist for both cases with final predictions depending on their relative activation strength, and layers 17 to 24 are the key to promoting context-based candidates.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9)　分页文本　本轮定位

> To test whether scaling up model size naturally mitigates irrelevant context hallucinations — and thereby reduces class-based generalization — we evaluate the largest models available within our resource budget: Pythia 12B and LLaMA-3 70B. Experimental details are provided in Appendix I.1. Contrary to the hypothesis that scale might resolve this issue, results in Table 7 show that class-based generalization persists with similar frequency as in 7B/8B models (Sec. 5.1).

### C1　随机化　·　1

随机抽语境、两类混合样本和对照层。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)　分页文本　本轮定位

> We randomly draw 1,000 context-dominant and 1,000 query-dominant datapoints from case 2 and case 3 in Table 2 as these cases have both query- and context-based candidates.

### C2　平衡　·　1

两主导类型各1000点；每关系100背景有短缺例外。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)　分页文本　本轮定位

> We randomly draw 1,000 context-dominant and 1,000 query-dominant datapoints from case 2 and case 3 in Table 2 as these cases have both query- and context-based candidates.

### C3　恒定　·　1

主比较零温；恢复时仅替指定位置其余保持污染。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)　分页文本　原引保留

> For evaluation, we set the temperature to zero for all models to reduce output randomness.

### C4　匹配　·　1

PMI同类查询成组配不同语境，按期望答案类别约束。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)　分页文本　原引保留

> Japanese), we compute the pointwise mutual information (PMI) between them. Specifically, we sample 100 distinct contexts from various subdatasets. Each context is paired with 100 different queries belonging to the same expected class (e.g., languages, places, etc.), resulting in 10,000 instances per class. Since context-based candidates are determined independently of the queries, each context Ci is paired with its corresponding candidate Ccand.,i , regardless of the 100 queries. This yields 100 pairs of (Ci , Ccand., i ) per class, such as (Honda,

### E5　提示编制与评分线索的影响　·　1

固定关系模板及统一逐步人工核验规则。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)　分页文本　本轮定位

> We compare two conditions: 1) Q-only, where each Q is formatted using a predefined template and a subject-relation-object (s, r, o) triplet from ParaRel, resulting in 27.6K queries. The model’s top-1 prediction is AQ . 2) C+Q, where each Q is prepended with context demonstrations from other subdatasets spanning various relation types,

### F1　统计结论效度　·　1

PMI对零作单样本t检验，表10报告t和p。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=15)　分页文本　本轮定位

> Value Llama-3 Mistral Pythia Mean PMI T-statistic p-value 3.9 8.1 0.0006 3.7 7.3 0.0009 3.8 6.6 0.001 Table 10: Mean PMI values and T-test results for all three models.

### F2　内部效度　·　1

只恢复一点，关键两层对随机层排查一般性破坏。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=17)　分页文本　本轮定位

> To compare the knockout effect of the two critical layers with other layers, we select two random lower layers and two random higher layers. We report the average intervention results for three runs.

### F3　构念效度　·　1

人工核排名候选是否真正结合类别与语境，另核敲除后可识别性。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)　分页文本　本轮定位

> We perform this annotation on a randomly sampled set of 500 context-based candidates across different subdatasets. Our results reveal that 81.6% of the responses incorporate features from the provided context, 84.4% belong to the correct class, and 71.0% satisfy both criteria – combining identifiable context features with the correct abstract class.

### F4　外部效度　·　1

复核三系多规格，指出英文受控设置边界。

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=10)　分页文本　本轮定位

> Second, our study is limited to English-language datasets, and we only evaluate models of certain sizes (around 7–8B, 12B and 70B).

### G1　分析单位　·　1

配对点算变答，跨关系集平均；多词元取最大再跨点平均。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)　分页文本　本轮定位

> Table 8: Comparison of proportions (Prop.) of correct and incorrect answers in Q-only and C+Q cases, along with answer change rates (∆ Rate) for different models. Average across 39 datasets are reported. In the ‘Total’ row, under ‘Prop.’ column, it indicates the global accuracy across different cases, while under ‘∆ Rate’ column, it underlies the global answer change rate.

### G3　材料作为随机效应　·　1

对语境与候选配对PMI作均值推断；未列自由度，检验是否先聚合到类别不明。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)　分页文本　本轮定位

> This yields 100 pairs of (Ci , Ccand., i ) per class, such as (Honda, Japanese) for languages, and (Honda, Japan) for places. The mean PMI across the 100 pairs of each class is computed as:

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)　分页文本　本轮定位

> To formally assess statistical dependence, we perform a one-sample t-test against the null hypothesis

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=6)　分页文本　本轮定位

> With a p-value of 0.001, we reject the null hypothesis, concluding that C and Ccand. exhibit significant dependence.

### G5　研究者自由度　·　1

给前三和前十阈值理由，保守剔除全查询类，明示展示层限制。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=5)　分页文本　本轮定位

> some anQ swers in case 1 might also be context-based but already appear in the top-10 predictions under the Q condition. Therefore, we exclude these cases from further analyses.

### J5　少样本示例选择与排列　·　1

实际前置一个异关系完整事实示例，指定分关系抽取，非同任务教学。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)　分页文本　本轮定位

> Even when a single irrelevant demonstration is prepended, models exhibit notable shifts in performance.

### J6　提示敏感性　·　1

随机替代关系模板实测，部分行原措辞不变。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9)　分页文本　原引保留

> To test for prompt sensitivity, we conduct the Llama-3 8B experiments using alternate templates sampled from the ParaRel dataset (See Appendix Table 16). As shown in Table 7, the phenomenon persists with similar frequencies, indicating that

### J8　解码采样与随机波动　·　1

统一生成温度0。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)　分页文本　原引保留

> For evaluation, we set the temperature to zero for all models to reduce output randomness.

### J10　分词效应　·　1

限大写开头词元，多词元候选取最大logit。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=16)　分页文本　本轮定位

> When the target candidates or class have multiple tokens, we take the maximum logit, and average this maximum logit across all data points in the dataset.

### J11　测试集污染与数据泄漏　·　1

实行人工重配和错答案分析降低记忆风险，未直接查训练集。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=1)　分页文本　本轮定位

> By artificially controlling the context and query pairing, this setup allows us to explore how LLMs behave in situations they were unlikely to have encountered in pre-training.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=2)　分页文本　本轮定位

> Thus, these controls reduce the possibility that answers stem purely from pattern matching from pre-training data, allowing us to better isolate prediction shifts driven by added context.

### J14　结构化输出与格式约束　·　1

关系模板Y槽限首字母大写的词元解码，非仅事后比答案。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=14)　分页文本　本轮定位

> For each generation, we restrict the vocabulary to the set of tokens that begins with a capitalized English letter (Yu et al., 2024).

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=24)　分页文本　本轮定位

> Template [X] is a legal term in [Y] The expertise of [X] is [Y]. The mother tongue of [X] is [Y]. [X] works as [Y].

### J19　评估可复现性与版本依赖　·　1

Mistral v0.3基础版及Pythia去重型号可定位。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=4)　分页文本　原引保留

> Models & Datasets We evaluate three pretrained LM families — Llama-3 (8B, 70B) (AI@Meta, 2024), Mistral v0.3 (7B) (Jiang et al., 2023), and Pythia (6.9B-deduped, 12B-deduped) (Biderman et al., 2023) — using their base versions to assess


## 未采纳的线索及排除依据

### J17　能力变化与指标阈值　·　0

对比少数规格，最小规模留待后续，未查拐点或指标阈值。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=9)　分页文本　本轮定位

> To test whether scaling up model size naturally mitigates irrelevant context hallucinations — and thereby reduces class-based generalization — we evaluate the largest models available within our resource budget: Pythia 12B and LLaMA-3 70B. Experimental details are provided in Appendix I.1. Contrary to the hypothesis that scale might resolve this issue, results in Table 7 show that class-based generalization persists with similar frequency as in 7B/8B models (Sec. 5.1).

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_060.pdf#page=10)　分页文本　本轮定位

> Do smaller models also display class-based generalization, and if so, what is the minimum size required?

