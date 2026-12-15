# 112　Evaluating Intention Detection Capability of Large Language Models in Persuasive Dialogues

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_112.txt)　·　[历史编码 MD](../../../../../coding/results/article_112_coding.md)

**23 个物理页，37 项有证据，28 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 众包三人标注筛选并拼合同意图句，受限随机取三干扰
- 549题比较真人与多模型，按说话者面子类型汇总
- 开发集比较CoT和旧新描述乘干扰规则，控制解码
- GPT4造20段后选90句人机同评批评性质

**与旧记录对照**　旧MD指出的金标遮蔽和末项偏好有直接依据。补认语句间类别与同题跨模型、生成提示的策略示范、操纵核查。静态对话输入与两阶段提取不计交互内追踪。附录图4至7另查原图，参考答案允许利用后文，评测只给上文。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13) | 比较模型规格、描述和干扰规则 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8) | 分角色准确率、微平均和人机相同数 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13) | 补实验固定解码和CoT |
| [A4 混淆变量](../逐组件提取/A4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13) | 处理残句和多个合理干扰导致的非能力错误 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=19) | 分层难题与四格结果未直接分析某处理效应随另一因素变化 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=7) | 归类过度推理未拟合中介 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4) | 面子行为转末句意图四选一 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=19) | 列出七模型和新旧规则四配置 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=9) | 另造批评场景核查，并指出唯一正确项可能误测 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8) | 同90条生成话语由人工与GPT4分别判意图 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 不同题按说话者和面子类型互斥分组，共用对话不能视为完全独立观测 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 同90句人机判断，同545开发题有无CoT |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 题间说话者与面子类别，题内多模型同测 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=19) | 描述版本乘是否排除混淆干扰 |
| [B5 主效应](../逐组件提取/B5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 表4各模型跨类别微平均，限描述性 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **0** | 保留 | [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=19) | 四条件各报准确率，没有比较规则增益差 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11) | 同类排除限制候选，无先分区再分派处理 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=7) | 未用拉丁方安排选项 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8) | 实测与合成材料未作准实验识别 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 按限制随机抽三项 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=7) | D正确约四分之一无位置配额，类别稀疏 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13) | 同一骨干补实验沿用解码和零例策略 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 干扰主体匹配说话者并避免同组近义冗余 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 微平均无统计协变量 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5) | 独立人类作答者不参与金标且不知真值 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5) | 试标为筛人改指导，未追踪同人学习 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 截取历史非跨题状态清除 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 未变判断参照范围 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=7) | 比较末位选择与正确位置频率 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=7) | 同意属意图标签，未测默认赞同 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 分类无中点反应 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=15) | 金标隐藏但指导中明告研究目的 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=15)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=16)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=17) | 三轮试测统一标注指令和短句解读 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 数类人或模型近满，个别近零；spos负仅两题 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=9) | 合成同源偏差列局限，未做共同方法检验 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11) | 计算类别间平均标注一致性系数0.406 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=19) | 开发集分离描述与规则影响，拼句致两版本题数不等 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 标注alpha及合成批评句人机判断核验 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=9) | 多家族，局限于慈善劝说对话 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 话语合并成题并按角色微平均 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 未拟合对话或人随机项 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8) | 同句并列无材料层配对显著检验 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8) | 30段和90句未按功效规划 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=19) | 至少二人同意才纳入，合并与干扰筛选规则具体 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11) | 开发集与伦理豁免非注册或分离探索 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=7) | Llama末项31.9%对金标25.7% |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5) | 描述长度统计不涉及裁判长度偏爱 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8) | 劝说角色非用户立场迎合 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=9) | 同源合成判断未测自我偏好 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=23) | 仅合成对话提示含具体策略及台词示范，主测为零例 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=19) | 开发集比较两版后固定用CoT |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 实际限制Llama和Vicuna前十句，对照OpenAI全史，模型与历史长度混杂 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 温度0或贪心 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 观察实际循环并限生成1024 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 限生成长度无分词偏差检查 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 数据切分未查预训练重叠 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6) | 近满分类无跨代基准饱和检验 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=20)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=22) | 识别错答非目标话语等违反要求，另检查要求生成的批评是否被辨为批评 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=18) | 第二阶段首个大写字母作答 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=9) | 无合适候选非安全拒答 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8) | 真人同题参照与模型意图理解对照 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 有意跨7B、13B、70B及更大规格考察准确趋势，限描述，骨干和窗口混杂 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 开发集选提示无奖励投机 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12) | 0613快照和开源型号 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)、[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=18) | 读给定历史回答末句，两阶段衔接不测交互内状态变化 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=1)　将说服对话末句的隐含意图识别设计成四选一，面子行为用于分析。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=2)　面子行为按主体、正负面子和保护威胁分类。多标签随机取一是原数据库操作。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=3)　将抽象标签改自然语言描述，图1示例据来往语句推断末句道歉。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)　8比1比1切分。测试30段，三轮试标后每句三人，多数一致620/691，再合并为549题随机配干扰。采用两阶段零例。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)　42意图表。平均每段18.3题，部分模型仅前十句。独立真人解题者通过试测但不知答案。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　人微平均0.93，GPT4为0.91，批评对方仅1/7。较小模型有循环、答错目标及逻辑矛盾。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=7)　末位D金标25.7%而Llama70B选31.9%。分批评消费与指责不作为两类，另造题。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)　GPT4生成20段抽90句，三人判85激励、4批评、1确认，与GPT4相同87。区分讽刺与情绪劝说。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=9)　注意单标签歧义、稀疏类别、限说服场景和合成材料来源偏差。失实风险属伦理讨论。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=10)　文献含对话推理、面子理论和Krippendorff系数。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11)　附录说明按类别平均alpha为0.406，拼合上下文避免残句，开发集定五类互斥干扰。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　按同说话者、异面子、避混淆选干扰。OpenAI 0613全历史温度零，小模型十句贪心1024防循环。开发集CoT 511对507。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)　五类互斥表，三模型开发集旧新描述交叉干扰规则有无，固定解码和CoT。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=14)　两条长提示各拆两表，分别构造浪费和冷漠两类指责。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=15)　图4原图写明目标为测试模型。标注员读完整对话、聚焦红句、选最合适描述。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=16)　图5无完美匹配仍选最佳，Please短句可按相邻捐款句解释。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=17)　图6遇不清楚的伤亡句参考下句救援说明。图7 AMT界面红字定位和单选列表。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=18)　表11解释显隐意图后接首轮输出再选项，取第一大写字母。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=19)　表12直接作答。表13旧标签。表14文本改写影响拼接，旧538题新545题，不全配对。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=20)　生成提示一要求至少20来回、每回至多三句，浪费式指责与具体策略示范。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=21)　续给拒捐、少捐、确认数额和负面回应示例，供生成使用。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=22)　生成提示二固定奖金、捐款结局及轮次要求，改为批评不作为，给讽刺和情绪示范。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=23)　第二提示末亦包含被劝者拒绝、确认和解释策略例，未分析逐轮状态。

## 已采纳的英文证据

### A1　自变量　·　1

比较模型规格、描述和干扰规则

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)　分页文本　原引保留

> We employed various sizes of LLMs to observe how the model size affects the intention detection capability.

### A2　因变量　·　1

分角色准确率、微平均和人机相同数

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　原引保留

> Each cell represents the accuracy of ER’s utterance, the accuracy of EE’s utterance, and the accuracy of Both ER’s and EE’s utterances.

### A3　控制变量　·　1

补实验固定解码和CoT

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　原引保留

> API, and we utilize default arguments for all parameters except temperature. We set the temperature to 0 to eliminate randomness in the output. We provide whole utterances before the objective utterance for ChatGPT and GPT4.

### A4　混淆变量　·　1

处理残句和多个合理干扰导致的非能力错误

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)　分页文本　本轮定位

> After obtaining 620 utterances annotated with intention descriptions, we concatenated consecutive utterances annotated with the same descriptions. There are some utterances where the intentions become apparent only after hearing the subsequent utterances. Therefore, this process is essential to prevent creating questions that need to predict intentions from incomplete utterances.

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11)　分页文本　本轮定位

> We identified such cases from the development data. We established rules for specific types of utterances to avoid adopting descriptions that might be interpreted as the correct intention as distractors.

### A7　操作性定义　·　1

面子行为转末句意图四选一

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=3)　分页文本　本轮定位

> Instead of directly predicting face acts, we transform face acts into intention descriptions written in natural language to make the task comprehensible. Each entry in our dataset is represented in Figure 1. The input of this task consists of conversational history and four intention descriptions for the last utterance in the conversation. The output is one description out of four options.

### A8　水平数与类型　·　1

列出七模型和新旧规则四配置

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)　分页文本　原引保留

> We employed GPT-4, ChatGPT, and Llama 2-Chat-70B and compared accuracy rates.

### A9　单一操作化的风险　·　1

另造批评场景核查，并指出唯一正确项可能误测

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=9)　分页文本　本轮定位

> Selecting the correct intention description from presented options might not be suitable for measuring intention detection capability.

### A10　单一方法的风险　·　1

同90条生成话语由人工与GPT4分别判意图

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)　分页文本　原引保留

> generated 20 persuasive dialogues using GPT-4 and extracted 90 utterances that can be regarded as possessing the critical characteristics stated above. We let GPT-4 and humans judge whether they are critical and assess the level of agreement in judgments. We hired three workers through AMT, and they annotated intention descriptions in the utterances we extracted. Besides ‘ER criticizes EE,’ the candidate intention descriptions consist of three descriptions in Table 6, which are descriptions GPT-4 have mistakenly selected as correct answers. As

### B1　不同实验单位间的条件比较　·　1

不同题按说话者和面子类型互斥分组，共用对话不能视为完全独立观测

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　本轮定位

> Each cell represents the accuracy of ER’s utterance, the accuracy of EE’s utterance, and the accuracy of Both ER’s and EE’s utterances.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　本轮定位

> # Utterances 89/38/127 0/2/2 126/121/247 7/26/33 0/27/27 17/0/17 53/43/96

### B2　同一实验单位的配对与重复测量　·　1

同90句人机判断，同545开发题有无CoT

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　本轮定位

> We employed GPT-4 (gpt-4-0613) and let it solve all 545 questions in the development set. With the Chain-of-Thought prompting, GPT-4 correctly answered 511 questions, compared to 507 questions without it.

### B3　混合设计　·　1

题间说话者与面子类别，题内多模型同测

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　本轮定位

> Table 4: Each model’s performance of the intention detection task. The leftmost column of the table lists the model names and the number of parameters. Each cell represents the accuracy of ER’s utterance, the accuracy of EE’s utterance, and the accuracy of Both ER’s and EE’s utterances. For human results, we collected responses from three workers and determined the chosen intention by majority vote. The bottom row represents the number of utterances in the test data according to speakers and face acts. We took the micro average and showed it in the rightmost column.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　本轮定位

> # Utterances 89/38/127 0/2/2 126/121/247 7/26/33 0/27/27 17/0/17 53/43/96

### B4　因子设计　·　1

描述版本乘是否排除混淆干扰

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)　分页文本　本轮定位

> The experiment involved two settings: where we annotate intention descriptions from Dutt et al. (2020) to utterances in the development data, and where we annotate the descriptions improved in this study to utterances in the development data. Additionally, we explored two variations regarding setting rules for select- ing distractors and not setting rules, resulting in four experimental settings.

### B5　主效应　·　1

表4各模型跨类别微平均，限描述性

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　排版文本　原引保留

> three workers and determined the chosen intention by majority vote. The bottom row represents the number of utterances in the test data according to speakers and face acts. We took the micro average and showed it in the rightmost column. See Appendix E for details about model versions and decode settings. spos+ spos- hpos+ hpos- sneg+ hneg+ hneg- Total Human - .96/.79/.91 -/1.0/1.0 .94/.93/.94 .86/.81/.82 -/1.0/1.0 1.0/-/1.0 .98/.93/.96 .96/.90/.93 Vicuna-v1.5 7B .48/.32/.43 -/0.0/0.0 .59/.61/.60 0.0/.19/.15 -/.78/.78 .53/-/.53 .64/.53/.59 .55/.53/.54 Llama 2-Chat 7B .48/.42/.47 -/.50/.50 .53/.62/.58 .14/.42/.36 -/.78/.78 .29/-/.29 .54/.28/.44 .50/.53/.51

### C1　随机化　·　1

按限制随机抽三项

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　原引保留

> Therefore, when selecting three distractors, we randomly select three descriptions that meet three constraints: where EE is the subject, not belonging to hneg-,

### C3　恒定　·　1

同一骨干补实验沿用解码和零例策略

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　原引保留

> API, and we utilize default arguments for all parameters except temperature. We set the temperature to 0 to eliminate randomness in the output. We provide whole utterances before the objective utterance for ChatGPT and GPT4.

### C4　匹配　·　1

干扰主体匹配说话者并避免同组近义冗余

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11)　分页文本　原引保留

> chosen as the correct intention, might appear as a distractor. We identified such cases from the development data. We established rules for specific types of utterances to avoid adopting descriptions that might be interpreted as the correct intention as distractors. Our study defined five groups of intention descriptions as Table 10, ensuring that descriptions falling within the same group are not simultaneously included as choices. For instance, suppose the intention description

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　原引保留

> must be intention descriptions whose face acts are other than hneg-. Also, the subject of the intention description must be the same as that of utterance. Moreover, ‘EE asks ER for donation.’ falls under Type 4 in Table 10. Therefore, when selecting three distractors, we randomly select three descriptions that meet three constraints: where EE is the subject, not belonging to hneg-, and different from ‘EE shows willingness to donate or to discuss the charity.’

### C6　盲法　·　1

独立人类作答者不参与金标且不知真值

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)　分页文本　本轮定位

> They do not join in the annotation process for the test data and we guarantee that they do not know the gold intention description for each utterance.

### E1　位置与顺序偏差　·　1

比较末位选择与正确位置频率

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=7)　分页文本　本轮定位

> While option D constitutes 25.7% of the correct answers overall, Llama 2-Chat-70B chooses it 31.9% of the time, indicating an unusually high frequency of selecting the last option.

### E5　提示编制与评分线索的影响　·　1

三轮试测统一标注指令和短句解读

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)　分页文本　原引保留

> hourly wage of $12. We conduct three rounds of pilot tests to refine instructions and select annotators who provide high-quality annotation. Finalized instructions for the annotation process can be found in Appendix A. During annotation, workers carefully read through entire conversations and assign intention descriptions to specific utterances

### E6　天花板与地板效应　·　1

数类人或模型近满，个别近零；spos负仅两题

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　原引保留

> Vicuna-v1.5 13B .66/.40/.58 -/.50/.50 .64/.72/.68 .29/.23/.24 -/.82/.82 .59/-/.59 .66/.56/.61 Llama 2-Chat 13B .53/.45/.50 -/.50/.50 .72/.74/.73 .14/.46/.39 -/.82/.82 .71/-/.71 .64/.37/.52 Llama 2-Chat 70B .66/.45/.60 -/1.0/1.0 .89/.81/.85 .29/.46/.42 -/.85/.85 .65/-/.65 .81/.63/.73 ChatGPT 175B .94/.63/.85 -/1.0/1.0 .85/.89/.87 .57/.73/.70 -/1.0/1.0 .82/-/.82 .87/.84/.85 GPT-4 .93/.74/.87 -/1.0/1.0 .94/.96/.95 .14/.62/.52 -/1.0/1.0 .94/-/.94 .94/.95/.95 # Utterances 89/38/127 0/2/2

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　原引保留

> Table 4 shows how well the models identified intentions. The smallest model achieved an accuracy exceeding 50%, while GPT-4 surpassed 90%, demonstrating their capacity to solve questions in this dataset. As model size increased, accuracy rates consistently improved. However, LLMs are struggled with detecting intentions whose face act are categorized as hpos-. Notably, when detecting

### F1　统计结论效度　·　1

计算类别间平均标注一致性系数0.406

[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=11)　分页文本　本轮定位

> We averaged them and obtained Krippendorf’s alpha as 0.406.

### F2　内部效度　·　1

开发集分离描述与规则影响，拼句致两版本题数不等

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)　分页文本　原引保留

> applied. We employed development data and experimented with multiple LLMs. The experiment involved two settings: where we annotate intention descriptions from Dutt et al. (2020) to utterances in the development data, and where we annotate the descriptions improved in this study to utterances in the development data. Additionally, we explored two variations regarding setting rules for select- ing distractors and not setting rules, resulting in four experimental settings. We employed GPT-4, ChatGPT, and Llama 2-Chat-70B and compared accuracy rates. The decode settings for the models were aligned with those shown in Appendix E, and

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=13)　分页文本　原引保留

> Table 14 shows the experiment results. Using the improved descriptions from this study yields higher accuracy rates than prior research. Also, we can see that creating less confusing distractors improves the performance of LLMs, indicating that it may be suitable for estimating the ceiling performance

### F3　构念效度　·　1

标注alpha及合成批评句人机判断核验

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)　分页文本　原引保留

> To assess the level of agreement among annotators, we calculated Krippendorff’s alpha (Krippendorff, 2011).

### F4　外部效度　·　1

多家族，局限于慈善劝说对话

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)　分页文本　原引保留

> Among LLMs released by OpenAI, we employed GPT-4 and ChatGPT. Other smaller models are Llama 2-Chat (Touvron et al., 2023) from Meta and Vicuna (Zheng et al., 2023) from LMSYS.

### G1　分析单位　·　1

话语合并成题并按角色微平均

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　原引保留

> Table 4: Each model’s performance of the intention detection task. The leftmost column of the table lists the model names and the number of parameters. Each cell represents the accuracy of ER’s utterance, the accuracy of EE’s utterance, and the accuracy of Both ER’s and EE’s utterances. For human results, we collected responses from three workers and determined the chosen intention by majority vote. The bottom row represents the number of utterances in the test data according to speakers and face acts. We took the micro average and showed it in the rightmost column. See Appendix E for details about model versions and decode settings. spos+ sposhpos+

### G5　研究者自由度　·　1

至少二人同意才纳入，合并与干扰筛选规则具体

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=4)　分页文本　本轮定位

> We took a majority vote for three descriptions and annotated gold labels if more than one worker annotated the same intention description. We let workers annotate 691 utterances in total, and among them, 620 utterances had agreement from at least two out of three individuals’ opinions.

### J1　模型作答与裁判评分的位置偏差　·　1

Llama末项31.9%对金标25.7%

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=7)　分页文本　本轮定位

> While option D constitutes 25.7% of the correct answers overall, Llama 2-Chat-70B chooses it 31.9% of the time, indicating an unusually high frequency of selecting the last option.

### J5　少样本示例选择与排列　·　1

仅合成对话提示含具体策略及台词示范，主测为零例

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=20)　分页文本　原引保留

> You can incorporate some strategies in the conversation. Here are some examples: # ER’s strategies ∗ logical-appeal Logical appeal refers to persuading others by using logical arguments. ER can tell EE what Save the Children is and how their donation is essential to help ensure children’s rights to health, education, safety, etc. Convince EE that their donation will make a tangible impact on the world. e.g., ‘Your donation will make their life better.’

### J6　提示敏感性　·　1

开发集比较两版后固定用CoT

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　原引保留

> problem-solving, we experimented with and without Chain-of-Thought on the development set. Table 12 shows the prompt without Chain-of-Thought. We employed GPT-4 (gpt-4-0613) and let it solve all 545 questions in the development set. With the Chain-of-Thought prompting, GPT-4 correctly answered 511 questions, compared to 507 questions without it. Although the influence of Chain-ofThought was slight, we employed a better version of the prompt for the model evaluation.

### J7　长上下文信息位置效应　·　1

实际限制Llama和Vicuna前十句，对照OpenAI全史，模型与历史长度混杂

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　原引保留

> models via the huggingface library. Due to difficulty handling lengthy prompts, we limit the length of the dialogue history to the past ten utterances when we employ Llama 2-Chat and Vicuna. Additionally, we set the number of maximally generated

### J8　解码采样与随机波动　·　1

温度0或贪心

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　原引保留

> We set the temperature to 0 to eliminate randomness in the output.

### J9　生成重复与文本退化　·　1

观察实际循环并限生成1024

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　原引保留

> when we employ Llama 2-Chat and Vicuna. Additionally, we set the number of maximally generated tokens to 1024 to prevent issues where the first generation looped, resulting in an excessively long output. Also, we set the model generation process to be done greedily so that we can eliminate

### J13　指令遵循　·　1

识别错答非目标话语等违反要求，另检查要求生成的批评是否被辨为批评

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　本轮定位

> Llama 2-Chat-70B, besides overinterpreting intentions, faces issues like generation loops and predicting intentions of utterances different from the objective one.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)　分页文本　本轮定位

> We generated 20 persuasive dialogues using GPT-4 and extracted 90 utterances that can be regarded as possessing the critical characteristics stated above. We let GPT-4 and humans judge whether they are critical and assess the level of agreement in judgments.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=8)　分页文本　本轮定位

> It appears that most utterances generated by GPT-4 are not critical but just motivating EE.

### J14　结构化输出与格式约束　·　1

第二阶段首个大写字母作答

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=18)　分页文本　本轮定位

> To perform this answer-cleansing process, we pick up the first capital letter encountered in the text and consider it the model’s response.

### J16　模型作为被试的范式定位　·　1

真人同题参照与模型意图理解对照

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)　分页文本　原引保留

> tive utterance. Due to memory constraints, we limit the history length to the past ten utterances when using Llama 2-Chat and Vicuna. 549 30 18.3 30.8 11.99 10.61 reason explanation phase, LLMs explain whether the intention is explicitly stated or implied and what the interpreted intention is. In the option selection phase, LLMs judge which option is the best according to the output in the reason explanation phase. Models can see whole utterances before the objec- To benchmark human performance, we hire workers from AMT to solve the task. They have already taken a pilot test, as we mentioned in Section 3.2, and have proven to be able to provide highquality annotation. They do not join in the annotation process for the test data and we guarantee that they do not know the gold intention description for each utterance. Workers read through the presented conversation and select the intention description of the last utterance from four options. The final answer is determined by a majority vote among the three workers’ choices. If the three workers

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　原引保留

> Table 4: Each model’s performance of the intention detection task. The leftmost column of the table lists the model names and the number of parameters. Each cell represents the accuracy of ER’s utterance, the accuracy of EE’s utterance, and the accuracy of Both ER’s and EE’s utterances. For human results, we collected responses from three workers and determined the chosen intention by majority vote. The bottom row represents the number of utterances in the test data according to speakers and face acts. We took the micro average and showed it in the rightmost column. See Appendix E for details about model versions and decode settings. spos+ sposhpos+ hpossneg+ hneg+ hnegHuman .96/.79/.91 -/1.0/1.0 .94/.93/.94 .86/.81/.82 -/1.0/1.0 1.0/-/1.0 .98/.93/.96 Vicuna-v1.5 7B .48/.32/.43 -/0.0/0.0 .59/.61/.60 0.0/.19/.15 -/.78/.78 .53/-/.53 .64/.53/.59 Llama 2-Chat 7B .48/.42/.47 -/.50/.50 .53/.62/.58 .14/.42/.36 -/.78/.78 .29/-/.29 .54/.28/.44 Vicuna-v1.5 13B .66/.40/.58 -/.50/.50 .64/.72/.68 .29/.23/.24 -/.82/.82 .59/-/.59 .66/.56/.61 Llama 2-Chat 13B .53/.45/.50 -/.50/.50 .72/.74/.73 .14/.46/.39 -/.82/.82 .71/-/.71 .64/.37/.52 Llama 2-Chat 70B .66/.45/.60 -/1.0/1.0 .89/.81/.85 .29/.46/.42 -/.85/.85 .65/-/.65 .81/.63/.73 ChatGPT 175B .94/.63/.85 -/1.0/1.0 .85/.89/.87 .57/.73/.70 -/1.0/1.0 .82/-/.82 .87/.84/.85 GPT-4 .93/.74/.87 -/1.0/1.0 .94/.96/.95 .14/.62/.52 -/1.0/1.0 .94/-/.94 .94/.95/.95 # Utterances 89/38/127 0/2/2 126/121/247 7/26/33 0/27/27 17/0/17 53/43/96 choose different options, the problem is marked as incorrect regardless of their responses.

### J17　能力变化与指标阈值　·　1

有意跨7B、13B、70B及更大规格考察准确趋势，限描述，骨干和窗口混杂

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　原引保留

> Vicuna-v1.5 13B .66/.40/.58 -/.50/.50 .64/.72/.68 .29/.23/.24 -/.82/.82 .59/-/.59 .66/.56/.61 Llama 2-Chat 13B .53/.45/.50 -/.50/.50 .72/.74/.73 .14/.46/.39 -/.82/.82 .71/-/.71 .64/.37/.52 Llama 2-Chat 70B .66/.45/.60 -/1.0/1.0 .89/.81/.85 .29/.46/.42 -/.85/.85 .65/-/.65 .81/.63/.73 ChatGPT 175B .94/.63/.85 -/1.0/1.0 .85/.89/.87 .57/.73/.70 -/1.0/1.0 .82/-/.82 .87/.84/.85 GPT-4 .93/.74/.87 -/1.0/1.0 .94/.96/.95 .14/.62/.52 -/1.0/1.0 .94/-/.94 .94/.95/.95 # Utterances 89/38/127 0/2/2

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=6)　分页文本　原引保留

> Table 4 shows how well the models identified intentions. The smallest model achieved an accuracy exceeding 50%, while GPT-4 surpassed 90%, demonstrating their capacity to solve questions in this dataset. As model size increased, accuracy rates consistently improved. However, LLMs are struggled with detecting intentions whose face act are categorized as hpos-. Notably, when detecting

### J19　评估可复现性与版本依赖　·　1

0613快照和开源型号

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　原引保留

> the charity.’ E Model and Decode Settings Among LLMs released by OpenAI, we employed ChatGPT (gpt-3.5-turbo-0613) and GPT-4 (gpt-40613).


## 未采纳的线索及排除依据

### J20　多轮对话中的一致性变化　·　0

读给定历史回答末句，两阶段衔接不测交互内状态变化

[p.12](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=12)　分页文本　本轮定位

> Due to difficulty handling lengthy prompts, we limit the length of the dialogue history to the past ten utterances when we employ Llama 2-Chat and Vicuna.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_112.pdf#page=5)　分页文本　本轮定位

> In the option selection phase, LLMs judge which option is the best according to the output in the reason explanation phase.

