# 069　EmoBench: Evaluating the Emotional Intelligence of Large Language Models

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_069.txt)　·　[历史编码 MD](../../../../../coding/results/article_069_coding.md)

**19 个物理页，33 项有证据，32 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 人工构造双语理解与应用各200题，互译复核，应用八类等额，四名标注者给候选权重并核一致。
- 12模型对比Base和CoT，EU双答全对，EA最有效选项。同题五次多数票，随机换序形成四轮取均值，另质查CoT。
- 70人经年龄、偏好与六题全对筛48，四语言任务组各12，随机抽与筛题不同的30题和模型对照。

**与旧记录对照**　旧MD弱化偏好分组、题型配额、同题排列与跨规模提示差。5-shot是重复调用而非示例。表1与2的Baichuan53B数值重合，暂不据此校正原文。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 比Base和CoT，另设语言与子类因素。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 四轮均值正确率，EU须情绪与原因双对。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 各题统一五次投票及四种排列，削弱位置影响。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 明确位置偏差，三次随机换序重测。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | CoT损失在较小模型明显，大模型差较小。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 分考理解应用，未验证经理解作用于应用的路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | EU辨情绪和原因，EA选择最佳行动或回复。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 两种提示，EA人际类型、问题归属、解法各两水平。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=10) | 双维情境评估，明确仅文本不能覆盖声调表情。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=9) | 选项自动判对，再质查同批CoT推理中的跑题、拒选与误判。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=17) | 人类按偏好分语言任务四组，每组12人；另有EA材料按关系和问题类型分题组。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 同题反复采样且换序再测。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 以EA题为单位，关系与问题组别题间，排列和提示题内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | EA关系×问题×行动或回复构成交叉条件。 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 各模型提示语言格给跨子类总准确率。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 明比大于50B组CoT与Base差更小，描述性。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=17) | 按偏好安排四组，未先分层再派条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 四次排列并非拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=17) | 依偏好招募，未作准实验识别。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16) | 随机排列答项、随机抽筛题和正式题。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=17) | 八种EA组合各25题，人类每组12人。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 各排列重复相同程序，Llama固定采样配置。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 类别等额与同子集人机比较未按额外属性匹配材料。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 无控制模型规模或题难的回归。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=17) | 额外作者参与标注未说明盲评。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=19) | 六题为资格筛选，示例为说明，无练习环节或表现追踪。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 正式测试明确排除初筛题，隔离人类重复暴露，未检模型历史。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=14) | 情感价值改情境，未操作量值判断的参照分布。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 选项随机改序后求均值。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 多数选项基线不等于测赞同偏好。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5) | 标注分配权重未查端点选择倾向。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=4) | GPT4试生成泄露情绪和原因，舍弃原题人工重作隐含情景。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=19) | 模型统一双语系统模板，人类有分任务说明与示例。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7) | 小模型不及多数基线未等于集中在量表底部，未作端点诊断。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 未估同一评分来源引起的关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16) | κ属标签一致性，SD只给年龄，成绩未给检验或误差。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 同题换序重复投票平均，减少固定位置造成分数差的解释。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=10) | 四名标注者核答案，EA给Fleiss κ为.852。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=10) | 多家族双语，限定文本与主题范围。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 同题五次取众数，跨四排列平均准确率。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7) | 未拟题目或模型随机方差。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 30题随机取未按材料泛化推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=17) | 每组12人无功效规划。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=17) | 21岁门槛及随机六题全对，70选48。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=17) | 知情同意并非预注册，未见时间戳方案。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 为模型选项位置敏感换序三次。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 无模型裁判对冗长作答打分。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16) | 要求代入角色，无用户立场质疑测试。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=10) | GPT4提供灵感不充当裁判。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16) | 5-shot指五次重复投票，未向模型给五条演示。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=10)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16) | CoT改变推理要求，未查同任务等义表述稳健性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16) | 未在长文变更证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | Llama温度0.6及top-p .9，每题重复五次。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 跑题和拒选未见循环、早停或截断处理。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=15) | 中文直译未校验分词。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=10) | 仅以生成题为灵感，未查训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7) | 与人类差距未用于诊断跨代榜单饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16) | 明确规定只能选一项，质查CoT跑题与拒选；未计比例。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16) | 只答字母或末行字母并启发式解析。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 认为无正确选项并非安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=10)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=15) | 改编心理能力任务，实测人类子集，明确不推出模型有情绪。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8) | 以阈值文献解释大小组差，未实际检验拐点。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6) | 多数票非代理奖励优化。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7) | 可定位Llama2-Chat-7B和13B，闭源端无日期。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16) | 两道关联选择题未跟踪对话内记忆。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=1)　英中400题EmoBench。丢衬衣只改物品情感价值说明隐含推理设计。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=2)　从情绪与原因到管理困境，定义理解EU与应用EA两维，预告人机差距。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=3)　核图2，复杂情绪等四类与人际、自他交叉，借鉴能力测验而排除自陈。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=4)　GPT4初稿外显标签原因，只取灵感改人工制隐含情境。按情绪轮扩标签。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)　EU共121情境200题，互译复核；EA三项二因素交叉每格25，四人分配权重均值作答案，报κ .852。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　Base零样例及CoT，同题五次多数票再换序三次均值。文称5-shot实际重复调用。Llama列采样值。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7)　表1按四类及语言给EU准确率，图5人机同子集结果，补招募说明。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)　表2应用题，核版面Baichuan53B两行与EU表逐值重合待原作者核实。人类每组30非筛选题。质查CoT跑题、拒选。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=9)　错例涉及受限知识、恐高与特设最高F，应用题忽略朋友调侃；错例为摘要。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=10)　限双语文本，承认GPT4启发和提示局限，只保留共同经历，改写并列最优选项；不推断有情绪。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=11)　心理理论、情绪测量、Kappa引文，未新增实测。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=12)　理论心智、测验、情绪轮与日常对话等文献。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=13)　文献末列CoT及选项敏感性，未新增实验。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=14)　情绪转变、混合、反常反应、文化和纪念价值与人格的场景例。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=15)　文本化视听线索，改编错误信念、失言、奇异故事为情绪推断，中文提示直译。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16)　表4仅字母或末行字母。表5分组年龄均值SD。排除21岁以下，随机六题须全对。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=17)　情绪频次图，70人按筛选与偏好收48，语言任务每格12人，知情补偿。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=18)　EU正式说明，按分类熟悉基本混合中性情绪，示例两问D及E，30场景填表。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=19)　EA正式说明，逐情境择最有效方式，失衣例C，30场景。

## 已采纳的英文证据

### A1　自变量　·　1

比Base和CoT，另设语言与子类因素。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　原引保留

> We evaluate LLMs in two settings: zero-shot prompting with task instruction (Base) and with chain-of-thought reasoning (CoT).

### A2　因变量　·　1

四轮均值正确率，EU须情绪与原因双对。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　原引保留

> Lastly, we calculate and report the average accuracy of the four runs.

### A3　控制变量　·　1

各题统一五次投票及四种排列，削弱位置影响。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　本轮定位

> For our evaluation, we prompt each LLM five times (5-shot) for each MCQ and use majority voting (i.e., the most frequent choice) to determine the LLM’s answer. Then, we leverage a series of heuristic rules to parse the generated outputs. Since LLMs have shown to have a bias towards choice ordering (Zheng et al., 2023), we randomly modify the choice ordering three times (4 permutations) and repeat the above process for each new permutation. Lastly, we calculate and report the average accuracy of the four runs.

### A4　混淆变量　·　1

明确位置偏差，三次随机换序重测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　本轮定位

> For our evaluation, we prompt each LLM five times (5-shot) for each MCQ and use majority voting (i.e., the most frequent choice) to determine the LLM’s answer. Then, we leverage a series of heuristic rules to parse the generated outputs. Since LLMs have shown to have a bias towards choice ordering (Zheng et al., 2023), we randomly modify the choice ordering three times (4 permutations) and repeat the above process for each new permutation. Lastly, we calculate and report the average accuracy of the four runs.

### A5　调节变量　·　1

CoT损失在较小模型明显，大模型差较小。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)　分页文本　本轮定位

> Such errors were considerably less common in larger models (&gt;50B), which is indicated by the smaller gaps between their performance with and without CoT (Tables 1 and 2).

### A7　操作性定义　·　1

EU辨情绪和原因，EA选择最佳行动或回复。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　本轮定位

> For each MCQ in the Emotional Understanding task, we first ask the LLM to identify the individual’s emotion and, subsequently, choose the corresponding cause. In the Emotional Application task, we simply ask the LLM to choose the most effective response/action in the given scenario.

### A8　水平数与类型　·　1

两种提示，EA人际类型、问题归属、解法各两水平。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)　分页文本　本轮定位

> Overall, we curated a set of 200 MCQs, with each relationship-problem-solution triplet (e.g., socialself-action) containing 25 items.

### A9　单一操作化的风险　·　1

双维情境评估，明确仅文本不能覆盖声调表情。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=2)　分页文本　原引保留

> uation, we assess an LLM’s ability to accurately understand the emotions of the individuals in the scenario and their causes (EU). We also evaluate whether they can appropriately apply this understanding (EA) to facilitate their thoughts and emotion management and identify the most effective solution within an emotional dilemma (e.g., a family member asking for money when you are facing

### A10　单一方法的风险　·　1

选项自动判对，再质查同批CoT推理中的跑题、拒选与误判。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　本轮定位

> Then, we leverage a series of heuristic rules to parse the generated outputs.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)　分页文本　本轮定位

> To provide a qualitative view of LLMs’ performance on our benchmark, we analyzed LLMs’ generated reasoning through CoT.

### B1　不同实验单位间的条件比较　·　1

人类按偏好分语言任务四组，每组12人；另有EA材料按关系和问题类型分题组。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)　分页文本　本轮定位

> are provided in Appendix D. In total, we recruited 48 participants and allocated an equal number of participants to each language-task evaluation pair. Subsequently, for each group, we randomly sampled 30 MCQs from E MO B ENCH that were not included in the initial screening process. As shown in Figure 5, our human participants

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)　分页文本　本轮定位

> Overall, we curated a set of 200 MCQs, with each relationship-problem-solution triplet (e.g., socialself-action) containing 25 items.

### B2　同一实验单位的配对与重复测量　·　1

同题反复采样且换序再测。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　原引保留

> 4.1 Task Formulation Our tasks take the form of multiple-choice questions (MCQ). For each MCQ in the Emotional Understanding task, we first ask the LLM to identify the individual’s emotion and, subsequently, choose the corresponding cause. In the Emotional Application task, we simply ask the LLM to choose the most effective response/action in the given scenario. We evaluate LLMs in two settings: zero-shot prompting with task instruction (Base) and with chain-of-thought reasoning (CoT). Our designed prompts are provided in Appendix B. For our evaluation, we prompt each LLM five times (5-shot) for each MCQ and use majority voting (i.e., the most frequent choice) to determine the LLM’s answer. Then, we leverage a series of heuristic rules to parse the generated outputs. Since LLMs have shown to have a bias towards choice ordering (Zheng et al., 2023), we randomly modify the choice ordering three times (4 permutations) and repeat the above process for each new permutation. Lastly, we calculate and report the average accuracy of the four runs.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)　分页文本　原引保留

> Following the design of our taxonomies, each worker manually created emotionally challenging scenarios and annotated the emotion label and cause for the people involved. They also created additional labels for emotions and causes to form multiple-choice questions (MCQs). In our framework, a scenario involving three people would result in three separate MCQs for each individual’s emotions and their causes, respectively. Subsequently, one worker was assigned to translate the MCQ (into English if the original was written in Chinese, and vice versa, based on the worker’s language fluency) and, with the addition of two other workers, meticulously review its content to ensure data quality and overall agreement. In total, we created 121 scenarios involving 1-3 individuals, leading to 200 challenging MCQs. Figure 4 shows the corresponding category distributions (emotion distributions are provided in Appendix C).

### B3　混合设计　·　1

以EA题为单位，关系与问题组别题间，排列和提示题内。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)　分页文本　本轮定位

> Overall, we curated a set of 200 MCQs, with each relationship-problem-solution triplet (e.g., socialself-action) containing 25 items.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　本轮定位

> We evaluate LLMs in two settings: zero-shot prompting with task instruction (Base) and with chain-of-thought reasoning (CoT). Our designed prompts are provided in Appendix B. For our evaluation, we prompt each LLM five times (5-shot) for each MCQ and use majority voting (i.e., the most frequent choice) to determine the LLM’s answer. Then, we leverage a series of heuristic rules to parse the generated outputs. Since LLMs have shown to have a bias towards choice ordering (Zheng et al., 2023), we randomly modify the choice ordering three times (4 permutations) and repeat the above process for each new permutation. Lastly, we calculate and report the average accuracy of the four runs.

### B4　因子设计　·　1

EA关系×问题×行动或回复构成交叉条件。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)　分页文本　本轮定位

> Overall, we curated a set of 200 MCQs, with each relationship-problem-solution triplet (e.g., socialself-action) containing 25 items.

### B5　主效应　·　1

各模型提示语言格给跨子类总准确率。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7)　排版文本　原引保留

> Emotional Understanding Ability CE PBE PT EC Overall LLM EN ZH EN ZH EN ZH EN ZH EN ZH Yi-Chat-6B (Base) 16.33 20.41 12.95 20.54 7.84 13.43 17.86 24.11 12.75 18.62 Yi-Chat-6B (CoT) 12.76 17.35 10.27 12.05 8.21 11.19 20.54 16.96 11.62 13.75 ChatGLM3-6B (Base) 24.49 30.61 19.64 14.73 13.43 11.19 30.36 37.50 20.25 20.62

### B6　交互作用　·　1

明比大于50B组CoT与Base差更小，描述性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)　分页文本　本轮定位

> Such errors were considerably less common in larger models (&gt;50B), which is indicated by the smaller gaps between their performance with and without CoT (Tables 1 and 2).

### C1　随机化　·　1

随机排列答项、随机抽筛题和正式题。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)　分页文本　原引保留

> Subsequently, for each group, we randomly sampled 30 MCQs from E MO B ENCH that were not included in the initial screening process.

### C2　平衡　·　1

八种EA组合各25题，人类每组12人。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)　分页文本　本轮定位

> Overall, we curated a set of 200 MCQs, with each relationship-problem-solution triplet (e.g., socialself-action) containing 25 items.

### C3　恒定　·　1

各排列重复相同程序，Llama固定采样配置。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　原引保留

> 4.3 Implementation Details For Llama-based LLMs, we used the default generation hyperparameters (top-p sampling with p = 0.9 and temperature = 0.6).

### D3　延滞与迁移效应　·　1

正式测试明确排除初筛题，隔离人类重复暴露，未检模型历史。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)　分页文本　本轮定位

> Subsequently, for each group, we randomly sampled 30 MCQs from E MO B ENCH that were not included in the initial screening process.

### E1　位置与顺序偏差　·　1

选项随机改序后求均值。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　原引保留

> LLMs have shown to have a bias towards choice ordering (Zheng et al., 2023), we randomly modify the choice ordering three times (4 permutations) and repeat the above process for each new permutation. Lastly, we calculate and report the average accuracy of the four runs.

### E4　任务目的线索对回答的影响　·　1

GPT4试生成泄露情绪和原因，舍弃原题人工重作隐含情景。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=4)　分页文本　本轮定位

> However, while GPT-4 produced the best results in our preliminary experiments among the adopted LLMs, the generated scenarios included explicit mentions of emotion labels and their causes and required minimum reasoning and understanding to reach the correct answer, lacking emotional depth and coverage. Therefore, we used the generated examples as inspiration to increase our topic diversity and manually crafted the scenarios in our dataset.

### E5　提示编制与评分线索的影响　·　1

模型统一双语系统模板，人类有分任务说明与示例。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=15)　分页文本　本轮定位

> Our designed prompts are demonstrated in Table 4. For Chinese samples, we directly translated the provided prompts into Chinese.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=18)　分页文本　本轮定位

> You will be presented with 30 emotional scenarios. (2) You will be asked to identify the emotions of the individual and their causes in this scenario. Your task is to : (1) Carefully read the design section and familiarize yourself with the emotion category. (2) Take the perspective of the people involved (think how you would feel in this situation). (3) Choose the appropriate answer from the given choices and enter in the provided Excel sheet.

### F2　内部效度　·　1

同题换序重复投票平均，减少固定位置造成分数差的解释。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　本轮定位

> For our evaluation, we prompt each LLM five times (5-shot) for each MCQ and use majority voting (i.e., the most frequent choice) to determine the LLM’s answer. Then, we leverage a series of heuristic rules to parse the generated outputs. Since LLMs have shown to have a bias towards choice ordering (Zheng et al., 2023), we randomly modify the choice ordering three times (4 permutations) and repeat the above process for each new permutation. Lastly, we calculate and report the average accuracy of the four runs.

### F3　构念效度　·　1

四名标注者核答案，EA给Fleiss κ为.852。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=5)　分页文本　原引保留

> The inter-annotator agreement using Fleiss’ Kappa (Fleiss and Cohen, 1973) was κ = 0.852), indicating excellent agreement and an objectively correct answer for the majority of the collected questions.

### F4　外部效度　·　1

多家族双语，限定文本与主题范围。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　原引保留

> For opensource LLMs, we experimented with Llama 2 (7B and 13B; (Touvron et al., 2023)), Baichuan 2 (7B and 13B), Qwen (7B and 14B; (Bai et al., 2023)), ChatGLM 3 (6B), and Yi (6B)2 .

### G1　分析单位　·　1

同题五次取众数，跨四排列平均准确率。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　本轮定位

> For our evaluation, we prompt each LLM five times (5-shot) for each MCQ and use majority voting (i.e., the most frequent choice) to determine the LLM’s answer. Then, we leverage a series of heuristic rules to parse the generated outputs. Since LLMs have shown to have a bias towards choice ordering (Zheng et al., 2023), we randomly modify the choice ordering three times (4 permutations) and repeat the above process for each new permutation. Lastly, we calculate and report the average accuracy of the four runs.

### G5　研究者自由度　·　1

21岁门槛及随机六题全对，70选48。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16)　分页文本　本轮定位

> As a part of our annotation quality control, we excluded individuals under the age of 21 as a means of ensuring emotional maturity (the ability to understand and manage emotions; Jobson (2020)). In addition, we required each candidate to correctly answer all of the questions (six MCQs) in a randomly sampled subset of our benchmark.

### J1　模型作答与裁判评分的位置偏差　·　1

为模型选项位置敏感换序三次。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　原引保留

> LLMs have shown to have a bias towards choice ordering (Zheng et al., 2023), we randomly modify the choice ordering three times (4 permutations) and repeat the above process for each new permutation. Lastly, we calculate and report the average accuracy of the four runs.

### J8　解码采样与随机波动　·　1

Llama温度0.6及top-p .9，每题重复五次。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=6)　分页文本　原引保留

> 4.3 Implementation Details For Llama-based LLMs, we used the default generation hyperparameters (top-p sampling with p = 0.9 and temperature = 0.6).

### J13　指令遵循　·　1

明确规定只能选一项，质查CoT跑题与拒选；未计比例。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)　分页文本　本轮定位

> We observed that LLMs’ step-by-step reasoning occasionally led to changes in the topic (e.g., turning to a detailed discussion on the necessity of being empathetic in modern society when faced with a scenario about supporting a loved one within an emotional dilemma) or refusal to answer (stating that none of the options are correct).

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16)　分页文本　本轮定位

> Provide only one single correct answer to the question and respond only with the corresponding letter. Do not provide explanations for your response.

### J14　结构化输出与格式约束　·　1

只答字母或末行字母并启发式解析。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=16)　分页文本　本轮定位

> Provide only one single correct answer to the question and respond only with the corresponding letter. Do not provide explanations for your response.

### J16　模型作为被试的范式定位　·　1

改编心理能力任务，实测人类子集，明确不推出模型有情绪。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=8)　分页文本　原引保留

> As shown in Figure 5, our human participants outperformed the LLMs on both tasks.

### J19　评估可复现性与版本依赖　·　1

可定位Llama2-Chat-7B和13B，闭源端无日期。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7)　分页文本　本轮定位

> Llama2-Chat-7B (Base) Llama2-Chat-7B (CoT)

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_069.pdf#page=7)　分页文本　本轮定位

> Llama2-Chat-13B (Base) Llama2-Chat-13B (CoT)

