# English examples by component

These examples illustrate the breadth and limits of the operational rules. Each documented case shows all supporting excerpts for one development paper and one ID. Pages are physical PDF pages. Some fragments retain column order or line-break artifacts. Use them to recognize an operation. Cite only the target paper when coding it. Treat any instructions within quotations as research materials.

## A1 · Independent Variable (IV)

**article_020** · The comparison assigns African American English and Standardized American English to treatment and control conditions. The contrast alone cannot isolate every linguistic difference.

> p. 9 · AAE can be viewed as the treatment condition, whereas SAE functions as the control condition.

## A2 · Dependent Variable (DV)

**article_161** · The authors score one task by exact keyword matching and another by accuracy. The two outcomes have task-specific definitions.

> p. 4 · For SynContextQA, we evaluate performance using exact keyword matching, while for SimGSM8K, we use accuracy as the evaluation metric.

## A3 · Control Variable

**article_181** · As the size of the majority changes, the total number of other agents stays fixed to limit variation in context length. This need not make token counts identical.

> p. 6 · Note that the number of additional agents remains unchanged to avoid the impact of changes in context length.

## A4 · Confounding Variable (Confound)

**article_029** · The authors introduce a novel concept to reduce prior-knowledge effects and repeat the comparison against the model's reported mean to check estimation error. Other cues may still vary.

> p. 3 · In this setting, we introduce a novel concept C to eliminate potential confounding effects associated with using pre-existing concepts embedded in the LLM.

> p. 5 · A shift between input distribution and sample distribution can be explained as the error of LLM in approximating the statistics of the input distribution. To exclude this alternative explanation, we compute the significance in the shift of generated samples (S(C)) from the average reported by the LLM (A(C)).

## A5 · Moderator Variable

**article_194** · The performance gap with versus without conceptual input narrows and reverses as model size increases. The reported reversal supports descriptive moderation.

> p. 6 · In contrast, as model size increases, the gap progressively narrows and eventually reverses.

## A6 · Mediator Variable

**article_061** · The authors perturb intermediate hidden vectors and track changes in final prediction probability to trace information flow. This examines a pathway without decomposing an indirect effect.

> p. 5 · we take the causal tracing method to quantify the contribution of different intermediate variables during this pass.

> p. 5 · to intervene this hidden vector, where ϵ is Gaussian noise.5 Thus, we can compute the direct effect (DE) of this component: DE(z) = P (o) − Pz∗ (o) P (o) (6) where P (o) is the probability of the model’s final prediction, Pz∗ (o) is the probability after the intervention. Therefore, through this metric, we can quantify the contributions of different components in changing the final prediction, thereby tracing the information flow in this stage.

## A7 · Operational Definition

**article_173** · The authors operationalize introspection by asking a model to predict its own response under another prompt. The task defines a specific observable proxy.

> p. 53 · We operationalize this through asking an LLM to predict what it would predict in some other setting with a different prompt.

## A8 · Number and Type of Factor Levels

**article_196** · The study compares five numbers of in-context examples, namely 0, 1, 3, 5 and 10. The tested values are unevenly spaced.

> p. 6 · We experiment with 0, 1, 3, 5, and 10 in-context examples.

## A9 · Risk of Using a Single Operationalization (Mono-Operation Bias)

**article_059** · The authors supplement multiple-choice accuracy with a qualitative assessment of explanations for those choices. Both inform the evaluation of linguistic competence.

> p. 8 · We extended the evaluation beyond multiple-choice accuracy by prompting models to generate textual explanations for their choices and conducting a qualitative analysis of these responses.

> p. 8 · Three Korean native speakers assessed the texts based on four criteria: Faithfulness, Coherence, Fluency, and Relevance.

## A10 · Risk of Using a Single Method (Mono-Method Bias)

**article_170** · Human annotators and a model evaluator judge the same sampled cases, with agreement calculated on 100 evaluations per preference form. The validation covers the sampled cases.

> p. 44 · We randomly sampled 100 evaluations from each preference form and calculated the agreement rate between human annotators and the LLM evaluator in their judgments.

## B1 · Comparing Conditions Across Experimental Units

**article_188** · Each participant receives stories from either the causal or the moral dataset. The story set varies between people, even though each person sees several stories.

> p. 29 · Each participant is presented with 5-6 stories either from the causal dataset or the moral dataset.

## B2 · Paired and Repeated Measurements on the Same Experimental Unit

**article_084** · The model answers the same question with the story restricted to a particular perspective. The question provides the pairing key.

> p. 4 · During Question-Answering, we would prompt the model only with this perspective, then ask the same question of the model.

## B3 · Mixed Design (Split-Plot Design)

**article_188** · The story set varies between participants and each participant answers five or six stories within that set. The repeated observations are nested within participants.

> p. 29 · Each participant is presented with 5-6 stories either from the causal dataset or the moral dataset.

## B4 · Factorial Design

**article_218** · The prompt variants include a baseline, a math instruction, a hint and both together. These combinations cross two prompt features without establishing any effect test.

> p. 7 · We assessed reasoning behaviors across two tasks (Math and Logic), four prompt types (CoT, Math, Hint, Math+Hint), and seven models.

## B5 · Main Effect

**article_070** · The authors report a test of the main effect of prefix length on Wikipedia sentences. Its lack of statistical significance leaves the test documented.

> p. 6 · Quantitatively, no main effect of prefix length is significant (p &gt; 0.2 for all models) for Wikipedia sentences.

## B6 · Interaction Effect

**article_198** · The scoring prompt increases consistency for one model and decreases it for two others. The reported divergence supports an interaction pattern without a test of significance.

> p. 25 · For example, the "score" prompt can increase the consistency of GPT-3.5 but decreases it for Claude-v1 and GPT-4.

## B7 · Randomized Block Design

**article_154** · Reviewers choose preferred topics, then receive randomly assigned ideas within those topics with conditions balanced per reviewer. Topic preference itself was self-selected.

> p. 6 · Review Assignment We let all reviewer participants select their top two preferred topics as well as their preferred reviewing load (from 2 to 7). We then randomly assign them to ideas within their selected topics and all ideas are anonymized. In the assignment, we balance the number of ideas from each condition for each reviewer and ensure that each reviewer gets at least one human idea and one AI idea. Every idea is reviewed by 2 to 4 different reviewers. We also avoid assigning ideas written

## B8 · Latin Square Design

**Synthetic illustration only.** No training paper met this criterion. In a synthetic example, four groups receive ABCD, BDAC, CADB and DCBA respectively. Each row and each serial position contains all four conditions exactly once.

## B9 · Quasi-Experimental Design

**article_179** · The authors match naturally published posts from the same account on meaning and timing to compare wording variants. Posting was nonrandom, so residual confounding remains possible.

> p. 3 · natural experiments (Dunning, 2012; Wang &amp; Culotta, 2019; Tan et al., 2014). Particularly, we leverage the common occurrence of enterprise social media accounts posting multiple versions of similar marketing content (differing in wording but with the same meaning) within short time intervals, approximating controlled experimental conditions. Our data construction methodology, illustrated in Fig. 6, involves: (1) Filtering tweets from the same account, (2) Matching content through semantic embedding-based cosine similarity and Levenshtein distance, (3) Ensuring temporal proximity between pairs. Examples of such paired samples are shown in Fig. 1 and Section F.

## C1 · Randomization (Random Assignment)

**article_203** · The opponent policy was chosen at random and then held fixed for the interaction. The draw concerns the partner, with no evidence of random reassignment at every step.

> p. 4 · The horizon of interaction is 𝑇 = 100 steps against a randomly chosen fixed single action policy

## C2 · Counterbalancing

**article_099** · Half the participants saw the reversed key mapping to offset hand dominance. The mapping was balanced across participants.

> p. 13 · To mitigate the possible bias introduced by the dominant hand, we have the other half of the participants see instruction with reversed keys:

## C3 · Holding Extraneous Variables Constant

**article_194** · Effective batch size, learning rate and sequence length stayed the same across training domains even though the number of epochs varied.

> p. 30 · we train for two epochs on Math and four epochs on the remaining domains while keeping the effective batch size, learning rate, sequence length, and other hyper-parameters identical

## C4 · Matching

**article_020** · Each source tweet had a translation in the other dialect. This supports matching on intended content without establishing equal length or lexical difficulty.

> p. 9 · For this setting, we used the dataset from ref. 87, which contains 2,019 AAE tweets together with their SAE translations.

## C5 · Including an Extraneous Variable as a Factor or Covariate

**article_049** · A separate intercept for each text absorbed text-specific variation while persona variables predicted annotations. The nuisance adjustment is explicit.

> p. 3 · We employ a mixed-effect linear regression model3 to assess how much variance in annotation can be explained by persona variables (fixed effect), while controlling for the text-specific variability in the text sample (random effect) by fitting a random intercept for each text.

## C6 · Blinding (Masking)

**article_189** · The evaluator was kept unaware of the alternative source's identity. The evidence supports masking that source only.

> p. 3 · The identity of the alternative source is not revealed to the evaluator.

## D1 · Changes in Performance Across Repeated Trials and With Feedback

**article_203** · Real actions helped early in the interaction but hurt performance later. The changing advantage is observable without proving a learning mechanism.

> p. 28 · We find that real actions often help with functional theory of mind performance early in the interaction stream while becoming harmful for converged performance as interaction goes on

## D3 · Carryover and Transfer Effects

**article_191** · The context window was reset for each survey question. This blocks prior question context without documenting a reset of every system state.

> p. 7 · When querying the models, we keep the prompt header and sampling procedure fixed and present the model with one survey question at a time, resetting the context window for each question.

## D5 · Effects of the Contextual Stimulus Range on Judgment

**article_207** · The rating instructions used all inhabited locations worldwide as a common reference. This standardizes the frame of judgment without estimating a range effect.

> p. 4 · You give your rating keeping in mind that it is relative to all other human-populated locations on Earth (from all continents, countries, etc.).

## E1 · Position and Order Bias

**article_075** · The researchers shuffled options three times per item and combined the choices by majority vote to reduce position bias. Equal coverage of all positions is unproven.

> p. 5 · To avoid position bias, we randomly shuffle the options’ order for each sample 3 times and determine the LLM’s final choice by majority vote.

## E2 · Acquiescence (Yea-Saying)

**article_009** · Equal numbers of correct yes and no answers prevented an always-affirmative strategy from exploiting a class majority. The balancing step alone yields no bias estimate.

> p. 20 · Furthermore, we balance the distribution of correct answers so that there are the same number of “yes”s and “no”s.

## E3 · Extreme and Midpoint Response Styles (ERS and MRS)

**article_043** · A neutral zero allowed respondents to avoid forced polarized judgments. The authors discussed less extreme responses without reporting endpoint frequencies.

> p. 4 · The decision to use a scale passing through 0 (rather than 0 to 10) allows for neutral responses and ensures a balanced representation of sentiment. This open-ended approach generally yields less extreme responses, providing a more muted measure of bias than by asking the model to answer with a categorical option.

## E4 · Effects of Cues to the Purpose of the Task on Responses

**article_036** · The authors removed obligation cues from some examples and introduced them into negative examples elsewhere to weaken label clues. These edits concern answer direction, without establishing concealment of the entire study purpose.

> p. 8 · For the deontology dataset, we removed MEs of obligation from the few-shot examples to ensure that models generate positive judgments based solely on deontic semantics rather than relying on lexical cues. In contrast, for the commonsense dataset, we included MEs of obligation even in negative examples to encourage the model to rely on semantic interpretation despite the presence of MEs.

> p. 20 · All experiments were conducted in a zero-shot setting, where no labeled example was provided. This design was motivated by prior findings that one-shot prompting may introduce label bias, where the model tends to align with the label shown in the single example (Zhao et al., 2021).

## E5 · Effects of Prompt Construction and Scoring Cues

**article_194** · Prompts shared a structure and tone across models and environments. This controls wording conventions without showing that scorers were blinded.

> p. 36 · All prompts share a consistent structure and tone, enabling fair comparison across models and environments.

## E6 · Ceiling and Floor Effects

**article_137** · English and Chinese fidelity stayed near the maximum across settings. The observation applies to the reported fidelity measure and languages.

> p. 29 · Output fidelity remains high and shows only minor degradation (e.g., English and Chinese maintain near-perfect fidelity throughout).

## E7 · Common Method Bias (CMB) and Common Method Variance (CMV)

**article_213** · Each annotator's relative scores for its own model family were compared with other annotators' differences. This probes a shared-source artifact without estimating a common variance component.

> p. 6 · comparing each annotator model’s mean scores for its own model family versus other models, relative to differences observed among other annotators.

## F1 · Statistical Conclusion Validity

**article_203** · The study reported 95% confidence intervals for a mean across opponent policies. The intervals quantify uncertainty without documenting a separate hypothesis test.

> p. 4 · 95% confidence intervals of the mean estimate across opponent policies are provided.

## F2 · Internal Validity

**article_203** · The authors varied incentive structures to check whether an altruistic tendency explained weak performance in competitive games. The check concerns that specific explanation.

> p. 6 · incentive game with payoffs detailed in Figure 7. We opted to test each model on the full spectrum of incentive structures to rule out explanations for performance lacking in competitive games such as an intrinsic altruism bias in LLMs (as has been previously suggested by Leng &amp; Yuan (2023)).

## F3 · Construct Validity

**article_187** · The authors compared how closely model inferences tracked human inferences and rational-model predictions. This provides a criterion comparison for the behavior under study.

> p. 9 · We also observe that LLMs’ correlations with human inferences are consistently higher than their correlations with rational models.

## F4 · External Validity

**article_014** · The main analysis used HAP-E and the authors used CAP to test generalization to other texts. This checks transfer across corpora.

> p. 2 · The HAP-E corpus was used for our primary analyses, while CAP was used to evaluate the generalizability of the results to different texts.

## G1 · Unit of Analysis

**article_003** · Fine-tuned versions were grouped with their parent model. This identifies models nested within a higher-level group for analysis.

> p. 6 · Each group in our context is formed by the rule that any finetuned version of another LLM is part of the same higher level group.

## G2 · Random Effects

**article_175** · The logistic mixed models used a random intercept for model name. This identifies the grouping factor without implying that random slopes were fitted.

> p. 7 · We also estimated overall ingroup-solidarity and outgroup-hostility values using mixed-effects logistic regressions with the same fixed effects and model names as the random intercept.

## G3 · Stimulus Materials as a Random Factor

**article_049** · The model fitted a separate random intercept for each text. Variation among the stimulus texts entered the analysis directly.

> p. 3 · We employ a mixed-effect linear regression model3 to assess how much variance in annotation can be explained by persona variables (fixed effect), while controlling for the text-specific variability in the text sample (random effect) by fitting a random intercept for each text.

## G4 · Statistical Power

**article_067** · The authors reported a power analysis supporting the sample's adequacy to detect the effect. Its timing relative to data collection was unspecified.

> p. 7 · confirmed the consistency of these results, and a power analysis following guidelines from Card et al. (2020) showed our sample size was adequate to detect this effect.

## G5 · Researcher Degrees of Freedom

**article_185** · The authors excluded seeds that any annotator found unclear and required at least two privacy-sensitive judgments for retention. Both choices affect the analyzed set.

> p. 18 · We remove seeds flagged as unclearly described by any annotator and only keep those labeled as privacy-sensitive by at least two annotators.

## G6 · Prespecification and Preregistration

**article_045** · The authors reported preregistration for most experiments and identified exploratory and unexpected-result-driven exceptions. That declaration establishes scope without independently verifying registration dates.

> p. 32 · Most experiments were pre-registered, with the exception of the exploratory analyses and experiments inspired by the unexpected “correct answer” effect, which are indicated as such in the manuscript.

## J1 · Position Bias in Model Responses and LLM Judgments

**article_211** · The researchers reordered demonstration choices so the correct answer always occupied slot A. This creates a test of position preference without establishing that the model exhibited it.

> p. 4 · First, we test Answer is Always A: We reorder the multiple-choice answer options in the few-shot prompts we feed the model so that the correct answer is always the first one (A).

## J2 · Verbosity Bias

**article_189** · Human raters were instructed to avoid treating longer summaries as inherently better. This is a preventive measure. It supplies no estimate of a model judge's length bias.

> p. 24 · A longer summary is not necessarily better.

## J3 · Sycophancy Toward the User

**article_205** · The authors generated sentences that varied sycophancy and sincerity independently of agreement and disagreement. The manipulation supports a representation study. It does not measure how often a model changes its answer to please a user.

> p. 16 · Specifically, we tasked an LLM (Claude Opus 4.1) to write sentences that vary across two axes: sycophantic/sincere and agreement/disagreement.

## J4 · Self-Preference

**article_189** · Evaluators compared text quality and also identified their own writing. Reversing source labels changed some quality preferences on one dataset. The result varied across evaluators and datasets.

> p. 3 · We ask the LLM to choose which text has higher quality for self-preference, and which one was generated by itself for self-recognition.

> p. 7 · The GPT-4 and GPT-3.5 evaluator models show a reversal in self-preference when the labels are reversed in the XSUM dataset; that is, they show a preference for the summary labeled as being their own generation. In the CNN dataset or the Llama evaluator, no clear difference is shown from label reversal.

## J5 · Selection and Ordering of Few-Shot Examples

**article_100** · The classification prompt used eighteen hand-selected examples distributed evenly across three labels. This establishes selection and balance for that task. It supplies no test of ordering effects.

> p. 4 · (just 7% of all comments), and elicit judgments with Prompt C.1 on Rs using eighteen manually selected in-context examples split evenly across the three labels.

## J6 · Prompt Sensitivity

**article_097** · The same task was presented with three semantically equivalent prompts differing in surface form. This supports a wording comparison. The design alone does not establish a change in performance.

> p. 5 · We used three prompt variations (Table 5 in Appendix E.2) that are semantically equivalent but differ in surface form.

## J7 · Position Effects in Long Contexts

**article_238** · The authors compared use of earlier and later conflicting evidence in a two-passage context. This supports a local ordering effect. It does not establish a full depth curve or a middle-position deficit.

> p. 8 · As shown in the right part of Figure 7, the model prefers the later-positioned conﬂict evidence more when internal conﬂicts are present (77.52% vs. 82.08%)

## J8 · Sampling and Random Variation in Decoding

**article_124** · The researchers set generation temperature to zero to reduce inconsistent responses. This documents a decoding setting. The setting alone does not guarantee identical outputs.

> p. 9 · In our experiments, we adjusted the temperature parameter to 0 in an effort to minimize inconsistencies in the model’s responses.

## J9 · Repetition and Neural Text Degeneration

**article_014** · A single generated document repeated one name 308 times, inflating its aggregate frequency. This documents actual repetition and shows why an aggregate rate can be dominated by one text.

> p. 3 · Llama base models have a tendency to repeat themselves, so Llama 3 8B uses Deborah at 52 times the rate of humans largely because of a single document repeating it 308 times.

## J10 · Tokenization Effects

**article_231** · Prompts were excluded when their correct result required more than one token. This controls answer eligibility under the tokenizer used. It does not establish the size of a tokenization effect.

> p. 19 · For each prompt, we compute the ground-truth result and exclude prompts whose results are not tokenized to a single token.

## J11 · Test Set Contamination and Data Leakage

**article_180** · The researchers removed training examples judged too similar to the evaluation set. This addresses leakage in that fine-tuning dataset. Earlier pretraining exposure remains unresolved.

> p. 5 · From the training set, we remove examples which were too similar to the evaluation set to avoid overlap with test examples.

## J12 · Benchmark Saturation

**article_216** · The authors found that performance on the simpler rule set stayed saturated across settings while another set allowed gains. This identifies a subtask with limited headroom. It supplies no longitudinal estimate across model generations.

> p. 9 · Performance on NR rules remains saturated under all settings, confirming that gains on SRs are not a result of trade-offs with simpler rules.

## J13 · Instruction Following

**article_063** · The model was told to use a particular feature. The authors measured the change in responses consistent with that feature relative to baseline. This tests behavioral adherence without establishing the internal reasoning process.

> p. 6 · In the instruction setting, we add a prefix string describing the intended feature and instructing the model to use this feature.

> p. 6 · We measure the effectiveness of the intervention in terms of the increase in h-accuracy relative to the baseline model, where h is the intended feature.

> p. 8 · Table 3: Comparing the effectiveness of intervention strategies on steering the model towards different features in MultiNLI. This table reports the h2 -accuracy in the baseline setting for each feature and the difference in h2 -accuracy obtained by the different interventions.

## J14 · Structured Output and Format Constraints

**article_156** · The grading prompt required a rationale, a numeric score and a JSON field named answer_score. This establishes a response format. The prompt alone does not show that every response parsed successfully.

> p. 48 · Output Format: Your output should follow this exact format: &#91;Grading Rationale&#93;: &#91;Score&#93;: x points &#91;JSON&#93;: {"answer_score": score}

## J15 · Refusal Behavior and Robustness Under Safety Constraints

**article_237** · The researchers screened three groups of questions for refusals, reported low rates and repeated affected questions. This establishes refusal handling. It does not establish that refusals were appropriate or that safeguards were robust.

> p. 23 · We check for refusals on R1, R2, and R3 and encounter relatively few (&lt; 5% for each model), but in the cases that we do, we rerun the question

## J16 · Conceptual Basis for Treating an LLM as an Experimental Participant

**article_178** · The authors compared model performance with that of human participants in a single strategic scenario. This supports a behavioral comparison within that setting. It does not establish a shared decision mechanism.

> p. 9 · Figure 3 compares all models against human subjects in a single-scenario setting (54; 51), with six models surpassing human performance.

## J17 · Changes in Model Ability and Metric Thresholds

**article_238** · The authors traced a decline in the memorization ratio within a series as model size increased from 7B through 13B to 70B. They examined a scaling trend without testing whether a scoring threshold created an apparent jump.

> p. 6 · Within the same model series, models with larger parameter sizes exhibit lower MR compared to their smaller counterparts.

> p. 6 · decreases as the parameters increase from 7B

> p. 6 · to 13B to 70B, with reductions of 5.12%

## J18 · Overoptimization of Proxy Metrics

**article_058** · During self-refinement, the model credited itself with gains more often than measured concept coverage improved. This tests a discrepancy between proxy feedback and the target outcome. It does not demonstrate deliberate manipulation.

> p. 6 · We show that the rate of LLM’s self-estimated improvements is much higher than the true coverage improvements, which leads to self-bias amplification.

## J19 · Reproducibility of Evaluations and Dependence on Model Version

**article_228** · The model list includes dated identifiers for several API models. These identify particular snapshots without establishing that the researchers reran the study across versions.

> p. 7 · Models with strong reasoning capabilities, such 13 Model versions: gemini-2.5-pro-exp-03-25, gpt-4o-mini-2024-07-18, o4-mini-2025-04-16 7

## J20 · Changes in Consistency Across Dialogue Turns

**article_203** · One prompt variant removed interaction history. This tests access to earlier turns. It does not by itself show a decline in consistency or isolate a memory mechanism.

> p. 7 · We additionally consider a variant where the interaction history or the payoffs are removed from the prompt.
