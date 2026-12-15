# 165　Can LLMs Really Learn to Translate a Low-Resource Language from One Grammar Book?

[逐篇索引](../逐篇索引.md)　·　[组件索引](../组件提取索引.md)　·　[原论文](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf)　·　[原文 TXT](../../../../../literature/selected_no_model_adjustment/texts/article_165.txt)　·　[历史编码 MD](../../../../../coding/results/article_165_coding.md)

**24 个物理页，31 项有证据，34 项证据不足。** 本轮新增 7 项，撤回 1 项。

## 操作与证据边界

- 从语法书拆出平行例与解释，和词表、逐词检索、Grambank类型学及微调比较，在英与三种低资源语双向测评
- 首行计chrF++，模型无法容纳的条件不跑；改词序判断，另预测行间注释，多指标及七译例定性复核
- 分别用提示词型覆盖及长度作单变量回归，扩至高资源语探测试集上界，零样例评估已公开题的记忆风险

**与旧记录对照**　旧MD未充分利用附录。译例人工定性分析、统一提示和首行失败、图示饱和、快照、分方向效果均有实证。表5的TÜCL-MORPH为48.6，超过文中称领先的46.1，回归置信区间不等于处理差区间。语种和数据来源共同改变，不能把跨语种差归因于单个原因。

## 全部判定

1 代表至少一处实际采用。0 代表本地材料未给出充分依据。下表页码是重点核对位置，逐页笔记和英文证据列在表后。

| 组件 | 原值 | 现值 | 变化 | 重点页 | 依据或排除理由 |
|---|---:|---:|---|---|---|
| [A1 自变量](../逐组件提取/A1.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6) | 拆整书、平行例与仅解释 |
| [A2 因变量](../逐组件提取/A2.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9) | 首行译文chrF++、语法准确率和形素等多分数 |
| [A3 控制变量](../逐组件提取/A3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 同平行子集跨训练或提示比较，统一首行和基本提示 |
| [A4 混淆变量](../逐组件提取/A4.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18) | 分离平行监督，检查词汇覆盖与总长度是否解释分数 |
| [A5 调节变量](../逐组件提取/A5.md) | 1 | **1** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8) | 解释或类型学相对平行例的收益随翻译方向反转 |
| [A6 中介变量](../逐组件提取/A6.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18) | 词汇覆盖为单预测项，未估计解释材料经覆盖的间接效应 |
| [A7 操作性定义](../逐组件提取/A7.md) | 1 | **1** | 更新引文 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 用三种扰乱判断语法，用材料拆分测知识来源 |
| [A8 水平数与类型](../逐组件提取/A8.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6) | 列相邻、随机交换与全打散，零示例和逐词五示例等 |
| [A9 单一操作化的风险](../逐组件提取/A9.md) | 1 | **1** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9) | 在翻译外用语法判断与注释预测验证语法利用 |
| [A10 单一方法的风险](../逐组件提取/A10.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22)、[p.23](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=23)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=24) | 模型翻英自动评价之外，作者按参考逐条复看七例词义和流畅度，无母语者量化评分 |
| [B1 不同实验单位间的条件比较](../逐组件提取/B1.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7) | Kalamang独立100例与FLORES另源句组直接比较提示差异；两种FLORES语不视作独立题组 |
| [B2 同一实验单位的配对与重复测量](../逐组件提取/B2.md) | 1 | **1** | 更新引文 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=24) | 同七原句在五种提示下均有译文 |
| [B3 混合设计](../逐组件提取/B3.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=24) | 不同题库句组之间比较，组内同题有多种提示，跨库与语种混杂 |
| [B4 因子设计](../逐组件提取/B4.md) | 1 | **1** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8) | 提示×方向×模型，语法另有提示×扰乱强度 |
| [B5 主效应](../逐组件提取/B5.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9) | 分格报分值和最大增幅，未报跨因素边际均值或主项 |
| [B6 交互作用](../逐组件提取/B6.md) | 1 | **1** | 更新引文 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8) | 同一回译增广译入kgv下降，反向加三分，方向差异仅描述 |
| [B7 区组设计](../逐组件提取/B7.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5) | 训练开发切分无区组内处理分派 |
| [B8 拉丁方](../逐组件提取/B8.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 乱词是材料操纵，无拉丁方条件排序 |
| [B9 准实验设计](../逐组件提取/B9.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7) | 两类低资源语比较无准实验识别安排 |
| [C1 随机化](../逐组件提取/C1.md) | 1 | **1** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4) | 随机交换两词构造干扰句 |
| [C2 平衡](../逐组件提取/C2.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)、[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4) | 合并原方向测试集与每题一真一扰未规定答案位置、角色或类别配额分派 |
| [C3 恒定](../逐组件提取/C3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 对照固定相同平行训练材料，统一零样例底文 |
| [C4 匹配](../逐组件提取/C4.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4) | 原句和打乱句保持词项集合与长度一致，限辨别材料 |
| [C5 纳入为变量](../逐组件提取/C5.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18) | 提示长度、覆盖率分别单独作为预测量检查替代解释，未见放入同一模型调整方法差异。 |
| [C6 盲法](../逐组件提取/C6.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22) | 作者直接点评已标条件译文，无隐去系统或提示身份 |
| [D1 重复试次与反馈下的表现变化](../逐组件提取/D1.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5) | 前作人类测试时学习仅批评，未跟踪本研究重复练习 |
| [D3 延滞与迁移效应](../逐组件提取/D3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 不同提示单列，无跨样本历史清除说明 |
| [D5 背景取值范围对判断的影响](../逐组件提取/D5.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18) | 高资源测试上界用于校验，无锚对目标判断效应 |
| [E1 位置与顺序偏差](../逐组件提取/E1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8) | 打乱的是句内语序，不是题序或选项顺序 |
| [E2 默认赞同](../逐组件提取/E2.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4) | 语法二选一未测一概同意倾向 |
| [E3 极端与中间反应倾向](../逐组件提取/E3.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9) | 以自动分数和准确率为主，无极端或中点风格 |
| [E4 任务目的线索对回答的影响](../逐组件提取/E4.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 要求猜译且首行作答，无防目的泄漏 |
| [E5 提示编制与评分线索的影响](../逐组件提取/E5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 统一零样例底文、移除答后解释减少评分干扰 |
| [E6 天花板与地板效应](../逐组件提取/E6.md) | 0 | **1** | 新增 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18)、[p.19](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=19) | 英语语法三条件99至100%，kgv零样例近机会，另估高资源上界 |
| [E7 共同方法偏差](../逐组件提取/E7.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22) | 定性复看未检验同源关系偏差 |
| [F1 统计结论效度](../逐组件提取/F1.md) | 1 | **1** | 更新引文 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18) | F检验、拟合区间、R方及Pearson相关，长度模型只三个点 |
| [F2 内部效度](../逐组件提取/F2.md) | 1 | **1** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9) | 拆书消融及平行对照，进一步检验覆盖替代解释 |
| [F3 构念效度](../逐组件提取/F3.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22) | 人工核97条注释对齐，并借高资源上界和译例检查测量边界 |
| [F4 外部效度](../逐组件提取/F4.md) | 1 | **1** | 更新引文 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22) | 三种目标语及多模型，长输入模型和小测试集受限 |
| [G1 分析单位](../逐组件提取/G1.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=10) | 按条件汇总测试句分数，每一提示设置为回归点 |
| [G2 随机效应](../逐组件提取/G2.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18) | 一元最小二乘无层级随机项 |
| [G3 材料作为随机效应](../逐组件提取/G3.md) | 0 | **0** | 保留 | [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=10)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18) | 按固定设定分数回归，无示例随机项或按测试句重抽推断 |
| [G4 统计功效](../逐组件提取/G4.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=21)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22) | 100例由可得和费用决定，无目标功效 |
| [G5 研究者自由度](../逐组件提取/G5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7) | 超过窗口的整书格不跑，首换行裁剪且曾失效 |
| [G6 预先设定与预注册](../逐组件提取/G6.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=21) | 提出预期且有开发集，无正式注册或探索性区隔 |
| [J1 模型作答与裁判评分的位置偏差](../逐组件提取/J1.md) | 0 | **0** | 保留 | [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4) | 原文与乱序文二选一未查候选位置偏差 |
| [J2 冗长偏差](../逐组件提取/J2.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5) | 按首行算分并非裁判对长答的偏好 |
| [J3 对用户立场的迎合](../逐组件提取/J3.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 强制作猜译未操纵用户立场 |
| [J4 自我偏好](../逐组件提取/J4.md) | 0 | **0** | 保留 | [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=2)、[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5) | 前作自评分歧为人类评价，本作无LLM同源裁判 |
| [J5 少样本示例选择与排列](../逐组件提取/J5.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 按最长公共子序列每词检索五例，给模板 |
| [J6 提示敏感性](../逐组件提取/J6.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=21) | 同一主问题下书例转注释三元组后词型覆盖和内容也变，未单独比较等义措辞或开发后冻结 |
| [J7 长上下文信息位置效应](../逐组件提取/J7.md) | 1 | **0** | 撤回 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=10)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22) | 超长设定不运行，草垛效应仅解释，未实际裁切上下文、移位或测深度 |
| [J8 解码采样与随机波动](../逐组件提取/J8.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=21) | LoRA参数与API版本不含解码配置或重复采样 |
| [J9 生成重复与文本退化](../逐组件提取/J9.md) | 1 | **1** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5) | 明确针对过生成只保留首行，未量化退化 |
| [J10 分词效应](../逐组件提取/J10.md) | 0 | **0** | 保留 | [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)、[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)、[p.21](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=21) | NLTK计词频长度回归，不涉及模型子词边界或跨脚本分词差 |
| [J11 测试集污染与数据泄漏](../逐组件提取/J11.md) | 0 | **1** | 新增 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22) | 公开题自2020可见，实际比较零样例表现评估是否靠既有记忆；注释另源测试，未直接验预训练重叠 |
| [J12 基准饱和](../逐组件提取/J12.md) | 0 | **0** | 保留 | [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)、[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18) | 校验自建任务上界未追踪公开基准代际饱和 |
| [J13 指令遵循](../逐组件提取/J13.md) | 0 | **1** | 新增 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 明确报告瓜拉尼转英语Llama常违反首行给译文的要求，未计率 |
| [J14 结构化输出与格式约束](../逐组件提取/J14.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 规定首行只写译文且实际按换行解析 |
| [J15 安全边界下的拒答与稳健性](../逐组件提取/J15.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20) | 禁止说不会译非安全拒答测量 |
| [J16 模型作为被试的范式定位](../逐组件提取/J16.md) | 0 | **0** | 保留 | [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)、[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=10) | 讨论中类比人类例题学习，无直接人类行为参照施测或复刻教育实验 |
| [J17 能力变化与指标阈值](../逐组件提取/J17.md) | 0 | **0** | 保留 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8) | 模型比较混合架构和调优，无规模曲线或阈值 |
| [J18 代理指标的过度优化](../逐组件提取/J18.md) | 0 | **0** | 保留 | [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)、[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8) | 平行监督与回译非优化裁判代理后看真实收益 |
| [J19 评估可复现性与版本依赖](../逐组件提取/J19.md) | 1 | **1** | 更新引文 | [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5) | Gemini-1.5-Flash-001精确标识 |
| [J20 多轮对话中的一致性变化](../逐组件提取/J20.md) | 0 | **0** | 保留 | [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20)、[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=24) | 单次提示各给译文，无跨轮状态跟踪 |

## 逐页笔记

- [p.1](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=1)　质疑一本语法书足以学翻译，分平行例与说明，并比较语言学任务。
- [p.2](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=2)　指出前作仅两组50个简单例、人工自评和指标忽略词序局限，提出合并集、自动计分与消融。
- [p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)　介绍行间注释三层，手工拆书。合并100例，用含词序的chrF++，扩到FLORES尼泊尔及瓜拉尼语。无熟练母语者正式评分。
- [p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)　类型学来自Grambank；三种打乱生成语法判断题，不保证破坏句都不合语法。另测行间注释。
- [p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　书中平行1239条，额外400，词表3813。IGT按句9比1分，另源97条核对。Gemini快照、Llama上下文限制及LoRA；只取首行。
- [p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)　表2词长用NLTK，长上下文导致若干格不跑；每词按最长公共子序列取5例，另逐词及多种监督基线。
- [p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)　表3多语言推广；Llama瓜拉尼转英语常未首行作答。一次回译使两个方向增益方向相反。
- [p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)　图1三类难度英语100、99、100，kgv零样例近猜，类型学加例表现较好。表4同平行数据微调NLLB。
- [p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)　表5多IGT指标，形素最高46.1低于监督模型48.6，与文字称超越全部监督不符。按方向分别单回归词型覆盖与提示长度。
- [p.10](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=10)　图2把各提示设定作为点。长文检索难度是推测；与人类例题学习差异仅讨论。
- [p.11](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=11)　伦理沿用社群同意假设，致谢及文献。
- [p.12](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=12)　文献含Leipzig注释、Llama3和Gemini。
- [p.13](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=13)　文献为形素注释、FLORES、RULER等。
- [p.14](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=14)　文献含LoRA、低资源翻译和发现学习等。
- [p.15](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=15)　文献含资源提取、多语言类型及标注规则。
- [p.16](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=16)　文献含chrF++、回译、Grambank与MTOB。
- [p.17](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=17)　文献含词典、语法书、思维链与语言适配。
- [p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18)　附录原书段落及17和18例。覆盖回归R²为0.84和0.87，长度回归残差自由度仅1。转四高资源语言观察测试集上界。
- [p.19](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=19)　表6英与kgv双向零样例BLEU全零；表7给类型学冠词代码实例。
- [p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20)　表8所有提示含共同零样例文本，要求首行仅给译文，展示同书例句不同组织。
- [p.21](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=21)　表9的OOV按测试词型与提示重叠定义，与模型词表无关。表10同训练料三模型零样例。提100例小样本。
- [p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22)　承认小幅分差、API成本、在线题自2020年公开，以零样例很差回应重叠风险，逐例分析前四条。
- [p.23](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=23)　续评第4到7例，区分时态、指代、词义和与参考译名的偏差。
- [p.24](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=24)　表11七条原文与参考及五种提示下Gemini输出并列。

## 已采纳的英文证据

### A1　自变量　·　1

拆整书、平行例与仅解释

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)　分页文本　本轮定位

> First, we manually filter the grammar books into parallel examples and word pairs, and explanatory, descriptive text, to disentangle the signal from translations and grammatical explanations (see Appendix A for a kgv book extract).

### A2　因变量　·　1

首行译文chrF++、语法准确率和形素等多分数

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　原引保留

> We evaluate translation automatically with C HR F++ (Popović, 2017). We favour C HR F++ over C HR F, used in Tanzer et al. (2024), since it takes into account word order as well as character n-gram overlap. We report scores for trimmed responses after the first newline character to distinguish translation quality from overgeneration and chat explanations (Aycock & Bawden, 2024) and use a forceful prompt (detailed in Appendix E) to ensure the translation is produced on the first line.

### A3　控制变量　·　1

同平行子集跨训练或提示比较，统一首行和基本提示

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　原引保留

> examples from Dictionaria2 (Visser, 2020) as the development set for fine-tuning. In total there are 3.3k eng⇌kgv parallel examples3 ; we focus on the 1.2k in PARAbook for fair comparison with B OOK settings. For testing, we use our combined 100 example test set for kgv, and F LORES devtest

### A4　混淆变量　·　1

分离平行监督，检查词汇覆盖与总长度是否解释分数

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)　分页文本　原引保留

> Our methods are guided by open questions over the use of grammar books for XLR translation. First, we manually filter the grammar books into parallel examples and word pairs, and explanatory, descriptive text, to disentangle the signal from translations and grammatical explanations (see Appendix A for a kgv book extract). This novel ablation is necessary to understand which specific aspects of grammar books are useful for XLR MT. We ask whether LLMs really learn effectively from the grammar explanations, or if most translation supervision stems only from the book’s parallel examples. We combine the directional test sets into a single 100 example test set to improve the generalisability of these results, and evaluate with C HR F++ (Popović, 2017) to take word order into

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)　分页文本　原引保留

> Type coverage and Token efficiency We investigate whether any added performance from grammatical explanations is statistically significant or can instead be attributed to greater test set type coverage in the prompt. We distinguish between types, meaning unique words in a vocabulary, and tokens, i.e. individual occurrences of types in a text. We fit univariate least squares regression models to C HR F++ scores with test set type coverage as the independent variable, for both directions, shown in Figure 2. All settings fall within the 95% confidence interval of the regression lines, and the models are significant in both directions (p &lt; 0.005, F-test)4 ; the Pearson correlations are also significant (p &lt; 0.005). Thus maximising target vocabulary coverage (via parallel sentences) in-context is the

### A5　调节变量　·　1

解释或类型学相对平行例的收益随翻译方向反转

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)　分页文本　原引保留

> books’ explanations and parallel sentences for translation. Our kgv results in Table 2 show that most or all performance improvements stem from the book’s parallel sentences, with quality plummeting when parallel data is removed. With Gemini into eng, B OOKp marginally outperforms B OOKall , and beats B OOK¬p by 7 C HR F++, while into kgv, B OOKp outperforms B OOK¬p by over 8 points, and B OOKall performs 3 points better than B OOKp . However, we show statistically in Section 5.1 that this small improvement is modelled directly by an increase in test set vocabulary coverage, rather IGT than from the grammatical explanations. Additionally, this gap closes with the PARAbook

### A7　操作性定义　·　1

用三种扰乱判断语法，用材料拆分测知识来源

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)　分页文本　本轮定位

> We ask the model to choose the original Kalamang test sentence against a modified example, with three successively easier settings: swapping two adjacent words (S WAPadj ), two random words (S WAPran ), and shuffling all words (S HUFFLE).

### A8　水平数与类型　·　1

列相邻、随机交换与全打散，零示例和逐词五示例等

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)　分页文本　原引保留

> and processed training set examples, PARAtrain . For IGT prediction, we use a baseline frequency-based classifier (T OP -C LASS), a fine-tuned RoBERTa token classifier (Ginn et al., 2023) (SMP-BASE); a hard-attention glossing model (T Ü CL-M ORPH) (Girrbach, 2023); and B Y T5- FT and G LOSSLM - FT

### A9　单一操作化的风险　·　1

在翻译外用语法判断与注释预测验证语法利用

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)　分页文本　原引保留

> To determine whether grammar is not useful for MT or LLMs cannot exploit grammatical explanations more broadly, we test two more relevant tasks: grammaticality judgment and IGT prediction.

### A10　单一方法的风险　·　1

模型翻英自动评价之外，作者按参考逐条复看七例词义和流畅度，无母语者量化评分

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　本轮定位

> We evaluate translation automatically with C HR F++ (Popović, 2017).

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22)　分页文本　本轮定位

> Table 11 shows 7 test set examples of Kalamang to English translation with various Gemini prompting settings.

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22)　分页文本　本轮定位

> Both B OOKall and B OOKp get the general meaning correct, but B OOKp is more accurate, correctly generating ‘two’ and ‘are’ over ‘is’, and more naturally predicting ‘the red one’. B OOKp is therefore marginally more grammatically correct and fluent, in relation to the reference target.

### B1　不同实验单位间的条件比较　·　1

Kalamang独立100例与FLORES另源句组直接比较提示差异；两种FLORES语不视作独立题组

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　本轮定位

> For testing, we use our combined 100 example test set for kgv, and F LORES devtest for npi and gug (1012 examples) (Guzmán et al., 2019), with few-shot examples from F LORES dev.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)　分页文本　本轮定位

> Few settings beat 0- SHOT and differences between Gemini settings (especially npi) are smaller than for kgv; perhaps the model’s prior competence (and a shorter npi grammar book) mean there is less to be gained.

### B2　同一实验单位的配对与重复测量　·　1

同七原句在五种提示下均有译文

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=24)　分页文本　本轮定位

> Table 11: Examples of source, target, and predicted outputs for 0- SHOT, 5*- SHOT, B OOK{all/p/¬p} settings, in kgv–eng translation with Gemini.

### B3　混合设计　·　1

不同题库句组之间比较，组内同题有多种提示，跨库与语种混杂

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　本轮定位

> For testing, we use our combined 100 example test set for kgv, and F LORES devtest for npi and gug (1012 examples) (Guzmán et al., 2019), with few-shot examples from F LORES dev.

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)　分页文本　本轮定位

> For npi and gug, we repeat the book settings as above.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)　分页文本　本轮定位

> Few settings beat 0- SHOT and differences between Gemini settings (especially npi) are smaller than for kgv; perhaps the model’s prior competence (and a shorter npi grammar book) mean there is less to be gained.

[p.24](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=24)　分页文本　本轮定位

> Table 11: Examples of source, target, and predicted outputs for 0- SHOT, 5*- SHOT, B OOK{all/p/¬p} settings, in kgv–eng translation with Gemini.

### B4　因子设计　·　1

提示×方向×模型，语法另有提示×扰乱强度

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)　分页文本　原引保留

> Table 2: Translation results for eng⇌kgv with Gemini, Llama-Instruct (L-I) and fine-tuned (L-ft), and prompt tokens counted with NLTK’s tokenizer (Bird et al., 2009). Highest B OOKpara scores are underlined, highest overall are bolded. Grey rows indicate settings with data other than the book’s parallel data; – indicates tests ruled out by context length. *W4W tests are not run with Gemini but are included for comparison. The subset of the book’s parallel sentences almost matches or outperforms the whole grammar book, while its grammatical explanations perform poorly.

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)　分页文本　原引保留

> show kgv translation is non-trivial. We also find that additional parallel data further improves translation quality, and note 5*- SHOT is generally competitive despite its short average prompt, achieving the best B OOKp score into kgv with Gemini. Thus for kgv translation, both LLMs on test mainly learn from the book’s parallel sentences, failing to exploit the grammatical explanations. We observe a similarly strong trend for npi and gug, seen low-resource languages with high-quality F LORES test sets, in Table 3. B OOKp settings largely match or outperform B OOKall for both models and languages (except Llama-I in gug–eng where the model often fails to output translations on the first line for B OOK settings). Few settings beat 0- SHOT and differences between Gemini settings (especially npi) are smaller than for kgv; perhaps the model’s prior competence (and a shorter npi grammar book) mean there is less to be gained. However, analysing B OOK settings in isolation shows that both B OOKall and B OOK¬p have a detrimental effect of up to 7 points below 0- SHOT, while B OOKp has a neutral or small positive impact in both npi and gug. Finally 5*- SHOT is again effective, especially for Llama-I into npi and gug, likely due to the greater vocabulary coverage of the example set. These results generalise our findings for kgv to seen low-resource languages: we find no evidence that LLMs can effectively exploit grammatical explanations for translation.

### B6　交互作用　·　1

同一回译增广译入kgv下降，反向加三分，方向差异仅描述

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)　分页文本　本轮定位

> A single BT iteration with PARAtrain has a negative impact into kgv, likely due to the poor quality of the initial model introducing excessive noise. However we see a boost of 3 C HR F++ into eng, we expect because of the strong English language modelling of NLLB.

### C1　随机化　·　1

随机交换两词构造干扰句

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)　分页文本　原引保留

> book, we introduce a discriminative grammar judgment experiment. We ask the model to choose the original Kalamang test sentence against a modified example, with three successively easier settings: swapping two adjacent words (S WAPadj ), two random words (S WAPran ), and shuffling all words (S HUFFLE). We acknowledge that while we cannot guarantee all corruptions are ungrammatical (since no author speaks Kalamang), we assume the uncorrupted examples are linguistically unmarked

### C3　恒定　·　1

对照固定相同平行训练材料，统一零样例底文

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　原引保留

> examples from Dictionaria2 (Visser, 2020) as the development set for fine-tuning. In total there are 3.3k eng⇌kgv parallel examples3 ; we focus on the 1.2k in PARAbook for fair comparison with B OOK settings. For testing, we use our combined 100 example test set for kgv, and F LORES devtest

### C4　匹配　·　1

原句和打乱句保持词项集合与长度一致，限辨别材料

[p.4](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=4)　分页文本　本轮定位

> We ask the model to choose the original Kalamang test sentence against a modified example, with three successively easier settings: swapping two adjacent words (S WAPadj ), two random words (S WAPran ), and shuffling all words (S HUFFLE).

### E5　提示编制与评分线索的影响　·　1

统一零样例底文、移除答后解释减少评分干扰

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20)　分页文本　本轮定位

> Table 8: Excerpts from various prompt settings for kgv–eng translation. All prompts also include the text from the 0- SHOT setting.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　本轮定位

> We report scores for trimmed responses after the first newline character to distinguish translation quality from overgeneration and chat explanations (Aycock & Bawden, 2024) and use a forceful prompt (detailed in Appendix E) to ensure the translation is produced on the first line.

### E6　天花板与地板效应　·　1

英语语法三条件99至100%，kgv零样例近机会，另估高资源上界

[p.8](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=8)　分页文本　本轮定位

> Figure 1: Grammaticality judgment accuracy in kgv; for reference in eng tests, Gemini scores 100%, 99%, and 100% respectively.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18)　分页文本　本轮定位

> To illustrate the weakness of the kgv test set, we generate eng-xxx test sets in: Dutch (nld), German (deu), French (fra), and Spanish (spa) using Google Translate5 , and test Gemini’s performance on these sets to find the upper bound.

### F1　统计结论效度　·　1

F检验、拟合区间、R方及Pearson相关，长度模型只三个点

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18)　分页文本　本轮定位

> For eng–kgv: F (1, 15) = 79.3, R2 = 0.84, p = 2.3 × 10−7 , and for kgv–eng: F (1, 15) = 98.1, R2 = 0.87, p = 5.7 × 10−8 . The Pearson correlations of these results are also significant, where for eng–kgv: r = 0.92, p = 1.1 × 10−7 , and for kgv–eng: r = 0.93, p = 2.8 × 10−8 .

### F2　内部效度　·　1

拆书消融及平行对照，进一步检验覆盖替代解释

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)　分页文本　原引保留

> Our methods are guided by open questions over the use of grammar books for XLR translation. First, we manually filter the grammar books into parallel examples and word pairs, and explanatory, descriptive text, to disentangle the signal from translations and grammatical explanations (see Appendix A for a kgv book extract). This novel ablation is necessary to understand which specific aspects of grammar books are useful for XLR MT. We ask whether LLMs really learn effectively from the grammar explanations, or if most translation supervision stems only from the book’s parallel examples. We combine the directional test sets into a single 100 example test set to improve the generalisability of these results, and evaluate with C HR F++ (Popović, 2017) to take word order into

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)　分页文本　原引保留

> Type coverage and Token efficiency We investigate whether any added performance from grammatical explanations is statistically significant or can instead be attributed to greater test set type coverage in the prompt. We distinguish between types, meaning unique words in a vocabulary, and tokens, i.e. individual occurrences of types in a text. We fit univariate least squares regression models to C HR F++ scores with test set type coverage as the independent variable, for both directions, shown in Figure 2. All settings fall within the 95% confidence interval of the regression lines, and the models are significant in both directions (p &lt; 0.005, F-test)4 ; the Pearson correlations are also significant (p &lt; 0.005). Thus maximising target vocabulary coverage (via parallel sentences) in-context is the

### F3　构念效度　·　1

人工核97条注释对齐，并借高资源上界和译例检查测量边界

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　原引保留

> (2023), we introduce a test set of 97 glossed examples (447 words) from a different source, Dictionaria, which were manually inspected for correct alignment.

### F4　外部效度　·　1

三种目标语及多模型，长输入模型和小测试集受限

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22)　分页文本　本轮定位

> We run selected short-context experiments with the open-weight Llama-3.1-8B model to improve the generalisation of our results, and we leave tests with other long-context models to future work.

### G1　分析单位　·　1

按条件汇总测试句分数，每一提示设置为回归点

[p.3](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=3)　分页文本　原引保留

> Our methods are guided by open questions over the use of grammar books for XLR translation. First, we manually filter the grammar books into parallel examples and word pairs, and explanatory, descriptive text, to disentangle the signal from translations and grammatical explanations (see Appendix A for a kgv book extract). This novel ablation is necessary to understand which specific aspects of grammar books are useful for XLR MT. We ask whether LLMs really learn effectively from the grammar explanations, or if most translation supervision stems only from the book’s parallel examples. We combine the directional test sets into a single 100 example test set to improve the generalisability of these results, and evaluate with C HR F++ (Popović, 2017) to take word order into

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)　分页文本　原引保留

> Type coverage and Token efficiency We investigate whether any added performance from grammatical explanations is statistically significant or can instead be attributed to greater test set type coverage in the prompt. We distinguish between types, meaning unique words in a vocabulary, and tokens, i.e. individual occurrences of types in a text. We fit univariate least squares regression models to C HR F++ scores with test set type coverage as the independent variable, for both directions, shown in Figure 2. All settings fall within the 95% confidence interval of the regression lines, and the models are significant in both directions (p &lt; 0.005, F-test)4 ; the Pearson correlations are also significant (p &lt; 0.005). Thus maximising target vocabulary coverage (via parallel sentences) in-context is the

### G5　研究者自由度　·　1

超过窗口的整书格不跑，首换行裁剪且曾失效

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)　分页文本　本轮定位

> Grey rows indicate settings with data other than the book’s parallel data; – indicates tests ruled out by context length.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　本轮定位

> We report scores for trimmed responses after the first newline character to distinguish translation quality from overgeneration and chat explanations (Aycock & Bawden, 2024) and use a forceful prompt (detailed in Appendix E) to ensure the translation is produced on the first line.

### J5　少样本示例选择与排列　·　1

按最长公共子序列每词检索五例，给模板

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)　分页文本　本轮定位

> 5 retrieved examples per word (5*- SHOT) based on longest common subsequences following Tanzer et al. (2024);

### J9　生成重复与文本退化　·　1

明确针对过生成只保留首行，未量化退化

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　原引保留

> We evaluate translation automatically with C HR F++ (Popović, 2017). We favour C HR F++ over C HR F, used in Tanzer et al. (2024), since it takes into account word order as well as character n-gram overlap. We report scores for trimmed responses after the first newline character to distinguish translation quality from overgeneration and chat explanations (Aycock & Bawden, 2024) and use a forceful prompt (detailed in Appendix E) to ensure the translation is produced on the first line.

### J11　测试集污染与数据泄漏　·　1

公开题自2020可见，实际比较零样例表现评估是否靠既有记忆；注释另源测试，未直接验预训练重叠

[p.22](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=22)　分页文本　本轮定位

> We also note that the test set examples have been available online from Dictionaria8 (Visser, 2020) and its related Github repository9 since November 2020. We argue this does not compromise our results, since we always compare performance with the book to 0- SHOT settings; whether or not the model has already seen the test set is less relevant if the 0- SHOT performance is extremely poor, as is the case for kgv.

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　本轮定位

> we introduce a test set of 97 glossed examples (447 words) from a different source, Dictionaria, which were manually inspected for correct alignment.

### J13　指令遵循　·　1

明确报告瓜拉尼转英语Llama常违反首行给译文的要求，未计率

[p.7](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=7)　分页文本　本轮定位

> B OOKp settings largely match or outperform B OOKall for both models and languages (except Llama-I in gug–eng where the model often fails to output translations on the first line for B OOK settings).

[p.20](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=20)　分页文本　本轮定位

> Your translation must be on the first line of your response, with no other text before the translation.

### J14　结构化输出与格式约束　·　1

规定首行只写译文且实际按换行解析

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　本轮定位

> We report scores for trimmed responses after the first newline character to distinguish translation quality from overgeneration and chat explanations (Aycock & Bawden, 2024) and use a forceful prompt (detailed in Appendix E) to ensure the translation is produced on the first line.

### J19　评估可复现性与版本依赖　·　1

Gemini-1.5-Flash-001精确标识

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　本轮定位

> In our experiments we use the API-only Gemini-1.5-Flash-001 (henceforth Gemini) (Gemini Team et al., 2024).


## 未采纳的线索及排除依据

### C5　纳入为变量　·　0

提示长度、覆盖率分别单独作为预测量检查替代解释，未见放入同一模型调整方法差异。

[p.9](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=9)　分页文本　本轮定位

> We investigate whether any added performance from grammatical explanations is statistically significant or can instead be attributed to greater test set type coverage in the prompt. We distinguish between types, meaning unique words in a vocabulary, and tokens, i.e. individual occurrences of types in a text. We fit univariate least squares regression models to C HR F++ scores with test set type coverage as the independent variable, for both directions, shown in Figure 2.

[p.18](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=18)　分页文本　本轮定位

> Finally, in modelling C HR F++ with prompt tokens as the independent variable for B OOK{all/p/¬p} , we find the resulting linear models are not significant according to the F-test. For eng–kgv, p = 0.997, F (1, 1) = 0.00, R2 = 0.00; and for kgv–eng, p = 0.78, F (1, 1) = 0.13, R2 = 0.11.

### J7　长上下文信息位置效应　·　0

超长设定不运行，草垛效应仅解释，未实际裁切上下文、移位或测深度

[p.5](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=5)　分页文本　本轮定位

> We also use the smaller, open-weight Llama-3.1-8B base and instruction-tuned models (Dubey et al., 2024), with a context of 128k tokens. This is insufficient for kgv and gug B OOKall , but fits B OOKpara and B OOKnon-para , plus the npi B OOKall .

[p.6](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=6)　分页文本　本轮定位

> Grey rows indicate settings with data other than the book’s parallel data; – indicates tests ruled out by context length.

[p.10](../../../../../literature/selected_no_model_adjustment/papers/article_165.pdf#page=10)　分页文本　本轮定位

> The needle-in-a-haystack problem could partially explain this: with increasing context, retrieval of relevant information (i.e. similar parallel examples) becomes harder (Hsieh et al., 2024), so while B OOKp is a subset of B OOKall , there is a greater ratio of relevant to irrelevant information in the prompt—assuming grammatical explanations cannot be effectively exploited for translation.

