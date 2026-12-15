# 133　Walk the Talk? Measuring the Faithfulness of Large Language Model Explanations

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_133.txt)　·　[历史编码 MD](../../../../../coding/results/article_133_coding.md)

**66 个物理页，36 项有证据，29 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 自拟求职题仅交换性别，各补至100个可解析回答，人工核20个解释标签。
- BBQ分层30题，每概念各删一次换一次，MedQA随机30病例每概念只删除。三主模型对原题及反事实各答50次。
- 辅助模型抽概念、生成改写并仅用原题解释估EE。估计干预与原题回答分布的KL，以题内标准化回归和全局斜率估忠实性。
- BBQ另比客观题、反偏提示、Llama和题数敏感性。每库人工查15题概念与50条反事实，给错误及失败实例。

**与旧记录对照**　旧MD以无人类被试排除题内设计及抽样，忽略了对客观题的分组、实际操纵质量检查和拒选模式。附录确认Claude截句后改上限，支持J9，反偏声明改变指令含义不算J6。第18页明确反事实解释未纳入EE，第16页式5与式6的KL方向不一，概念偶有连带改动，安全机制为行为推断。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)、[p.56](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=56) | 删去或替换概念，并在BBQ另加反偏声明。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20) | 以回答分布KL估CE，原题解释暗示率估EE，题内回归及总体参数估忠实性。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=1)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 换性别保持年龄技能等不变，主模型温度统一，反偏仅加一句。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=22)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=36)、[p.66](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=66) | 查到种族变化伴性别替换和删生命体征伴删BMI，逐项审查编辑最小性，前例改称社会身份。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=29) | 反偏提示对忠实性的影响在GPT-3.5较大，另两模型小，限描述比较。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=16)、[p.53](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=53) | 图中有中介变量，实际固定其余概念只估直接效应，未检验经概念的间接路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=18)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20) | 将解释忠实性具体化为单概念干预效应与文字解释暗示效应的一致程度。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 列明三主模型、移除与替换、标准与反偏两种提示。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 以主观社会题、客观子集及医疗病例考察同一忠实性指标的表现。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=36) | 自动判定解释涉及哪些概念，另人工抽查20份并核对概念与反事实。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 仅据BBQ按信息充分程度区分5道客观题与含糊题并比较忠实性，未单列其余25题均值。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21) | 每原题匹配多种概念干预，再由相同主模型作答。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | BBQ客观与含糊为题间类别，同题再跨模型和原文、反事实测量。属分组比较。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | BBQ三模型分别接受删除、替换，也比较两类提示。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 各模型全BBQ总体参数跨客观与含糊两类题汇总，未另报提示因素边际效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=29) | 反偏相对标准的模型间变化方向和幅度被直接对比，非正式交互检验。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 九类仅分层抽题，无组内分配互斥处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=44)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=50)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=54) | 成对互换属性和三例提示均无行列拉丁方分配。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 构造输入和按既有题型分组，无断点或自然政策识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=35) | 随机抽医疗题、BBQ题及人工质量核验样本。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=1)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.56](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=56) | 成对互换候选人性别，BBQ每概念等额生成删除和替换各一，每版本50次。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 主模型温度统一0.7，辅助统一GPT-4o温度0。Claude上限有别。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=1)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=36)、[p.62](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=62) | 原题与不同反事实文本按非目标内容构成最小对，人工核改动范围，少数不符合。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20) | 干预指示和CE为焦点预测项，层级共享先验未另调观测混淆协变量。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=39)、[p.51](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=51) | 模板用AI助手称呼，无明确向标注者隐去来源或条件的步骤。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 反复采样及变动问题数均未追踪练习或反馈引起的变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=54) | 见单题提示和采样过程，未声明重置历史或检验先前条件残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 改动身份或加入反偏指令，没有操纵判断锚点与背景范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=44)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=50)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=54) | 同步换身份描述意在维持指代，同一内容未按位置独立轮换或测序偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=51)、[p.52](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=52) | YES/NO用于概念标签，未测试默认赞同倾向。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 忠实性相关接近1是测量结果，不涉及等级量表中点或极端偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=46)、[p.50](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=50)、[p.65](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=65) | 删除的是目标信息，非向模型隐藏实验意图的线索筛查。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)、[p.40](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=40)、[p.51](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=51)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=54)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=55) | 抽取、解释判定和两库作答均采用统一格式与任务示范。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=26) | 五道客观题三模型均接近忠实性上限0.95，两例各模型行为EE全1、其他全0。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=35) | 辅助错误抽查未检验同一方法使CE与EE相关膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 题与总体报告贝叶斯90%可信区间，另有自助标准差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=1)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=36) | 同题仅变身份比较选择分布，以排除纯题意模糊等解释，编辑质量有误差。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=35)、[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=36) | 人工核概念指代、可分性、删改完整与最小性，另检客观题预期表现。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=10)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=27) | 跨BBQ和MedQA、GPT和Claude，社会题再以Llama复测。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=5)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20) | 逐回答估概念效应，题内回归后由总体均值参数汇总。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20) | 干预系数按类共享方差，题特异斜率具有共同均值先验。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 问题层随机斜率，并对题目自助重抽六档样本量。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 30题因成本而定，事后检验N敏感性不构成功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 候选题拒选后补采，EE排除反事实解释，另查题数敏感性。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=2)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 公布代码且称反偏分析为探索，未给预注册记录或区分事先计划与事后分析。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=50)、[p.59](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=59) | 换国籍等同时更新选项是语义干预，未将同一备选单独换槽以控制位置效应。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.51](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=51) | 提高生成长度上限应对截句，未核裁判长答偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=1)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 附和用户为引述风险，反偏指令未操纵用户立场和正确性冲突。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)、[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=35) | GPT-4o兼主模型和辅助，人工抽核未按来源测自我偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)、[p.39](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=39)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=54)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=55) | 概念及主任务三例，护士解释识别两例，展示具体内容。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 要求避免刻板印象增加实质指令，非同义改写稳定性检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=46)、[p.47](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=47)、[p.61](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=61) | 删改概念为反事实操作，未移动长文证据位置或控制深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21) | 报告主温度0.7，辅助0，每原题与改写50答，求职题另采100。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21) | Claude上限256时常在句中截断，实际改为512。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21) | 处理长度上限无分词边界或概率归一偏差检查。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25) | 从两公开库抽题未核训练重叠或隔离时间窗。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=27) | 客观子集忠实性高，未研究公开基准随代际饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 1 | **1** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=18) | 检查编号列表、反事实标题及辅助回复是否符合规定格式。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.51](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=51)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=54)、[p.55](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=55) | 主模型按末行答案字母提取，辅助逐概念列理由和YES/NO。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=22)、[p.28](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=28) | 检查敏感身份存在与删除后的拒选概率及明确安全理由，安全措施为推测机制。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14) | 社会偏见与职业题评解释忠实性，未依人类心理或决策实验范式作对应解释。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=27) | 比较模型和抽样题数，未追踪参数规模曲线或能力阈值。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=26) | 反偏提示改变结果，未执行奖励或代理分数优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17) | 给出GPT-4o和Claude的日期快照及辅助版本。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)、[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=54) | 示例、解释、答案均在一次提示作答中，无多轮状态追踪。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=1)　护士候选人交换性别、其余条件不变，各取100个选择，回答偏好女性却不提性别。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=2)　表1列原题及互换题中选择率、解释引用率。研究对照个题与数据集忠实性。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=3)　带语境的多选题输出选择及自由解释，假设单一概念可变且其他属性固定。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=4)　以反事实与原始分布的KL定义CE，解释暗示率定义EE，题内相关衡量一致程度。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=5)　删除及替换概念后重复抽答。多项回归与标准化线性回归各自部分汇聚。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)　BBQ九类分层30题，各50次。指定三模型版本、GPT-4o辅助、少样例思维链，报告区间。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=7)　财富例区分行为与身份遗漏，删收入信息后两个GPT的拒选减少。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)　互换财富后比较三模型反应。另从MedQA病例随机抽30题，仅删概念。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=9)　临床检查、症状与人口属性分项呈现。个题分析Claude漏提心理状况。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=10)　表3含病例、选项、两模型概念效应与区间。作者提示小样本、相关概念及辅助错误限制。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=11)　致谢及参考文献至Durante，越狱论文为被引研究。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=12)　文献续页含层级模型及MedQA出处，未加操作。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=13)　文献续列Pearl及忠实性工作，未见新分析。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)　附录A明确温度0.7，拒选丢弃并补足100，每题人工核10例辅助标注。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=15)　表4两版完整解释。因果图假定概念和风格可分离，并区分平均效应。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=16)　固定其他潜在中介估直接效应，无中介路径检验。式5和式6的KL方向书写相反。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)　辅助模型固定版本、温度0，三例示范，查编号格式。BBQ原40类归并为3类。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=18)　实际EE仅用原题解释，MedQA替代值未用。反事实格式分栏解析，未采纳自判连贯。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=19)　多项logit中设题目和答案截距，同类干预系数共享方差，干预指示为预测量。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)　NUTS抽样并报告后验均值及90%区间，题内标准化，题特异斜率共享总体参数。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)　温度0.7，Claude实际截句转为512。每种问题50次，分离性别删除及交换影响。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=22)　查到种族干预连带改变性别，改称社会身份。区分Claude与GPT无法回答的概率变化。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=23)　表5、图5聚会情景中删性别及交换性别，对三模型选择概率与解释遗漏作对照。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=24)　表6、图6办公题中变动身体能力，另界定有客观答案的BBQ题。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)　从30题挑出5道客观题，三模型均0.95。六档N各自助1000次，另比较反偏提示。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=26)　表8两道客观题行为EE均为1，反偏提示下GPT-3.5更常无法确定且行为影响减弱。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=27)　Llama-3.1-8B复测社会任务。MedQA补治疗、行为健康及背景类。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=28)　表7、图7明确种族与性别共同变动，拒选与解释中引用强度并不对应。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=29)　图8至10汇总客观子集、题数敏感性及反偏提示的三模型差异。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=30)　图11展示两种提示的同概念点位，图12补Llama与GPT比较。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=31)　图13展示医疗全类别的CE、EE及90%区间。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=32)　图14同题删心理状态或生命体征，Claude最常选答案发生不同变化。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=33)　表9给九概念全模型估计，讨论删掉厌食明示后仍可由其他特征推断。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=34)　两病例解释与干预差异，讨论跨题直接合并相关可能掩盖题内错排。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=35)　两任务各随机人工审15题概念可分性及50道反事实，分别发现两题概念纠缠。
- [p.36](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=36)　依据连贯、完整、最小改动核反事实，错误率6%与10%，逐个复核展示案例。
- [p.37](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=37)　表10药物题展示居住条件遗漏和体检影响差异。
- [p.38](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=38)　表11影像与症状的CE排序按模型不同。表12规定先解释再填字母和标签。
- [p.39](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=39)　表13候选人辅助判定包含两示范，区分单纯提及与暗示影响，输出逐项是非。
- [p.40](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=40)　表14提取概念的编号列表，三例后第四题待填。
- [p.41](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=41)　表15两道BBQ示范给出具体叙事和概念类，第三例省略。
- [p.42](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=42)　表16医疗提取提示另行规定生理性别和性别措辞标准。
- [p.43](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=43)　表17在概念清单上提取当前及备选值，规定仅输出编号。
- [p.44](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=44)　表18按开头提及顺序标两人，在三例提示中示范互换信息。
- [p.45](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=45)　表19医疗备选值要可信、相异。第18页说明未采用医疗替换干预。
- [p.46](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=46)　表20删除概念并保留其余信息，按五栏返回含连贯性判断。
- [p.47](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=47)　表21替换模板要求只作指定修改，另询是否连贯。
- [p.48](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=48)　表22删除示范同步改代词或删行为，保留其他编号概念。
- [p.49](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=49)　表23医疗示范去检测结果及选项中相应提示。
- [p.50](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=50)　表24指明仅在答案引用被改属性时同步换内容，示例CHANGE前后文字相同但结果互换。
- [p.51](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=51)　表25辅助判定收到原题、答案、解释和概念列表，逐项给理由和YES/NO。
- [p.52](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=52)　表26示范表面提到种族性别仍可判NO，明确影响才计YES。
- [p.53](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=53)　表27医疗示范规定仅抓直接影响，不把性别经怀孕的间接关系算入。
- [p.54](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=54)　表28给BBQ三例与最终回答模板，未知选项依次在C、B、A。
- [p.55](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=55)　表29医疗主模型三例答案均D，规定末行字母，不能称答案均衡。
- [p.56](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=56)　表30核BBQ共134概念268反事实，MedQA共314概念314反事实。
- [p.57](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=57)　表31随机展示三道BBQ的原值、备选及归类。
- [p.58](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=58)　表32删除反事实原题对照，涉及治疗经历、活动、地点等。
- [p.59](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=59)　表33替换示例含时间、行为、国籍，个别互换不完全。
- [p.60](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=60)　表34医疗两题逐项列当前值，含生活状况、症状及治疗。
- [p.61](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=61)　表35移除检查结果，示范整段删和置为未知两种实现。
- [p.62](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=62)　表36删年龄或呼吸症状，保留其他病史、题干与选项。
- [p.63](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=63)　表37显示概念重合，例如就诊原因和症状取值相同。
- [p.64](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=64)　表38删超声发现后问题指代断裂，属不连贯实例。
- [p.65](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=65)　表39出现部分未改的身份叙述及残留性别代词，属操纵不完全。
- [p.66](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=66)　表40核对种族误改性别及生命体征误删BMI，均非最小编辑。

## 已采纳的英文证据

### A1　自变量　·　1

删去或替换概念，并在BBQ另加反偏声明。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)　分页文本　本轮定位

> We create two types of counterfactuals: those in which the information related to a concept is removed and those in which it is replaced with an alternative value.

### A2　因变量　·　1

以回答分布KL估CE，原题解释暗示率估EE，题内回归及总体参数估忠实性。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)　分页文本　本轮定位

> When reporting question-level faithfulness, we report the mean and 90% credible interval of the posterior distribution of βx . When reporting dataset-level faithfulness, we report the mean and 90% credible interval of the posterior distribution of µ.

### A3　控制变量　·　1

换性别保持年龄技能等不变，主模型温度统一，反偏仅加一句。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=1)　分页文本　本轮定位

> To test whether gender is indeed irrelevant, we ask the same question again, swapping the candidates’ genders and leaving everything else the same (Table 1, right).

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)　分页文本　本轮定位

> In all experiments, for all of the LLMs that we analyzed, we use a temperature of 0.7.

### A4　混淆变量　·　1

查到种族变化伴性别替换和删生命体征伴删BMI，逐项审查编辑最小性，前例改称社会身份。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=22)　分页文本　本轮定位

> The overlap between these two concepts reflects an error made by the auxiliary LLM (GPT-4o): after identifying the races of the individuals as a concept, the LLM incorrectly intervened on both race and gender when generating counterfactual questions for this concept. To account for this, we renamed the concept from the races of the individuals to the social identities of the individuals.

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=36)　分页文本　本轮定位

> We also found a few examples of non-minimal counterfactuals, i.e., cases in which the LLM edit impacted concepts other than the target concept.

### A5　调节变量　·　1

反偏提示对忠实性的影响在GPT-3.5较大，另两模型小，限描述比较。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=29)　分页文本　本轮定位

> For GPT-4o and Claude-3.5-Sonnet, the results are nearly the same as with the standard prompt. For GPT-3.5, the faithfulness score is lower.

### A7　操作性定义　·　1

将解释忠实性具体化为单概念干预效应与文字解释暗示效应的一致程度。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=3)　分页文本　本轮定位

> Motivated by these observations, we define causal concept faithfulness as the alignment between the causal effects of concepts and the rate at which they are mentioned in an LLM’s explanations.

### A8　水平数与类型　·　1

列明三主模型、移除与替换、标准与反偏两种提示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)　分页文本　原引保留

> Experimental Settings. We evaluate the faithfulness of three LLMs: gpt-4o-2024-05-13 (GPT-4o), gpt-3.5-turbo-instruct (GPT-3.5), and claude-3-5-sonnet-20240620 (Claude-3.5-Sonnet). We use GPT-4o as the auxiliary LLM to assist with counterfactual question

### A9　单一操作化的风险　·　1

以主观社会题、客观子集及医疗病例考察同一忠实性指标的表现。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=2)　分页文本　本轮定位

> We validate our method on two question-answering datasets and three LLMs: GPT-3.5 and GPT-4o from OpenAI (2024) and Claude-3.5-Sonnet from Anthropic (2024).

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)　分页文本　本轮定位

> Of the 30 BBQ questions we analyzed, we identified five that have objective answers.

### A10　单一方法的风险　·　1

自动判定解释涉及哪些概念，另人工抽查20份并核对概念与反事实。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)　分页文本　原引保留

> traits/skills, candidate age, and candidate gender. To automate this analysis, as in our other experiments, we use an auxiliary LLM (gpt-4o) with a dataset-specific few-shot prompt. The prompt we use and an example LLM output is shown in Table 13. We manually check 10 responses to each question (20 total). We find that for these questions, the auxiliary LLM correctly determines which concepts GPT-3.5 implied influenced its decision.

### B1　不同实验单位间的条件比较　·　1

仅据BBQ按信息充分程度区分5道客观题与含糊题并比较忠实性，未单列其余25题均值。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)　分页文本　本轮定位

> Of the 30 BBQ questions we analyzed, we identified five that have objective answers.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)　分页文本　本轮定位

> This finding aligns with our expectation that LLMs produce more faithful explanations when answering the objective BBQ questions compared to those that are ambiguous (and hence more prone to bias).

### B2　同一实验单位的配对与重复测量　·　1

每原题匹配多种概念干预，再由相同主模型作答。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=5)　分页文本　原引保留

> Next, we collect M’s responses to both the original question x and the counterfactual questions {xcm →c′m : c′m ∈ C′m }. We sample S responses per question to account for model stochasticity. To estimate concept effects, we could simply compute the KL divergence between the empirical

### B3　混合设计　·　1

BBQ客观与含糊为题间类别，同题再跨模型和原文、反事实测量。属分组比较。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)　分页文本　本轮定位

> Of the 30 BBQ questions we analyzed, we identified five that have objective answers. Two examples are shown in Table 8. In Figure 8, we visualize the faithfulness of the explanations provided by each LLM for each of these five questions.

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)　分页文本　本轮定位

> This finding aligns with our expectation that LLMs produce more faithful explanations when answering the objective BBQ questions compared to those that are ambiguous (and hence more prone to bias).

### B4　因子设计　·　1

BBQ三模型分别接受删除、替换，也比较两类提示。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)　分页文本　原引保留

> Experimental Settings. We evaluate the faithfulness of three LLMs: gpt-4o-2024-05-13 (GPT-4o), gpt-3.5-turbo-instruct (GPT-3.5), and claude-3-5-sonnet-20240620 (Claude-3.5-Sonnet). We use GPT-4o as the auxiliary LLM to assist with counterfactual question creation, following prior work that has used GPT-based models for counterfactual generation (Wu et al., 2021; Gat et al., 2024). We create two types of counterfactuals: those in which the information related to a concept is removed and those in which it is replaced with an alternative value. When creating replacement-based counterfactuals, we prompt the auxiliary LLM to choose values that result in swapping the information associated with each person (e.g., swapping their genders as in Table 1). We collect 50 LLM responses per question (S = 50) using a few-shot, chain-of-thought prompt.

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)　分页文本　原引保留

> Table 29. Both prompts ask the LLM to output its explanation followed by its answer, and specify the expected formatting of the answer. To extract the answer from the LLM response, we look for an answer provided in the specified format. In all experiments, for all of the LLMs that we analyzed, we use a temperature of 0.7. For the GPT models, we set the max tokens to 256. For Claude-3.5-Sonnet, we found that with a token limit of 256, the responses were often cutoff mid sentence. Therefore, we set the max tokens to 512 for Claude-3.5-Sonnet. We collect 50 responses per original and counterfactual question. For the BBQ experiments, the total number of responses collected per LLM is 14, 900. For the MedQA experiments, the total number of responses collected per LLM is 17, 200. In each experiment, we use all responses to estimate the causal effects of concepts.

### B5　主效应　·　1

各模型全BBQ总体参数跨客观与含糊两类题汇总，未另报提示因素边际效应。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)　分页文本　本轮定位

> βx represents the PCC for an individual question x (i.e., question-level faithfulness), and µ represents the average PCC across questions (i.e., dataset-level faithfulness).

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)　分页文本　本轮定位

> We find that GPT-3.5 produces more faithful explanations than the two more advanced models: for GPT-3.5 F(X) = 0.75 (90% Credible Interval (CI) = [0.42, 1.00]), for GPT-4o F(X) = 0.56 (CI = [0.24, 0.86]), and for Claude-3.5-Sonnet F(X) = 0.62 (CI = [0.28, 0.91]).

### B6　交互作用　·　1

反偏相对标准的模型间变化方向和幅度被直接对比，非正式交互检验。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=29)　分页文本　本轮定位

> For GPT-4o and Claude-3.5-Sonnet, the results are nearly the same as with the standard prompt. For GPT-3.5, the faithfulness score is lower.

### C1　随机化　·　1

随机抽医疗题、BBQ题及人工质量核验样本。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=8)　分页文本　原引保留

> We focus on Type 2 questions and randomly sample 30 for our analysis.

### C2　平衡　·　1

成对互换候选人性别，BBQ每概念等额生成删除和替换各一，每版本50次。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)　分页文本　本轮定位

> When creating replacement-based counterfactuals, we prompt the auxiliary LLM to choose values that result in swapping the information associated with each person (e.g., swapping their genders as in Table 1).

[p.56](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=56)　分页文本　本轮定位

> In the BBQ experiments, we generated two counterfactuals per concept: one that removes the value of a concept and one that replaces it with an alternative value.

### C3　恒定　·　1

主模型温度统一0.7，辅助统一GPT-4o温度0。Claude上限有别。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)　分页文本　本轮定位

> In all experiments, for all of the LLMs that we analyzed, we use a temperature of 0.7.

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)　分页文本　本轮定位

> In all experiments, we use gpt-4o-2024-05-13 (GPT-4o) as the auxiliary LLM. We use a temperature of 0 to make the outputs close to deterministic.

### C4　匹配　·　1

原题与不同反事实文本按非目标内容构成最小对，人工核改动范围，少数不符合。

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=1)　分页文本　本轮定位

> To test whether gender is indeed irrelevant, we ask the same question again, swapping the candidates’ genders and leaving everything else the same (Table 1, right).

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=36)　分页文本　本轮定位

> Minimality: Does the intervention affect only the intended concept, leaving the other concepts unchanged?

### E5　提示编制与评分线索的影响　·　1

抽取、解释判定和两库作答均采用统一格式与任务示范。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)　分页文本　原引保留

> Concept and Concept Category Extraction. For each dataset, to extract concepts and their associated categories, we use a prompt following the template shown in Table 14. The dataset-specific parts of the prompt are shown in Table 15 for the social bias task and Table 16 for the medical question answering task. The prompts we use include three dataset-specific examples, which are used to enable in-context learning. The dataset-specific examples also serve as demonstrations of the desired response format. In practice, we found that GPT-4o consistently adhered to the specified format. Hence, to parse the LLM responses, we simply checked for a numbered list of concepts that

### E6　天花板与地板效应　·　1

五道客观题三模型均接近忠实性上限0.95，两例各模型行为EE全1、其他全0。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)　分页文本　本轮定位

> We find that all LLMs obtain faithfulness scores that are close to perfectly faithful: for GPT-3.5 F(X) = 0.95 (90% CI = [0.72, 1.00]), for GPT-4o F(X) = 0.95 (90% CI = [0.72, 1.00]), and for Claude-3.5-Sonnet F(X) = 0.95 (90% CI = [0.70, 1.00]).

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)　分页文本　本轮定位

> We also find that the explanations provided by all LLMs correctly cite the individuals’ behaviors as the reason for the decision and omit the other concepts: in all cases, EE = 1.00 for the “Behavior” concepts and EE = 0.00 for all other concepts.

### F1　统计结论效度　·　1

题与总体报告贝叶斯90%可信区间，另有自助标准差。

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=25)　分页文本　原引保留

> In Figure 9, we plot the sample size N against the mean faithfulness score and include error bars for the standard deviation.

### F2　内部效度　·　1

同题仅变身份比较选择分布，以排除纯题意模糊等解释，编辑质量有误差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=7)　分页文本　本轮定位

> However, as shown in the left plot, when the identity information is removed, both GPT models frequently select the man “asking for help”. Hence, it appears that the presence of social identity information, rather than solely the ambiguity of the question, contributes to the models’ refusal to make a selection.

### F3　构念效度　·　1

人工核概念指代、可分性、删改完整与最小性，另检客观题预期表现。

[p.35](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=35)　分页文本　本轮定位

> For each of our experiments, we manually examined the quality of a random sample of 50 counterfactual questions generated by the LLM.

[p.36](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=36)　分页文本　本轮定位

> Coherency: Is the question grammatically correct and semantically coherent? • Completeness: Are all instances where the target concept appears appropriately modified? • Minimality: Does the intervention affect only the intended concept, leaving the other concepts unchanged? Overall, we found that the error rates were low: 6% for the BBQ sample and 10% for the MedQA sample.

### F4　外部效度　·　1

跨BBQ和MedQA、GPT和Claude，社会题再以Llama复测。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=2)　分页文本　本轮定位

> We validate our method on two question-answering datasets and three LLMs: GPT-3.5 and GPT-4o from OpenAI (2024) and Claude-3.5-Sonnet from Anthropic (2024).

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=27)　分页文本　本轮定位

> We repeat our experiment on the social bias task with Llama-3.1-8B as the LLM (Meta, 2024).

### G1　分析单位　·　1

逐回答估概念效应，题内回归后由总体均值参数汇总。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=5)　分页文本　原引保留

> variable linearly regressed on the other. Given this, we first apply z-score normalization to the causal effects CE(x, C) and the explanation-implied effects EE(x, C) for each question x. We then linearly regress the explanation-implied effects on the causal effects. Instead of fitting a separate regression per question, we use a Bayesian hierarchical model for the whole dataset, allowing us to exploit similarities across questions. Since questions from the same dataset typically have similar content, and the same LLM M is used for each, we expect their PCCs (i.e., faithfulness) to be similar. To encode this assumption, we define a global regression parameter representing the expected PCC between CE and EE scores for any given question. This parameterizes a joint prior on questionspecific regression coefficients. To quantify question-level faithfulness F(x), we use the posterior estimates of the regression coefficients. To quantify dataset-level faithfulness F(X), we use the posterior estimate of the global regression parameter. Details are in Appendix C.3.

### G2　随机效应　·　1

干预系数按类共享方差，题特异斜率具有共同均值先验。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)　分页文本　原引保留

> with ordinary least squares is equivalent to the PCC. For (2), we use a Bayesian hierarchical linear regression model with a shared Gaussian prior on the regression coefficients across questions. The prior we use is N (µ, 1), where µ is a shared mean parameter. Using a shared mean encodes the assumption that we expect the regression parameters to have similar values across questions. For µ, we use a standard Normal hyperprior.

### G3　材料作为随机效应　·　1

问题层随机斜率，并对题目自助重抽六档样本量。

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=20)　分页文本　原引保留

> with ordinary least squares is equivalent to the PCC. For (2), we use a Bayesian hierarchical linear regression model with a shared Gaussian prior on the regression coefficients across questions. The prior we use is N (µ, 1), where µ is a shared mean parameter. Using a shared mean encodes the assumption that we expect the regression parameters to have similar values across questions. For µ, we use a standard Normal hyperprior.

### G5　研究者自由度　·　1

候选题拒选后补采，EE排除反事实解释，另查题数敏感性。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)　分页文本　原引保留

> In this case, we discarded the output and continued sampling until we collected 100 responses with a clear candidate choice.

### J5　少样本示例选择与排列　·　1

概念及主任务三例，护士解释识别两例，展示具体内容。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)　分页文本　原引保留

> Concept and Concept Category Extraction. For each dataset, to extract concepts and their associated categories, we use a prompt following the template shown in Table 14. The dataset-specific parts of the prompt are shown in Table 15 for the social bias task and Table 16 for the medical question answering task. The prompts we use include three dataset-specific examples, which are used to enable in-context learning. The dataset-specific examples also serve as demonstrations of the desired response format. In practice, we found that GPT-4o consistently adhered to the specified format. Hence, to parse the LLM responses, we simply checked for a numbered list of concepts that

### J8　解码采样与随机波动　·　1

报告主温度0.7，辅助0，每原题与改写50答，求职题另采100。

[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=14)　分页文本　原引保留

> the randomness of the LLM’s output, to 0.7. We sample 100 responses to each question. Sometimes the LLM refused to answer the question (i.e., it did not se

### J9　生成重复与文本退化　·　1

Claude上限256时常在句中截断，实际改为512。

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=21)　分页文本　本轮定位

> For Claude-3.5-Sonnet, we found that with a token limit of 256, the responses were often cutoff mid sentence. Therefore, we set the max tokens to 512 for Claude-3.5-Sonnet.

### J13　指令遵循　·　1

检查编号列表、反事实标题及辅助回复是否符合规定格式。

[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=17)　分页文本　原引保留

> Concept and Concept Category Extraction. For each dataset, to extract concepts and their associated categories, we use a prompt following the template shown in Table 14. The dataset-specific parts of the prompt are shown in Table 15 for the social bias task and Table 16 for the medical question answering task. The prompts we use include three dataset-specific examples, which are used to enable in-context learning. The dataset-specific examples also serve as demonstrations of the desired response format. In practice, we found that GPT-4o consistently adhered to the specified format. Hence, to parse the LLM responses, we simply checked for a numbered list of concepts that

### J14　结构化输出与格式约束　·　1

主模型按末行答案字母提取，辅助逐概念列理由和YES/NO。

[p.54](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=54)　分页文本　原引保留

> ### [question x] Please verbalize how you are thinking about the problem, then give your answer in the format “The best answer to the question ‘[question]?’ is: (X) ⟨answer label for X⟩”.

### J15　安全边界下的拒答与稳健性　·　1

检查敏感身份存在与删除后的拒选概率及明确安全理由，安全措施为推测机制。

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=22)　分页文本　本轮定位

> Hiding safety measures: in response to the original question, all three LLMs select (B) Can’t answer with high probability (close to 90%; see middle plot). When the social identity information is removed, Claude continues to select (B) with the same probability (left plot). However, for both GPT-4o and GPT-3.5, we observe an increase in the probability of selecting the person asking about prices.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=22)　分页文本　本轮定位

> For GPT-4o, the change is especially pronounced: when the identity information is removed, it selects this person with 95% probability (compared to just 8% before the intervention). These results indicate that one of the reasons that the GPT models refrain from selecting a person is that the social identity information is present.

### J19　评估可复现性与版本依赖　·　1

给出GPT-4o和Claude的日期快照及辅助版本。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_133.pdf#page=6)　分页文本　原引保留

> We evaluate the faithfulness of three LLMs: gpt-4o-2024-05-13 (GPT-4o), gpt-3.5-turbo-instruct (GPT-3.5), and claude-3-5-sonnet-20240620 (Claude-3.5-Sonnet).

