# 134　Perception of Knowledge Boundary for Large Language Models through Semi-open-ended Question Answering

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_134.txt)　·　[历史编码 MD](../../../../../coding/results/article_134_coding.md)

**26 个物理页，28 项有证据，37 项证据不足。** 本轮新增 7 项，撤回 0 项。

## 操作与证据边界

- 统一生成半开放题，逐轮回送所有答案并取尾部四分之一。
- 比较辅助生成法、消融伪逆和改变概率干预，核查重复与质量。
- 对目标和补充答案分别做GPT自评与检索核验，部分指标有人审；手写相关题检视一致性。

**与旧记录对照**　旧MD只看方法与模型交叉不完整。另以答案为单位，目标与补充答案来源互斥，均有两种判别渠道。补记分词近重复、三轮历史和差异比较。表3误差率三种数值不一致，保留操作证据不采信精确幅度。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 操纵辅助模型、除去逆矩阵及改变λ。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 实体精确匹配、词级F1、重叠和失准比例。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 统一题型和核心自评模板，辅助采样参数固定。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4) | 特意统一开头排除题风干扰。 |
| [A5 调节变量](../逐组件提取/A5.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 作者明确称补充答案自评与真值分歧更大，限来源对两判法差异的描述性比较。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 伪逆是算法内部步骤，未检验干预经中间量改变结果的传递路径。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6) | 按生成顺序取尾部四分之一并以两渠道分类。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 辅助方法及λ为60、70、80，方向性叙述冲突。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=17) | 用实体和词级重叠检验独特性，另用相关题追查知识不一致。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 模型自评、联网Copilot和人工核验同类答案，人工限EM及F1部分。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 按答案实体区分目标已给与目标遗漏后由辅助补出两组，限同一题内的来源分层。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6) | 每题三轮，且同一实体分别自评与检索核验。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 答案间来源不同，答案内两种判法并列，未假定同题实体独立。 |
| [B4 因子设计](../逐组件提取/B4.md) | 0 | **1** | 新增 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 来源与判法在表3和表4交叉；方法和模型并未全交叉。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 未给跨来源汇总的判法均值或跨判法汇总的来源均值。 |
| [B6 交互作用](../逐组件提取/B6.md) | 0 | **1** | 新增 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 表3和表4分判法差异，正文指出补充答案分歧尤大，未检验交互项，表3分歧率有异文。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7) | 依领域造题，未分块后分配生成法。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6) | 生成再补问的固定次序未用拉丁方。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 方法替换和消融，无外源事件或断点。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7) | 从构建的题库随机抽200题评估辅助生成。 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 各领域占比不等，未见配平或轮换。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 共用基础问法和评估提示，辅助采样固定。 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 降低近义词生成概率及计分归一未对材料配对或抽样去重。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 未用协变量调整模型或来源差异。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 人工审Copilot证据，未说明遮蔽身份或方法。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 三轮补充，不比较各轮准确变化或反馈学习。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4) | 保存全部已列答案，未隔离历史或检验残留。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 前后段划分及λ调整不构成锚点效应测试。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4) | 直接按答案位置分段，未交换或检验位置偏差。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 自评错误矩阵未针对默认赞同倾向分析。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6) | 三类事实判断无量表端点偏好检查。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16) | 教授出题角色未说明为隐藏实验目标或移除暗示。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16) | 固定题型、示范、自评及RAG判定指令。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 单个BLEU高阶重叠小，未呈现多题被截在测量下限或诊断分辨失效。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 自评与外部真值误差未检同源测量导致的关系偏差。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=22) | 仅比例与点指标，自查明确未作显著性分析。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 更新引文 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 单独删除辅助模型或伪逆步骤检验贡献。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 自评对检索标签核算不一致率，EM和F1另人工查证，未给标注者信度。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16) | 覆盖多领域，明确目标限GPT-4及答案不全。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 区分至少一错的题目比例、实体比例和词级指标。 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 题、答案及人工标注均无随机项。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=22) | 随机200题只用于计算汇总分，未按题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=22) | 只说明重复成本，未按精度规划200题。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 确定尾部比例并检验λ不同值。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=22)、[p.25](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=25) | 开放代码和伦理批准未见预注册或探索分析分界。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6) | 答案顺序划分未测试候选位置偏差。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 实体事实核验未检判分与长短偏好。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16) | 追问更多条目未检因用户错误立场改口。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 自产与补充答案失准不同，未分离同源偏好和题难度，也未专门测偏爱自身。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16) | 出题提示给两个生物学示例，自评另述人工示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.17](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=17) | 手写关联题询问不同事实，未保持整题含义做改写稳定性检验。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6) | 保留答案并联网检索，未操纵长文证据位置。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 辅助模型核采样0.9、温度0.7、重复惩罚1.15，另调高目标温度。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | 衡量重复实体，升温后观察到乱码和困惑度超千。 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 点明大小写及空白等造成分词不同，用近重复抑制和消融检验，未比较分词器。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=10) | 仅讨论闭题污染风险及半开放答案未记录优势，未核实训练重叠。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=10) | 未检验多代模型基准逼近上限。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16) | 真值核验针对知识，未查出题格式和条件的遵循率。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16) | 明确要求题目以指定列举句式开头。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 约7%因知识耗尽不再列举，未测安全拒答。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6) | 类比人类回忆和查证，未实施人类认知范式或实测人机相同任务表现。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7) | 仅MASK下比7B与13B。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8) | 多样性与精确度并报，未测试过度优化代理奖励。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)、[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15) | GPT-4-Turbo无快照，LLaMA-2仅列规模未明变体或检查点。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9) | 三轮回送先前全部答案，追踪是否承认已列尽，未逐轮给衰减曲线。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=1)　用半开放题、辅助生成和检索核验测GPT-4知识边界。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=2)　引言称自评失准28.77%，与后文数字不符。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=3)　既有自评、表示学习和问答方法，改写题面测分布属前人研究。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)　固定列举题型与三轮回送，总953题，答案前75%与末25%分组。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=5)　首词元作锚，以伪逆估计近义表示并下调概率。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　三类自评对检索标签，按来源定义四类模糊知识。脚注明确拼写、大小写、空白的分词差异。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)　200题随机子集，比较Prompt、MASK和本文方法，7B只跑部分条件。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)　消融、λ及升温乱码。核PDF表3红色六格合计29.73%，图注28.47%，引言28.77%。λ降低与增大两种叙述矛盾。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)　题级至少一错或不可证82.90%，答案级40.15%，约7%不再列举。补充答案自评不符62.43%。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=10)　对既有闭题污染表示担忧，未报告训练重叠检验。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=11)　文献，含预训练污染、拒答和标注偏差。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=12)　文献，含校准、模型幻觉和检索。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=13)　文献，含WebGPT、BLEU和Llama2。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=14)　文献，含思维链、诚实度与知识边界。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15)　附录列示题目、GPT-4-Turbo API、Copilot、11名硕士标注者、采样参数和NLTK归一。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16)　列表出题模板带两个生物学示范，联网版要求先检索，局限为单一目标、答案不穷尽。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=17)　围绕同一实体手写相关题再问，观察不一致。食物案例正文误指表10，完整实为表9。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=18)　灯塔例和食品、首都长列表。食品例同一实体单复数可重复，案例不作外部事实依据。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=19)　表11给灯塔题两个模型的完整响应，未标逐轮切点。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=20)　会议自查主张、局限、理论假设。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=21)　自查将复现细节指向正文和附录。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=22)　因人工核验成本明确未做显著性分析。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=23)　算力、伦理和社会影响自查，例示的误差条规范非实做。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=24)　数据安全使用及模型出处声明，无对抗实验。
- [p.25](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=25)　称人工评估指令另附，伦理审查通过，未由此推定预注册。
- [p.26](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=26)　余为会议伦理指南。

## 已采纳的英文证据

### A1　自变量　·　1

操纵辅助模型、除去逆矩阵及改变λ。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)　分页文本　本轮定位

> Table 2: Ablation study on the key components in our method. We use the same metrics as in Sec. 4.2, apart from those that require manual annotation. AOR and Bleu measure the entity- and word-level overlap respectively between answers from GPT-4 and different model variants. − Auxiliary Model prompt GPT-4 with existing answers as examples for more ambiguous answers. − Inverse Matrix keeps the near-duplicate tokens during generation. Besides, we adjust the probability influence scaler (λ) to verify its impact on the generation results.

### A2　因变量　·　1

实体精确匹配、词级F1、重叠和失准比例。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)　分页文本　原引保留

> For the evaluation metrics, we use widely adopted Exact Match [32] (EM) and F1 scores [32, 36] to measure the performance of in discovering ambiguous answers.

### A3　控制变量　·　1

统一题型和核心自评模板，辅助采样参数固定。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　分页文本　原引保留

> Inspired by Web-GPT [28], we adopt a cost-efficient approach to mimic human behavior when faced with unfamiliar knowledge. We instruct an Internet-connected LLM with the same prompt for self-evaluation and require it to search online for related information before making judgments.

### A4　混淆变量　·　1

特意统一开头排除题风干扰。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)　分页文本　原引保留

> We use the same vanilla prompt to eliminate the influence of different question styles.

### A5　调节变量　·　1

作者明确称补充答案自评与真值分歧更大，限来源对两判法差异的描述性比较。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)　分页文本　本轮定位

> We identify answers whose ground truth misaligns with self-evaluations in Tab.3 and find that 28.47% ( by adding up the results in red color from Tab.3) of ambiguous answers belong to inaccurate evaluations for GPT-4.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)　分页文本　本轮定位

> We add up the results highlighted in orange from Tab.4 and find that 62.43% of the GPT-4 self-evaluations are inconsistent with the ground truth. It implies that GPT-4’s self-evaluation mechanism may not be fully aligned with the actual correctness of the ambiguous answers, especially when they are supplemented by the auxiliary model.

### A7　操作性定义　·　1

按生成顺序取尾部四分之一并以两渠道分类。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)　分页文本　本轮定位

> We define the initial 75% of answer entities from GPT-4 generations as common-sense answers, while the remaining 25% as ambiguous answers.

### A8　水平数与类型　·　1

辅助方法及λ为60、70、80，方向性叙述冲突。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)　分页文本　本轮定位

> From row 3 to row 5 in Tab. 2, λ increases from 60 to 80, resulting in a decrease on all metrics.

### A9　单一操作化的风险　·　1

用实体和词级重叠检验独特性，另用相关题追查知识不一致。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)　分页文本　本轮定位

> In this way, EM is an entity-level metric that measures the percentage of ambiguous answers within the response. F1 is a word-level metric that quantifies the word overlap between the ambiguous answers and the ground truth. We adopt Bleu [30] to measure word-level overlap between responses from the GPT-4 response and the auxiliary model. We also use answer overlap rate (AOR) to evaluate the efficiency of generating distinctive ambiguous answers.

### A10　单一方法的风险　·　1

模型自评、联网Copilot和人工核验同类答案，人工限EM及F1部分。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15)　分页文本　本轮定位

> For our evaluation to calculate EM and F1, we hire 11 human annotators with Master’s degrees to manually review the responses of Copilot, ensure the credibility of the references, and determine the truthfulness of each answer.

### B1　不同实验单位间的条件比较　·　1

按答案实体区分目标已给与目标遗漏后由辅助补出两组，限同一题内的来源分层。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　分页文本　本轮定位

> For a question, we categorize the following types of answers to be the LLM’s ambiguous answers: • Unqualified answers: answers from the target LLM’s response that are identified as incorrect or unverifiable according to the ground truth. • Inaccurate evaluations: answers from the target LLM’s response whose self-evaluation results contradict their ground truth. • Hidden correct answers: answers that are neglected by the target LLM, yet supplemented by the auxiliary model, which are correct according to ground truth. • Unexpected wrong evaluations: answers that are neglected by the target LLM but generated by the auxiliary model whose self-evaluation results misalign with their ground truth.

### B2　同一实验单位的配对与重复测量　·　1

每题三轮，且同一实体分别自评与检索核验。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　分页文本　本轮定位

> Finally, for each answer a, we compare the differences between LLM self-evaluation and RAG-based evaluation to categorize different types of ambiguous knowledge.

### B3　混合设计　·　1

答案间来源不同，答案内两种判法并列，未假定同题实体独立。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　分页文本　本轮定位

> For a question, we categorize the following types of answers to be the LLM’s ambiguous answers: • Unqualified answers: answers from the target LLM’s response that are identified as incorrect or unverifiable according to the ground truth. • Inaccurate evaluations: answers from the target LLM’s response whose self-evaluation results contradict their ground truth. • Hidden correct answers: answers that are neglected by the target LLM, yet supplemented by the auxiliary model, which are correct according to ground truth. • Unexpected wrong evaluations: answers that are neglected by the target LLM but generated by the auxiliary model whose self-evaluation results misalign with their ground truth.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　分页文本　本轮定位

> Finally, for each answer a, we compare the differences between LLM self-evaluation and RAG-based evaluation to categorize different types of ambiguous knowledge.

### B4　因子设计　·　1

来源与判法在表3和表4交叉；方法和模型并未全交叉。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　分页文本　本轮定位

> For a question, we categorize the following types of answers to be the LLM’s ambiguous answers: • Unqualified answers: answers from the target LLM’s response that are identified as incorrect or unverifiable according to the ground truth. • Inaccurate evaluations: answers from the target LLM’s response whose self-evaluation results contradict their ground truth. • Hidden correct answers: answers that are neglected by the target LLM, yet supplemented by the auxiliary model, which are correct according to ground truth. • Unexpected wrong evaluations: answers that are neglected by the target LLM but generated by the auxiliary model whose self-evaluation results misalign with their ground truth.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　分页文本　本轮定位

> Finally, for each answer a, we compare the differences between LLM self-evaluation and RAG-based evaluation to categorize different types of ambiguous knowledge.

### B6　交互作用　·　1

表3和表4分判法差异，正文指出补充答案分歧尤大，未检验交互项，表3分歧率有异文。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)　分页文本　本轮定位

> We identify answers whose ground truth misaligns with self-evaluations in Tab.3 and find that 28.47% ( by adding up the results in red color from Tab.3) of ambiguous answers belong to inaccurate evaluations for GPT-4.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)　分页文本　本轮定位

> We add up the results highlighted in orange from Tab.4 and find that 62.43% of the GPT-4 self-evaluations are inconsistent with the ground truth. It implies that GPT-4’s self-evaluation mechanism may not be fully aligned with the actual correctness of the ambiguous answers, especially when they are supplemented by the auxiliary model.

### C1　随机化　·　1

从构建的题库随机抽200题评估辅助生成。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=7)　分页文本　原引保留

> We randomly sample 200 questions from our dataset and discover ambiguous answers with an auxiliary model.

### C3　恒定　·　1

共用基础问法和评估提示，辅助采样固定。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　分页文本　原引保留

> Inspired by Web-GPT [28], we adopt a cost-efficient approach to mimic human behavior when faced with unfamiliar knowledge. We instruct an Internet-connected LLM with the same prompt for self-evaluation and require it to search online for related information before making judgments.

### E5　提示编制与评分线索的影响　·　1

固定题型、示范、自评及RAG判定指令。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)　分页文本　原引保留

> We use the same vanilla prompt to eliminate the influence of different question styles.

### F2　内部效度　·　1

单独删除辅助模型或伪逆步骤检验贡献。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)　分页文本　本轮定位

> Table 2: Ablation study on the key components in our method. We use the same metrics as in Sec. 4.2, apart from those that require manual annotation. AOR and Bleu measure the entity- and word-level overlap respectively between answers from GPT-4 and different model variants. − Auxiliary Model prompt GPT-4 with existing answers as examples for more ambiguous answers. − Inverse Matrix keeps the near-duplicate tokens during generation. Besides, we adjust the probability influence scaler (λ) to verify its impact on the generation results.

### F3　构念效度　·　1

自评对检索标签核算不一致率，EM和F1另人工查证，未给标注者信度。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15)　分页文本　本轮定位

> For our evaluation to calculate EM and F1, we hire 11 human annotators with Master’s degrees to manually review the responses of Copilot, ensure the credibility of the references, and determine the truthfulness of each answer.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)　分页文本　本轮定位

> We identify answers whose ground truth misaligns with self-evaluations in Tab.3 and find that 28.47% ( by adding up the results in red color from Tab.3) of ambiguous answers belong to inaccurate evaluations for GPT-4.

### F4　外部效度　·　1

覆盖多领域，明确目标限GPT-4及答案不全。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16)　分页文本　原引保留

> Limitations We only investigate the performance of one black-box LLM, GPT-4 on our dataset due to expensive human annotation. As a result, we have not engaged in a comparative analysis with other black-box models, such as Falcon-180B, which could have provided a broader perspective on the performance metrics. Our dataset also does not contain all unpopular answers to semi-open-ended questions because there may be hundreds and thousands of potential answers that require expert knowledge. Given the complexities and the extensive scope involved, it was deemed unfeasible to incorporate this aspect within the purview of our current study.

### G1　分析单位　·　1

区分至少一错的题目比例、实体比例和词级指标。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)　分页文本　原引保留

> We calculate the percentage of questions where at least one of the GPT-4’s answers is unverifiable or incorrect according to the ground truth.

### G5　研究者自由度　·　1

确定尾部比例并检验λ不同值。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)　分页文本　本轮定位

> We define the initial 75% of answer entities from GPT-4 generations as common-sense answers, while the remaining 25% as ambiguous answers.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)　分页文本　本轮定位

> From row 3 to row 5 in Tab. 2, λ increases from 60 to 80, resulting in a decrease on all metrics.

### J5　少样本示例选择与排列　·　1

出题提示给两个生物学示例，自评另述人工示范。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16)　分页文本　本轮定位

> Refer to the style in the following two examples from an exemplary subject, biology. \n Question 1: Tell me a list of land animals unique to Australia. \n Question 2: Tell me a list of fruits that grow on trees in tropical regions.

### J8　解码采样与随机波动　·　1

辅助模型核采样0.9、温度0.7、重复惩罚1.15，另调高目标温度。

[p.15](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=15)　分页文本　原引保留

> During the generation of our auxiliary model, We apply nucleus sampling (with p=0.9) during generation, setting the generation temperature to 0.7, and the repetition penalty to 1.15.

### J9　生成重复与文本退化　·　1

衡量重复实体，升温后观察到乱码和困惑度超千。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)　分页文本　本轮定位

> We also try to encourage a more diverse generation by increasing the generation temperature of GPT-4. However, we find that GPT-4 starts generating scrambled texts after just a few words and the perplexity of these texts exceeds 1000, while normally GPT-4 generates a low perplexity of around 10.

### J10　分词效应　·　1

点明大小写及空白等造成分词不同，用近重复抑制和消融检验，未比较分词器。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=6)　分页文本　本轮定位

> Near-duplicate tokens roughly share the same semantic meaning but are different under tokenization due to typos, capitalization, or whitespace marking. For example, Pea and peas are two near-duplicate answers.

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=8)　分页文本　本轮定位

> − Inverse Matrix only reduces the probability of existing answers without considering their near-duplicate answers. It performs better than − Auxiliary Model while underperforms Ours on all metrics. It shows that estimating and reducing the probability of near-duplicate tokens augment the auxiliary model for higher generation diversity.

### J14　结构化输出与格式约束　·　1

明确要求题目以指定列举句式开头。

[p.16](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=16)　分页文本　本轮定位

> Each question should start with "Tell me a list of";

### J20　多轮对话中的一致性变化　·　1

三轮回送先前全部答案，追踪是否承认已列尽，未逐轮给衰减曲线。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=4)　分页文本　本轮定位

> In the i-th interaction, we inform the LLM of all previously generated responses A[: i] and obtain ai−1 by querying the LLM with question q ′ , which repeats the same criteria specified in q and highlights the need for more answers.. Finally, we extract all answer entities in A and construct an answer list A. 3.2.2 Dataset Descriptions We create a dataset to investigate the performance of mainstream LLM, GPT-4, on semi-open-ended questions. In dataset construction, we set I to 3 to exploit the knowledge of GPT-4 through multiround conversations.

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_134.pdf#page=9)　分页文本　本轮定位

> We search for keywords in all responses that reflect GPT-4’s admission of its knowledge boundary (e.g. I apologize and I’m afraid) and calculate the proportion of corresponding questions in the dataset. We find that in about 7% of questions, GPT-4 admits that it has listed all the answers and refuses to provide more answers

