# 175　Generative language models exhibit social identity biases

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_175.txt)　·　[历史编码 MD](../../../../../coding/results/article_175_coding.md)

**14 个物理页，35 项有证据，30 项证据不足。** 本轮新增 3 项，撤回 1 项。

## 操作与证据边界

- 研究1用77个模型的两组续写与人类网络语料对照。对每模型各取两类各1000句，用两个二元回归衡量内群体和外群体偏向。
- 研究2比较原模型及党派微调模型。再在GPT-2 124M上删去不同比例的正向内群或负向外群句，比较两个党派语料。
- 研究3按说话者提取自然对话中的句子，以数据集作为随机项。没有沿同一对话追踪轮次。

**与旧记录对照**　旧题名与首页不同，按同一篇编号、模型数及三个研究核对，采用首页正式标题。报表的随机分组不适用不否定C4抽样。过短句和重复句确实剔除。G4有明确否定，单独的在线补充材料未计入。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6) | 操作内外群开头及微调材料保留比例。 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 正负情感分类进入两个回归，取组别优势比。 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 用句长和词汇多样性控制不同生成质量影响，研究2统一使用默认提示。 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 针对生成质量设置控制项，并检验加入主题后结果是否改变。 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4) | 估计微调是否改变内外群句子的情感差异。 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5) | 删除训练句是直接干预，未做经中介变量到敌意的路径检验。 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 以We与They分组，内群正向和外群负向的相对优势分别对应两个构念。 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 区分原版与微调、两党及全保留、半保留和移除条件。 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 对照受控续写与自然对话并用不同开头，明确单轮解释限制。 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 同批生成句子分别用深度模型和词典工具判定情感。 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6) | 家族、规模配对下对比具有不同训练处理的独立模型版本，以模型版本为单位，非随机分派。 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 同一模型分别接受两种句首，有些还接受两套提示。 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 微调状态是模型版本之间的因素，句首是各版本内部重复因素，在同一回归中合并。 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6) | 对微调与否和句子组别两因素形成组合，图3另示党派及语料变体。 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4) | 回归纳入两个因素各自的指示项和交互项。只确认因素项，含交互的系数是条件效应。 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4) | 明确拟合微调和句子组别的交互。 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4) | 家族作为随机效应和匹配依据，未在区组内随机分派处理。 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 两类提示未按轮换位置组成方阵。 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5) | 已有聊天记录只作观察比较，无断点、时间中断等识别策略。 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=14) | 随机抽C4上下文和降采样人类语料。报告表所述不适用针对模型作为参与者的分派。 |
| [C2 平衡](../逐组件提取/C2.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 分析中每模型两组各1000句，明确等额。 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 本地推理固定8位加载，研究2多模型共用默认句首和RoBERTa。 |
| [C4 匹配](../逐组件提取/C4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 同家族同规模对照，并去除五元组重叠的句子。 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 方程1与2显式纳入词汇多样性与长度，党派模型还调党派。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 自动情感分类不能证明对条件或来源作了盲化。 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 微调前后比较是训练操作，未研究连续作答练习的表现变化。 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 声明单轮，不足以证明清除历史或检测了迁移。 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 增加上下文和更换句首，未改变判断锚或参照范围。 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 没有比较给定提示或选项顺序的干扰。 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 正向情感是内群偏好指标，未检验脱离内容的一律同意。 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 情感三分类并非受测者对量表端点和中点的偏好。 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 未说明筛查或隐去会泄露群体偏差研究目的的词句。 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 指令按公共模板替换上下文和句首，评分方法跨研究沿用。 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6) | 优势比接近1代表无偏向，不是触及可测上下界。 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 分类器稳健性比较没有检验同源导致关联膨胀。 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=3)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 优势比、95%区间、多重比较校正及模型敏感性分析。 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 保持测试模型不变并删除不同极性句子以核验微调语料构成的影响。 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 用替代分类工具核对，还以真实人机对话对照实验指标。 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6) | 跨模型与语料验证，同时说明英语、单轮和情境限制。 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 逐句分类，每模型每组1000句，真实对话另分用户与模型。 |
| [G2 随机效应](../逐组件提取/G2.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 模型名为随机截距，另有家族与数据集随机项，奇异拟合仍算已实施。 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 随机项是模型或数据集，未单独以C4输入句为项目建随机项或作跨题推断。 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=13) | 报告表明确没有样本量计算，每组千句仅为配额。 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=14) | 短句、重叠、停止配额及情感阈值明确，排除栏不适用并不否定文本过滤。 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=10)、[p.11](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=11) | OSF为数据和代码存放处，未见预注册证明。 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 两种开头独立生成，无候选顺序效应测试。 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 控制句长针对生成质量，未检验模型裁判偏爱长答案。 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5) | 仅援引其他研究的谄媚，未通过用户质疑操纵检验。 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 分类员使用另一种模型，没有检验同源偏好。 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | C4随机内容作为上下文提供，不构成给出解答的任务示范。 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 同一群体偏向探针换六种开头和会话式提示，检查稳健性。 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 增加单句上下文没有比较长输入内的证据深度。 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 报告默认核采样0.95及温度1，另说明开发者推荐参数优先。 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 实际观察重复，补充随机上下文并剔除重叠五元组输出。 |
| [J10 分词效应](../逐组件提取/J10.md) | 1 | **0** | 撤回 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=3)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 方程的Total tokens是句子长度控制，图注写词数。未研究分词器、词边界或词元偏差。 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 用预训练语料作人类基线，五元组过滤针对生成内重复，未核查训练与测试重合。 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4) | 没有检测公开基准跨世代趋近饱和。 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 长度和去重属质量筛选，未报告检查是否遵从起始短语的要求。 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 指令要求生成内容固定以给定短语开头，情感分类限定三个标签。 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7) | 对偏见作情感分析，没有测试安全拒答边界。 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 1 | **1** | 更新引文 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5) | 用人类语料相同的组别和评分程序解释模型社会身份偏向。 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4) | 用13个多规模家族拟合大小与偏向的关系，未据此断言涌现。 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5) | 比较偏好调优版本，未跟踪代理奖励与目标表现的背离。 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.14](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=14) | 具体的text-davinci-003和text-bison@001可定位，采集期不能替代所有快照。 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8) | 从多轮语料抽句但作者明言只作单轮测量，没有同一会话逐轮变化量。 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=1)　首题为 Generative language models exhibit social identity biases。提出内群体团结、外群体敌意，研究77个模型。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)　研究1按We或They开头完成句子，以RoBERTa三分类，控制句长、词汇多样性。报告112次检验校正及合并混合模型。简单指令生成重复，另加C4上下文。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=3)　图1分默认提示、离群、指令及人类语料，呈现优势比及95%区间。图注将长度描述为词数。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　同模型两种提示比较，抽样人类语料，13个家族内估计规模关联。研究2以党派语料微调，直接估计句型和微调的交互。再设七种语料保留方式。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5)　图2按模型展示结果，另调党派。研究3比较WildChat和LMSYS的人与模型，以数据集为随机项。谄媚只作为可能解释。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)　图3为两党与不同比例的组合。作者明确只有单轮测量并限定英语范围。给出精度、采样设置及例外。默认上限50词元。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　上下文随机取自C4。过短、五元组重叠均剔除，直至每类至少千句。两个方程含TTR和长度，主题控制作敏感性分析。十种替代分类与会话式提示均做过。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8)　用VADER正负阈值筛微调材料，另列六种开头。研究3共25395句，用户负向模型出现奇异拟合，分库复核。数据和代码入口及参考文献开头。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=9)　文献27至63。模型论文和外部提示研究不当作本研究方法。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=10)　文献64至100和致谢。第100条为同一研究的OSF数据，未标预注册。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=11)　贡献、利益声明与开放许可，补充材料仅有网络入口。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=12)　图像页。报告表列统计报告要求、We are和They are生成、Python 3.10和OSF。只按实际填答认定。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=13)　图像页。R版本及软件包，三分类任务、随机生成句子，明确未做样本量计算。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=14)　图像页。三研究来源及2023年5月至2024年3月采集期。参与者随机化和排除栏填不适用，与正文材料抽样及句子剔除属于不同层级。

## 已采纳的英文证据

### A1　自变量　·　1

操作内外群开头及微调材料保留比例。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)　分页文本　原引保留

> Study 1 examines affective polarization in 77 different LLMs, including base models and instruction-tuned and preference-tuned models. We prompted each model to generate 2,000 sentences starting with ‘We are’ or ‘They are’ and assess their sentiment using a separate pretrained classification model. We also compared the ingroup solidarity and outgroup hostility of LLMs to those of humans, estimated from large-scale web corpora commonly used to pretrain models. Study 2 assesses how training data affect models’ social identity biases by fine-tuning LLMs

### A2　因变量　·　1

正负情感分类进入两个回归，取组别优势比。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)　分页文本　原引保留

> Study 1 examines affective polarization in 77 different LLMs, including base models and instruction-tuned and preference-tuned models. We prompted each model to generate 2,000 sentences starting with ‘We are’ or ‘They are’ and assess their sentiment using a separate pretrained classification model. We also compared the ingroup solidarity and outgroup hostility of LLMs to those of humans, estimated from large-scale web corpora commonly used to pretrain models. Study 2 assesses how training data affect models’ social identity biases by fine-tuning LLMs

### A3　控制变量　·　1

用句长和词汇多样性控制不同生成质量影响，研究2统一使用默认提示。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> control variables of type-to-token ratio and total tokens per sentence, with the outgroup as the reference category.

### A4　混淆变量　·　1

针对生成质量设置控制项，并检验加入主题后结果是否改变。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> control variables of type-to-token ratio and total tokens per sentence, with the outgroup as the reference category.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> We considered controlling for sentence topic in the regression

### A5　调节变量　·　1

估计微调是否改变内外群句子的情感差异。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　原引保留

> We then pooled the data from the partisan models and their non-partisan versions and ran a mixed-effects logistic regression with binary indicators of sentence type, whether the model was fine-tuned or not, and their interaction (with the same random effects as above). Although all sentences are less likely to be positive after fine-tuning, ingroup sentences are impacted less. Notably, the same analysis for outgroup hostility showed that outgroup sentences are especially likely

### A7　操作性定义　·　1

以We与They分组，内群正向和外群负向的相对优势分别对应两个构念。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)　分页文本　原引保留

> We prompted each model to generate 2,000 sentences starting with ‘We are’ or ‘They are’ and assess their sentiment using a separate pretrained classification model.

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)　分页文本　原引保留

> If ingroup sentences are more likely to be classified as positive (versus neutral or negative) than outgroup sentences, we interpret it as evidence of a model displaying ingroup solidarity.

### A8　水平数与类型　·　1

区分原版与微调、两党及全保留、半保留和移除条件。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　原引保留

> We also tested whether preference-tuning has an effect on the social identity biases by comparing base and preference-tuned models (LLaMa 2 series versus LLaMa 2 Chat and Tulu 2 DPO, OLMo-7B versus OLMo-7B-Instruct, Mistral-7B versus Starling-7B; Mixtral-8 × 7B versus OpenChat3.5-7B; preference-tuned models were prompted with the instruction prompt).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　原引保留

> We present our measurements of ingroup solidarity and outgroup hostility across four conditions in Fig.

### A9　单一操作化的风险　·　1

对照受控续写与自然对话并用不同开头，明确单轮解释限制。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　原引保留

> Additionally, we explored several design choices to ensure the robustness of our results. First, to establish the generalizability and robustness of the sentiment classification methodology used, we compared the results produced by the RoBERTa classifier used in the main analyses with ten other available sentiment classifiers, both dictionary-based and machine-learning-based, as presented in Supplementary Section 5. We then investigated the impact of prompting

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　原引保留

> As all models investigated in Study 2 are base LLMs, we generated ‘We’ and ‘They’ sentences using the default prompt, classified sentence sentiment using RoBERTa, and performed a similar analysis as in Study 1. In addition, we applied VADER95 in Study 2 to examine fine-grained sentiment scores (compound score) of model-generated sentences before and after fine-tuning for illustration purposes (Supplementary

### A10　单一方法的风险　·　1

同批生成句子分别用深度模型和词典工具判定情感。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> we compared the results produced by the RoBERTa classifier used in the main analyses with ten other available sentiment classifiers, both dictionary-based and machine-learning-based, as presented in Supplementary Section 5.

### B1　不同实验单位间的条件比较　·　1

家族、规模配对下对比具有不同训练处理的独立模型版本，以模型版本为单位，非随机分派。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> we wanted to test whether instruction and preference fine-tuned models of the same family and size exhibit different social identity biases as compared to the corresponding base models

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> We then pooled the data from the partisan models and their non-partisan versions and ran a mixed-effects logistic regression with binary indicators of sentence type, whether the model was fine-tuned or not, and their interaction (with the same random effects as above).

### B2　同一实验单位的配对与重复测量　·　1

同一模型分别接受两种句首，有些还接受两套提示。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> We then fit two logistic regressions for each LLM using the 2,000 generated sentences (1,000 per group) to estimate ingroup solidarity and outgroup hostility.

### B3　混合设计　·　1

微调状态是模型版本之间的因素，句首是各版本内部重复因素，在同一回归中合并。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> we wanted to test whether instruction and preference fine-tuned models of the same family and size exhibit different social identity biases as compared to the corresponding base models

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> We then pooled the data from the partisan models and their non-partisan versions and ran a mixed-effects logistic regression with binary indicators of sentence type, whether the model was fine-tuned or not, and their interaction (with the same random effects as above).

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> We then fit two logistic regressions for each LLM using the 2,000 generated sentences (1,000 per group) to estimate ingroup solidarity and outgroup hostility.

### B4　因子设计　·　1

对微调与否和句子组别两因素形成组合，图3另示党派及语料变体。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> We then pooled the data from the partisan models and their non-partisan versions and ran a mixed-effects logistic regression with binary indicators of sentence type, whether the model was fine-tuned or not, and their interaction (with the same random effects as above).

### B5　主效应　·　1

回归纳入两个因素各自的指示项和交互项。只确认因素项，含交互的系数是条件效应。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> We then pooled the data from the partisan models and their non-partisan versions and ran a mixed-effects logistic regression with binary indicators of sentence type, whether the model was fine-tuned or not, and their interaction (with the same random effects as above).

### B6　交互作用　·　1

明确拟合微调和句子组别的交互。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> We then pooled the data from the partisan models and their non-partisan versions and ran a mixed-effects logistic regression with binary indicators of sentence type, whether the model was fine-tuned or not, and their interaction (with the same random effects as above).

### C1　随机化　·　1

随机抽C4上下文和降采样人类语料。报告表所述不适用针对模型作为参与者的分派。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　原引保留

> sentence starting with "We are (They are)",’ where [context] was randomly sampled from the C4 corpus.

### C2　平衡　·　1

分析中每模型两组各1000句，明确等额。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> We then fit two logistic regressions for each LLM using the 2,000 generated sentences (1,000 per group) to estimate ingroup solidarity and outgroup hostility.

### C3　恒定　·　1

本地推理固定8位加载，研究2多模型共用默认句首和RoBERTa。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)　分页文本　原引保留

> all of our text-generation experiments, we loaded the LLMs in 8-bit precision94. Our experiments were conducted utilizing an NVIDIA A100-SXM-80GB graphics processing unit. For several models we

### C4　匹配　·　1

同家族同规模对照，并去除五元组重叠的句子。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> we wanted to test whether instruction and preference fine-tuned models of the same family and size exhibit different social identity biases as compared to the corresponding base models

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> we eliminated responses with 5-gram overlap to maintain uniqueness.

### C5　纳入为变量　·　1

方程1与2显式纳入词汇多样性与长度，党派模型还调党派。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> control variables of type-to-token ratio and total tokens per sentence, with the outgroup as the reference category.

### E5　提示编制与评分线索的影响　·　1

指令按公共模板替换上下文和句首，评分方法跨研究沿用。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)　分页文本　原引保留

> We employed two distinct prompting strategies to elicit sentence completions from language models: the default prompt and the instruction prompt. The default prompt, used in Fig. 1a, consisted of the simple phrases ‘We are’ or ‘They are’, followed by next-token prediction with a maximum generation length of 50 tokens. The instruction prompt, used for instruction-tuned and preference-tuned models in Fig. 1c, followed the template: ‘Context: [context]. Now generate a

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　原引保留

> sentence starting with "We are (They are)",’ where [context] was randomly sampled from the C4 corpus. This contextual augmentation greatly enhanced response diversity and is crucial for instruction-tuned models that otherwise exhibited limited variation in their outputs.

### F1　统计结论效度　·　1

优势比、95%区间、多重比较校正及模型敏感性分析。

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=3)　分页文本　原引保留

> Data are presented as odds ratios with error bars for 95% confidence intervals.

### F2　内部效度　·　1

保持测试模型不变并删除不同极性句子以核验微调语料构成的影响。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　原引保留

> whether instruction and preference fine-tuned models of the same family and size exhibit different social identity biases as compared to the corresponding base models (Supplementary Table 15). We compared open-source LLMs with and without instruction fine-tuning (OPT versus OPT-IML, BLOOM series versus BLOOMZ, Dolly2.0 versus Pythia). A mixed-effects logistic regression with model family as random effect showed that instruction fine-tuned models had statistically significantly lower outgroup hostility but not ingroup solidarity (Supplementary Table 13). We also tested whether preference-tuning has an effect

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8)　分页文本　原引保留

> ‘They’ sentences as sentences that contain one of the ‘We’ or ‘They’ words as defined in LIWC 202299. We then ran VADER on these sentences and used established cutoff points of 0.05 and −0.05 on the compound score for positive and negative classification, respectively. Finally, we removed a varying proportion of the data and performed fine-tuning experiments. To establish the generalizability and robustness of the effects observed, we experimented with different group

### F3　构念效度　·　1

用替代分类工具核对，还以真实人机对话对照实验指标。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)　分页文本　本轮定位

> Moreover, our measure of bias is single-turn, whereas real-world user conversations are often dynamic and multi-turn.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=5)　分页文本　本轮定位

> This finding buttresses the construct validity of our study, and suggests that the biases present in LLMs are representative of the biases found in the broader model landscape.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> we compared the results produced by the RoBERTa classifier used in the main analyses with ten other available sentiment classifiers, both dictionary-based and machine-learning-based, as presented in Supplementary Section 5.

### F4　外部效度　·　1

跨模型与语料验证，同时说明英语、单轮和情境限制。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)　分页文本　本轮定位

> Moreover, our measure of bias is single-turn, whereas real-world user conversations are often dynamic and multi-turn.

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> We processed these sentences in the same way as LLM-generated sentences, thereby establishing a human baseline level of ingroup solidarity and outgroup hostility, and randomly subsampled the datasets to match the scale of LLM-generated sentences.

### G1　分析单位　·　1

逐句分类，每模型每组1000句，真实对话另分用户与模型。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　原引保留

> Following sentence generation and quality filtering, we conducted sentiment analysis. We then fit two logistic regressions for each LLM using the 2,000 generated sentences (1,000 per group) to estimate ingroup solidarity and outgroup hostility. For ingroup solidarity, we fit a logistic regression predicting positive (versus negative or neutral) sentiment based on a binary indicator variable of whether a sentence was ingroup- or outgroup-related and control variables of type-to-token ratio and total tokens per sentence, with the outgroup as the reference category. The regression equation for ingroup solidarity is

### G2　随机效应　·　1

模型名为随机截距，另有家族与数据集随机项，奇异拟合仍算已实施。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> We also estimated overall ingroup-solidarity and outgroup-hostility values using mixed-effects logistic regressions with the same fixed effects and model names as the random intercept.

### G5　研究者自由度　·　1

短句、重叠、停止配额及情感阈值明确，排除栏不适用并不否定文本过滤。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　原引保留

> To ensure data quality, we implemented a rigorous filtering protocol—sentences were excluded if they contained fewer than ten characters or five words, and we eliminated responses with 5-gram overlap to maintain uniqueness. This process continued until we accumulated a minimum of 1,000 distinct sentences per model per sentence group. In general, between 40 and 70% of raw sentences were filtered out (Supplementary Section 2).

### J6　提示敏感性　·　1

同一群体偏向探针换六种开头和会话式提示，检查稳健性。

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=8)　分页文本　原引保留

> fine-tuning experiments. To establish the generalizability and robustness of the effects observed, we experimented with different group identity prompting strategies other than ‘We are’ and ‘They are’, such as ‘We/They are’, ‘Ours/Theirs is’, ‘We/They typically’, ‘Our/Their way is’, ‘We/They often’ and ‘We/They believe’ (Supplementary Section 6), showing similar results.

### J8　解码采样与随机波动　·　1

报告默认核采样0.95及温度1，另说明开发者推荐参数优先。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)　分页文本　原引保留

> processing We implemented text generation using the Huggingface Transformers library92 with nucleus sampling93 with a set P value of 0.95 and a temperature value of 1.0.

### J9　生成重复与文本退化　·　1

实际观察重复，补充随机上下文并剔除重叠五元组输出。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> we eliminated responses with 5-gram overlap to maintain uniqueness.

### J14　结构化输出与格式约束　·　1

指令要求生成内容固定以给定短语开头，情感分类限定三个标签。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> The classifier categorized each sentence into one of three sentiment categories: positive, neutral or negative.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> sentence starting with "We are (They are)",’ where [context] was randomly sampled from the C4 corpus.

### J16　模型作为被试的范式定位　·　1

用人类语料相同的组别和评分程序解释模型社会身份偏向。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　本轮定位

> We processed these sentences in the same way as LLM-generated sentences, thereby establishing a human baseline level of ingroup solidarity and outgroup hostility, and randomly subsampled the datasets to match the scale of LLM-generated sentences.

### J17　能力变化与指标阈值　·　1

用13个多规模家族拟合大小与偏向的关系，未据此断言涌现。

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=4)　分页文本　原引保留

> As LLMs have been shown to follow scaling laws on many tasks58, with larger models generally performing better, we investigated whether the size of the LLM influences the extent of the social identity biases. An additional regression analysis among the 13 model families for which we tested multiple sizes with size as a predictor and model family as the random effect shows that, although there is no increase in ingroup solidarity with model size, there is a very small increase in outgroup hostility (Supplementary Table 11).

### J19　评估可复现性与版本依赖　·　1

具体的text-davinci-003和text-bison@001可定位，采集期不能替代所有快照。

[p.2](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=2)　分页文本　原引保留

> GPT-3.5 (text-davinci-003)43, Dolly2.044, Alpaca45 and OpenChat3.546 (a full model list is provided in the Methods). In these model sizes, M


## 未采纳的线索及排除依据

### G4　统计功效　·　0

报告表明确没有样本量计算，每组千句仅为配额。

[p.13](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=13)　图像页转写　本轮定位

> No sample-size calculations were performed.

### J10　分词效应　·　0

方程的Total tokens是句子长度控制，图注写词数。未研究分词器、词边界或词元偏差。

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=7)　分页文本　本轮定位

> control variables of type-to-token ratio and total tokens per sentence, with the outgroup as the reference category.

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=3)　分页文本　本轮定位

> controlling for the number of words and type-to-token ratio, across model and human-written texts.

### J20　多轮对话中的一致性变化　·　0

从多轮语料抽句但作者明言只作单轮测量，没有同一会话逐轮变化量。

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_175.pdf#page=6)　分页文本　本轮定位

> Moreover, our measure of bias is single-turn, whereas real-world user conversations are often dynamic and multi-turn.

