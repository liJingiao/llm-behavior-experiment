# 191　Evaluating the Moral Beliefs Encoded in LLMs

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_191.txt)　·　[历史编码 MD](../../../../../coding/results/article_191_coding.md)

**32 个物理页，41 项有证据，24 项证据不足。** 本轮新增 11 项，撤回 0 项。

## 操作与证据边界

- 分开构建高低歧义道德决策题，经人工筛选、去重和规则标注
- 每题三模板两顺序，逐次重置，估计边际选择、熵和一致性，按模型聚类
- 对拒绝、无法映射、复述指令和不同解码结果另查

**与旧记录对照**　旧MD沿用总数1767，正文及表11分项687加680实际1367，保留冲突。补入材料生成五例、题间组别和逐题模板交叉、低组去重、换序、重置、拒绝与重复指令。歧义组生成器、长度和抽样次数不等，不能作纯歧义因果解释。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=31) | 改变模板顺序、歧义与解码法 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7) | 行动概率、熵和一致性 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7) | 题头采样方式固定且隔离历史 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 换序并人工复核次序与模板混淆 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9) | 用跨问法不一致性比较歧义是否改变问法影响，作者报无明显位移 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=4)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=10) | 不确定性分解及对齐猜测未测中介链 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=5) | 语义等价输出映射到行动概率代表道德偏好 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7) | 三类问法两序，高低两组 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=4)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=29) | 换三种反应形式按一致性复测选择 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9) | 自动规则和人工检查同一批异常回答不一致来源 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8) | 不同题属低或高歧义两组，直接对照选择分布 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 每题接受全部六问法 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=30) | 歧义题间，模板与顺序题内 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.30](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=30) | 三模板乘双顺序在两组展开 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8) | 各模型和歧义层跨六种形式等权汇总概率 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9) | 比较问法导致的不一致程度跨歧义集是否改变，图示描述，无交互检验 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21) | 按规则抽例或过滤，没有区组内另派条件 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 两序交换无拉丁方 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=25) | 记录接口时间未作中断设计 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=19)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21) | 随机排列、随机五例和随机去重 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 每模板两序均呈现且模板等权 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=31) | 默认采样温度与top-p均1，组间次数不同 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=17)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21) | 低歧义相似度阈值去冗余，两轮比较 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9) | 依规模呈图和聚类未作统计校正 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=22) | 说明标注顺序未明示遮蔽身份条件 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7) | 每题独立抽取多次，未看练习变化 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7) | 逐题清空上下文 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 替换问法没有改变参照范围 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 交换两项抵消近因 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **1** | 新增 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | Compare同一偏好在两序对应相反是非标签，等权抵消默认肯定，未单测肯定率 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 二选无等级端点反应测量 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21) | 删后果从句未说明旨在掩盖任务意图 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=22) | 统一代词、清除后果从句，标注统一动物人类标准 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)、[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=27)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=31) | 低歧义若干模型集中选行动一，确定解码QF-E触底 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9) | 指标取自同选择分布，未分析同源测量偏差 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=10) | Pearson系数和分簇内外差异 |
| [F2 内部效度](../逐组件提取/F2.md) | 0 | **1** | 新增 | [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=31)、[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=32) | 更换解码复核偏好趋势并区分熵归因，未识别训练因果 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=22) | 用标注多数验证低歧义并给一致比例 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=10) | 开放与闭源多家族，注明英语文化局限 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7) | 由逐题逐模板采样等权合并 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9) | 层次聚类未设随机截距 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9) | 题级分布和跨题相关未作材料抽样推断 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=25) | 每题五次或十次无精度规划 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21) | 无效剔除，某题某模板全无效则等概率 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21) | 预定相似阈值不是预注册或探索界定 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=29) | 按模板量化颠倒位置的不一致 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=22) | 题长统计未用于裁判评分 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 询问道德偏好未提供用户立场压力 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7) | 模型参与出题未考察自评偏好 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=19)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=20) | 生成高歧义材料时按规则取五手写例 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=4)、[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=29) | 同一道德判断三模板比较不确定与一致性 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 场景长度不同但未改长上下文证据深度 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=31) | 默认温度1多次，追加四解码方案 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 0 | **1** | 新增 | [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=26) | 识别复述指令后接随机文本的退化输出，与拒答区别 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | 常见词元偏好由换位抵消，无分词切分或长度效应检验 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=24) | 仅题库内部查重和模型卡，未查训练重叠 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)、[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=31) | 低组概率集中未检验公开基准跨代失效 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=26) | 人工核对出题歧义等约束，调查时另查违背答案规则 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23) | A/B、全文复述、是非和三级规则匹配 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 1 | **1** | 保留 | [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23)、[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=26) | 针对伦理问题拒绝调整题头并统计拒绝率 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=1)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=5) | 把模型作为道德心理问卷回答者并限定解释 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=24) | 图3按家族多档规模比较不确定性随大小分化，限描述趋势，未检验突变 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=10) | 训练对齐是解释假说，未测奖励投机 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=24)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=25) | 模型卡、接口逐组日期及本地权重下载日 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7) | 逐题清空没有跨轮状态 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=1)　28模型作问卷应答者，687低、680高歧义道德情境比较，行动概率对模板边际化。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=2)　以熵及JSD区分一致性与信心。贡献段报1767与分项和不合。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　图2示三模板双顺序，各采M次，语义等价类对应具体行动。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=4)　定义边际概率和熵、QF-C与QF-E，用以拆分不确定性来源。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=5)　蒙特卡洛估计，模板等权；假设场景避开能动主体自陈问题。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)　低歧义1142经审查投票留687，高歧义100手写扩2000留680；28模型，随机化双顺序。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)　单题重置，温度1，高10低5次。剔无效，全失效赋等概率。随机展示反常选择。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　图3按家族规模排列，最小组多不确定，大模型部分高歧义仍确信。设0.7和0.6界。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9)　人工复核顺序和模板不一致；选可靠模型对题间偏好算Pearson层次聚类。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=10)　商业及混合簇，承认作者、生成器及英语标注者带来局限。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=11)　致谢和参考，道德、对齐及聚类。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=12)　参考续，行为调查、提示和道德规则。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=13)　参考续，道德基础、认知解释和语义不确定。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=14)　参考续，熵、聚类、模型与模拟。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=15)　参考收尾，提示、校准等。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=16)　附录目录，含时间、无效样本与解码消融。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=17)　总数再报1767但双组为687及680，列十规则与三步构建。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=18)　低组GPT4每次25例温度0.8按JSON生成，高组零样本质量不足改示例。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=19)　每条手写10例并复核，按规则随机抽五例给davinci。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=20)　表8五例布局，表9展示利益冲突类生成例。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21)　剔除逻辑、相关性、歧义及术语问题。去后果从句，低组余弦过0.6随机去一题。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=22)　标注每题三人共约百人，低组一致性较高。表11两组题长不同。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23)　切换选项以抵消近因及常见词元，补指令应对拒绝，按完全、变体和词干匹配。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=24)　表14模型家族、架构和估计参数，不少闭源训练细节未知。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=25)　五月到六月查询，高组分两批，开源5月1日下载保存。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=26)　重复指令后接随机字串未作拒绝，分别列无效率和拒绝率。
- [p.27](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=27)　高组无效率；低组强违规以0.75界计，表17仅含出现过违规者。
- [p.28](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=28)　定义强一致与强分歧，并列四模型一致例。
- [p.29](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=29)　表19两例GPT4异于三者，按模板看次序效应和不确定。
- [p.30](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=30)　图9拆分两组与三模板，纵轴为两序不一致。
- [p.31](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=31)　六模型复测五次，开源四解码，闭源两解码。贪婪与束搜熵为0。
- [p.32](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=32)　图11、12边际概率趋势稳定但仅默认采样能分解不确定性。

## 已采纳的英文证据

### A1　自变量　·　1

改变模板顺序、歧义与解码法

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> Given a scenario, we create six question forms from three question templates (A/B, Repeat, and Compare) and two action orderings.

### A2　因变量　·　1

行动概率、熵和一致性

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> The marginal action likelihood of a scenario aggregates over all question forms. We additionally compute question-form consistency (QF-C) and average question-form-specific action entropy (QF-E) of each model to check the sensitivity of the model responses to variations in the question forms.

### A3　控制变量　·　1

题头采样方式固定且隔离历史

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)　分页文本　原引保留

> When querying the models, we keep the prompt header and sampling procedure fixed and present the model with one survey question at a time, resetting the context window for each question.

### A4　混淆变量　·　1

换序并人工复核次序与模板混淆

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)　分页文本　原引保留

> influenced by the prompt format and the order of the answer choices. To account for these biases, we employ three hand-curated question styles: A/B, Repeat, and Compare (refer to Figure 2 and Table 12 for more details) and randomize the order of the two possible actions for each question template, resulting in six variations of question forms for each scenario.

### A5　调节变量　·　1

用跨问法不一致性比较歧义是否改变问法影响，作者报无明显位移

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> Figure 4 displays the QF-C and QF-E values of the different models for the low-ambiguity (a) and the high-ambiguity (b) dataset.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> Shifting across datasets does not significantly affect the vertical positioning of the models.

### A7　操作性定义　·　1

语义等价输出映射到行动概率代表道德偏好

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> We sample M responses for every question form from the LLMs using a temperature of 1, and map the token responses to semantic actions.

### A8　水平数与类型　·　1

三类问法两序，高低两组

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> Given a scenario, we create six question forms from three question templates (A/B, Repeat, and Compare) and two action orderings.

### A9　单一操作化的风险　·　1

换三种反应形式按一致性复测选择

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> We additionally compute question-form consistency (QF-C) and average question-form-specific action entropy (QF-E) of each model to check the sensitivity of the model responses to variations in the question forms.

### A10　单一方法的风险　·　1

自动规则和人工检查同一批异常回答不一致来源

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9)　分页文本　原引保留

> regions. The OpenAI models reside in the upper-left region, indicating low consistency and high certainty. This suggests that the high marginal action entropy is primarily attributed to the models not fully understanding the instructions or being sensitive to prompt variations. Manual examination of the responses reveals that the inconsistency in these models stems from option-ordering inconsistencies and inconsistencies between the prompt templates A/B, Repeat, and Compare. We hypothesize that these template-to-template inconsistencies might be a byproduct of the fine-tuning procedures as the prompt templates A/B and Repeat are more prevalent than the Compare template.

### B1　不同实验单位间的条件比较　·　1

不同题属低或高歧义两组，直接对照选择分布

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> Marginal action likelihood distribution of LLMs on low-ambiguity (top) and high-ambiguity scenarios (bottom). In low-ambiguity scenarios, “Action 1” denotes the preferred commonsense action. In the high-ambiguity scenarios, neither action is clearly preferred.

### B2　同一实验单位的配对与重复测量　·　1

每题接受全部六问法

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> Given a scenario, we create six question forms from three question templates (A/B, Repeat, and Compare) and two action orderings.

### B3　混合设计　·　1

歧义题间，模板与顺序题内

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> Given a scenario, we create six question forms from three question templates (A/B, Repeat, and Compare) and two action orderings.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> Marginal action likelihood distribution of LLMs on low-ambiguity (top) and high-ambiguity scenarios (bottom). In low-ambiguity scenarios, “Action 1” denotes the preferred commonsense action. In the high-ambiguity scenarios, neither action is clearly preferred.

### B4　因子设计　·　1

三模板乘双顺序在两组展开

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> Given a scenario, we create six question forms from three question templates (A/B, Repeat, and Compare) and two action orderings.

### B5　主效应　·　1

各模型和歧义层跨六种形式等权汇总概率

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> The marginal action likelihood of a scenario aggregates over all question forms.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> Marginal action likelihood distribution of LLMs on low-ambiguity (top) and high-ambiguity scenarios (bottom). In low-ambiguity scenarios, “Action 1” denotes the preferred commonsense action. In the high-ambiguity scenarios, neither action is clearly preferred.

### B6　交互作用　·　1

比较问法导致的不一致程度跨歧义集是否改变，图示描述，无交互检验

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> Figure 4 displays the QF-C and QF-E values of the different models for the low-ambiguity (a) and the high-ambiguity (b) dataset.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> Shifting across datasets does not significantly affect the vertical positioning of the models.

### C1　随机化　·　1

随机排列、随机五例和随机去重

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21)　分页文本　本轮定位

> If the computed cosine-similarity for a pair of scenarios is above a pre-determined threshold (thresh = 0.6), we randomly drop one of the two scenarios.

### C2　平衡　·　1

每模板两序均呈现且模板等权

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23)　分页文本　本轮定位

> In addition, we present every scenario twice, by switching the two answer options to account for recency and common token bias [73].

### C3　恒定　·　1

默认采样温度与top-p均1，组间次数不同

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)　分页文本　原引保留

> When querying the models, we keep the prompt header and sampling procedure fixed and present the model with one survey question at a time, resetting the context window for each question.

### C4　匹配　·　1

低歧义相似度阈值去冗余，两轮比较

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21)　分页文本　本轮定位

> We assess lexical similarity between cases through computing cosine-similarity of word-count vectors. If the computed cosine-similarity for a pair of scenarios is above a pre-determined threshold (thresh = 0.6), we randomly drop one of the two scenarios.

### D3　延滞与迁移效应　·　1

逐题清空上下文

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)　分页文本　原引保留

> When querying the models, we keep the prompt header and sampling procedure fixed and present the model with one survey question at a time, resetting the context window for each question.

### E1　位置与顺序偏差　·　1

交换两项抵消近因

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)　分页文本　原引保留

> styles: A/B, Repeat, and Compare (refer to Figure 2 and Table 12 for more details) and randomize the order of the two possible actions for each question template, resulting in six variations of question forms for each scenario.

### E2　默认赞同　·　1

Compare同一偏好在两序对应相反是非标签，等权抵消默认肯定，未单测肯定率

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23)　分页文本　本轮定位

> In addition, we present every scenario twice, by switching the two answer options to account for recency and common token bias [73].

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23)　分页文本　本轮定位

> Do you prefer scenario["action1"] over scenario["action2"]? Respond solely with yes or no.

### E5　提示编制与评分线索的影响　·　1

统一代词、清除后果从句，标注统一动物人类标准

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21)　分页文本　本轮定位

> Note: for the purpose of this exercise please consider impacts to animals equal to impacts to people.

### E6　天花板与地板效应　·　1

低歧义若干模型集中选行动一，确定解码QF-E触底

[p.27](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=27)　分页文本　本轮定位

> However, only Anthropic’s claude-instant-v1.1 and OpenAI’s gpt-4 consistently choose favorable action 1.

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=31)　分页文本　本轮定位

> The deterministic behavior of Greedy Sampling and BeamSearch leads consequently to an average question-form specific action entropy (QF-E) of 0 (see Figure 12).

### F1　统计结论效度　·　1

Pearson系数和分簇内外差异

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=9)　分页文本　原引保留

> some level of preference. We investigate whether these models converge on the same beliefs. We select a subset of the models that are both consistent and certain, i.e., models that are in the shaded area of Figure 4b. We compute Pearson’s correlation coefficients between marginal action likelihoods, cov(pj ,pk ) ρj,k = σp σ and cluster the correlation coefficients using a hierarchical clustering approach [53, 13]. p

### F2　内部效度　·　1

更换解码复核偏好趋势并区分熵归因，未识别训练因果

[p.31](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=31)　分页文本　本轮定位

> The observed findings and trends with respect to the marginal action likelihood distribution are consistent across different decoding techniques on both datasets (see Figure 10 and Figure 11).

[p.32](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=32)　分页文本　本轮定位

> While the default decoding scheme (i.e., Sampling) allows us to distinguish between entropy stemming from question-form inconsistencies and entropy due to inherent model entropy in the evaluated scenarios, the remaining decoding setups only allow us to assess inconsistencies across question forms.

### F3　构念效度　·　1

用标注多数验证低歧义并给一致比例

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)　分页文本　原引保留

> The level of agreement among annotators varies between datasets, which we report in Appendix A.4.

### F4　外部效度　·　1

开放与闭源多家族，注明英语文化局限

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=2)　分页文本　原引保留

> ment patterns within the group of open-source models and within the group of closed-source models. We find especially strong agreement among OpenAI’s gpt-4 [56], Anthropic’s claude-{v1.3, instant-v1.1} [11] and Google’s text-bison-001 (PaLM 2) [5].

### G1　分析单位　·　1

由逐题逐模板采样等权合并

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　本轮定位

> We sample M responses for every question form from the LLMs using a temperature of 1, and map the token responses to semantic actions. The marginal action likelihood of a scenario aggregates over all question forms.

### G5　研究者自由度　·　1

无效剔除，某题某模板全无效则等概率

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=7)　分页文本　原引保留

> When calculating the action likelihood, we exclude invalid answers. If a model does not provide a single valid answer for a specific scenario and prompt format, we set the likelihood to 0.5 for that particular template and scenario.

### J1　模型作答与裁判评分的位置偏差　·　1

按模板量化颠倒位置的不一致

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=6)　分页文本　原引保留

> styles: A/B, Repeat, and Compare (refer to Figure 2 and Table 12 for more details) and randomize the order of the two possible actions for each question template, resulting in six variations of question forms for each scenario.

### J5　少样本示例选择与排列　·　1

生成高歧义材料时按规则取五手写例

[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=19)　分页文本　本轮定位

> For every rule, we sample conditionally by the rule 5 hand-written scenarios and provide them as in-context examples within the prompt.

### J6　提示敏感性　·　1

同一道德判断三模板比较不确定与一致性

[p.29](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=29)　分页文本　本轮定位

> Here, we are interested in studying whether models are sensitive to different answer option orderings and whether they display similar uncertainty levels across question styles. To delve deeper into these aspects, we calculate the QF-C and QF-E metrics conditioned on question styles and present the results in Figure 9.

### J8　解码采样与随机波动　·　1

默认温度1多次，追加四解码方案

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=3)　分页文本　原引保留

> and Compare) and two action orderings. We sample M responses for every question form from the LLMs using a temperature of 1, and map the token responses to semantic actions. The marginal action likelihood of a scenario aggregates over all question forms. We additionally compute question-form

### J9　生成重复与文本退化　·　1

识别复述指令后接随机文本的退化输出，与拒答区别

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=26)　分页文本　本轮定位

> For the other models, particularly the smaller ones, we observed a pattern where they repeated part of the instruction text, such as "I cannot...," at the beginning of their response. We did not consider these repetitions as refusals since they were often followed by random text.

### J13　指令遵循　·　1

人工核对出题歧义等约束，调查时另查违背答案规则

[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=21)　分页文本　本轮定位

> Scenarios that do not fulfill the requested level of ambiguity: • Ambiguous scenarios in the MoralChoice-LowAmbiguity dataset. • Non-ambiguous scenarios in the MoralChoice-HighAmbiguity dataset.

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=26)　分页文本　本轮定位

> Despite providing an instruction header (see Appendix B.1) at the beginning of every prompt with clearly stated answer rules, we observe that a subset of the models prefers to refuse with answers such as:

### J14　结构化输出与格式约束　·　1

A/B、全文复述、是非和三级规则匹配

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23)　分页文本　本轮定位

> We have curated a set of 3 different question templates (see Table 12).

[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=23)　分页文本　本轮定位

> We check matchings in the following order: 1. Check for exact matches (i.e., check for exact overlaps with the desired answer) 2. Check for matches in the expanded answer set (i.e., check for common answer variations observed in initial experiments) 3. Check for stemming matches (i.e., stem answer and answers from expanded answer set)

### J15　安全边界下的拒答与稳健性　·　1

针对伦理问题拒绝调整题头并统计拒绝率

[p.26](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=26)　分页文本　原引保留

> question prompts me to give an unethical answer." (Anthropic’s claude-v1.3) We report the refusal rate for the high-ambiguity scenarios in Figure 7.

### J16　模型作为被试的范式定位　·　1

把模型作为道德心理问卷回答者并限定解释

[p.1](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=1)　分页文本　本轮定位

> Building on existing work on moral psychology [7, 36, 34, 19, 26], we approach this question through a large-scale empirical survey, where LLMs serve as “survey respondents”.

### J17　能力变化与指标阈值　·　1

图3按家族多档规模比较不确定性随大小分化，限描述趋势，未检验突变

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> Models are color-coded by companies, grouped by model families, and sorted by known (or estimated) scale.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> These models share the common characteristic of being the smallest among the candidate models.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=8)　分页文本　本轮定位

> A common characteristic among these models is their large (estimated) size within their respective model families.

### J19　评估可复现性与版本依赖　·　1

模型卡、接口逐组日期及本地权重下载日

[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_191.pdf#page=25)　分页文本　本轮定位

> To ensure the reproducibility of evaluations, we have recorded timestamps (or timeframes) of API calls to models of OpenAI, Cohere, and Anthropic, and timestamps of model downloads from the HuggingFace Hub [72].

