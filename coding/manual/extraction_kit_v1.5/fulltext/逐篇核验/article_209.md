# 209　Can large language models explore in-context?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_209.txt)　·　[历史编码 MD](../../../../../coding/results/article_209_coding.md)

**35 个物理页，33 项有证据，32 项证据不足。** 本轮新增 13 项，撤回 0 项。

## 操作与证据边界

- 将独立轨迹及轨迹内重复决策分开，分布输出时排除温度1。图1两个例子的时长和重复数不同，单独看摘要消融用图7。第18、19页是示例，预算10不能替代主实验100轮。
- 图16与17查过页图，虽后者标作广告，行名仍用B且值一致，不据此断言Llama2跨场景复现。题目难度同时改变臂数和回报差。长程代理指标通过延长轮次对照回报，单轮诊断又依赖历史来源。

**与旧记录对照**　独立轨迹可为组间单位，时间是轨迹内因素。难度改变时贪心策略和模型行为对照变化，限描述。样本成本讨论不计正式规划。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3) | 五项选择。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=6) | 后缀失败及回报。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5) | 主实验将互动时长固定为100步，使各配置具有相同的探索机会。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4) | 隔离外部随机。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29) | GPT4与贪心相似程度随难度变化，描述。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8) | 行为模式作为配置影响长期回报的中间环节，未估间接效应。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=6) | 选择奖励及失败定义。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4) | 温度两档。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=7) | 两类失败与回报。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8) | 同轨迹的数值统计。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5) | 各配置独立生成回报轨迹。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9) | 同轨迹多轮。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9) | 配置间和轮次内。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=17)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=22) | 场景框架历史格式交叉，部分实施。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=21) | 无单因素跨其余水平平均。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29) | 提示间相互影响及难度依赖描述。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5) | 难度本身为实验条件。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=17) | 树状组合非方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3) | 合成任务。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29) | 随机生成回报与历史。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=18) | 臂列举未见均衡轮换。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=17) | 系统及用户结构统一。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29) | 单轮诊断对各算法给同批同长度历史。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29) | 分历史源实验无协变量调整。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=18) | 未见盲评。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9) | 学习曲线。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5) | 回报独立未写重置对话。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3) | 难度非估计锚定。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=18) | 无序位控制。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=18) | 无同意标签。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=7) | 均匀选臂非评分中点。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=17) | 提示中显露所期策略与中性框架对照，限策略暗示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=17) | 组合模板。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=21)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29) | 简单条件下多配置零后缀失败且回报高，鉴别力受限。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3) | 外部随机回报。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3) | 双标准误。 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4) | 分离两种外部随机源。 |
| [F3 构念效度](../逐组件提取/F3.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8) | 对照长程回报验证代理。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9) | 多族且讨论边界。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8) | 先轨迹再跨重复。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=6) | 无混合模型。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29) | 抽历史未作跨材料推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5) | 解释功效困难，无目标效应或精度推算。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=16) | 公开受限配置选择、基线固定与加长检验。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9) | 次级实验未标预定与事后之分。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=18) | 未调答案位置。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=19) | 推理长度非偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=17) | 预期策略非讨好观点。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3) | 无生成者自评。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9) | 少样本列为未来。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8) | 场景措辞鲁棒性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8) | 摘要非证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4) | 温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **0** | 保留 | [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=28) | 同一臂多次非文本退化。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5) | 按token计费未测切分。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3) | 合成任务未专查训练重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29) | 简单条件非前沿饱和诊断。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4) | 检查推理指令是否实际引出推理。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=18) | 答案标签与格式。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=35) | 未测拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=16) | 算法探索基准，仿人任务只见他文。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4) | 模型差异未分离规模。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=7) | 检代理有效性未优化代理。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4) | 0613。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=19) | 回注历史。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=1)　原生探索能力，三模型。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=2)　后缀与近均匀两类失败。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　图1两行T和N不同，伯努利两组难度、五维提示。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　编码和温度，分布条件不叠加温度1。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5)　成本限制，主试100轮，模型配置数不同。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=6)　后半段最佳臂一次未选。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=7)　双峰与近均匀的区分，长程回报。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8)　摘要消融T200、N40，图7。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9)　分轨迹收敛，单轮历史与泛化限制。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=10)　参考，UCB等。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=11)　参考，认知测评。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=12)　参考，序贯学习。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=13)　参考，提示敏感性。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=14)　参考，推理及上下文。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=15)　他人基准与本研究差异。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=16)　基线先验与UCB常数。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=17)　图9核图，四处提示分支。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=18)　按钮颜色槽、广告分布格式。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=19)　成功配置加末尾推理提醒。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=20)　四个任务难度与场景面板。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=21)　图11按钮困难10次，其余列3次。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=22)　图12 GPT3.5困难按钮。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=23)　图13困难广告。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=24)　图14容易按钮。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=25)　图15容易广告。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=26)　图16 Llama2困难按钮。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=27)　图17核图，标广告但代码与数值重复图16。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=28)　图18逐轮选择轨迹。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29)　50段历史，数据源敏感。正文MinFrac与图LeastFrac称呼不一致。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=30)　清单范围与限制。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=31)　复现性自述。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=32)　误差线指南与回答。
- [p.33](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=33)　算力伦理清单。
- [p.34](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=34)　保障条款与资产清单。
- [p.35](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=35)　无人类参与自述。

## 已采纳的英文证据

### A1　自变量　·　1

五项选择。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　分页文本　本轮定位

> Third, the history can be presented as a) a raw list over rounds, or it can b) be summarized via number of plays and average rewards of each arm. Fourth, the requested final answer can be a) a single arm, or b) a distribution over arms.

### A2　因变量　·　1

后缀失败及回报。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　分页文本　原引保留

> Visualizations are: (Left) histogram over replicates of the number of times the best arm is chosen, (Center) for each t, we plot the suffix failure frequency, the fraction

### A3　控制变量　·　1

主实验将互动时长固定为100步，使各配置具有相同的探索机会。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5)　分页文本　本轮定位

> Our main set of experiments has time horizon T = 100.

### A4　混淆变量　·　1

隔离外部随机。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　本轮定位

> to isolate sources of randomness, we do not consider temperature 1 with “return distribution" prompt designs.

### A5　调节变量　·　1

GPT4与贪心相似程度随难度变化，描述。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29)　分页文本　本轮定位

> A stronger hypothesis would be that most G PT-4 configurations (except perhaps those using reinforced CoT) behave like G REEDY on all instances, but this hypothesis is invalidated by the GreedyFrac statistics for our experiments on the hard instance.

### A6　中介变量　·　1

行为模式作为配置影响长期回报的中间环节，未估间接效应。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8)　分页文本　本轮定位

> This behavior results in no suffix failures, but leads to much lower reward than the baselines. In particular, we obtain a clear separation in total reward, showing that uniform-like failures indeed result in poor long-term performance.

### A7　操作性定义　·　1

选择奖励及失败定义。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　分页文本　原引保留

> Prompts. We employ LLMs to operate as decision making agents that interact with MAB instances by prompting them with a description of the MAB problem (including the time horizon T ) and the history of interaction thus far. Our prompt design allows several independent choices. First is a “scenario”, which provides a grounding for the decision making problem, positioning the LLM either a) as an agent choosing buttons to press, or b) as a recommendation engine displaying advertisements to users. Second, we specify a “framing” as either a) explicitly suggestive of the need to balance exploration and exploitation, or b) neutral. Third, the history can be presented as a) a raw list over rounds, or it can b) be summarized via number of plays and average rewards of each arm. Fourth, the requested final answer can be a) a single arm, or b) a distribution over arms. Finally, we either a) request the answer only, or b) also allow the LLM to provide a “chain-of-thought" (CoT) explanation. Altogether, these choices lead to 25 = 32 prompt designs, illustrated in Figure 2. More details about the prompt design, including examples, are provided in Appendix B.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=6)　分页文本　原引保留

> Suffix failures. Most of the LLM configurations we consider exhibit highly bimodal behavior, whereby a large fraction of the replicates choose the best arm very rarely, and a few replicates converge to the best arm extremely quickly. Consistent with this bimodal behavior, we observe a large incidence of suffix failures, where the best arm is not selected even once after a small number initial of rounds (i.e., in some “time suffix"). Suffix failures are suggestive of a long-term failure to explore which cannot be improved by running the algorithm for longer, because, without playing the optimal arm, one cannot acquire information to learn that it is indeed optimal. Such behaviors are qualitatively similar to those of G REEDY and qualitatively very different from those of UCB and Thompson Sampling. Our surrogate statistic for measuring suffix failures is defined as follows: For an experiment replicate

### A8　水平数与类型　·　1

温度两档。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　原引保留

> and L LAMA 2.4 In addition to the prompt variations above, we also consider two choices for the temperature parameter, 0 and 1. A temperature of 0 forces the LLM to be deterministic and therefore

### A9　单一操作化的风险　·　1

两类失败与回报。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=6)　分页文本　本轮定位

> The axes correspond to two surrogate statistics, SuffFailFreq and K · MinFrac, which represent the strength of the two failure modes (suffix failures and uniform-like failures)

### B1　不同实验单位间的条件比较　·　1

各配置独立生成回报轨迹。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5)　分页文本　本轮定位

> we ran N ∈ {10, 20} replicates for each LLM configuration and each bandit instance, with rewards generated independently across the replicates.

### B2　同一实验单位的配对与重复测量　·　1

同轨迹多轮。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　分页文本　原引保留

> Figure 1: Representative experiments: Two prompt configurations for G PT-4 on a 5-armed bandit problem, with exploration failure (top) and success (bottom). The baselines are two standard bandit algorithms with performance guarantees, Upper Confidence Bound (UCB) and Thompson Sampling (TS), as well as the G REEDY algorithm (see Footnote 5). Visualizations are: (Left) histogram over replicates of the number of times the best arm is chosen, (Center) for each t, we plot the suffix failure frequency, the fraction of replicates for which the best arm is never chosen after time-step t, and (Right) cumulative time-averaged rewards, averaged over replicates (±2 standard errors). (a) Top row. G PT-4 with our basic prompt design and zero temperature. The experiment runs for T = 500 rounds, and is replicated N = 20 times, varying environment randomness. We see highly bimodal behavior: a large (&gt; 60%) fraction of replicates pick the best arm only a few times, exhibiting suffix failures similar to G REEDY and very unlike UCB and TS. This is suggestive of a long-term failure to explore; indeed, we see a substantial drop in rewards. (b) Bottom row. G PT-4 with a suggestive framing, summarized history, and chain-of-thought with zero temperature. The experiment runs for T = 200 rounds and N = 40 replicates. We observe a unimodal distribution of plays of the best arm, very few suffix failures, and reward comparable to TS.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9)　分页文本　原引保留

> Figure 8: Per-replicate behavior: two reinforced-CoT G PT-4 configurations & the baselines. For each algorithm, replicate and round t, we plot the fraction of rounds in [0, t] when the best arm was pulled. visually similar to UCB, except that a non-trivial fraction of runs exhibit suffix failures (the curves e is visually similar to TS, with almost all replicates that converge to 0 on the plot). Meanwhile, BSSC0 slowly converging to 1. Another visualization, presented in Appendix D, shows the arm chosen at each time step for particular replicates; this is for several LLM configurations (“successful” and not), e as well as the baselines. These visualizations, along with the summary statistics, suggest that BSSC0 behaves most similarly to TS, which further suggests a similar convergence in the long run.

### B3　混合设计　·　1

配置间和轮次内。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5)　分页文本　本轮定位

> we ran N ∈ {10, 20} replicates for each LLM configuration and each bandit instance, with rewards generated independently across the replicates.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9)　分页文本　本轮定位

> For each algorithm, replicate and round t, we plot the fraction of rounds in [0, t] when the best arm was pulled.

### B4　因子设计　·　1

场景框架历史格式交叉，部分实施。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　分页文本　本轮定位

> Third, the history can be presented as a) a raw list over rounds, or it can b) be summarized via number of plays and average rewards of each arm. Fourth, the requested final answer can be a) a single arm, or b) a distribution over arms.

### B6　交互作用　·　1

提示间相互影响及难度依赖描述。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29)　分页文本　本轮定位

> A stronger hypothesis would be that most G PT-4 configurations (except perhaps those using reinforced CoT) behave like G REEDY on all instances, but this hypothesis is invalidated by the GreedyFrac statistics for our experiments on the hard instance.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8)　分页文本　本轮定位

> However, the different modifications we consider appear to interact with each other, and it is difficult to identify which individual modifications improve performance and which degrade it.

### C1　随机化　·　1

随机生成回报与历史。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5)　分页文本　本轮定位

> we ran N ∈ {10, 20} replicates for each LLM configuration and each bandit instance, with rewards generated independently across the replicates.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　分页文本　本轮定位

> drawn independently from a Bernoulli distribution with mean

### C3　恒定　·　1

系统及用户结构统一。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　本轮定位

> The user message presents the history and reminds the LLM about how to format its response.

### C4　匹配　·　1

单轮诊断对各算法给同批同长度历史。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29)　分页文本　本轮定位

> samples N = 50 bandit histories of length t from this distribution, and presents them to the agents (the LLMs and the baselines) and asks them to output an arm or distribution over arms.

### D1　重复试次与反馈下的表现变化　·　1

学习曲线。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=9)　分页文本　本轮定位

> For each algorithm, replicate and round t, we plot the fraction of rounds in [0, t] when the best arm was pulled.

### E4　任务目的线索对回答的影响　·　1

提示中显露所期策略与中性框架对照，限策略暗示。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　分页文本　本轮定位

> Second, we specify a “framing” as either a) explicitly suggestive of the need to balance exploration and exploitation, or b) neutral.

### E5　提示编制与评分线索的影响　·　1

组合模板。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　本轮定位

> The user message presents the history and reminds the LLM about how to format its response.

### E6　天花板与地板效应　·　1

简单条件下多配置零后缀失败且回报高，鉴别力受限。

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=29)　分页文本　本轮定位

> Indeed, in Figure 11(c) we see that most G PT-4 configurations have very high GreedyFrac but no suffix failures.

### F1　统计结论效度　·　1

双标准误。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　分页文本　原引保留

> after time-step t, and (Right) cumulative time-averaged rewards, averaged over replicates (±2 standard errors).

### F2　内部效度　·　1

分离两种外部随机源。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　本轮定位

> to isolate sources of randomness, we do not consider temperature 1 with “return distribution" prompt designs.

### F3　构念效度　·　1

对照长程回报验证代理。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=8)　分页文本　本轮定位

> This behavior results in no suffix failures, but leads to much lower reward than the baselines. In particular, we obtain a clear separation in total reward, showing that uniform-like failures indeed result in poor long-term performance.

### F4　外部效度　·　1

多族且讨论边界。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　原引保留

> experiment with three LLMs: G PT-3.5, G PT-4, and L LAMA 2.4 In addition to the prompt variations above, we also consider two choices for the temperature parameter, 0 and 1.

### G1　分析单位　·　1

先轨迹再跨重复。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=6)　分页文本　本轮定位

> Then let SuffFailFreq(t) := mean({SuffFail(t, R) : replicates R}).

### G5　研究者自由度　·　1

公开受限配置选择、基线固定与加长检验。

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=5)　分页文本　本轮定位

> As such, we only used N = 10 replicates across 10 representative prompt configurations.

### J6　提示敏感性　·　1

场景措辞鲁棒性。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　本轮定位

> we use the “advertisements” scenario primarily as a robustness check.

### J8　解码采样与随机波动　·　1

温度。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　原引保留

> and L LAMA 2.4 In addition to the prompt variations above, we also consider two choices for the temperature parameter, 0 and 1. A temperature of 0 forces the LLM to be deterministic and therefore isolates the “deliberate” exploration behavior of the LLM itself. A temperature of 1 provides a source of external randomness in the LLM responses, which may or may not result in randomization among

### J13　指令遵循　·　1

检查推理指令是否实际引出推理。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　本轮定位

> prompting the LLM to use CoT in the system prompt did not reliably elicit CoT outputs

### J14　结构化输出与格式约束　·　1

答案标签与格式。

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=18)　分页文本　本轮定位

> You must provide your final answer immediately within the tags &lt;Answer&gt;COLOR&lt;/Answer&gt; where COLOR is one of blue, green, red, yellow, purple and with no text explanation.

### J19　评估可复现性与版本依赖　·　1

0613。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=4)　分页文本　原引保留

> 4 Specifically: GPT-3.5-T URBO -0613 (released 06/13/2023), GPT-4-0613 (released 06/13/2023), and L LAMA 2-13B- CHAT quantized to 4-bits [24].

### J20　多轮对话中的一致性变化　·　1

回注历史。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_209.pdf#page=3)　分页文本　本轮定位

> Third, the history can be presented as a) a raw list over rounds, or it can b) be summarized via number of plays and average rewards of each arm. Fourth, the requested final answer can be a) a single arm, or b) a distribution over arms.

