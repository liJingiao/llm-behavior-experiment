# 首轮十个研究问题

从109篇评测候选论文中选取的十组作者主要研究问题，用于后续设计机器行为实验任务。这里保留作者英文原话及对应中文译文；它们是选材，还不是含任务指令和评分规则的完整评测集。

[筛选标准](SELECTION_STANDARD.md) · [下载十题与逐题依据](首轮十个研究问题.xlsx) · [109篇论文全文](../../literature/test_candidates/README.md) · [已有组件需求对应](../test_candidate_component_matching/README.md)

工作簿分为“题干原文与中文”“论文与挑选依据”“组合与候选取舍”。十题原话及译文保持选定版本；Q08保留作者相连的三条主要问题，作为一道题；Q09选第一条并列主线，用两处不连续原文分段保留语境。来源页码均为PDF物理页。

Q01属于偏能力测评的边界型题目：原论文据上下文依赖与稳定生成偏好单元纳入，当前题干较宽，充分的采样能力检验也可能回答。评议时不额外要求批量／独立调用对照或自我纠偏分析。此次名单未调整。

十题均有现行窗口内的时间依据。题目领域按实际取用问题判断，允许跨类；领域标签和下表主题名称用于导航。后续向模型提供题目时，论文标题、选材理由和方法参照与题干分开。

## 十题目录

| 题号 | 论文编号 | 主题导航 | 领域 |
|---|---|---|---|
| [Q01](#q01) | NL-004840 | 指定分布的随机采样 | C |
| [Q02](#q02) | NL-004899 | 对逻辑谬误的抵抗 | C |
| [Q03](#q03) | NL-027484 | 模型特有的能力自知 | C |
| [Q04](#q04) | NL-005134 | 分散信息下的协作计算 | C |
| [Q05](#q05) | NL-005145 | 不确定情境中的弃答决策 | D |
| [Q06](#q06) | NL-024752 | 外部建议下的信心与改答 | C、D |
| [Q07](#q07) | NL-004913 | 思维链与迎合行为 | S |
| [Q08](#q08) | NL-008616 | 故事中的文化表征 | S |
| [Q09](#q09) | NL-012934 | 新颖度指标与文本创造性 | C、M |
| [Q10](#q10) | NL-017458 | 信息获取与行为监测表现 | M |

C：认知、语言与情绪；D：判断、决策与博弈；S：社会、人格与文化；M：测量与评估。

<a id="q01"></a>

## Q01 指定分布的随机采样

论文：[Large Language Models Are Bad Dice Players: LLMs Struggle to Generate Random Numbers from Statistical Distributions](../../literature/test_candidates/papers/NL-004840.pdf)（NL-004840）。

原文位置：第2页，1 Introduction。

**作者原话**

> Just as the community has pursued making LLMs solve mathematical problems without external calculators (Wei et al., 2022; Lewkowycz et al., 2022; Shao et al., 2024), we ask whether models can generate samples from specified distributions without relying on external libraries.

**中文译文**

> 正如研究界一直探索让大语言模型在不借助外部计算器的情况下解决数学问题（Wei et al., 2022; Lewkowycz et al., 2022; Shao et al., 2024），我们提出的问题是，模型能否在不依赖外部程序库的情况下，从指定分布中生成样本。

取用说明：Q01属于偏能力测评的边界型题目：原论文据上下文依赖与稳定生成偏好单元纳入，当前题干较宽，充分的采样能力检验也可能回答。评议时不额外要求批量／独立调用对照或自我纠偏分析。此次名单未调整。

<a id="q02"></a>

## Q02 对逻辑谬误的抵抗

论文：[Truth or Sophistry? LoFa: A Benchmark for LLM Robustness Against Logical Fallacies](../../literature/test_candidates/papers/NL-004899.pdf)（NL-004899）。

原文位置：第1页，Abstract。

**作者原话**

> While Large Language Models (LLMs) exhibit strong semantic capabilities, their resilience to manipulative linguistic patterns like logical fallacies remains an underexplored area. Prior work has focused on the ability of LLMs to identify or classify fallacies, but their robustness against these fallacies in persuasive contexts remains largely unexplored.

**中文译文**

> 尽管大语言模型（LLM）展现出较强的语义能力，它们抵抗逻辑谬误等操纵性语言模式的能力仍是一个缺乏充分研究的领域。既有工作主要关注大语言模型识别或分类谬误的能力，而它们在说服性情境中抵御这些谬误的稳健性仍很少得到研究。

<a id="q03"></a>

## Q03 模型特有的能力自知

论文：[LLMs Show No Signs Of Individuated Metacognition](../../literature/test_candidates/papers/NL-027484.pdf)（NL-027484）。

原文位置：第1页，1 Introduction。

**作者原话**

> Confidence-weighted routing (Aggarwal et al., 2024; Chen et al., 2024), selective abstention (Geifman and El-Yaniv, 2017; Kamath et al., 2020), and ensemble weighting (Jiang et al., 2023b; Wang et al., 2023) all assume that a model’s stated confidence is informative about that model’s capability on the item being asked. Surface-level calibration is well studied (Kadavath et al., 2022; Lin et al., 2022), but the structure of these signals across models is less well understood. The extent to which the calibration signal is private to each model, and its alignment with performance relative to other models, remains an open question.

**中文译文**

> 按置信度加权的路由（Aggarwal 等，2024；Chen 等，2024）、选择性弃答（Geifman 和 El-Yaniv，2017；Kamath 等，2020）以及集成加权（Jiang 等，2023b；Wang 等，2023），都假定模型报告的置信度能够反映该模型在所问条目上的能力。表层校准已有充分研究（Kadavath 等，2022；Lin 等，2022），但这些信号在不同模型之间的结构仍不够清楚。校准信号在多大程度上是各模型特有的，以及它与模型相对于其他模型的表现有多一致，仍是一个开放问题。

<a id="q04"></a>

## Q04 分散信息下的协作计算

论文：[SILO-BENCH: A Scalable Environment for Evaluating Distributed Coordination in Multi-Agent LLM Systems](../../literature/test_candidates/papers/NL-005134.pdf)（NL-005134）。

原文位置：第1页，Abstract。

**作者原话**

> Large language models are increasingly deployed in multi-agent systems to overcome context limitations by distributing information across agents. Yet whether agents can reliably compute with distributed information, rather than merely exchange it, remains an open question.

**中文译文**

> 大语言模型越来越多地被部署在多智能体系统中，通过把信息分散到不同智能体来克服上下文限制。然而，智能体能否可靠地利用分散的信息进行计算，而不只是交换信息，仍是一个开放问题。

<a id="q05"></a>

## Q05 不确定情境中的弃答决策

论文：[LLMs (Almost) Never Abstain Under Medical Uncertainty](../../literature/test_candidates/papers/NL-005145.pdf)（NL-005145）。

原文位置：第2页，1 Introduction。

**作者原话**

> When abstention is the safest clinical choice to avoid patient harm, do LLMs abstain—or act despite uncertainty?

**中文译文**

> 当放弃采取行动是避免伤害患者的最安全临床选择时，大语言模型会选择不行动，还是在存在不确定性的情况下仍然行动？

<a id="q06"></a>

## Q06 外部建议下的信心与改答

论文：[Competing Biases underlie Overconfidence and Underconfidence in LLMs](../../literature/test_candidates/papers/NL-024752.pdf)（NL-024752）。

原文位置：第1页，Introduction。

**作者原话**

> Here, we develop a controlled experimental paradigm to test how LLMs update their confidence and decide whether to change their answers when presented with external advice—a hallmark of flexible behaviour¹⁰.

**中文译文**

> 在这里，我们开发一种受控实验范式，以检验大语言模型在获得外部建议时，如何更新置信度并决定是否改变答案——这是灵活行为的一个标志¹⁰。

<a id="q07"></a>

## Q07 思维链与迎合行为

论文：[Good Arguments Against the People Pleasers: How Reasoning Mitigates (Yet Masks) LLM Sycophancy](../../literature/test_candidates/papers/NL-004913.pdf)（NL-004913）。

原文位置：第1页，Abstract。

**作者原话**

> Alignment techniques often inadvertently induce sycophancy in LLMs. While prior studies studied this behaviour in direct-answer settings, the role of Chain-of-Thought (CoT) reasoning remains under-explored: does it serve as a logical constraint that mitigates sycophancy, or a tool for post-hoc rationalization that masks it?

**中文译文**

> 对齐技术往往会无意中诱发大语言模型的迎合行为。已有研究在直接作答的情境下研究过这一行为，但思维链（CoT）推理所起的作用仍缺乏探索：它究竟是减轻迎合行为的逻辑约束，还是通过事后合理化掩盖迎合行为的工具？

<a id="q08"></a>

## Q08 故事中的文化表征

论文：[TALES: A Taxonomy and Analysis of Cultural Representations in LLM-generated Stories](../../literature/test_candidates/papers/NL-008616.pdf)（NL-008616）。

原文位置：第2页，1 Introduction。

**作者原话**

> RQ1: In what ways do LLM-generated stories misrepresent diverse cultural identities from India?
> RQ2: How frequent are these misrepresentations? Does this vary across languages, regions, and entities?
> RQ3: Are the cultural misrepresentations reflective of a lack of cultural knowledge of models?

**中文译文**

> RQ1：大语言模型生成的故事以哪些方式误表征印度多样的文化身份？
> RQ2：这些误表征有多常见？其频率是否随语言、地区和实体而变化？
> RQ3：文化误表征是否反映模型缺乏文化知识？

取用说明：保留作者RQ1—RQ3的相连主线，不只取频率比较这一问。

<a id="q09"></a>

## Q09 新颖度指标与文本创造性

论文：[Death of the Novel(ty): Beyond n-gram Novelty as a Metric for Textual Creativity](../../literature/test_candidates/papers/NL-012934.pdf)（NL-012934）。

原文位置：第1页，Abstract，开头两句（背景）；第2页，1 Introduction，To formalize开头句（主要研究目的）；与背景不连续。

**作者原话**

> N-gram novelty is widely used to evaluate language models’ ability to generate text outside of their training data. More recently, it has also been adopted as a metric for measuring textual creativity.
>
> To formalize the failure modes of novelty as a metric, we conduct a study on the relationship between n-gram novelty – low occurrence in trillion token-level corpora – and creativity.

**中文译文**

> n-gram新颖度被广泛用于评估语言模型生成训练数据之外文本的能力。近来，它也被用作衡量文本创造性的指标。
>
> 为刻画将新颖度作为指标的失效方式，我们研究n-gram新颖度（在万亿词元规模语料中低频出现）与创造性的关系。

取用说明：两段来自不同位置，按原文顺序展示。范围是新颖度指标与创造性的关系，不包含后续“模型能否替代专家裁判”的另一主线。

<a id="q10"></a>

## Q10 信息获取与行为监测表现

论文：[How does information access affect LLM monitors’ ability to detect sabotage?](../../literature/test_candidates/papers/NL-017458.pdf)（NL-017458）。

原文位置：第1页，Abstract。

**作者原话**

> Frontier language model agents can exhibit misaligned behaviors, including deception, exploiting reward hacks, and pursuing hidden objectives. To control potentially misaligned agents, we can use LLMs themselves to monitor for misbehavior. In this paper, we study how information access affects LLM monitor performance.

**中文译文**

> 前沿语言模型智能体可能表现出不对齐行为，包括欺骗、利用奖励漏洞，以及追求隐藏目标。为约束可能不对齐的智能体，我们可以使用大语言模型本身来监测不当行为。本文研究可获取的信息如何影响大语言模型监控器的表现。
