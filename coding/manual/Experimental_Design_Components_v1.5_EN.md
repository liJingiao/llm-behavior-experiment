# Experimental Design Principles: A Component-Based Coding Manual, v1.5

> **Basis** — This edition integrates the 69-component manual `实验组件_v1.4.md`, whose entries were checked against the original sources, with `machine_behavior_library_2026-11-22`, a methods library developed from 243 papers to address 381 gaps.
> **Date** — November 25, 2026. Version 1.5 expands and reorganizes the manual for machine-behavior experiments. Verification of v1.4 was completed on November 23, 2026.
> **Version** — v1.5 retains the psychology definitions, source citations, worked examples, checks, APA and machine-learning (ML) reporting requirements, binary scoring rules (1 = present, 0 = absent), and bibliography from v1.4. Review of the 243 development papers yielded **65 standalone components and four legacy IDs**. Fifty-nine components retain their original scope. Six retain their IDs with a revised scope (B1, B2, D1, D5, E4, E5). Three were merged into adjacent components (B10 → B2, C7 → C2, D4 → D3). One was removed as a standalone entry and its functions reassigned (D2 → J7/J9/J20/D3/C2/C5/G5). Each entry now provides guidance for machine-behavior experiments, cross-references to the K01–K10 methods library, and examples drawn from the development corpus where available.
> **Scope** — Sections A–G cover 45 general experimental-design components. Section J covers 20 components specific to large language models (LLMs) and machine behavior. The 65 standalone components are followed by an index of the four legacy IDs.
> **Intended use** — Use this manual to design human- and machine-behavior experiments and to code published research reports.

> **English edition · November 28, 2026.** The field labels and scoring rules follow the Chinese v1.5 manual. Translations of Chinese textbook quotations and titles are supplied for this edition. Source-verification labels and example classifications record the status reported in that manual. “APA reporting requirements” and “APA and ML reporting requirements” are its checklist headings. The terminology companion documents the English terms and distinguishes published names from descriptive labels introduced in v1.5. The `[Added in v2.0]` tags on J16–J20 retain the Chinese source’s academic-baseline lineage marker (entries introduced in the internal v2.0 baseline prior to the v1.5 component-manual numbering). [Bilingual terminology and source references](Terminology_and_Sources_v1.5.md)

## Coding rules

### Coding values
- **1 = Present** — The report clearly documents correct use of the component’s core procedure and meets the minimum requirement.
- **0 = Absent (missing or incorrect)** — The report omits the core procedure, or the reported procedure clearly violates the principle. Apply the NR rule below when the available text is too sparse to decide.
- **NA = Not applicable** — The component has no bearing on the study design.
- **NR = Cannot be determined from the report** — The available text provides insufficient information.

### Coding categories
- **Design** — Structural choices about variable definitions, study design, assignment, sampling, and units of analysis.
- **Control** — Procedures for controlling bias and improving validity, including randomization, counterbalancing, holding variables constant, matching, blinding, preregistration, and control of sampling.
- **Bias identification** — Identification and reporting of response biases, order effects, threats to validity, LLM-specific biases, and how investigators addressed them.

### Applying the binary scoring rule

Version 1.5 removes the intermediate score of `0.5`. The **minimum requirement** at the beginning of each component’s scoring criteria is the sole threshold for assigning **1 (present)** or **0 (absent)**.

1. **Assign 1** when the study documents the core procedure and its implementation contains no fundamental error.
2. **Assign 0** when the minimum requirement is unmet because the procedure was omitted, the report omits its core elements, or the procedure clearly violates the principle.
3. **Recommended reporting details** retain the fuller criteria from the previous version, including supplementary statistics, sensitivity analyses, and auxiliary tests. These details guide design and quality control. Omission of a recommended detail carries no scoring penalty.

**Distinguishing NR from 0.** Assign 0 when the available report establishes that the procedure was omitted or incorrect. Assign NR when the evidence is insufficient to decide whether the minimum requirement was met, for example when the Methods section is too brief or necessary supplementary material is unavailable. If an item repeatedly receives NR across a sample, record the reason in the coding log.

### Two dimensions of verification

Since v1.3, coders have recorded source verification and coverage in Chinese textbooks in two independent fields.

**Source verification** records whether the operational definition and the statements in the Sources field were checked against the cited works, claim by claim.

- **Checked against the original source** — The source was consulted directly. The entry gives a page number for a Chinese textbook or a version identifier for a paper, such as an arXiv version or journal volume, issue, and pages.
- **Partially verified** — Some sources were checked directly. Others were available only through secondary citations or were missing from the library. Identify the unverified part.
- **Unverified** — The original work was unavailable and the entry provisionally uses the conventional definition pending verification.

**Coverage in Chinese textbooks** records whether the term appears in the Chinese textbooks consulted.

- **Covered** — A textbook gives the corresponding term and definition at a citable page.
- **Indirect coverage only** — A textbook describes the same or a related mechanism using different terminology. Explain the correspondence in the Adjudication field.
- **No coverage** — The textbooks contain no corresponding material. The entry relies on English-language sources.
- **Not applicable** — Section J covers LLM-specific components for which there is no corresponding Chinese textbook entry.

The two fields are independent. For D5, for example, the Chinese textbooks provide no coverage, while the original English paper by Poulton (1973) was checked directly.

**Scope of the verification labels.** These fields apply to the **operational definition and the Sources field**. Each worked example carries its own designation: verified source, partially verified source, or illustrative example constructed for this manual. A component with a verified definition may therefore include a constructed example.

### Fields used in Section J

For J1–J20, the field **Corresponding principles in human experiments** explains the link to Sections A–G and replaces **Applicability to experiments with a single model** and **Adjudication**. Coverage in Chinese textbooks is coded as “not applicable” throughout. Section J already concerns single-model experiments, and these entries require no adjudication across Chinese and English textbooks.



***

## Textbook abbreviations and page references



| Short reference | Textbook | Relationship between printed and PDF page numbers |
| --- | ----------------------------------------- | -------------------------------- |
| Zhu | Zhu Ying (2016), *Experimental Psychology*, 4th ed., Peking University Press | Printed page = PDF page − 9 (checked against running headers). |
| Guo | Guo Xiuyan (2008), *Experimental Psychology*, 2nd ed., publisher unverified | PDF page numbers throughout. The reflowed electronic copy has a text layer but lacks printed page numbers and a copyright page. |
| Xin | Xin Ziqiang (2017), *Research Methods in Psychology*, 2nd ed., Beijing Normal University Press | Printed page = PDF page − 17 (checked against running headers). |
| Dai | Dai Haiqi and Zhang Feng (2018), *Psychological and Educational Measurement*, 4th ed., Jinan University Press | Printed page = PDF page − 7 (checked against footers). |
| Zhang | Zhang Houcan and Xu Jianping (2020), *Modern Statistics for Psychology and Education*, 5th ed., Beijing Normal University Press | Printed page = PDF page − 13 (checked against running headers). |

> **Terminology convention**
> The Chinese manual follows Zhu (4th ed.) for Chinese terminology and Shadish, Cook, and Campbell (SCC) and Maxwell, Delaney, and Kelley (MDK) for English terminology. Several Chinese textbook renderings of *construct validity* are treated as equivalent in this manual. The Adjudication field records discrepancies between sources.



***

## Index to the machine-behavior methods library (K01–K10)

> The ten chapters and 150 methods subsections in `machine_behavior_library_2026-11-22` address 381 gaps identified in the development corpus. Codes such as `KXX-YY` in the component entries identify a chapter and subsection.

| Chapter | Methods covered | Gaps addressed |
|---|---|---:|
| K01 | Statistical analysis: correlation, t tests, rank-based tests, ANOVA, bootstrapping, permutation tests, multiple-comparison corrections, mixed models, and statistical power | 114 |
| K02 | Annotation, adjudication, and reliability: Cohen’s and Fleiss’ kappa, Krippendorff’s alpha, intraclass correlation coefficients (ICCs), and internal consistency | 16 |
| K03 | Text and semantic evaluation: embedding similarity, BLEU, ROUGE, METEOR, BERTScore, reference-free metrics, and degeneration through repetition | 36 |
| K04 | Obtaining and conditioning probabilities and comparing distributions: candidate-token probabilities, top-k restrictions, perplexity, entropy, Kullback–Leibler divergence, Wasserstein distance, and PriDe calibration | 37 |
| K05 | Calibration, discrimination, and ranking: conditional calibration, ROC and precision–recall curves, area under a curve, Bradley–Terry models, and spectral ranking | 15 |
| K06 | Cognitive models, causal inference, and symbolic methods: structural causal models, counterfactuals, covariate adjustment, graph structure, and logical validity | 74 |
| K07 | Dynamic state, memory, and external execution: constrained decoding, session resets, conversation-history truncation, and locating information in long contexts | 15 |
| K08 | Measuring and intervening on model internals: integrated gradients, TracIn, activation patching, and weight–activation importance | 22 |
| K09 | Stimulus construction, graph structure, and representational geometry: random sampling and assignment, stimulus matching using integer programming, clustering, MDS, UMAP, PCA, and Procrustes analysis | 51 |
| K10 | Releasing encrypted materials for later decryption: preventing data leakage and enabling verification of publicly released materials | 1 |

## Master coding table (65 standalone components)

| ID | Component | Category | Coding question |
|---|---|---|---|
| A1 | Independent Variable (IV) | Design | Does the report identify the independent variable manipulated by the researcher and describe the manipulation, the number and values of its levels, how units were assigned to levels, and the manipulation check? |
| A2 | Dependent Variable (DV) | Design | Does the report specify the instrument or measure used for the dependent variable, its scoring and units, the evidence for reliability and validity, and how continuous measures were preprocessed and ceiling and floor effects addressed? |
| A3 | Control Variable | Design | Does the report list the extraneous variables that were actually held constant or otherwise controlled and describe the method used for each? |
| A4 | Confounding Variable (Confound) | Design | Does the report identify potential confounds and how they were controlled, and candidly describe threats to internal validity from residual confounding or revealed by sensitivity analyses? |
| A5 | Moderator Variable | Design | Does the report state how the moderator was measured or manipulated and what type of variable it is, and does it report the interaction test, any centering or standardization, and simple slopes at the moderator levels? |
| A6 | Mediator Variable | Design | Does the report give separate estimates and confidence intervals for the direct and indirect (mediated) effects, report the a and b path coefficients, and discuss the theoretical assumptions underlying the causal chain? |
| A7 | Operational Definition | Design | Does the report give a reproducible operational procedure for each construct, covering the manipulation of independent variables and measurement of dependent variables, beyond simply naming each construct? |
| A8 | Number and Type of Factor Levels | Design | Does the report give the number of levels for each independent variable, each level’s value or label, the type of levels (nominal, ordinal, or continuous), their spacing, and their range? |
| A9 | Risk of Using a Single Operationalization (Mono-Operation Bias) | Bias identification | Does the report describe multiple operationalizations or measures of key constructs and, where only one operation was used, discuss how that choice limits generalizability? |
| A10 | Risk of Using a Single Method (Mono-Method Bias) | Bias identification | If independent and dependent variables were obtained from the same source or method, does the report describe how common method bias was assessed and controlled and identify differences in measurement sources across constructs? |
| B1 | Comparing Conditions Across Experimental Units | Design | Does the report identify the unit of assignment (individual participant, task material, independent run trajectory, or model instance) and ensure that mutually independent units contribute to the different conditions? |
| B2 | Paired and Repeated Measurements on the Same Experimental Unit | Design | Does the report specify how observations on the same unit (participant, item, or trajectory) are paired or repeated, identify the pairing key and counterbalancing scheme, and justify the design or isolate runs when effects are irreversible? |
| B3 | Mixed Design (Split-Plot Design) | Design | Does the report identify each factor as between subjects or within subjects and use a statistical model and error terms appropriate to each type? |
| B4 | Factorial Design | Design | Does the report describe the factorial structure in full (number of factors and levels, design matrix, and sample size per cell) and provide complete statistics for the main effects and interactions? |
| B5 | Main Effect | Design | In a factorial design, does the report give complete statistics for the main effect of each factor and qualify the interpretation of main effects when an interaction is significant? |
| B6 | Interaction Effect | Design | Does the report test the interaction and, when it is significant, report follow-up comparisons of simple main effects and display error bars in the figure? |
| B7 | Randomized Block Design | Design | If blocking or stratification was used, does the report specify the blocking variable, how blocks were defined, the number of blocks, and the procedure for random assignment within blocks? |
| B8 | Latin Square Design | Design | For a within-subjects design, does the report describe how the Latin square was constructed, how k relates to the number of participant groups, and the sequence each participant received? |
| B9 | Quasi-Experimental Design | Design | When random assignment was infeasible, does the report identify the quasi-experimental design, explain why assignment could not be randomized, identify sources of selection bias, and state the limits on causal inference? |
| C1 | Randomization (Random Assignment) | Control | Does the report specify the random assignment method, the tool used to generate random numbers, and the mechanism for allocation concealment? |
| C2 | Counterbalancing | Control | Does the report identify the counterbalancing scheme (complete counterbalancing, Latin square, or ABBA), describe its construction and the allocation to sequences, and justify the assumption of symmetric transfer? |
| C3 | Holding Extraneous Variables Constant | Control | Does the report identify the extraneous variables held constant, specify their fixed levels, and discuss the resulting limits on external validity? |
| C4 | Matching | Control | If matching was used, does the report specify the matching variables and method, assess balance after matching, and discuss regression artifacts? |
| C5 | Including an Extraneous Variable as a Factor or Covariate | Control | Were known confounders measured and included as blocking factors or covariates in the analysis, and were the key ANCOVA assumptions examined? |
| C6 | Blinding (Masking) | Control | Does the report specify the type of blinding, who was blinded, how blinding was implemented, and how its success was assessed? |
| D1 | Changes in Performance Across Repeated Trials and With Feedback | Bias identification | Does the report describe the practice blocks, the control of early practice effects, and whether trial position was included as a covariate? |
| D3 | Carryover and Transfer Effects | Bias identification | Does the report anticipate carryover or transfer, describe controls such as washout periods or session resets, test whether transfer is symmetric in the two directions, and examine whether carryover contaminates the treatment effect? |
| D5 | Effects of the Contextual Stimulus Range on Judgment | Bias identification | In a within-subjects absolute-judgment or rating-scale task, does the report discuss the risk of range effects and use a between-subjects comparison or an absolute anchor? |
| E1 | Position and Order Bias | Bias identification | Did the study randomize or counterbalance the order of stimulus presentation, response options, or within-subject treatments, and report how counterbalancing was implemented? |
| E2 | Acquiescence (Yea-Saying) | Bias identification | Does the scale include reverse-scored items, and did the researchers check agreement between positively and negatively keyed items for evidence of acquiescence? |
| E3 | Extreme and Midpoint Response Styles (ERS and MRS) | Bias identification | Does the report describe the distribution of scale scores and either adjust for between-group differences in response style or discuss how those differences threaten the comparison? |
| E4 | Effects of Cues to the Purpose of the Task on Responses | Bias identification | Did the study use a cover story or a single-blind procedure and report the proportion of participants who inferred the hypothesis in a postexperimental inquiry? |
| E5 | Effects of Prompt Construction and Scoring Cues | Bias identification | Does the report identify the level of blinding (single, double, or triple) and describe experimenter or rater training and the extent to which procedures were scripted? |
| E6 | Ceiling and Floor Effects | Bias identification | Does the report give descriptive statistics for the primary dependent variable to check for ceiling and floor effects and explain how task difficulty was calibrated? |
| E7 | Common Method Bias (CMB) and Common Method Variance (CMV) | Bias identification | Does the report describe procedural controls and statistical tests for common method bias (CMB), and state the proportion of measures obtained from the same source? |
| F1 | Statistical Conclusion Validity | Control | Does the report justify the sample size and present effect sizes, confidence intervals, all primary analyses, and any adjustments for multiplicity? |
| F2 | Internal Validity | Control | Does the report describe random assignment and allocation concealment, baseline equivalence across groups, participant flow, and the handling of attrition? |
| F3 | Construct Validity | Control | Does the report provide reliability and validity evidence for the key measures, report manipulation checks for the independent variables, and describe the use of multiple operationalizations? |
| F4 | External Validity | Control | Does the report describe the sample source and its representativeness, the limits of generalization, and the results of replications across samples or settings? |
| G1 | Unit of Analysis | Design | Does the report identify the level at which treatments were assigned and randomized, explain how the analysis accounts for that level, and describe how nesting or clustering was handled? |
| G2 | Random Effects | Design | Does the report identify the factors modeled as random effects and specify their structure so that readers can determine the populations to which the inferences generalize? |
| G3 | Stimulus Materials as a Random Factor | Design | Does the analysis include random effects for stimulus materials or items to support generalization to the population of materials? |
| G4 | Statistical Power | Design | Does the report describe a design-stage power analysis (target power, expected effect size, and resulting sample size) and give effect sizes and confidence intervals in the results? |
| G5 | Researcher Degrees of Freedom | Control | Does the report disclose all data-exclusion rules, dependent variables, and conditions, explain how the sample size was determined, and distinguish confirmatory from exploratory analyses? |
| G6 | Prespecification and Preregistration | Control | Did the researchers preregister the primary hypotheses, sample size or stopping rule, exclusion criteria, and analysis plan before collecting data, and distinguish confirmatory analyses from exploratory analyses? |
| J1 | Position Bias in Model Responses and LLM Judgments | Bias identification | When an LLM chooses among alternatives, ranks them, or acts as a judge, does the report identify and control systematic bias due to candidate position, for example by swapping A and B, randomizing the position of the correct answer, or counterbalancing example order? |
| J2 | Verbosity Bias | Bias identification | When an LLM acts as a judge or the study evaluates generated text, does the report identify and control the tendency to treat response length as evidence of quality? |
| J3 | Sycophancy Toward the User | Bias identification | In dialogue evaluations involving a user’s stated position, feedback, or correction, does the report describe a manipulation of the user’s prior position and measure the model’s tendency to agree with it (sycophancy)? |
| J4 | Self-Preference | Bias identification | When an LLM judges model outputs, does the report identify and control self-enhancement bias, the judge’s tendency to favor its own responses or those of its model family? |
| J5 | Selection and Ordering of Few-Shot Examples | Bias identification | In a few-shot in-context learning experiment, does the report identify and control the systematic effects of example selection, class proportions, and example order on test outputs? |
| J6 | Prompt Sensitivity | Control | Does the report treat prompt wording and format as controlled variables and address the researcher degrees of freedom involved in prompt engineering through version control, sensitivity or ablation analyses, and separate development and test sets? |
| J7 | Position Effects in Long Contexts | Control | In long-context or retrieval-augmented generation (RAG) experiments, does the report test whether the model uses information throughout the context by varying the position of key information and controlling the ordering strategy, beyond simply reporting the context-window size? |
| J8 | Sampling and Random Variation in Decoding | Control | Does the report document decoding and sampling hyperparameters and random seeds, and use repeated sampling and confidence intervals to account for LLM nondeterminism as a known source of variation? |
| J9 | Repetition and Neural Text Degeneration | Control | Does the report treat the decoding strategy as a controlled variable, document the decoding method and repetition rate, and hold the strategy constant across conditions to avoid confounding text degeneration with model ability? |
| J10 | Tokenization Effects | Control | In experiments that compare languages, writing systems, or input formats, does the report identify the tokenizer version and control differences in token count to avoid confounding language effects with tokenization efficiency? |
| J11 | Test Set Contamination and Data Leakage | Bias identification | Does the report identify and assess overlap between the pretraining or fine-tuning data and the test benchmark (contamination) so that reproduction of memorized material is distinguishable from generalization? |
| J12 | Benchmark Saturation | Bias identification | Does the report assess whether performance approaches the benchmark ceiling and, if the benchmark is saturated, use a continuous measure or a more difficult subset to avoid reporting small differences within the noise as significant gains? |
| J13 | Instruction Following | Bias identification | When measuring instruction following, does the report apply machine-verifiable criteria in place of LLM judgments and give accuracy by constraint type to identify systematic failures to follow instructions? |
| J14 | Structured Output and Format Constraints | Bias identification | When an experiment requires structured or format-constrained output, does the report specify the grammar constraints and proportion of valid outputs and report formatting failures separately from content errors? |
| J15 | Refusal Behavior and Robustness Under Safety Constraints | Bias identification | When evaluating model safety or alignment, does the report measure both the refusal rate on ordinary prompts and the attack success rate on adversarial prompts, treating them as measures of distinct constructs? |
| J16 | Conceptual Basis for Treating an LLM as an Experimental Participant | Design | When an LLM serves as a participant in a psychology or cognitive science experiment, does the report specify the construct measured in the model and justify its similarities to and differences from the human construct bearing the same name before generalizing findings from humans? |
| J17 | Changes in Model Ability and Metric Thresholds | Design | When a report claims that an ability emerges or changes abruptly with model scale or training progress, does it show a continuous measure and curves for multiple seeds to rule out an artifact of a nonlinear metric? |
| J18 | Overoptimization of Proxy Metrics | Design | When a study optimizes a proxy metric such as a benchmark score, reward-model score, or LLM judge score, does the report use an independent, held-out human evaluation to monitor overoptimization and distinguish gains in the proxy score from gains in generalization? |
| J19 | Reproducibility of Evaluations and Dependence on Model Version | Design | Does the report account for dependence on random seeds, checkpoints, and model snapshots when designing a reproducible LLM evaluation, using repeated runs, confidence intervals, precise snapshot identifiers, and paired tests? |
| J20 | Changes in Consistency Across Dialogue Turns | Design | In a multi-turn dialogue experiment, does the report score performance separately by turn or cumulatively across turns and control context truncation to detect declines in instruction following or consistency as the conversation progresses? |

> **Legacy IDs (4).** B10 was incorporated into B2, C7 into C2, and D4 into D3. D2 was removed as a standalone component. Its functions in machine-behavior experiments are covered by J7, J9, J20, D3, C2, C5, and G5. See [Legacy IDs and their current locations](#legacy-ids-and-their-current-locations).

***

## A. Variables

### A1 Independent Variable (IV)

**Operational definition** — **An independent variable is a factor that the researcher deliberately manipulates at two or more levels to bring about a change in the dependent variable.** Also called a stimulus variable, it is a factor that the experimenter selects, manipulates, or changes to influence the dependent variable. Zhu Ying (2016, 4th ed., p. 3) defines it as “the stimulus variable, selected and controlled by the experimenter, that determines changes in behavior or mental activity.” Guo Xiuyan (2008, 2nd ed., PDF p. 63) describes it as “the variable manipulated by the experimenter that influences a participant’s response.” Xin Ziqiang (2017, 2nd ed., p. 116) describes “a stimulus or stimulus condition that the researcher deliberately changes to influence the dependent variable … often dichotomous, although it may have more levels or be continuous.” An independent variable must have at least two levels (“the independent variable must vary,” Guo, PDF p. 65). Guo (PDF pp. 63–64) distinguishes task, environmental, and participant variables. Zhu (pp. 3–4) gives four categories: stimulus characteristics, environmental characteristics, participant characteristics, and temporarily induced differences between participants.

**Guidance for machine-behavior experiments (v1.5)** — Specify exactly which input or step in a run changes. Give its values, the unit of assignment, the comparator, and the settings held constant. When several operations change together, attribute the effect to the condition as a whole.
- **Related methods** — K08-09
- **Basis for revision (243-paper development corpus)** — 229 linked papers in the original table. Decision: **retain original scope**. Paper 001 progressively added reference solutions in the order in which they were uploaded for each problem. The manipulation was the number of solutions, and their order still affects interpretation.

**Sources** — Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 1, pp. 3–4. Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 63–65. Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 5, pp. 114, 116. Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and quasi-experimental designs for generalized causal inference*. Houghton Mifflin. Maxwell, S. E., Delaney, H. D., & Kelley, K. (2018). *Designing experiments and analyzing data: A model comparison perspective* (3rd ed.). Routledge.

**Applicability to experiments with a single model** — Applicable. LLM experiments also require a manipulable independent variable with specified levels, such as a prompt template, temperature, or number of few-shot examples. The concept does not depend on characteristics unique to human participants.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — Stroop color–word interference**
- **Paradigm or task** — In the Stroop (1935) color-naming task, participants name the ink color of each printed word as quickly as possible while ignoring its meaning.
- **Participants or experimental units** — University students are randomly assigned to conditions or experience the conditions within subjects. Individual trials are the units of analysis, with results aggregated by participant.
- **Stimuli and materials** — Present color words printed in red, green, blue, or yellow. A congruent item is “red” in red ink and an incongruent item is “green” in red ink. Neutral controls are noncolor words or color patches.
- **Independent variable and levels** — Word meaning–ink color congruency has three levels: congruent, neutral, and incongruent.
- **Dependent variable and scoring** — Naming reaction time (ms) for correct trials and error rate (%). Exclude error trials and observations more than 3 SD from the mean from the reaction-time analysis.
- **Procedure** — Randomize trial order, use equal numbers of congruent and incongruent trials, and include a practice block. Administer conditions within subjects and counterbalance them.
- **Expected pattern of results** — Reaction times are significantly longer for incongruent than for congruent trials (Stroop interference), with neutral trials in between: RT(incongruent) > RT(neutral) > RT(congruent).

**Example 2 (LLM, illustrative example constructed for this manual) — The proportion of demonstration labels as the independent variable in few-shot learning**
- **Paradigm or task** — A binary few-shot classification task tests whether the composition of demonstrations can serve as a manipulated independent variable.
- **Participants or experimental units** — The unit of analysis is one test item. The model snapshot is fixed.
- **Stimuli and materials** — An item stem, several few-shot demonstrations, and a content-free probe such as “N/A.”
- **Independent variable and levels** — The demonstration-label proportion has two levels: skewed toward one label (most examples have that label) or balanced. Match demonstration count, length, and ordering rules across the levels.
- **Dependent variable and scoring** — Classification accuracy (%) on a balanced test set, and the distribution of predicted probabilities across labels for a content-free input (strength of label priors).
- **Procedure** — Fix sampling hyperparameters such as temperature, counterbalance the demonstration order, and resample demonstration sets with multiple random seeds. Report mean ± standard deviation.
- **Expected pattern of results (illustrative example)** — If accuracy varies systematically with label proportions and content-free inputs favor the majority label, demonstration composition acts as an independent variable whose effect must be distinguished from item difficulty.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the independent variable defined with ≥2 levels? | The report lists the independent variable and at least two distinguishable levels whose difference represents the intended construct. | Add a comparison level. With only one treated group, redesign as a one-group pretest–posttest study, identify it as quasi-experimental, and qualify causal claims. |
| Is the manipulation procedure clear? | The report gives reproducible steps for creating each level, including stimuli, instructions, and parameter values. | Add the manipulation script, stimulus templates, or parameter table to the Method section or appendix. |
| Do the levels cover the range of interest without confounding? | The levels span the theoretically relevant range, adjacent levels are distinguishable, and no other systematic difference accompanies them. | Redesign the levels by adding intermediate values or removing the confounded factor. Conduct a manipulation check where necessary. |
| Do any confounders covary with the independent variable? | Potential covariates have been identified and addressed by randomization, holding them constant, or balancing them, or a sensitivity analysis is reported. | List and control the sources of covariation. If a source cannot be controlled, identify it as a threat to internal validity and qualify the conclusion. |
| How were units assigned to levels? | The report explains the assignment of participants or items, including random assignment, within-subjects exposure, or blocking. | Provide the assignment scheme. For between-group comparisons, use random assignment where feasible. Otherwise identify the design as quasi-experimental. |
| Was a manipulation check reported? | Where feasible, the report verifies that the manipulation produced the intended differences between levels. | Add a manipulation-check item or probe. If this is impossible, explain why and note the risk to construct validity. |

**APA reporting requirements** — In Methods, describe the manipulation and how each level was created, give the number of levels and their values or labels, and explain how participants or other units were assigned to levels (randomization, between- or within-subject assignment, or blocking). Report manipulation-check results where feasible.

**Source verification** — Checked against the original source. Zhu pp. 3–4. Guo PDF pp. 63–65. Xin p. 114, p. 116.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Guo distinguishes three classes and Zhu four. Zhu’s additional class comprises temporary participant differences induced by instructions or group manipulations. The manual adopts their common requirement of a manipulable variable with at least two levels. Either classification can be used in its textbook context.

**Coding category** — Design

**Coding question** — Does the report identify the independent variable manipulated by the researcher and describe the manipulation, the number and values of its levels, how units were assigned to levels, and the manipulation check?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report names the independent variable and gives the values or labels for at least two levels.
- 1 = Present (minimum requirement met) — The report names the independent variable and gives the values or labels for at least two levels.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report does not define the independent variable, specifies fewer than two levels, or names the variable without giving any level values.
- NA = The study has no manipulated independent variable, as in a purely observational or correlational study or a review.
- **Recommended reporting details (for study design; optional for binary scoring)** — In the Method section, describe how each level was created, specify the number of levels and their values or labels, explain how units were assigned to levels (between subjects, within subjects, in blocks, or by random assignment), and report the results of the manipulation check.

**Where to look when coding** — In Methods, check Design or Variables and the steps defining each level and its assignment in Procedure. Look for the manipulation check in Procedure or Results and for instructions or stimulus templates in the appendix.

***

### A2 Dependent Variable (DV)

**Operational definition** — **A dependent variable is an observable or measurable response to manipulation of the independent variable. The manual assesses its quality in terms of reliability, validity, and sensitivity.** Also called a response variable, it is the behavior or outcome the experimenter observes or measures after manipulating the independent variable. Zhu Ying (2016, 4th ed., p. 4) defines it as “the participant’s response variable, an outcome produced by the independent variable and the behavioral variable observed or measured by the experimenter.” Guo Xiuyan (2008, 2nd ed., PDF p. 66) describes “a particular participant response elicited by manipulating the independent variable” and distinguishes objective measures (response speed, differences in response speed, accuracy, and difficulty of responding) from subjective measures (verbal reports). Xin Ziqiang (2017, 2nd ed., p. 116) notes that “dependent variables are often continuous, but may also be categorical or consist of counts.” Zhu (p. 5) gives three measurement criteria: **reliability** (consistency), **validity** (whether the independent variable actually produced the change), and **sensitivity** (avoiding upper limits or ceiling effects and lower limits or floor effects). Dai Haiqi and Zhang Feng (2018, 4th ed., p. 39) use classical test theory (CTT), in which observed score X = true score T + random error E.

**Guidance for machine-behavior experiments (v1.5)** — Choose the unit of observation to fit the research question. Score answer accuracy by item and agreement in a negotiation by the entire negotiation. For each unit, specify the event observed, the scoring rule and its direction, the denominator, the treatment of invalid outputs, and the aggregation of repeated observations. Retain the original model judgments and human ratings so that discrepancies between measures can be examined.
- **Related methods** — K04-01 · K02-01
- **Basis for revision (243-paper development corpus)** — 243 linked papers in the original table. Decision: **retain original scope**. Paper 001 gave each problem and its reference solutions to three model judges. They judged correctness first and novelty second. Define the event and denominator separately for each judgment.

**Sources** — Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 1, pp. 4–5. Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 66–67. Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 5, p. 116. Dai Haiqi and Zhang Feng. (2018). *Psychological and Educational Measurement* (4th ed.). Jinan University Press. Chapter 3, pp. 37–39. Cronbach, L. J., & Meehl, P. E. (1955). Construct validity in psychological tests. *Psychological Bulletin*, 52(4), 281–302.

**Applicability to experiments with a single model** — Applicable. Accuracy, output length, a distribution of log probabilities, or human ratings can serve as observable LLM outcomes. The measure must correspond to the construct of interest.

**Worked examples**

**Example 1 (human psychophysics, classic textbook paradigm) — Yes/no judgments in signal detection theory**
- **Paradigm or task** — A yes/no signal-detection task briefly presents a signal in noise or noise alone. Observers press a key to report whether the signal was present.
- **Participants or experimental units** — Trained observers participate. Individual trials are the units of analysis, and hit and false-alarm rates are summarized for each observer.
- **Stimuli and materials** — A faint point of light of fixed luminance and duration against a noise background, or noise alone. The response keys indicate “signal present” or “signal absent.”
- **Independent variable and levels** — Vary signal strength (signal-to-noise ratio) across strong, medium, and weak levels. The payoff matrix may also be manipulated, for example by emphasizing “report present” or “avoid misses.”
- **Dependent variable and scoring** — Hit rate P(H) and false-alarm rate P(FA), converted to discriminability d′ = z(H) − z(FA) and response bias β = O(H)/O(FA) (the manual’s notation). Several hundred trials per condition stabilize the rate estimates.
- **Procedure** — Randomly interleave signal and noise trials while holding the signal prior probability constant. Begin data collection after practice. Randomize within each observer.
- **Expected pattern of results** — Stronger signals yield higher d′. A payoff favoring “signal present” lowers β, increasing “present” responses, while d′ remains approximately unchanged. In this example, the dissociation of sensitivity and response bias is evidence for the validity and sensitivity of the rate-based outcomes.

**Example 2 (LLM, verified source) — Judge ratings as a dependent variable (Zheng et al., 2023)**
- **Paradigm or task** — Open-domain, multi-turn question answering on MT-Bench (80 questions in eight categories) assesses response quality across chat models.
- **Participants or experimental units** — The unit of analysis is a single model response. The systems evaluated are snapshots of several chat models.
- **Stimuli and materials** — Use the same multi-turn questions for all models. Fix sampling temperature and maximum output length across models.
- **Independent variable and levels** — Cross model (system) with rating method (GPT-4 pairwise judgment, GPT-4 single-response scoring, or human expert evaluation). The scoring-method factor is itself used to assess outcome reliability and validity.
- **Dependent variable and scoring** — The GPT-4 judge assigns a score from 1 to 10 using a fixed rubric. Agreement with human experts and the judge’s own consistency are used as reliability measures. Validity is assessed by the strength of the judge–human correlation.
- **Procedure** — Generate outputs with multiple random seeds, fix the judge-prompt version, and blind the judge by hiding model names.
- **Expected pattern of results** — The example treats scores as a valid dependent variable only when the judge’s ratings agree closely with human ratings. The expected ranking of model quality is stable across the judge and human raters (Zheng et al., 2023, *Judging LLM-as-a-Judge with MT-Bench*, NeurIPS Datasets and Benchmarks Track).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the dependent-variable measure clear? | The report gives the measure’s name, scoring rule, units, and, for a scale, item count, so that others can recompute it. | Define the measure and add a scoring manual or appendix with the scoring rules. |
| Is the independent variable set up appropriately? | The same dependent-variable measure is recorded at each independent-variable level, and the measured outcome responds to the manipulation. | Standardize outcome measurement across levels. Collect missing measurements for a level before comparing it with the others. |
| Is there evidence of reliability? | For scales, the report gives internal consistency (α) or test–retest reliability. For continuous measures, it documents preprocessing and consistency. | Add the reliability evidence. If reliability cannot be estimated, note the risk to measurement quality. |
| Were ceiling and floor effects avoided? | At each level, the outcome distribution does not pile up at either scale endpoint and task difficulty is appropriately calibrated. | Adjust material difficulty or improve measurement precision. If scores still reach the ceiling, use a more sensitive measure. |
| Are there confounds associated with outcome scoring? | Scoring does not covary with systematic differences in participant population, test version, or rater. | Identify the source and control it by holding it constant, blinding, or including a covariate. Qualify conclusions if it cannot be controlled. |

**APA reporting requirements** — Name the instrument or measure and give the item count, scoring procedure, and unit of measurement. For scales and tests, provide evidence of reliability (e.g., internal consistency α or test–retest reliability) and validity. For continuous outcomes such as reaction time, describe preprocessing, including exclusion criteria, and explain how ceiling and floor effects were addressed.

**Source verification** — Checked against the original source. Zhu pp. 4–5. Guo PDF pp. 66–67. Xin p. 116. Dai pp. 37–39.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 referred in general terms to construct validity. Zhu (p. 5) and Dai (pp. 38–39) distinguish reliability and validity when evaluating an outcome measure. Random error affects stability and accuracy. Systematic error can impair accuracy while leaving stability intact. The revision follows this measurement distinction.

**Coding category** — Design

**Coding question** — Does the report specify the instrument or measure used for the dependent variable, its scoring and units, the evidence for reliability and validity, and how continuous measures were preprocessed and ceiling and floor effects addressed?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report defines the measure of the dependent variable and how it was scored.
- 1 = Present (minimum requirement met) — The report defines the measure of the dependent variable and how it was scored.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The measure of the dependent variable is unclear or the report does not explain how it was scored.
- NA = A purely theoretical study or review contains no observed dependent-variable measure.
- **Recommended reporting details (for study design; optional for binary scoring)** — Give the instrument or measure, item count, scoring method, and units. Report evidence of reliability (e.g., coefficient α for internal consistency or test–retest reliability) and validity. For continuous measures such as reaction time, describe preprocessing, including exclusion criteria, and explain how ceiling and floor effects were avoided.

**Where to look when coding** — Check Measures or Apparatus for the instrument, scoring, and units. Find reliability and validity evidence in Measures or Results, preprocessing and exclusion criteria in Procedure or Data Analysis, and scale items in the appendix.

***

### A3 Control Variable

**Operational definition** — **A control variable is an extraneous variable that the researcher deliberately holds constant or systematically constrains so that it does not vary with the level of the independent variable.** The defining feature is what the researcher does to control the factor. Guo Xiuyan (2008, 2nd ed., PDF p. 70) explains that “besides the independent variable, other relevant variables are often present … because the experimenter must find ways to control their influence on the dependent variable, extraneous variables are also frequently called control variables. The two terms describe the same thing from different perspectives.” Zhu Ying (2016, 4th ed., p. 5) writes that “extraneous variables are variables that should be held constant in the experiment.” Control methods include elimination, holding a variable constant, matching, randomization, counterbalancing, and statistical control (Guo, PDF pp. 72–74). Xin Ziqiang (pp. 118, 121) discusses random and systematic error and statistical control. In a statistical context, Xin (p. 121) also uses “statistical control variable” for a covariate.

**Guidance for machine-behavior experiments (v1.5)** — List the conditions, apart from the intended manipulation, that could affect the output. Identify which were held constant or matched. For differences in version, context, or prompt that could only be recorded, check whether they covary with condition and qualify the interpretation accordingly. Save the configuration actually used for each request.
- **Related methods** — K07-02
- **Basis for revision (243-paper development corpus)** — 50 linked papers in the original table. Decision: **retain original scope**. Paper 026 obtained different rating variables in separate contexts. Some rating prompts also received different video information, which must be documented for each variable.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 70–74. Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 1, pp. 5–6. Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 5, pp. 118, 121. Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and quasi-experimental designs for generalized causal inference*. Houghton Mifflin.

**Applicability to experiments with a single model** — Applicable. In an LLM experiment, explicitly hold settings such as temperature, top-p, context window, system-prompt version, and seed constant where appropriate. Otherwise, variation in these settings can be confounded with the intended manipulation.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — A psychological refractory period (PRP) dual task**
- **Paradigm or task** — In a rapid serial dual task, participants respond to the pitch of an auditory tone (T1, response key 1), then to the case of a visual letter (T2, response key 2) after a variable stimulus onset asynchrony (SOA). Measure how T2 reaction time changes with SOA.
- **Participants or experimental units** — University students participate. Individual trials are the units of analysis, with results aggregated by participant.
- **Stimuli and materials** — T1 is an auditory pure tone and T2 a visual letter. Use different fingers or hands for the two responses to avoid response-key conflict.
- **Independent variable and levels** — Vary the T1–T2 stimulus onset asynchrony (SOA), for example across 50, 100, 200, 500, and 1200 ms.
- **Dependent variable and scoring** — Reaction time for T1 and T2 on correct trials. Exclude error trials and observations more than 2.5 SD from the mean.
- **Procedure (control variables)** — Keep stimulus intensity, auditory and visual clarity, response hand, and presentation duration constant at all SOAs. Randomize trial order and keep T1 difficulty identical across levels so only SOA changes. Include adequate practice.
- **Expected pattern of results** — Shorter stimulus onset asynchronies produce longer T2 reaction times (the PRP dual-task cost), while T1 reaction time barely changes. The example locates the processing bottleneck in response selection after T1 and rules out covarying stimulus characteristics such as intensity as an explanation within this design.

**Example 2 (LLM, verified source) — Holding other settings constant when comparing decoding strategies (Holtzman et al., 2020)**
- **Paradigm or task** — Generate continuations from a fixed set of prompts and compare text properties across decoding strategies.
- **Participants or experimental units** — The unit of analysis is one continuation. The same GPT-2 snapshot at a fixed model size is used throughout.
- **Stimuli and materials** — Use the same web-text prompts, maximum continuation length, and context length throughout.
- **Independent variable and levels** — Compare greedy decoding, beam search, temperature sampling, top-k sampling, and nucleus (top-p) sampling.
- **Dependent variable and scoring** — N-gram repetition rates and diversity measures, and the difference between generated and human text in the distribution of per-token probabilities (described in the source alongside perplexity).
- **Procedure (control variables)** — Fix the model weights and snapshot and all sampling hyperparameters other than the manipulated dimension. Use the same prompts and repeat across random seeds so that only the decoding strategy changes.
- **Expected pattern of results** — Maximization-based decoding (greedy or beam search) produces repetitive loops. Per-token probabilities remain unusually flat, while those in human text fluctuate substantially. Nucleus (top-p) sampling more closely resembles human text on these distributional properties (Holtzman et al., ICLR 2020; the manual checked arXiv v1, which does not include a human-rating experiment).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Does the report list the control variables? | The Method or Design section identifies extraneous variables actually held constant, such as equipment, environment, material parameters, and hyperparameters. | List the fixed conditions and relate each to a known source of covariation. |
| Is the independent variable set up appropriately? | By design, only the independent-variable levels change. Other potential sources of covariation are held constant or balanced. | Identify factors that covary with the independent variable and hold them constant. If that is infeasible, use a blocked or counterbalanced design. |
| Is the technique stated for each control variable? | For each variable, the report specifies holding constant, matching, randomization, counterbalancing, or inclusion as a covariate. | Identify the control method. For statistical control, report the ANCOVA and covariates. |
| Is there residual confounding? | No evident covariation remains outside the list of controls, and sensitivity analyses address identified residual factors. | Conduct a sensitivity analysis for residual covariation and report it in the limitations. |
| Were order and practice effects counterbalanced? | The report explains how trial order, task order, and testing times were balanced. | Add Latin-square or ABBA counterbalancing. If this is infeasible, discuss possible confounding by practice or fatigue. |

**APA reporting requirements** — In Methods or Design, list the variables actually held constant or otherwise controlled. Specify the method for each, such as matching, randomization, counterbalancing, or inclusion as a covariate in ANCOVA. Control of unidentified variables cannot be assumed.

**Source verification** — Checked against the original source. Guo PDF pp. 70–74. Zhu pp. 5–6. Xin p. 118, p. 121.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — The Chinese textbooks treat “control variable” and “extraneous variable” as two perspectives on the same variable (Guo, PDF p. 70). Zhu (p. 5) primarily uses “extraneous variable.” Version 1.0 used separate entries for a variable brought under control (A3) and an uncontrolled confound (A4). The manual retains this distinction. In the terminology of the Chinese texts, a control variable is an extraneous variable that the design brings under control.

**Coding category** — Design

**Coding question** — Does the report list the extraneous variables that were actually held constant or otherwise controlled and describe the method used for each?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report names at least one specific control variable and states how it was controlled.
- 1 = Present (minimum requirement met) — The report names at least one specific control variable and states how it was controlled.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report names no specific control variable or control method and assumes that unidentified variables have been controlled.
- NA = In the exceptional case where the design has no extraneous variable to control, this component is inapplicable.
- **Recommended reporting details (for study design; optional for binary scoring)** — List the control variables in the Method or Design section and describe how each was handled (holding it constant, matching, random assignment, counterbalancing, or inclusion as a covariate in ANCOVA).

**Where to look when coding** — Check Design and Procedure for equipment, setting, time of day, and stimulus parameters held constant. Look for matching or counterbalancing in Design and covariate adjustment or ANCOVA in Data Analysis.

***

### A4 Confounding Variable (Confound)

**Operational definition** — **A confounding variable is an extraneous variable that should have been controlled but varies systematically with the independent variable, preventing differences in the dependent variable from being attributed to the independent variable alone.** Confounding of the independent variable occurs when an extraneous variable left uncontrolled changes systematically with it. Zhu Ying (2016, 4th ed., pp. 5–6) explains that “if a change in the dependent variable is due to other factors instead of the independent variable … the independent variable is confounded,” and that “when the independent variable selected by the researcher and inadequately controlled factors jointly produce a change in the dependent variable, this is called confounding of the independent variable.” Zhu adds that “an extraneous variable is a potential independent variable.” Guo Xiuyan (2008, 2nd ed., PDF p. 72) writes that experimenter–participant interaction “confounds extraneous variables with the independent variable, thereby interfering with the experimental results.” Xin Ziqiang (2017, 2nd ed., p. 118) notes that uncontrolled extraneous variables can introduce systematic error and directly threaten validity.

**Guidance for machine-behavior experiments (v1.5)** — If the manipulation also changes prompt length, cues to the answer, or the number of turns, identify the resulting alternative explanations. Include a control that changes only the target component, or cross the factors that can be separated. Qualify the causal claim when their effects cannot be isolated.
- **Related methods** — K06-07
- **Basis for revision (243-paper development corpus)** — 18 linked papers in the original table. Decision: **retain original scope**. Paper 084 added the same rules to the baseline condition to assess whether the rules themselves accounted for part of the change in performance.

**Sources** — Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 1, pp. 5–6. Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 70–74. Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 5, p. 118. Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and quasi-experimental designs for generalized causal inference* (Chapter 2, internal validity). Houghton Mifflin.

**Applicability to experiments with a single model** — Applicable. If one prompt template is twice as long as another, length is confounded with template type. Model updates during data collection can also introduce confounding. Consider randomization, holding settings constant, or covariate adjustment as appropriate.

**Worked examples**

**Example 1 (human organizational/social psychology, classic textbook paradigm) — The Hawthorne Works illumination experiments**
- **Paradigm or task** — Systematically vary illumination intensity in a workshop and observe changes in work groups’ productivity.
- **Participants or experimental units** — Groups of women working at the factory are observed. The group-level measures are output per unit time and the proportion of defective products.
- **Stimuli and materials** — The assembly operation is the same throughout. Illumination is set at discrete levels.
- **Independent variable and levels** — Illumination intensity has three levels: bright, normal, and dim.
- **Dependent variable and scoring** — Output per unit time and the proportion of defective products.
- **Procedure** — In the early design, workers were taken separately to an observation room and knew they were being studied. Output rose when illumination was increased and when it was decreased.
- **Expected pattern of results (retrospective interpretation)** — The observed productivity changes do not establish a causal effect of lighting. Attention from researchers, the novelty of the situation, and group morale covaried with illumination, confounding lighting with participant reactivity. Later textbooks use this example to illustrate why the effect cannot be attributed to illumination alone (Zhu, pp. 5–6; Hawthorne effect).

**Example 2 (LLM, verified source) — Confounding between prompt semantics and surface form (Webson & Pavlick, 2022)**
- **Paradigm or task** — Manipulate the wording of few-shot prompts on a text classification task and measure accuracy.
- **Participants or experimental units** — The unit of analysis is one test example. T5/GPT-3 model snapshots are held fixed.
- **Stimuli and materials** — Compare meaningful task instructions, task-irrelevant prompts, and misleading prompts that point in the opposite direction. Webson and Pavlick hand-wrote more than 30 NLI templates. See their original templates for the exact strings.
- **Independent variable and levels** — Vary the semantic content of the prompt: a meaningful task instruction, an irrelevant prompt, or a misleading prompt. Match length, demonstration count, and the structure of label mappings.
- **Dependent variable and scoring** — Classification accuracy.
- **Procedure** — Match prompt length, demonstration count, and label set so that only semantic content varies. Use multiple random seeds.
- **Expected pattern of results** — Across few-shot learning curves with 4–256 examples, irrelevant and even misleading prompts yield learning rates comparable to those for “good” instructions. The pattern also holds for a 175B model and instruction-tuned T0 models (3B and 11B). The manual interprets the attribution that prompts teach the model their meaning as confounded by their surface form (Webson & Pavlick, 2022, NAACL, pp. 2300–2344).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the independent variable set up appropriately? | The levels are distinguishable by design, and no other systematic differences are built into them. | Redesign the levels. Separate the accompanying factor as an independent factor or balance it across conditions. |
| Were potential confounders identified? | The Design or Limitations section lists known candidate variables that covary with the independent variable. | Review threats to internal validity systematically across participants, materials, settings, and time. |
| Were confounders controlled? | The report states how each covarying factor was addressed by randomization, holding it constant, matching, or adjustment for a covariate. | Specify the controls. If control is infeasible, qualify causal claims and describe the design in quasi-experimental terms. |
| Was residual confounding addressed? | The report describes remaining confounders and their threat to internal validity, with sensitivity analysis where necessary. | Add a sensitivity analysis and discuss it in the Discussion or Limitations section. |
| Were units assigned at random? | For a between-subjects design, the report provides evidence of random assignment or matching. | Describe the randomization steps. If only pre-existing groups were compared, identify the design as quasi-experimental. |

**APA reporting requirements** — In Design or Limitations, identify potential confounders and explain how they were controlled. Report residual confounding, the findings of any sensitivity analysis, and their implications for internal validity.

**Source verification** — Checked against the original source. Zhu pp. 5–6. Guo PDF pp. 70–74. Xin p. 118.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Zhu (pp. 5–6) and Guo (PDF p. 72) describe the act of confounding an extraneous variable with an independent variable instead of using a separate noun for “confound.” The mechanism corresponds to the English term. A4 retains that name and connects it to A3 by defining the problem as uncontrolled covariation with the independent variable.

**Coding category** — Design

**Coding question** — Does the report identify potential confounds and how they were controlled, and candidly describe threats to internal validity from residual confounding or revealed by sensitivity analyses?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies and describes at least one potential confounding variable.
- 1 = Present (minimum requirement met) — The report identifies and describes at least one potential confounding variable.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report identifies no potential confound, or an evident uncontrolled confound goes unmentioned throughout.
- NA = An observational or correlational study has no manipulation and thus no question of confounding of a manipulated independent variable in the sense used here.
- **Recommended reporting details (for study design; optional for binary scoring)** — Identify potential confounds and their controls in the Design or Limitations section. Describe the threat to internal validity posed by residual confounding or revealed in a sensitivity analysis.

**Where to look when coding** — Check Design for potential confounding, Discussion or Limitations for residual threats, and Results or the appendix for sensitivity analyses.

***

### A5 Moderator Variable

**Operational definition** — **A moderator is a variable that affects the direction and strength of the relation between an independent and a dependent variable. Statistically, moderation is represented by an interaction between the independent variable and the moderator.** It specifies the conditions or the people for whom an effect occurs or is stronger. Xin Ziqiang (2017, 2nd ed., p. 314), citing Baron and Kenny (1986, p. 1174), describes moderators as qualitative variables such as sex, race, or social class, or quantitative variables such as level of reward, that influence the direction and strength of the relation between a predictor and an outcome. In Xin’s statistical account, moderation is indicated by a significant product term for the independent variable × moderator interaction (p. 315). A moderator acts as a conditioning variable and **need not have a causal relationship** with either the independent variable or the dependent variable (p. 317).

**Guidance for machine-behavior experiments (v1.5)** — Prespecify which model attribute or task condition might moderate the treatment effect. Estimate the treatment contrast at each level, then estimate the difference between contrasts and its uncertainty. Record accompanying differences when comparing pre-existing model attributes.
- **Related methods** — K01-16 · K01-19
- **Basis for revision (243-paper development corpus)** — 1 linked paper in the original table. Decision: **retain original scope**. Paper 175 estimated interactions of sentence type with model size or tuning status. Some comparisons also changed the prompt, limiting attribution to training alone.

**Sources** — Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 2, pp. 45–46, and Chapter 12, pp. 314–315, 317. Baron, R. M., & Kenny, D. A. (1986). The moderator–mediator variable distinction in social psychological research. *Journal of Personality and Social Psychology*, 51(6), 1173–1182.

**Applicability to experiments with a single model** — Partially applicable. Human individual traits have no direct counterpart for one model. Technical attributes, including parameter count, context-window length, and extent of instruction tuning, can moderate the effect of a prompting strategy.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — Presentation rate as a moderator of the serial position effect (Glanzer & Cunitz, 1966)**
- **Paradigm or task** — In free recall, participants study word lists and immediately report the words they remember. Measure recall probability by serial position.
- **Participants or experimental units** — University students are randomly assigned to presentation-rate conditions.
- **Stimuli and materials** — Word lists each contain 15 unrelated words.
- **Independent variable and levels** — Cross serial position (1–15, within subjects) with fast or slow presentation. A second experiment manipulates the distracting delay before recall (no delay vs. counting during a delay).
- **Dependent variable and scoring** — Recall probability, P(recall), at each serial position.
- **Procedure** — Keep presentation rate constant within each trial. Counterbalance lists across conditions and use a distractor task during the retention interval to examine recency.
- **Expected pattern of results** — The moderators act on different portions of the curve. Slower presentation mainly improves recall for early items (**primacy**), with little change for late items. A distracting delay before recall mainly eliminates **recency** while preserving primacy. Presentation rate and delay thus moderate different portions of the relation between serial position and recall probability (an interaction).

**Example 2 (LLM, illustrative example constructed for this manual) — Model size as a moderator of the effect of the number of few-shot examples**
- **Paradigm or task** — Vary the number of in-context demonstrations for multiple-choice questions and repeat the comparison at two sizes of the same model family. This is an illustrative design constructed for the manual.
- **Participants or experimental units** — Two fixed instruction-tuned snapshots from the same model family (7B and 70B parameters) are evaluated. The unit of analysis is one item.
- **Stimuli and materials** — Use the same multiple-choice item set and a fixed prompt template.
- **Independent variable and levels** — The number of few-shot examples takes values of 0, 2, 4, or 8. The moderator is model size (7B vs. 70B).
- **Dependent variable and scoring** — Classification accuracy (%).
- **Procedure** — Set temperature to 0, use a fixed prompt template, and repeat across random seeds.
- **Expected pattern of results (illustrative example)** — The smaller model gains substantially in accuracy as examples are added. The larger model starts from a higher baseline and its gains level off. Here model size moderates the strength of the relation between example count and accuracy. Test the example count × model size product term and report simple slopes at each model size.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Was the moderator specified from theory? | A theoretical model identifies the moderator before testing. It was not selected retrospectively because an interaction was significant. | Add the theoretical rationale and label post hoc interaction analyses as exploratory. |
| Is the independent variable set up appropriately? | A manipulation with ≥2 levels is present, and the moderator does not covary with those levels. The criterion distinguishes moderation from confounding. | Examine covariation and address any covarying factor using the controls in A3. |
| How was the moderator measured or manipulated? | The report states whether the moderator is categorical or continuous, how it was measured or manipulated, and, for a continuous moderator, its distribution. | Describe the method and variable type, including the range for a continuous moderator. |
| Was the interaction test reported? | The report describes a model with a product term and any centering or standardization. | Describe centering or standardization and give the regression results for the interaction term. |
| Were simple slopes examined? | The report gives the direction and significance of simple slopes at key moderator levels (e.g., ±1 SD or selected groups), and checks that the moderator does not covary with the independent variable. | Provide a table or figure of simple slopes. Address covarying factors using A3 before drawing conditional conclusions. |

**APA reporting requirements** — Describe how the moderator was measured or manipulated and whether it was categorical or continuous. Report the test of the product-term interaction, any centering or standardization, and the direction and statistical significance of the relevant simple slopes at specified values of the moderator.

**Source verification** — Checked against the original source. Xin pp. 45–46, pp. 314–315, p. 317. Baron & Kenny 1986 p. 1174.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — The definitions in the Chinese textbooks agree with Baron and Kenny. Xin (p. 317) adds that the roles of moderator and independent variable are determined by theory. The statistical result alone does not assign those roles.

**Coding category** — Design

**Coding question** — Does the report state how the moderator was measured or manipulated and what type of variable it is, and does it report the interaction test, any centering or standardization, and simple slopes at the moderator levels?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report defines the moderator and gives the result of the interaction test.
- 1 = Present (minimum requirement met) — The report defines the moderator and gives the result of the interaction test.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report does not define the moderator, or it proposes moderation without testing any interaction.
- NA = The theoretical model has no moderator.
- **Recommended reporting details (for study design; optional for binary scoring)** — Describe how the moderator was measured or manipulated and whether it was categorical or continuous. Report the interaction test for the product term, any centering or standardization, and the direction and statistical significance of key simple slopes at the moderator levels examined.

**Where to look when coding** — Check Measures for moderator measurement or manipulation. Look in Data Analysis or Results for the product-term interaction, centering, and simple-slope tests, and in the appendix for slope estimates and plots.

***

### A6 Mediator Variable

**Operational definition** — **A mediator lies between an independent and a dependent variable and transmits the effect of the former to the latter, addressing how or why the effect occurs.** Xin Ziqiang (2017, 2nd ed., p. 314) defines the concept as follows: “If the influence of one variable on another must operate through a third variable, that third variable is the mediator of their relationship.” In the statistical model described in the cited text, adding the mediator reduces the coefficient of the independent variable in the outcome regression. A reduction to zero denotes complete mediation. The mediated effect = total effect − direct effect = a × b, and it can be assessed with the Sobel test (Xin, p. 316). In psychological theory, mediators often represent psychological processes in a stimulus–organism–response (S–O–R) causal chain (Xin, p. 317). Guo Xiuyan (2008, 2nd ed., PDF pp. 73–74) gives motivation, attitude, emotion, and fatigue as examples of “mediating variables that are difficult to observe.”

**Guidance for machine-behavior experiments (v1.5)** — Identify the treatment, the proposed mediator, and the final outcome. Describe how the mediator is measured or manipulated and the assumptions under which the indirect path can be identified. If the evidence is a correlation between an explanation and an answer, report the observed association.
- **Related methods** — K06-09
- **Basis for revision (243-paper development corpus)** — 1 linked paper in the original table. Decision: **retain original scope**. Paper 148 used an observable condition as a proxy for an unobservable cross-condition quantity, relying on an assumption of surface similarity. The example illustrates why both the path analysis and its identifying assumptions are retained.

**Sources** — Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 12, pp. 314, 316–317. Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 73–74. Baron, R. M., & Kenny, D. A. (1986). The moderator–mediator variable distinction in social psychological research: Conceptual, strategic, and statistical considerations. *Journal of Personality and Social Psychology*, 51(6), 1173–1182.

**Applicability to experiments with a single model** — Partially applicable. The manual treats intermediate outputs or representations, such as chain-of-thought steps, attention-weight distributions, or hidden-layer activations, as candidate mediators. It assigns no direct model counterpart to human psychological mediators such as subjective anxiety or cognitive restructuring.

**Worked examples**

**Example 1 (human social psychology, classic textbook paradigm) — Diffusion of responsibility as a proposed mediator of the bystander effect (Darley & Latané, 1968)**
- **Paradigm or task** — In a simulated emergency, the participant hears another student apparently having a seizure over an intercom. Record whether and how soon the participant attempts to help.
- **Participants or experimental units** — University students are randomly assigned to different bystander-presence conditions.
- **Stimuli and materials** — A standardized emergency recording. Each participant is physically alone, and the experimenter manipulates the apparent number of other people present using the staged setup.
- **Independent variable and levels** — Bystander group size: alone, two people present, or five people present.
- **M (proposed mediator)** — Participants’ post-task reports of personal responsibility, using attribution or perceived-responsibility items. **The original study neither measured responsibility nor decomposed effects into direct and indirect effects. The manual adds this mediation design to illustrate A6.**
- **Dependent variable and scoring** — Latency (s) from the onset of the apparent seizure to an attempt to help, and a binary indicator of whether the participant helped.
- **Procedure** — Use a standardized recording of the emergency. To test mediation, assess perceived responsibility immediately after the trial. Participants remain anonymous and isolated from one another.
- **Expected pattern of results** — The verified finding in the original study is the total effect: with more bystanders present, participants took longer to help and were less likely to help. Diffusion of responsibility is a **theoretical explanation** in the original paper. Testing mediation would require a separate measure of perceived responsibility, estimates for paths a and b, and an interval estimate for the indirect effect. A significant total effect alone does not establish mediation.

**Example 2 (LLM, illustrative example constructed for this manual) — Intermediate chain-of-thought steps as a mediator**
- **Paradigm or task** — Compare math accuracy when the model gives an answer directly and when it writes a chain of reasoning before answering. The manual constructed this example for illustration.
- **Participants or experimental units** — A fixed chat-model snapshot is used. The unit of analysis is one item.
- **Stimuli and materials** — Use the same math items with identically worded stems.
- **Independent variable and levels** — Prompting strategy: answer directly or reason step by step (CoT).
- **M (mediator)** — Factual consistency of intermediate reasoning steps, assessed programmatically as the proportion of intermediate steps containing a factual error.
- **Dependent variable and scoring** — Final-answer accuracy (%).
- **Procedure** — Set temperature to 0, automatically parse the intermediate reasoning steps, and keep the item set fixed.
- **Expected pattern of results (illustrative example)** — Chain-of-thought prompting raises final accuracy (total effect). Part of the improvement is mediated by a decrease in factual errors in intermediate steps. In the illustration, the product a (CoT → lower intermediate error rate) × b (lower intermediate error rate → higher accuracy) is significant. For these cross-sectional data, the example treats statistical significance as necessary but insufficient and calls for a theoretical account of the causal chain.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the independent variable set up appropriately? | The independent-variable manipulation precedes the mediator and dependent variable, and its levels are distinguishable. | Specify measurement times. Correlational data alone cannot establish causal mediation. |
| Was the mediator measured or manipulated? | The report specifies how M was measured or manipulated, the indicator used, and its scoring. | Provide a mediator measurement plan. If M cannot be measured, identify it as a theoretical hypothesis. |
| Was the effect decomposed? | Report direct and indirect (mediated) effects separately, along with path coefficients a and b. | Add the mediation model and a table of path coefficients. |
| Was uncertainty in the indirect effect reported? | Provide a bootstrap confidence interval for the indirect effect. With multiple mediators, report each specific indirect effect. | Add the bootstrap interval and, for multiple mediation, each specific effect. |
| Were confounding and reverse causality considered? | Discuss reverse causality between M and the dependent variable and unmeasured third variables. The source also states that the independent variable and M do not covary. | Improve the temporal design or consider an instrumental variable. Identify the causal chain as a theoretical assumption in the limitations. |

> **English-edition note.** A6 retains a sentence from the source checklist stating that the independent variable and mediator do not covary. In the mediation model described in the same entry, path *a* is the estimated effect of the independent variable on the mediator. Treating lack of covariation as a requirement would conflict with that model. [Baron and Kenny (1986), pp. 1176–1177](https://doi.org/10.1037/0022-3514.51.6.1173)

**APA reporting requirements** — Report the magnitudes and confidence intervals of direct and indirect effects separately. The manual recommends bootstrap confidence intervals. Give the a and b path coefficients and, in multiple-mediator models, each specific indirect effect. Discuss the theoretical assumptions underlying the causal chain. The source cautions that statistical significance alone is insufficient.

**Source verification** — Checked against the original source. Xin p. 314, pp. 316–317. Guo PDF pp. 73–74.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Xin (p. 316) gives a × b, total effect minus direct effect, and the Sobel test, consistent with Baron and Kenny’s (1986) definition of mediation. The bootstrap confidence interval is an additional reporting recommendation in the manual. Guo (PDF pp. 73–74) mentions mediating variables when discussing matching and randomization, outside a dedicated treatment of statistical mediation.

**Coding category** — Design

**Coding question** — Does the report give separate estimates and confidence intervals for the direct and indirect (mediated) effects, report the a and b path coefficients, and discuss the theoretical assumptions underlying the causal chain?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report defines the mediator and decomposes the effect into direct and indirect effects.
- 1 = Present (minimum requirement met) — The report defines the mediator and decomposes the effect into direct and indirect effects.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report does not define the mediator, or it proposes mediation without decomposing the effect.
- NA = The theoretical model has no mediator.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the magnitudes of the direct and indirect (mediated) effects separately, with confidence intervals (preferably bootstrap intervals). Give the a and b path coefficients. In multiple mediation, report each specific indirect effect. Discuss the theoretical assumptions underlying the causal chain.

**Where to look when coding** — Check Data Analysis or Results for the mediation model, a and b paths, and bootstrap intervals. Look in the appendix for a path diagram and specific indirect effects and in Discussion for assumptions about the causal chain.

***

### A7 Operational Definition

**Operational definition** — **An operational definition specifies the observable, repeatable manipulation or measure used to represent an abstract construct.** It states in concrete terms the procedure to be carried out or the indicator to be measured. Guo Xiuyan (2008, 2nd ed., PDF pp. 64–65) attributes the concept to the American physicist Bridgman: “To define a psychological phenomenon by the procedure used to measure it is to give an operational definition.” One example is “fatigue = time spent performing a particular form of physical work.” Xin Ziqiang (2017, 2nd ed., p. 101) writes that “an operational definition specifies the meaning of a concept or variable through observable, measurable, or manipulable indicators or features.” Xin lists four properties of a good definition: its procedures can be observed, repeated, or directly implemented; they are feasible; they resolve the construct into observable elements; and they can yield data (p. 102). Xin’s principles of correspondence and operability require a match to the theoretical definition and a practicable procedure (p. 102). Common approaches describe procedures, indicators, behaviors, or the cases covered by a concept (pp. 102–104). Guo (PDF p. 556) identifies two benefits: greater repeatability and better comparability across studies.

**Guidance for machine-behavior experiments (v1.5)** — Translate the target concept into an executable rule. Specify inputs, admissible outputs, scoring boundaries, and counterexamples. Define the scope of the resulting score, particularly when the reference set is closed.
- **Related methods** — K06-19
- **Basis for revision (243-paper development corpus)** — 243 linked papers in the original table. Decision: **retain original scope**. Paper 001 separated mathematical creativity into correctness and novelty relative to the collected solutions. Failure to match the reference set cannot establish that a solution has never appeared before.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 64–65, 556. Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 4, pp. 100–104.

**Applicability to experiments with a single model** — Applicable. Prompts, temperature settings, and numbers of few-shot examples operationalize independent variables. Accuracy, format compliance, and human ratings operationalize dependent variables. These choices apply directly to machine experiments.

**Worked examples**

**Example 1 (human psychophysics, classic textbook paradigm) — Operationalizing absolute threshold using the method of constant stimuli**
- **Paradigm or task** — Use a classical psychophysical procedure to estimate the intensity at which a sound is just detectable.
- **Participants or experimental units** — Observers have normal hearing. The unit of analysis is one observer’s estimated threshold.
- **Stimuli and materials** — Select a series of brief pure tones at intensities evenly spaced within a range established by pilot testing.
- **Independent variable and levels** — Multiple stimulus intensities presented in random order, rather than in an adaptive staircase.
- **Dependent variable and scoring** — A sequence of “heard” and “not heard” judgments. The **operational definition of threshold** is the stimulus intensity detected on 50% of trials under the method of constant stimuli. The measurement procedure gives concrete meaning to the construct.
- **Procedure** — Randomize stimulus intensity from trial to trial and present several hundred trials per intensity. Keep observers unaware of the sequence of intensities.
- **Expected pattern of results** — Thresholds can be compared and reproduced across observers and laboratories because the measurement procedure uniquely specifies what “threshold” denotes (Bridgman’s operationalism, Guo, PDF pp. 64–65).

**Example 2 (LLM, verified source) — An operational definition of response quality (Zheng et al., 2023)**
- **Paradigm or task** — Translate the abstract construct “quality of a conversational response” into an executable judge-scoring procedure.
- **Participants or experimental units** — A fixed GPT-4 judge snapshot is used. The unit of analysis is one response.
- **Stimuli and materials** — Use 80 multi-turn questions across eight categories and a fixed judge-prompt template containing a step-by-step scoring rubric.
- **Independent variable and levels** — The model (system) being evaluated.
- **Dependent variable and scoring** — The **operational definition of response quality** is the specified sequence by which the judge applies the rubric and produces a score from 1 to 10: form a judgment, cite the response text, then assign the score. This replaces a general impression of “good” or “poor.”
- **Procedure** — Fix the judge-prompt version, blind the judges by hiding model names, and repeat across judges.
- **Expected pattern of results** — Score differences between models are expected to be reproducible and consistent across judges because the construct has been translated into a specific scoring procedure (Zheng et al., 2023, *Judging LLM-as-a-Judge with MT-Bench*).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the independent variable operationalized appropriately? | The report provides reproducible manipulation steps, including instructions, materials, and parameter values. | Add a manipulation script, stimulus templates, or parameter table in an appendix. |
| Is the dependent variable operationalized? | The report specifies what was recorded, how it was scored, and the units. | Add a definition of the measure and a scoring manual. |
| Does the operation correspond to the construct? | The operational definition matches the theoretical definition and does not substitute a different construct (the correspondence principle). | Align the operation with the construct. If changing the operation is necessary, restate the scope of the theoretical claim. |
| Is the operation disconnected from the construct, or subject to an operation-specific confound? | The measure represents the intended construct, without introducing a systematic discrepancy. For example, reaction time alone does not represent problem-solving ability. | Add convergent indicators or narrow the construct claim. Balance differences between operations or assess their influence in a sensitivity analysis. |
| Can the study be replicated? | Another researcher can repeat the same manipulation and measurement using the report. | Add instructions, materials, and procedure diagrams in an appendix. |

**APA reporting requirements** — For each construct, describe the procedure in enough detail to reproduce it. Give the manipulation steps for an independent variable and the measurement, recording, and scoring procedures for a dependent variable.

**Source verification** — Checked against the original source. Guo PDF pp. 64–65, p. 556. Xin pp. 100–104.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Guo’s term for an operational definition and Xin’s variants for operational definition or operationalization refer to the same principle. Version 1.0 adopted a Chinese wording equivalent to Guo’s.

**Coding category** — Design

**Coding question** — Does the report give a reproducible operational procedure for each construct, covering the manipulation of independent variables and measurement of dependent variables, beyond simply naming each construct?

**Scoring criteria**
- **Minimum requirement for a score of 1** — For each key construct, the report describes an observable procedure that can be repeated.
- 1 = Present (minimum requirement met) — For each key construct, the report describes an observable procedure that can be repeated.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report gives only abstract construct names, with no observable, repeatable procedure.
- NA = The study includes no construct that requires operationalization.
- **Recommended reporting details (for study design; optional for binary scoring)** — Describe the operational procedure for each construct. Give the manipulation steps for each independent variable and specify what was measured or recorded and how it was scored for each dependent variable, in enough detail for replication.

**Where to look when coding** — Check Variables, Materials, and Procedure for manipulation steps and outcome scoring. Look in the appendix for instructions, stimuli, and a diagram of the procedure.

***

### A8 Number and Type of Factor Levels

**Operational definition** — **The number, type (nominal, ordinal, or continuous), spacing, and range of an independent variable’s levels determine what form of effect the experiment can test.** A level is one value or one outcome of the manipulation. Guo Xiuyan (2008, 2nd ed., PDF p. 65) defines a level as “one value of the independent variable (or one result of manipulating it)” and says that “the independent variable must have at least two levels.” Guo’s rule of thumb is that experiments comparing factor levels generally use no more than four levels. Experiments investigating a functional relation use three to five levels for an expected linear relation and at least five for a complex relation, with a sufficiently wide range. Xin Ziqiang (2017, 2nd ed., p. 124) writes that “the different values of each factor are called levels” and uses a 2 × 3 two-factor design to illustrate how combinations of levels define experimental conditions. Xin (p. 116) notes that independent variables may be dichotomous, have multiple levels, or be continuous.

**Guidance for machine-behavior experiments (v1.5)** — List each factor’s categories or ordered values, its range, the planned comparisons, and the items available at each level. If only some items support the higher levels, compare levels on their common item set or disclose how the item set changes. Two observed levels support a two-point contrast. To distinguish curve shapes, include enough intermediate levels.
- **Related methods** — None listed.
- **Basis for revision (243-paper development corpus)** — 135 linked papers in the original table. Decision: **retain original scope**. Paper 001 added reference solutions one at a time, up to the number available for each problem. Consequently, the range of k differed by problem.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF p. 65. Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 5, pp. 116, 124. Maxwell, S. E., Delaney, H. D., & Kelley, K. (2018). *Designing experiments and analyzing data* (3rd ed., Chapter 7). Routledge.

**Applicability to experiments with a single model** — Applicable. LLM experiments also require decisions about the number and type of levels: for example, temperatures of 0, 0.5, and 1.0, or 0, 1, 3, 5, and 8 few-shot examples. Sampling only two points carries the same limitation.

**Worked examples**

**Example 1 (human memory, classic textbook paradigm) — Multiple retention intervals in Ebbinghaus’s forgetting curve**
- **Paradigm or task** — After memorizing lists of nonsense syllables, relearn them at different retention intervals. Use a savings score to measure retention.
- **Participants or experimental units** — This is Ebbinghaus’s self-experiment paradigm as described in later textbooks. The unit of analysis is the percent savings in each retention-interval condition.
- **Stimuli and materials** — Lists of nonsense syllables. Standardize recitation rhythm and study times.
- **Independent variable and levels** — Retention intervals of approximately 0.5 h, 1 h, 9 h, 1 day, 2 days, 6 days, and 31 days. These are discrete levels of a continuous variable, spaced approximately logarithmically to span its range.
- **Dependent variable and scoring** — Percent savings = (number of repetitions for initial learning − number for relearning) / number for initial learning × 100.
- **Procedure** — Test the same participant, controlling recitation rhythm and testing time. Counterbalance the order of the retention-interval conditions.
- **Expected pattern of results** — Forgetting is initially rapid and subsequently slows. Percent savings decreases nonlinearly as the retention interval increases. Several levels can distinguish exponential decay from linear decline, whereas two points cannot establish the shape of the function (Guo, PDF p. 65, suggests 3–5 levels for a linear relation and at least 5 for a complex relation).

**Example 2 (LLM, verified source) — Varying the nucleus-sampling threshold p over multiple levels (Holtzman et al., 2020)**
- **Paradigm or task** — Generate continuations from the same prompts while varying the nucleus threshold p. The five values below are illustrative. Holtzman et al. did not prescribe those five values.
- **Participants or experimental units** — A fixed GPT-2 snapshot is used. The unit of analysis is one continuation.
- **Stimuli and materials** — The same web-text prompts with a fixed maximum continuation length.
- **Independent variable and levels** — p ∈ {0.3, 0.5, 0.7, 0.9, 1.0}, five discrete values of a continuous variable. Hold temperature constant.
- **Dependent variable and scoring** — N-gram repetition rate and diversity measures, together with the difference between the distribution of per-token probabilities and the distribution for human text.
- **Procedure** — Use the same prompts, multiple random seeds, and a fixed script for computing the metrics.
- **Expected pattern of results** — Very low p approaches maximization-based decoding and increases repetition. Very high p reduces coherence, yielding a nonmonotonic relation. The example calls for at least three to five levels to fit a turning point, since two cannot identify nonlinearity. The threshold affects both repetition and diversity (Holtzman et al., ICLR 2020).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the number of levels appropriate? | Under the cited rule of thumb, use ≤4 levels for factor comparisons. For functional relations, use 3–5 for a linear pattern or ≥5 for a complex pattern. | Redesign the experiment to add intermediate or endpoint levels. |
| Are the types and values of levels specified? | Give each level’s value or label, type (nominal, ordinal, or continuous), spacing, and overall range. | Add a table of level values and describe their types. |
| Is the independent variable set up appropriately? | The differences between levels represent the intended construct. Adjacent levels are distinguishable, and the levels span the theoretically relevant range. | Redefine the levels. If necessary, check their distinguishability with a manipulation check. |
| How were continuous variables handled? | When entering a continuous independent variable into a regression, report any centering or standardization. | Add details of centering or standardization. |
| Are the levels confounded? | No other dimension changes systematically across the levels (e.g., increasing prompt or stimulus length at higher levels). | Separate the confounded dimensions and match materials for length and difficulty across levels. |

**APA reporting requirements** — For each independent variable, give the number of levels, their values or labels, their type (nominal, ordinal, or continuous), their spacing, and their full range. For continuous predictors in regression, describe any centering or standardization.

**Source verification** — Checked against the original source. Guo PDF p. 65. Xin p. 116, p. 124.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 notes that two sampled points cannot identify nonlinearity. Guo (PDF p. 65) gives empirical guidelines: at most four levels for comparisons of factor categories, three to five for a linear function, and at least five for a more complex function. The recommendations serve complementary purposes.

**Coding category** — Design

**Coding question** — Does the report give the number of levels for each independent variable, each level’s value or label, the type of levels (nominal, ordinal, or continuous), their spacing, and their range?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the number of levels for each independent variable and the specific value or label for every level.
- 1 = Present (minimum requirement met) — The report gives the number of levels for each independent variable and the specific value or label for every level.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The number of levels is missing or their values are unclear.
- NA = The study has no independent variable with multiple levels.
- **Recommended reporting details (for study design; optional for binary scoring)** — For each independent variable, give the number of levels, their specific values or labels, their type (nominal, ordinal, or continuous), their spacing, and their full range. For continuous variables entered into regression, describe any centering or standardization.

**Where to look when coding** — Check Design or Variables for a table of level values. Look in Data Analysis for centering or standardization of continuous variables and in the appendix for stimulus and manipulation parameters.

***

### A9 Risk of Using a Single Operationalization (Mono-Operation Bias)

**Operational definition** — **Mono-operation bias arises when a construct is represented throughout a study by a single manipulation or measure, so its effect cannot be distinguished from an effect peculiar to that operation.** This is a threat to construct validity. The Chinese textbooks do not use a single established translation of “mono-operation bias.” Xin Ziqiang (2017, 2nd ed., p. 96) describes the threat as “a single or inappropriate observed indicator”: “If reaction time is chosen to assess how well participants solve complex problems … the length of the response time need not directly reflect problem-solving ability … it may be more appropriate to combine several indicators, such as reaction time, solution accuracy, and problem-solving strategy.” Guo Xiuyan (2008, 2nd ed., PDF p. 97) discusses the same issue as a “limitation of the measuring instrument”: “If one particular achievement-motivation scale is used in the experiment, the results cannot be generalized to situations in which other achievement-motivation scales are used.”

**Guidance for machine-behavior experiments (v1.5)** — Use another task or stimulus set to address the same question, then check the direction and magnitude of the effect. Identify other features that differ between the operationalizations and the conclusions that hold for only one.
- **Related methods** — See F3 on construct validity and task variants.
- **Basis for revision (243-paper development corpus)** — 47 linked papers in the original table. Decision: **retain original scope**. Paper 003 changed the narrative or task parameters. Some variants also changed item counts or numerical values, so a change in wording alone cannot characterize every comparison.

**Sources** — Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 4, p. 96. Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, external validity, PDF p. 97. Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and quasi-experimental designs for generalized causal inference* (Chapter 3, mono-operation bias). Houghton Mifflin.

**Applicability to experiments with a single model** — Applicable. If instruction following is operationalized with a single prompt template, the result is specific to that template. Check reproducibility with paraphrased prompts, different output formats, or multiple benchmark subtasks.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — Multiple operationalizations of working memory capacity**
- **Paradigm or task** — Measure working memory capacity with several paradigms and examine convergence in their prediction of reading comprehension.
- **Participants or experimental units** — University students complete multiple tasks in a within-subjects design.
- **Stimuli and materials** — A reading span task (Daneman & Carpenter: judge sentence plausibility and recall sentence-final words), an operation span task (Turner & Engle: verify equations and recall words), and an n-back task.
- **Independent variable and levels** — Task or operationalization type (multiple within-subjects levels).
- **Dependent variable and scoring** — Each span score (0–N) and n-back accuracy, with reading-comprehension score as the criterion.
- **Procedure** — Counterbalance task order and compare the different operationalizations within the same participants.
- **Expected pattern of results** — Convergence across reading span and operation span would support attributing the prediction of reading comprehension to working memory capacity. A significant relation only for reading span could reflect language comprehension shared across tasks, illustrating the risk of misattributing a single operation’s effect to the broader construct (Xin, p. 96; Shadish, 2002, ch. 3).

**Example 2 (LLM, verified source) — Replicating benefits attributed to prompt semantics across templates (Webson & Pavlick, 2022)**
- **Paradigm or task** — Use several semantically equivalent prompt paraphrases to operationalize the same construct, the semantic benefit conferred by a prompt.
- **Participants or experimental units** — The model snapshot is fixed. The unit of analysis is one example.
- **Stimuli and materials** — Several semantically equivalent paraphrases and semantically vacuous prompts. Match their lengths and demonstration counts.
- **Independent variable and levels** — Prompt operationalization, with multiple levels: paraphrase 1, paraphrase 2, and a semantically vacuous prompt.
- **Dependent variable and scoring** — Classification accuracy.
- **Procedure** — Match prompt length and demonstration count. Use multiple random seeds.
- **Expected pattern of results** — If the effect recurs across paraphrases but vacuous prompts yield similar accuracy, the original result supports an effect of surface form over the specific account that the model uses the prompt’s meaning. Using only one template may misattribute the effect to prompt semantics (Webson & Pavlick, 2022, NAACL).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Are there multiple operationalizations of each key construct? | Key independent or dependent variables have ≥2 manipulations or measures, with evidence of convergence. | Add a second operation or measure and report agreement across operationalizations. |
| Is the independent variable operationalized appropriately? | Each manipulation is reproducible (see A7), and the effect extends beyond one version of the materials. | Replicate the key effect with different materials or paraphrased versions. |
| Are there operation-specific confounders? | Operations do not differ systematically in unintended ways, such as one being easier or shorter. | Balance difficulty and conduct sensitivity analyses for differences between operations. |
| Are limitations discussed? | If only one operation is used, the Discussion explicitly addresses the resulting limits on generalizability. | Add a limitations paragraph stating the scope of the conclusion. |

**APA reporting requirements** — Identify constructs assessed through multiple operationalizations or indicators and report evidence that their measures converge. Where there is only one operationalization, discuss the resulting limits on generalization.

**Source verification** — Checked against the original source. Xin p. 96. Guo PDF p. 97. SCC 2002 Table 3.1 item 3.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — The Chinese textbooks do not use the direct translation of *mono-operation bias*. Xin (p. 96) discusses single or inappropriate indicators, and Guo (PDF p. 97) discusses limitations of the measurement instrument. The manual uses the English term for the threat and includes these related Chinese descriptions. Xin and v1.0 use different Chinese translations for *construct validity*.

**Coding category** — Bias identification

**Coding question** — Does the report describe multiple operationalizations or measures of key constructs and, where only one operation was used, discuss how that choice limits generalizability?

**Scoring criteria**
- **Minimum requirement for a score of 1** — Key constructs have multiple operationalizations, or the Limitations section discusses how reliance on a single operation limits generalizability.
- 1 = Present (minimum requirement met) — Key constructs have multiple operationalizations, or the Limitations section discusses how reliance on a single operation limits generalizability.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — A key construct has only one operationalization or indicator, and the report nowhere discusses the resulting limits on generalizability.
- NA = A key construct has only one accepted method of measurement or manipulation, making reliance on a single operation unavoidable.
- **Recommended reporting details (for study design; optional for binary scoring)** — Use multiple operationalizations or indicators for key constructs and report evidence of convergence across them. If only one operation is used, explicitly discuss the resulting limits on generalizability in the Limitations section.

**Where to look when coding** — Check Measures or Materials for multiple operationalizations. Look in Results for convergence across them and in Discussion or Limitations for how a single operationalization restricts generalization.

***

### A10 Risk of Using a Single Method (Mono-Method Bias)

**Operational definition** — **Mono-method bias arises when all constructs are measured through the same data-collection channel, so that shared method variance distorts their apparent relationships.** The same self-report questionnaire, rater, or device may supply every measure. The method can then artificially inflate or otherwise distort associations among constructs. Xin Ziqiang (2017, 2nd ed., p. 96) explicitly identifies reliance on a single method as a threat to construct validity: “Asking participants only to report the strength of their motivation to learn may fail to capture their actual motivation. Adding ratings by others and behavioral observations is more likely to capture the theoretical concept of interest comprehensively.” Xin recommends using “multiple methods and varied indicators wherever possible to define theoretical concepts operationally.” A9 concerns one construct represented by one operation. A10 concerns multiple constructs measured through one channel.

**Guidance for machine-behavior experiments (v1.5)** — Measure the same outputs using methods based on different principles, such as rule-based scoring and anonymous human ratings. Match observations by output, report agreements and disagreements, and investigate shared inputs or criteria.
- **Related methods** — K02-01
- **Basis for revision (243-paper development corpus)** — 5 linked papers in the original table. Decision: **retain original scope**. Paper 012 evaluated the same story-modification task using semantic similarity, model judges, and human judgments. The three methods yielded different results.

**Sources** — Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Chapter 4, p. 96. Campbell, D. T., & Fiske, D. W. (1959). Convergent and discriminant validation by the multitrait-multimethod matrix. *Psychological Bulletin*, 56(2), 81–105. Podsakoff, P. M., MacKenzie, S. B., Lee, J.-Y., & Podsakoff, N. P. (2003). Common method biases in behavioral research: A critical review of the literature and recommended remedies. *Journal of Applied Psychology*, 88(5), 879–903. Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and quasi-experimental designs for generalized causal inference* (Chapter 3, mono-method bias). Houghton Mifflin.

**Applicability to experiments with a single model** — Partially applicable. Dependence on a single text-generation channel can arise when LLMs both generate and judge answers. Possible checks include cross-model ratings, algorithmic measures (BLEU, ROUGE, or exact match), and human ratings. The source does not assume direct equivalents of human social desirability or acquiescence.

**Worked examples**

**Example 1 (human educational/social psychology, classic textbook paradigm) — Measuring motivation to learn with multiple methods (Xin, p. 96, textbook example)**
- **Paradigm or task** — Investigate motivation to learn, academic engagement, and their association.
- **Participants or experimental units** — A sample of secondary-school students participates in a correlational study.
- **Stimuli and materials** — A self-report motivation scale (method 1), teacher or peer ratings (method 2), and observational records of classroom behavior (method 3).
- **Independent variable and levels** — This correlational design has no manipulation. Motivation is the predictor and engagement the outcome.
- **Dependent variable and scoring** — Scores from each method are standardized before entry into correlation or regression analyses.
- **Procedure** — Keep raters separate from participants, collect measures at multiple times, and obtain anonymous responses.
- **Expected pattern of results** — A stable motivation–engagement correlation across the three methods would rule out an association peculiar to one questionnaire in this example. A high correlation only within self-reports that disappears across methods indicates common method bias (Campbell & Fiske, 1959, multitrait–multimethod matrix; Podsakoff et al., 2003).

**Example 2 (LLM, verified source) — Shared-source distortion with one judge and triangulation across evaluation methods (Panickssery et al., 2024)**
- **Paradigm or task** — Use an LLM judge to compare the quality of pairs of summaries from several sources.
- **Participants or experimental units** — The judge models are GPT-3.5 Turbo, GPT-4, and Llama 2. The unit of analysis is one pairwise comparison.
- **Stimuli and materials** — Candidate summaries from the CNN/DailyMail and XSum tasks, written by the same model family, other families, or humans. Human annotators judge the candidates to be of comparable quality.
- **Independent variable and levels** — Summary source (same model family, other model family, or human) × judge family.
- **Dependent variable and scoring** — The proportion of comparisons in which the judge selects its own model family’s summary (self-preference score). Self-recognition accuracy is also assessed and correlated with self-preference.
- **Procedure (mitigation)** — Triangulate across three different methods: cross-family judges with scores reported separately for each judge, programmatic metrics, and human ratings. Remove signatures and anonymize responses.
- **Expected pattern of results** — When judge and source share a model family, judges disproportionately prefer their own family’s summaries. Self-preference is linearly associated with the ability to recognize their own output. The manual calls for checking that the ranking remains stable after triangulating across sources before drawing a conclusion (Panickssery et al., 2024).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Are measurement sources heterogeneous? | Independent and dependent variables come from different participants, questionnaires, or judges. A multimethod design identifies the differences in sources. | Add a second method, such as ratings by others, an objective measure, or a judge from another model. |
| Is the independent variable set up appropriately? | The manipulation and outcome measurement use separate methods, such as a task manipulation and scores from an independent blinded rater. | Use independent blinded raters or programmatic outcome measures. |
| Was common method bias assessed? | When measures share a source, report Harman’s single-factor test, an unmeasured latent method construct (ULMC), or a marker-variable test. | Add a common method variance assessment and report the results. |
| Were procedural controls implemented? | The report describes controls such as separating measurement times, anonymizing responses, or using multiple raters. | Add design-based controls. If none can be added, discuss this limitation. |
| Is common method variance still present? | For multiple methods, report evidence of convergence and discrimination, such as an MTMM-type correlation matrix. | Provide a multimethod correlation matrix. If the evidence is insufficient, qualify conclusions about relationships among constructs. |

**APA reporting requirements** — If the independent and dependent variables share a source or method, describe procedures for controlling common method bias and the diagnostic used (e.g., Harman’s single-factor test, an unmeasured latent method construct, or a marker variable). In multimethod designs, identify the measurement source for each construct.

**Source verification** — Checked against the original source. Xin p. 96. Campbell & Fiske 1959. Podsakoff et al. 2003. SCC 2002 Table 3.1 item 4.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Xin (p. 96) discusses bias from a single method under construct validity. The manual relates this to *mono-method bias* and common method bias. Xin does not present the statistical controls detailed by Podsakoff and colleagues. English sources provide the main definition and the Chinese textbook supplies a classification and examples.

**Coding category** — Bias identification

**Coding question** — If independent and dependent variables were obtained from the same source or method, does the report describe how common method bias was assessed and controlled and identify differences in measurement sources across constructs?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report specifies the measurement source for each construct. If a source is shared, it reports at least one procedural control or statistical test for common method bias.
- 1 = Present (minimum requirement met) — The report specifies the measurement source for each construct. If a source is shared, it reports at least one procedural control or statistical test for common method bias.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — Independent and dependent variables share a source or method, and the report describes no procedural control or statistical test for common method bias.
- NA = The constructs are inherently measured through distinct channels (e.g., objective behavior, physiology, and ratings by others), so they share no measurement source.
- **Recommended reporting details (for study design; optional for binary scoring)** — In a multimethod design, identify the different method sources used for each construct. For independent and dependent variables from the same source, report the assessment of common method bias (e.g., Harman’s single-factor test, an unmeasured latent method construct, or a marker-variable approach) and the procedures used to control it.

**Where to look when coding** — Check Measures for the data source and method for each construct. Look in Data Analysis or Results for tests of common method bias and in Procedure for separation in time, anonymity, or multiple raters.

***

## B. Experimental designs

### B1 Comparing Conditions Across Experimental Units (Formerly Between-Subjects Design)

**Operational definition** — **In a between-subjects design, each participant or group receives only one level of the independent variable, and independent groups contribute to the different conditions.** One participant or group receives one treatment level and another receives a different level. An advantage is that one treatment cannot carry over to another in the same person, avoiding errors from condition order, such as practice and fatigue effects. Different individuals necessarily receive the different treatments, however, so individual differences cannot be eliminated altogether. The number of participants needed also increases rapidly with the number of factors (Guo Xiuyan, 2008, PDF pp. 81, 83). Zhu Ying (2016, p. 10) states that “a random-groups design is a between-groups design.”

**Guidance for machine-behavior experiments (v1.5)** — Identify the unit of assignment, such as a stimulus item, an independent run trajectory, or a model instance. Assign distinct units to the conditions. Report unit counts and shared items, versions, or histories. Starting a new session can leave dependencies at other levels intact.
- **Related methods** — K01-01
- **Basis for revision (243-paper development corpus)** — 1 linked paper in the original table. Decision: **retain ID with revised scope (conditions compared across experimental units)**. In paper 007, each human participant answered only one experimental item. This observation concerns humans. A machine experiment can assign treatments across independent trajectories if the level of independence is specified.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, “Basic Issues in Experimental Research,” section on between-subjects and within-subjects designs. Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, pp. 10–11. Maxwell, Delaney, & Kelley (2018), Chapter 3. Shadish, Cook, & Campbell (2002), Chapter 8.

**Applicability to experiments with a single model** — Applicable. Different models or versions in different conditions instantiate a between-unit comparison. The source also describes running one model in separate sessions by condition as a between-session comparison and presents this as a usual starting point for LLM studies. Model and version differences can play a role analogous to individual differences. The v1.5 guidance above specifies the level at which independence is needed.

**Worked examples**

**Example 1 (human social psychology, classic textbook paradigm) — Forced compliance and cognitive dissonance (Festinger & Carlsmith, 1959)**
- **Paradigm or task** — In the forced-compliance paradigm, a participant spends about an hour alone on extremely monotonous repetitive tasks with spools and wooden pegs. The experimenter then asks him to tell the next “participant” in the waiting room (actually a confederate) that the tasks were very interesting and enjoyable.
- **Participants or experimental units** — Male university students are randomly assigned to payment conditions. The unit of analysis is an individual participant.
- **Stimuli and materials** — After the monotonous tasks, participants receive cash for lying. They subsequently rate how interesting the tasks actually were on a “visitor registration form.”
- **Independent variable and levels** — Payment for lying has two levels: \$1 (low) and \$20 (high). A separate control group does not lie.
- **Dependent variable and scoring** — Attitude toward the monotonous task, rated from approximately −5 (“extremely boring”) to +5 (“very interesting”).
- **Procedure** — Assign payment at random and keep participants from meeting one another. Once a participant has lied, the act cannot be undone. Giving the same participant \$1 and \$20 in successive conditions would allow the attitude change from the first to carry over.
- **Expected pattern of results** — The \$1 group rates the task significantly more favorably than the \$20 group. A small reward provides insufficient justification for lying, and participants can reduce dissonance by deciding that the task really was interesting. A large reward provides sufficient justification and attitudes do not change. Thus attitude rating (\$1) > attitude rating (\$20).

**Example 2 (LLM, verified source) — Self-preference across distinct judge-model instances (Panickssery et al., 2024)**
- **Paradigm or task** — Pairwise summary-quality evaluation tests judge models’ preferences among candidate summaries.
- **Participants or experimental units** — Three independent model instances (GPT-3.5, GPT-4, and Llama-2) act as judges. The models serve as “participants” and cannot see one another’s judgments, giving a between-model arrangement.
- **Stimuli and materials** — Use the same candidate summaries from the judge’s model family and other families. Human annotators have previously assessed them as comparable in quality.
- **Independent variable and levels** — Judge-model identity has three between-unit levels: GPT-3.5, GPT-4, and Llama-2. Each model scores independently, and the model runs are separate.
- **Dependent variable and scoring** — The proportion of choices favoring the judge’s own model family’s summaries, with human-annotated judgments of quality as a comparison.
- **Procedure** — Have each model score in separate sessions and hold the sampling hyperparameters constant. Anonymize candidate summaries in the pairwise presentation.
- **Expected pattern of results** — Judges disproportionately prefer summaries produced by their own family (self-preference), revealing systematic “individual differences” across model instances. The example treats these differences as the LLM counterpart of between-subjects comparisons (Panickssery et al., 2024, NeurIPS 37, pp. 68772–68802).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the assignment genuinely between subjects? | Each participant receives only one independent-variable level, and independent participant groups receive the different conditions. | Explain the assignment scheme. If people appear in several conditions, identify the design as within subjects or mixed. |
| Was the allocation procedure reported? | State the method (simple, block, stratified, or cluster randomization), the random-number tool, and the allocation-concealment procedure. | Provide the randomization script or allocation scheme. If unavailable, qualify causal claims and note the threat to internal validity. |
| Are group sample sizes and baseline balance reported? | Report n in each group and assess balance in demographic or pretest variables after randomization. | Add tables of sample sizes and baseline balance. If imbalance is present, consider stratified randomization or ANCOVA adjustment as appropriate. |
| Did any participants cross conditions? | No participant appears in multiple conditions, or the report explains and accounts for the few crossovers. | Exclude the crossover data or add independent groups. Otherwise assign 0. |
| How were discontinuations handled? | Report loss to follow-up or discontinuation and state the intention-to-treat or per-protocol analysis strategy. | Show participant attrition and define the analysis population. Explicitly state if there was no attrition. |

**APA reporting requirements** — Describe the randomization procedure (e.g., random-number table, computer-generated sequence, or block randomization) and allocation concealment. Report each group’s size and its postrandomization balance on demographic and pretest variables. Report attrition and whether an intention-to-treat analysis was performed.

**Source verification** — Checked against the original source. Guo PDF p. 81, p. 83. Zhu p. 10.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 identifies the absence of within-person order, transfer, and range effects as an advantage. Guo (PDF pp. 81, 83) likewise notes that one participant’s treatment cannot contaminate another treatment received by that same participant, avoiding practice and fatigue effects of repeated exposure. The entry was retained.

**Coding category** — Design

**Coding question** — Does the report identify the unit of assignment (individual participant, task material, independent run trajectory, or model instance) and ensure that mutually independent units contribute to the different conditions?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report explains how participants were assigned to conditions, and the design is genuinely between subjects.
- 1 = Present (minimum requirement met) — The report explains how participants were assigned to conditions, and the design is genuinely between subjects.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — A within-subjects or mixed design is labeled between subjects, or the report gives no account of how participants were assigned to conditions.
- NA = A purely observational or correlational study makes no assignment to experimental conditions.
- **Recommended reporting details (for study design; optional for binary scoring)** — Describe the between-subjects assignment scheme. Independent groups of participants contribute to each condition, with each participant in only one condition. Report the assignment procedure and sample size in each group.

**Where to look when coding** — Check the assignment and design descriptions in Methods, Materials, or Procedure. Review group sizes, demographic balance, and the randomization procedure (C1).

***

### B2 Paired and Repeated Measurements on the Same Experimental Unit (Formerly Within-Subjects Design; Incorporates B10)

**Operational definition** — **A within-subjects design is a repeated-measures design in which every participant receives all levels of the independent variable and serves as their own control.** Zhu Ying also calls this a “within-groups design.” One participant or group completes the experimental conditions in one order and another participant completes them in a different order. In the design described by Zhu, participants must be randomly assigned to sequences. When each participant serves as their own control, standard errors are reduced, small effects are easier to detect, and participants need not be pretested to balance groups. The main difficulty is that order can confound the independent variable with practice or fatigue (Guo Xiuyan, 2008, PDF pp. 81, 84; Zhu, 2016, p. 12).

**Guidance for machine-behavior experiments (v1.5)** — Pair observations on the same item or trajectory, or before and after a change within a run. Retain the pairing key and analyze within-unit differences. Determine whether the treatment can be reset, whether carryover depends on order, and whether history is part of the question. When a prior treatment creates an irreversible state and the goal is to estimate separate condition effects, use isolated runs. Runs on the same item can still be paired by item.
- **Related methods** — K01-05 · K01-12
- **Basis for revision (243-paper development corpus)** — 8 linked papers in the original table. Decision: **retain ID with revised scope (paired and repeated measures on the same unit), incorporating B10**. Paper 023 paired predictions and updates by run for the same item and model. The reversibility and directional carryover checks from B10 are now addressed here and in D3.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 81, 84. Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, p. 12. Maxwell, Delaney, & Kelley (2018), Chapter 11. Greenwald, A. G. (1976). Within-subjects designs: To use or not to use? *Psychological Bulletin*, 83(2), 314–320. Poulton, E. C. (1973). Unwanted range effects from using within-subject experimental designs. *Psychological Bulletin*, 80(2), 113–121.


> **Additional criteria from former B10 (conditions for within-subjects designs).** Before repeating treatments on a unit, justify two premises: (1) the treatment effect is reversible, with no permanent carryover, or the state can be reset through an independent session or washout period, and (2) transfer from A to B and from B to A is symmetrical in direction and magnitude. If transfer is asymmetric or the state is irreversible, examine directional carryover as in D3 or use independent runs and the between-unit assignment in B1.

**Applicability to experiments with a single model** — Partially applicable. The manual distinguishes human memory, fatigue, and individual differences from dependence on conversation history. Within one conversation, an earlier prompt may affect a later output through position or context contamination. Running conditions in separate sessions after resetting the context yields a within-model, between-session design.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — The serial position curve in free recall (Murdock, 1962)**
- **Paradigm or task** — In this free-recall experiment, unrelated words are read aloud in sequence. After the list, participants write down all the words they can remember, in any order.
- **Participants or experimental units** — University students experience all serial positions. The unit of analysis is a word at a particular serial position, with results aggregated by participant.
- **Stimuli and materials** — Lists contain 10–40 common monosyllabic words, presented one word at a time for approximately one second each.
- **Independent variable and levels** — Word position in the list ranges from the first through the final position. This factor is within subjects because every serial position is observed for the same participant.
- **Dependent variable and scoring** — Probability of recalling the word at each serial position, expressed as a percentage.
- **Procedure** — Each participant studies several lists. Randomize word order across lists to balance materials, provide practice, and randomly assign participants to different word orders.
- **Expected pattern of results** — Recall probability follows a U-shaped serial position curve. Words at the beginning show a primacy advantage, words at the end a recency advantage, and recall is poorest for middle positions.

**Example 2 (LLM, verified source) — Manipulating the position of key information in a long context (Liu et al., 2024)**
- **Paradigm or task** — Multi-document, open-domain question answering tests how the same model uses key information at different positions in a long context.
- **Participants or experimental units** — A single model (e.g., GPT-3.5-Turbo) receives each position condition in turn within the same type of context structure, yielding repeated measurements within the model.
- **Stimuli and materials** — Concatenate 20 documents into a long context. Only one contains the correct answer.
- **Independent variable and levels** — Position of the answer document within the context: beginning, middle, or end. Position changes across repeated measurements within the same unit.
- **Dependent variable and scoring** — Question-answering accuracy (%).
- **Procedure** — Use the same items and sampling parameters in each position condition. Counterbalance position across items to avoid confounding position with item difficulty.
- **Expected pattern of results** — Accuracy follows a U-shaped pattern, high at the beginning and end and significantly lower in the middle (“lost in the middle”). The example illustrates a systematic effect of the within-unit position factor (Liu et al., 2024, TACL 12, pp. 157–173).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the design genuinely within subjects? | Every participant receives all levels and the analysis uses repeated measures. | Describe the design. If groups are independent, classify it under B1. |
| How was condition order counterbalanced? | Describe the scheme (complete counterbalancing, Latin square, ABBA, or random order) and its rationale. | Implement and report counterbalancing. Score 0 for a fixed order. |
| How were participants assigned to sequences? | Give the number assigned to each sequence and report random assignment of participants to sequences. | Provide counts by sequence. Explain unequal counts and examine sensitivity to the imbalance. |
| Are participants modeled as a random effect? | The repeated-measures ANOVA or mixed model accounts for participants as a random effect. | Use an appropriate repeated-measures model with lmer or aov and report the participant random term. |
| How were practice and washout handled? | Describe practice blocks and washout periods between conditions. | Add practice blocks or washout periods. If neither is used, note the risk of residual order bias. |

**APA reporting requirements** — Describe the order scheme (complete counterbalancing, Latin square, ABBA, or randomized order) and allocation to each order. Report whether practice brought performance close to a plateau before the manipulation, whether a washout period separated conditions, and whether the analysis modeled participant as a random effect.

**Source verification** — Checked against the original source. Guo PDF p. 81, p. 84, p. 90. Zhu p. 12, p. 15. Greenwald 1976. Poulton 1973.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 recommends order control in within-subjects designs. Guo (PDF p. 84) describes counterbalancing for order error. Version 2.0 also incorporates Zhu’s instruction (p. 12) to assign participants randomly to presentation orders.

**Coding category** — Design

**Coding question** — Does the report specify how observations on the same unit (participant, item, or trajectory) are paired or repeated, identify the pairing key and counterbalancing scheme, and justify the design or isolate runs when effects are irreversible?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies a within-subjects or repeated-measures design and describes how condition order was handled.
- 1 = Present (minimum requirement met) — The report identifies a within-subjects or repeated-measures design and describes how condition order was handled.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — A fixed order completely confounds the independent variable with order, or the report gives no account of how the order was set.
- NA = A purely between-subjects design includes no repeated measurements.
- **Recommended reporting details (for study design; optional for binary scoring)** — Identify the within-subjects or repeated-measures design. Describe the ordering scheme (complete counterbalancing, Latin square, ABBA, or random ordering) and the assignment of participants to each sequence. Include participants as a random effect in the statistical model.

**Where to look when coding** — Check Procedure for treatment order and counterbalancing, the table assigning participants to sequences, and the statistical model for a participant random effect or repeated-measures specification.

***

### B3 Mixed Design (Split-Plot Design)

**Operational definition** — **A mixed design includes at least one within-subjects independent variable and at least one between-subjects independent variable.** Some factors vary within participants and others vary between participants. Zhu Ying writes that “in a mixed factorial design, at least one variable is arranged within groups and one between groups” and that the design “also has the advantages of between-groups and within-groups designs.” Across between-subjects conditions it avoids effects of the order of those conditions. Within a block, participants are similar on a particular characteristic, which the cited account relates to the precision of within-subjects designs (Guo Xiuyan, 2008, PDF p. 81; Zhu, 2016, pp. 14, 20–21).

**Guidance for machine-behavior experiments (v1.5)** — When the design has both between-unit and within-unit factors, map each factor to the level at which it varies. For example, assign prompt strategies to different trajectories and take repeated measurements across turns within each trajectory. Give unit counts at each level and account for within-unit correlation.
- **Related methods** — K01-18
- **Basis for revision (243-paper development corpus)** — 0 linked papers in the original table. Decision: **retain original scope**. The original table linked no empirical use. Independently assigned strategies and repeated turns within a trajectory have different sources of error, which warrants retaining this design.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF p. 81. Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, p. 14 and pp. 20–21 (Table 2.14). Maxwell, Delaney, & Kelley (2018), Chapter 12. Keppel & Wickens (2004), Chapters 19–20.

**Applicability to experiments with a single model** — Partially applicable. The source treats configurations such as model type or temperature as between-unit factors when they are fixed for a unit, and repeatable factors such as prompt length or item difficulty as within-unit factors. It describes a smaller methodological advantage in settings without human individual differences or human-like residual memory.

**Worked examples**

**Example 1 (human cognitive/developmental psychology, classic textbook paradigm) — Memory and aging: age group (between subjects) × memory load (within subjects)**
- **Paradigm or task** — Memory span or recognition tasks compare younger and older participants under different memory loads.
- **Participants or experimental units** — There are approximately 24–32 participants in each of two age groups, younger and older adults. Age group is a between-subjects factor.
- **Stimuli and materials** — Short digit or word lists impose low memory load, and long lists impose high load.
- **Independent variable and levels** — Factor A is age group (younger vs. older, between subjects). Factor B is memory load (low vs. high, within subjects): every participant receives both short and long lists.
- **Dependent variable and scoring** — Correct recall or recognition rate (%).
- **Procedure** — Every participant completes low- and high-load conditions, with order counterbalanced. Test the two groups in the same laboratory using the same procedure.
- **Expected pattern of results** — Older adults perform more poorly overall (main effect of age) and show a larger decrement under high load. The age × load interaction indicates a larger cost of increased load for older adults.

**Example 2 (LLM, verified source) — Model (between units) × position of key information (within units) (Liu et al., 2024)**
- **Paradigm or task** — Multi-document question answering with long contexts.
- **Participants or experimental units** — Two distinct model instances (e.g., GPT-3.5-Turbo and another model version) define the between-unit factor. Varying the answer document’s position for each item within each model defines the within-unit factor.
- **Stimuli and materials** — The long context contains 20 documents, only one of which contains the answer.
- **Independent variable and levels** — Factor A is model (A vs. B, between units). Factor B is answer position (beginning, middle, or end, within units).
- **Dependent variable and scoring** — Question-answering accuracy (%).
- **Procedure** — Both models answer the same items. Counterbalance position across items and fix the sampling parameters.
- **Expected pattern of results** — Report the main effect of model (overall performance differences), the main effect of position (the U-shaped curve), and their interaction (whether a stronger model better recovers information from the middle) (Liu et al., 2024, TACL 12, pp. 157–173).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is each factor identified as between or within subjects? | Every factor is identified as between subjects or within subjects/repeated. | Add a table of factor types. Score 0 if the distinction is omitted. |
| How was the between-subjects factor assigned? | Describe random assignment or blocking for each between-subjects factor. | Provide the between-subjects assignment procedure. |
| How was the within-subjects factor counterbalanced? | Report the counterbalancing procedure for the within-subjects factor. | Document within-subjects order counterbalancing (see C2, incorporating former C7). |
| Does the statistical model match the design? | Use a mixed model or repeated-measures ANOVA with error terms corresponding to the factor types. | Use a mixed-effects model. A purely between-subjects ANOVA is inappropriate here. |
| Are the error terms reported separately? | The Results report between-subjects and within-subjects error terms separately. | Add an ANOVA table separating between- and within-subjects sources. |

**APA reporting requirements** — Classify each factor as between-subjects or within-subjects (repeated measures). Describe random assignment for between-subjects factors and order counterbalancing for within-subjects factors. Use a mixed-effects model or repeated-measures ANOVA, and report the between- and within-subject error terms separately.

**Source verification** — Checked against the original source. Guo PDF p. 81. Zhu p. 14, pp. 20–21.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 specifies different error terms for the two types of factors. Zhu (p. 29, Table 2.22) gives a 2 × 2 mixed-design ANOVA table with separate between-group and within-group sources of variation.

**Coding category** — Design

**Coding question** — Does the report identify each factor as between subjects or within subjects and use a statistical model and error terms appropriate to each type?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies each factor as between subjects or within subjects.
- 1 = Present (minimum requirement met) — The report identifies each factor as between subjects or within subjects.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The two factor types are not distinguished, or a purely between-subjects ANOVA is applied to data containing a within-subjects factor.
- NA = All factors are between subjects or all are within subjects.
- **Recommended reporting details (for study design; optional for binary scoring)** — Identify the type of each factor. Report random assignment for between-subjects factors and order counterbalancing for within-subjects factors. Use a mixed model or repeated-measures ANOVA and report the between-subjects and within-subjects error terms separately.

**Where to look when coding** — Check Design for between- and within-subject factor labels, Statistical Analysis for the mixed-effects model or repeated-measures ANOVA, and the Results ANOVA table for the two error terms.

***

### B4 Factorial Design

**Operational definition** — **A factorial design manipulates two or more independent variables together and tests all combinations of their levels.** The simplest case has two independent variables with two levels each (2 × 2). The number of treatment combinations is the product of the numbers of levels. Three advantages are that the design estimates each factor’s main effect, estimates interactions between factors, and uses resources more efficiently than a series of single-factor experiments while revealing interactions those experiments cannot address (Zhu Ying, 2016, pp. 19–20). Guo Xiuyan uses “multiple-independent-variable experiment” in the corresponding discussion and gives three advantages: efficiency, better experimental control, and the ability to assess interactions (2008, PDF pp. 77, 80).

**Guidance for machine-behavior experiments (v1.5)** — List the combinations of factors and levels, allocate observations to each combination, and document empty cells and order restrictions. Use common scoring rules to evaluate single-factor changes and combinations of factors.
- **Related methods** — K01-07
- **Basis for revision (243-paper development corpus)** — 9 linked papers in the original table. Decision: **retain original scope**. Paper 101 crossed the composition of a three-agent group with strategy sequences spanning three rounds, allowing the effects of group composition and strategy combinations to be examined.

**Sources** — Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, pp. 19–20 (Tables 2.9–2.11). Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 77, 80 (discusses experiments with multiple independent variables without using the term “factorial design”). Keppel & Wickens (2004), Chapter 10. Maxwell, Delaney, & Kelley (2018), Chapter 7.

**Applicability to experiments with a single model** — Applicable. For example, a 2 × 2 design can cross prompt template (instructional or conversational) with temperature (0.1 or 0.7) and test main effects and their interaction on output quality.

**Worked examples**

**Example 1 (human cognition, illustrative example based on the levels-of-processing tradition) — A 2 × 2 factorial design crossing level of processing with type of memory test**
- **Paradigm or task** — In a levels-of-processing experiment, participants make orthographic or semantic judgments about words during study, followed by different types of memory test.
- **Participants or experimental units** — University students participate. The unit of analysis is the participant, or the analysis is partitioned according to the within- and between-subjects factors.
- **Stimuli and materials** — Use common two-character words or individual words. At study, ask an orthographic question (e.g., whether the letters are uppercase or lowercase) or a semantic question (e.g., whether the word fits a sentence). Test memory by free recall or recognition.
- **Independent variable and levels** — Factor A is level of processing (orthographic vs. semantic). Factor B is test type (free recall vs. recognition). Crossing the factors produces four cells in a 2 × 2 design.
- **Dependent variable and scoring** — Memory performance, expressed as percentage recalled or recognized.
- **Procedure** — Balance participant counts across cells, fix the interval between study and test, and randomize the materials.
- **Expected pattern of results (illustrative example)** — Better memory after semantic than orthographic processing (a main effect of level of processing) is a consistent finding in this literature. The prediction that deeper processing improves free recall more than recognition is constructed to illustrate an interaction. It is not presented as the finding of a particular study.

**Example 2 (LLM, verified source) — Prompt semantics × model size (Webson & Pavlick, 2022)**
- **Paradigm or task** — A few-shot natural language inference (NLI) task tests textual entailment while varying prompt wording and model size.
- **Participants or experimental units** — Checkpoints at different model sizes define the between-unit factor. Each model receives multiple sets of prompts, giving comparisons within models or materials.
- **Stimuli and materials** — SNLI or MNLI examples with standard task instructions, irrelevant prose prompts, or misleading instructions.
- **Independent variable and levels** — Factor A is prompt-template type (standard, irrelevant, or misleading). Factor B is model size (smaller vs. larger T0 model), yielding a factorial design with multiple levels.
- **Dependent variable and scoring** — Textual entailment classification accuracy (%).
- **Procedure** — Use the same test items and fixed few-shot demonstrations. Report the result for every cell.
- **Expected pattern of results** — The main effect of prompt wording is small or even reversed (irrelevant prompts can also work), and the pattern is similar across model sizes. The manual interprets this as evidence that the models’ answers do not depend on the semantics of the prompt as claimed (Webson & Pavlick, 2022, NAACL, pp. 2300–2344).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Are all factors and levels specified? | Give each factor’s name, number of levels, level names, and between- or within-subjects status. | Add a table of factors and levels. |
| Is the design matrix complete? | Give all combinations of levels (e.g., 2 × 2 × 3) and the sample size in each cell. | Provide the design matrix or a table of cell counts. |
| Are the main-effect statistics complete? | Report F, degrees of freedom, p, and effect size for each main effect. | Complete the missing entries in the ANOVA table. |
| Were interactions tested? | Report F, degrees of freedom, p, and effect size for each interaction tested. | Add the interaction test. For a single-factor design, assign NA. |
| Were higher-order interactions followed up? | For a significant interaction, report simple main effects and adjustment for multiple comparisons. | Add simple-main-effect tests and a correction such as Bonferroni. |

**APA reporting requirements** — Name each factor and its levels, give the number of levels, and indicate whether it varies between or within subjects. Give the full design (e.g., 2 × 2 × 3) and cell sizes. Report F, degrees of freedom, p, and an effect size (partial η² or ω²) for each main effect and interaction. For a higher-order interaction, report follow-up tests of simple main effects and the multiple-comparison adjustment.

**Source verification** — Checked against the original source. Zhu, pp. 19–20 (definition and Tables 2.9–2.11). Guo, PDF pp. 77 and 80 (experiments with multiple independent variables). Attribution revised in v1.4.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — The sources agree.

**Coding category** — Design

**Coding question** — Does the report describe the factorial structure in full (number of factors and levels, design matrix, and sample size per cell) and provide complete statistics for the main effects and interactions?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The levels of the factors are fully crossed and the report includes an interaction term.
- 1 = Present (minimum requirement met) — The levels of the factors are fully crossed and the report includes an interaction term.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — A single-factor design is described as factorial, or a multifactor study reports no interaction term.
- NA = A single-factor experiment has no factorial design.
- **Recommended reporting details (for study design; optional for binary scoring)** — For each factor, give its name, number and names of levels, and whether it is between or within subjects. Give the full design matrix and sample size per cell. Report F, degrees of freedom, p, and an effect size for each main effect and interaction in the ANOVA table.

**Where to look when coding** — Check Design for the factors and levels, the Results ANOVA table for F, degrees of freedom, p, and partial η², and the design matrix or table of cell sizes.

***

### B5 Main Effect

**Operational definition** — **A main effect in a factorial design is the effect of one independent variable averaged over the levels of the other independent variables.** It compares mean outcomes across levels of the factor after averaging over the other factors. Discussing a between-subjects 2 × 2 ANOVA, Zhu Ying explains that “the difference across I means that the two levels of frequency have significantly different effects on helping behavior, and the difference across J means that the two levels of reason also have significantly different effects on helping behavior.” Each contrast compares the means for levels of one factor overall. When an interaction is present, interpreting the main effect alone can mislead, so the manual calls for tests of simple main effects (Zhu, 2016, p. 25; Maxwell, Delaney, & Kelley, 2018, ch. 7).

**Guidance for machine-behavior experiments (v1.5)** — Specify the levels of the other factors over which the effect is averaged and the weights used. Report the resulting marginal means and contrasts. If there is a substantial interaction, also report contrasts within the relevant levels.
- **Related methods** — K01-19
- **Basis for revision (243-paper development corpus)** — 2 linked papers in the original table. Decision: **retain original scope**. Paper 163 reported separate factor effects and their interaction in an analysis that included model and choice factors.

**Sources** — Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, pp. 22–23 (Tables 2.16–2.17, the sources of variation labeled “between I” and “between J”) and p. 25 (interpretation of results). Maxwell, Delaney, & Kelley (2018), Chapter 7.

**Applicability to experiments with a single model** — Applicable. The mean effect of a factor such as prompt length, model size, or temperature can be tested in a factorial LLM experiment.

**Worked examples**

**Example 1 (human judgment and decision-making, classic textbook paradigm) — Anchoring: the main effect of anchor value in a 2 × 2 anchor (between or within subjects) × domain design**
- **Paradigm or task** — In an anchoring task of the kind studied by Tversky and Kahneman, present a high or low anchor (e.g., “Did Gandhi live past 144?” or “Did he live past 9?”), then ask participants to estimate the target quantity.
- **Participants or experimental units** — University students are randomly assigned to high- or low-anchor conditions, or experience both conditions within subjects.
- **Stimuli and materials** — Estimation questions from two domains, economics and health.
- **Independent variable and levels** — Factor A is the anchor (high vs. low). Factor B is question domain (economics vs. health).
- **Dependent variable and scoring** — Numerical estimates, log-transformed or standardized.
- **Procedure** — Obtain each estimate immediately after presenting its anchor. Counterbalance the order of items from the two domains.
- **Expected pattern of results** — Mean estimates are significantly higher with a high anchor than with a low anchor, averaging over domains (main effect of anchor). If domain interacts with anchor value, also test the simple main effects.

**Example 2 (LLM, verified source) — The main effect of the position of key information (Liu et al., 2024)**
- **Paradigm or task** — Multi-document question answering with long contexts.
- **Participants or experimental units** — For each item, the same model receives long contexts with the target at the beginning, middle, or end.
- **Stimuli and materials** — A context contains 20 documents, one of which contains the answer.
- **Independent variable and levels** — Answer position (beginning, middle, or end). Model or document count may be included as additional factors.
- **Dependent variable and scoring** — Question-answering accuracy (%).
- **Procedure** — Counterbalance position and fix the sampling parameters.
- **Expected pattern of results** — A significant main effect of position means that, on average, accuracy is lower in the middle than at the beginning or end. If position interacts with model or document count, the average position effect alone is insufficient (Liu et al., 2024, TACL 12, pp. 157–173).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Are the main-effect statistics complete? | Report F, numerator and denominator degrees of freedom, p, and partial η². | Complete the statistics for each main effect. |
| Is the main effect interpreted in light of the interaction? | When the interaction is significant, the report qualifies the main-effect interpretation. | State the limitation and retain the interaction pattern in the interpretation. |
| Were simple main effects reported? | Report tests of simple main effects when the interaction is significant. | Add simple-main-effect tests and a multiplicity correction. |
| Is the term “main effect” used within the manual’s scope? | For a single-factor design, the manual uses NA for this component. | Change the code to NA. |

**APA reporting requirements** — For each main effect, report F, numerator and denominator degrees of freedom, p, and partial η². If an interaction is significant, explain the limits on the marginal interpretation, report tests of simple main effects, and describe the interaction pattern.

**Source verification** — Checked against the original source. Zhu pp. 22–25.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 describes a main-effect test as a test of a factor’s average effect. The interpretation agrees with the between-I and between-J sources of variation in Zhu’s ANOVA table (p. 25).

**Coding category** — Design

**Coding question** — In a factorial design, does the report give complete statistics for the main effect of each factor and qualify the interpretation of main effects when an interaction is significant?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the result of the statistical test of the main effect.
- 1 = Present (minimum requirement met) — The report gives the result of the statistical test of the main effect.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The main-effect test is missing, or conclusions about main effects obscure or override a significant interaction pattern.
- NA = A single-factor design has no main effect in the factorial-design sense used here.
- **Recommended reporting details (for study design; optional for binary scoring)** — For each main effect, report F, numerator and denominator degrees of freedom, p, and an effect size (partial η²). When an interaction is significant, qualify the interpretation of the main effect and report tests of simple main effects.

**Where to look when coding** — Check the main-effect rows of the ANOVA table (F, degrees of freedom, p, partial η²). When an interaction is significant, look for the qualification of the main-effect interpretation and tests of simple main effects.

***

### B6 Interaction Effect

**Operational definition** — **An interaction occurs when the effect of one independent variable differs across levels of another.** In a factorial design, this dependence between the effects of factors is the interaction of the independent variables. Guo Xiuyan describes it as follows: “An interaction occurs when the effect produced by one independent variable differs across the levels of a second independent variable.” In the graphical example cited by the manual, the lines cross in the presence of an interaction and parallel lines indicate no interaction (Zhu Ying, 2016, pp. 17–18, definition and Figs. 2-1–2.4). Zhu (p. 19) is the source of the crossing/parallel-lines description. Version 1.4 corrected the earlier attribution to Guo, pp. 76–77.

**Guidance for machine-behavior experiments (v1.5)** — Specify the scale on which the effects of the two factors will be assessed. Calculate the contrast within each condition, then compare the contrasts and report the direction and interval estimate. A significant result in one subgroup and a nonsignificant result in another is insufficient evidence of an interaction.
- **Related methods** — K01-16
- **Basis for revision (243-paper development corpus)** — 8 linked papers in the original table. Decision: **retain original scope**. Paper 006 directly compared within-sentence and cross-sentence probability differences in two context conditions, making the direction of the difference-in-differences explicit.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 76–77 (Warrington & Weiskrantz’s 1970 amnesia experiment). Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, pp. 17–18 (Figures 2-1–2.4, as numbered in v1.5). Maxwell, Delaney, & Kelley (2018), Chapter 7. Keppel & Wickens (2004), Chapter 13.

**Applicability to experiments with a single model** — Applicable. For example, an instructional template might yield greater accuracy at low temperature while a conversational template produces more natural responses at high temperature. Examining marginal effects alone could obscure the conditional pattern described in the example.

**Worked examples**

**Example 1 (human cognitive neuroscience, classic textbook paradigm) — Amnesia: participant group × memory test interaction (Warrington & Weiskrantz, 1970)**
- **Paradigm or task** — Compare people with amnesia and control participants on different memory tests.
- **Participants or experimental units** — A group of patients with amnesia is compared with a matched control group (in Guo’s original account, the controls were patients with neurological disorders). Group is a between-subjects factor.
- **Stimuli and materials** — Word lists tested by free recall or partial-word completion (an indirect or implicit test).
- **Independent variable and levels** — Factor A is participant group (amnesia vs. control). Factor B is test type (free recall vs. word completion), yielding a 2 × 2 design.
- **Dependent variable and scoring** — Accuracy or completion rate (%) on each test.
- **Procedure** — Match materials and intervals across groups and counterbalance test order.
- **Expected pattern of results** — An interaction is expected: patients show significantly poorer free recall than controls (impaired explicit memory), but their performance on the indirect word-completion test is similar to that of controls. The group profiles cross or are nonparallel.

**Example 2 (LLM, verified source) — Model size × metric choice and the apparent emergence of abilities (Schaeffer et al., 2023)**
- **Paradigm or task** — Vary the evaluation metric to investigate whether an ability appears to emerge as model size increases.
- **Participants or experimental units** — Checkpoints at a series of increasing model sizes define the between-unit factor.
- **Stimuli and materials** — A collection of reasoning or knowledge tasks previously described as showing “emergence.”
- **Independent variable and levels** — Factor A is increasing model size. Factor B is metric (a strict, nonlinear exact-match metric vs. a continuous metric such as log probability or a soft-scoring metric).
- **Dependent variable and scoring** — Task score as defined by the selected metric.
- **Procedure** — Use the same model family and a fixed evaluation protocol. Re-evaluate the same checkpoint after changing the metric.
- **Expected pattern of results** — Model size interacts with the outcome metric. A strict metric gives the appearance of an abrupt step, whereas a continuous metric reveals smooth gains and the apparent emergence disappears. The example attributes part of apparent emergence to the definition of the metric.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Was the interaction tested statistically? | Report F, degrees of freedom, p, and effect size for the interaction. | Add an interaction test. A line plot alone is insufficient to establish an interaction. |
| Were simple main effects examined? | For a significant interaction, report simple main effects with adjustment for multiple comparisons. | Add follow-up comparisons with a correction such as Bonferroni. |
| Does the interaction plot show uncertainty? | The interaction plot includes error bars or confidence intervals. | Add confidence intervals. Lines alone should not suggest an absence of uncertainty. |
| Are qualitative and quantitative interactions distinguished? | Distinguish a qualitative (crossover) interaction from a quantitative (noncrossover) interaction. | Identify the interaction type. |

**APA reporting requirements** — Report F, degrees of freedom, p, and an effect size for the interaction. For a significant interaction, report tests of simple main effects and a multiple-comparison adjustment such as Bonferroni. Show confidence intervals as error bars. Distinguish the statistical test for interaction from the question of whether the interaction is qualitative or quantitative.

**Source verification** — Checked against the original source. Guo, PDF pp. 76–77, for the Warrington and Weiskrantz (1970) example. Zhu, pp. 17–19, for the definition, Figures 2-1–2.4, and the account of crossing lines.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 agrees with the Chinese textbook definitions.

**Coding category** — Design

**Coding question** — Does the report test the interaction and, when it is significant, report follow-up comparisons of simple main effects and display error bars in the figure?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the result of a statistical test of the interaction term.
- 1 = Present (minimum requirement met) — The report gives the result of a statistical test of the interaction term.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The interaction is entirely ignored, or a crossover in a line plot is taken as evidence of interaction without a statistical test.
- NA = A single-factor design has no interaction to test.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report F, degrees of freedom, p, and an effect size for the interaction. If it is significant, report simple-main-effect tests and the correction for multiple comparisons. Show error bars or confidence intervals in the interaction plot.

**Where to look when coding** — Check the interaction row in the ANOVA table, follow-up simple main effects, the multiplicity adjustment, and error bars or confidence intervals in the plots. Look for a distinction between qualitative and quantitative interactions in the appendix.

***

### B7 Randomized Block Design

**Operational definition** — **In a randomized block design, participants are grouped using a pretest or characteristic strongly related to the dependent variable, and conditions are assigned at random within each block.** Zhu Ying’s “randomized-block design” starts by testing participants and forming blocks on the basis of their scores, then assigning experimental conditions to participants within each block. The logic is that participants within a block differ little, allowing the block to be treated as analogous to one person across conditions. The design combines a between-subjects advantage (each person experiences only one condition) with a within-subjects advantage (participants within a block are alike on a relevant characteristic). Its effectiveness depends on how well the pretest predicts experimental performance. When there are six conditions, for example, each complete block requires six participants. The cited text suggests three or four conditions may be more practical (Zhu, 2016, pp. 13–14, Tables 2.5–2.6; Guo Xiuyan, 2008, PDF p. 82, “matched design”).

**Guidance for machine-behavior experiments (v1.5)** — If item type, difficulty, platform, or time period can be identified in advance as a source of variation, form blocks on that basis. In a randomized block design, randomize conditions or run order within blocks and retain the realized allocations. Include the blocks in the analysis and estimate treatment effects from within-block contrasts.
- **Related methods** — See C1 on randomization and the NIST/SEMATECH guidance on randomized block designs.
- **Basis for revision (243-paper development corpus)** — 0 linked papers in the original table. Decision: **retain original scope**. The original table linked no empirical use. With heterogeneous materials and treatment assignment within blocks, blocking can prevent complete confounding of condition with item type.

**Sources** — Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, pp. 13–14 (Tables 2.5–2.6). Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF p. 82 (matched design and pairing by pretest scores). Keppel & Wickens (2004), Chapter 11, §11.5, “Blocking Factor.” Maxwell, Delaney, & Kelley (2018), Chapter 9, “ANCOVA and Blocking.” NIST/SEMATECH *e-Handbook of Statistical Methods*, Randomized Block Designs (https://www.itl.nist.gov/div898/handbook/pri/section3/pri332.htm)

**Applicability to experiments with a single model** — Partially applicable. Blocking in an LLM study often addresses differences among materials. Form blocks by difficulty (easy, medium, or hard) or domain (mathematics, logic, or common sense) so experimental conditions have comparable item distributions.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — Blocking a practice experiment by working memory span**
- **Paradigm or task** — Compare the effects of distributed and massed practice on memory.
- **Participants or experimental units** — A working memory span pretest places participants in high-, medium-, or low-span blocks. The participant is the unit of analysis.
- **Stimuli and materials** — Use the same word list and administer an operation span pretest.
- **Independent variable and levels** — Practice schedule (distributed vs. massed) is a between-subjects factor. Working memory span (high, medium, low) is the blocking variable.
- **Dependent variable and scoring** — Delayed-recall accuracy (%).
- **Procedure** — Randomly assign participants within each span block to distributed or massed practice to balance span across conditions.
- **Expected pattern of results** — Distributed practice outperforms massed practice (main effect), and high-span participants perform better overall. Blocking accounts for variation in span and reduces error.

**Example 2 (LLM, illustrative example constructed for this manual) — Blocking test items by difficulty and domain**
- **Paradigm or task** — Compare question-answering accuracy for two prompt templates.
- **Participants or experimental units** — The unit of analysis is the item. Items are blocked by difficulty (easy, medium, hard) and domain (mathematics, logic, common sense).
- **Stimuli and materials** — Question-answering items spanning multiple domains.
- **Independent variable and levels** — The independent variable is prompt template (A vs. B). Blocks are defined by item difficulty × domain.
- **Dependent variable and scoring** — Correctness for each item (0/1), aggregated as accuracy.
- **Procedure** — Within each item block, run both templates on the same subset of items to balance their distributions across conditions. Fix the sampling settings and use multiple seeds.
- **Expected pattern of results** — Controlling for item-difficulty blocks makes the accuracy contrast between templates easier to interpret. If one template has an advantage only for hard items, a block × template interaction reveals it. This example illustrates blocking at the level of materials.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Are the blocking variable and rationale given? | Report the variable, the basis for forming blocks (pretest score, pre-existing characteristic, or material difficulty), and the number of blocks. | Define the blocks and choose a variable expected to be associated with the outcome. |
| Were assignments randomized within blocks? | Within each block, participants or items are randomly assigned to conditions. | Provide the within-block randomization procedure. Avoid covariation between block and treatment. |
| How are blocks modeled? | State whether block effects are fixed or random and include them in the model. | Specify how the model represents blocks. |
| Was the block × treatment interaction considered? | Test the interaction where feasible. | Add the interaction test and explain how the treatment effect varies by block. |
| Does the pretest predict the outcome? | There is an expected association between the blocking variable and the dependent variable. | Use a simple randomized design if no relevant variable is available. |

**APA reporting requirements** — Identify the blocking variable, how blocks were formed (e.g., pretest scores or naturally occurring attributes), and the number of blocks. Describe random assignment within blocks, specify whether block was modeled as a fixed or random effect, and state whether a block-by-treatment interaction was tested.

**Source verification** — Checked against the original source. Zhu pp. 13–14. Guo PDF p. 82.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 requires a blocking variable known before the experiment and expected to predict the outcome. Zhu (p. 14) likewise relates the design’s value to the predictive value of the pre-experimental measure. Guo describes the same assignment logic as a matched design: pair on pretest scores and then randomize. Version 2.0 integrates the two descriptions.

**Coding category** — Design

**Coding question** — If blocking or stratification was used, does the report specify the blocking variable, how blocks were defined, the number of blocks, and the procedure for random assignment within blocks?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report specifies the blocking variable and the within-block assignment procedure.
- 1 = Present (minimum requirement met) — The report specifies the blocking variable and the within-block assignment procedure.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report claims to have controlled individual differences through blocking although no blocks were formed, or the blocking variable has no expected association with the dependent variable.
- NA = The study used simple random assignment and had no relevant pretest or stratification variable available.
- **Recommended reporting details (for study design; optional for binary scoring)** — Give the blocking variable, the basis for forming blocks (pretest score, pre-existing characteristic, or material difficulty), their number, and the within-block randomization procedure. State whether the model treats blocks as fixed or random effects.

**Where to look when coding** — Check Methods for assignment, stratification, blocking, and the pretests used to define blocks. Check Statistical Analysis for the fixed or random block effect and the block-by-treatment interaction.

***

### B8 Latin Square Design

**Operational definition** — **A Latin square counterbalances serial position by placing every condition exactly once in each row (sequence) and exactly once in each column (position).** Guo Xiuyan describes a “balanced Latin square design,” often used when an independent variable has more than two levels. In Guo’s description, the square is a two-dimensional array with rows for participants and columns for presentations of the independent-variable levels. Each treatment occurs at each stage of practice. In the balanced construction described here, each level also precedes and follows every other level equally often, offsetting order effects (Guo, 2008, PDF pp. 85–86, Tables 2-1 and 2-2; Zhu Ying, 2016, pp. 14–15, Tables 2.7–2.8).

**Guidance for machine-behavior experiments (v1.5)** — Arrange k sequences as the rows of a square with k serial positions as columns. Each condition occurs exactly once in each row and column. Use these sequences to schedule runs and check their actual frequencies. An ordinary Latin square balances position. If first-order carryover matters, check the frequencies of ordered adjacent pairs as well.
- **Related methods** — See C2 on counterbalancing (formerly C7).
- **Basis for revision (243-paper development corpus)** — 0 linked papers in the original table. Decision: **retain original scope**. The original table linked no empirical use. As the number of possible orders increases, a Latin square offers a principled way to balance positions with fewer runs.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 85–86 (balanced Latin squares with six levels in Table 2-1 and five levels in Table 2-2). Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, pp. 14–15 (Table 2.7, Latin square for a drug experiment, and Table 2.8, usable Latin-square sequences). Keppel & Wickens (2004), Chapter 17.

**Applicability to experiments with a single model** — Partially applicable. Multiple conditions in a shared conversation can produce position bias and context contamination. Latin-square counterbalancing can address such sequence effects. When each condition has its own independent session, the particular within-conversation order problem no longer applies.

**Worked examples**

**Example 1 (human factors / psychology, classic textbook paradigm) — Counterbalancing four conditions with a 4 × 4 balanced Latin square**
- **Paradigm or task** — Compare reaction times in four display conditions (e.g., four interfaces, light colors, or stimulus onset asynchronies).
- **Participants or experimental units** — Participants are randomly assigned to one of four Latin-square sequences. The unit of analysis is the participant × condition observation.
- **Stimuli and materials** — Four conditions, A, B, C, and D.
- **Independent variable and levels** — Condition is a within-subjects independent variable with k = 4 levels (A, B, C, D).
- **Dependent variable and scoring** — Reaction time on correct trials (ms) and error rate (%).
- **Procedure** — Use the first-row formula 1, 2, n, 3, n−1, 4, n−2, … (Guo, PDF p. 85) to construct a balanced Latin square. Each condition occurs once in every row (sequence) and every column (position). Include a short break between conditions.
- **Expected pattern of results** — If a condition truly yields the shortest reaction time, it remains the fastest when averaged over all positions in the square. Symmetric counterbalancing offsets practice and fatigue across positions, allowing the condition difference to be attributed to the independent variable in this example.

**Example 2 (LLM, verified source) — Counterbalancing A/B position in pairwise comparisons by swapping order (Zheng et al., 2023)**
- **Paradigm or task** — An LLM judge compares a pair of responses and decides which is better.
- **Participants or experimental units** — The same judge model rates each pair in comparisons of the same type.
- **Stimuli and materials** — Two candidate responses, A and B.
- **Independent variable and levels** — The control is the position of the candidate response in the prompt (A first vs. B first), which counterbalances position.
- **Dependent variable and scoring** — The proportion of comparisons in which the judge selects A, measured again with positions swapped.
- **Procedure** — Judge each pair in one order, swap the two responses, and judge again. Under Zheng et al.’s conservative rule, count a win only when the same response is preferred in both orders. Record inconsistent decisions as a tie. Random assignment of positions is a less conservative alternative.
- **Expected pattern of results** — Without counterbalancing, the judge tends to favor the first answer. Swapping positions may systematically reverse the judgment. Consistency across the two orders directly measures susceptibility to position bias and illustrates the counterbalancing logic behind Latin squares in LLM pairwise evaluation (Zheng et al., 2023, NeurIPS Datasets and Benchmarks, pp. 46595–46623).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| How was the square constructed? | Describe the construction, such as the first-row formula or a row-balanced (digram-balanced) square. | Give the construction formula or list the squares used. |
| Are the row and column constraints satisfied? | Each condition occurs exactly once in each row and column. | Rearrange the square to satisfy both constraints. |
| How does k relate to the number of groups? | Describe the relationship between k and the number of participant groups. For odd k, the balanced construction uses two reverse-order squares. | For odd k, add the second, reversed square. |
| What order did each participant receive? | Give the actual sequence for each participant. | Provide a participant-by-sequence table. |
| Are adjacent condition pairs balanced? | The row-balanced version additionally balances ordered adjacent condition pairs. | Use a digram-balanced square when needed. |

**APA reporting requirements** — Describe the construction of the Latin square. Guo (PDF p. 85) gives the first row as 1, 2, n, 3, n−1, 4, n−2, … . For this counterbalancing scheme, relate the k conditions to the number of order groups: a k × k square for even k and two oppositely ordered squares for odd k. Give the actual order for each participant and indicate whether a digram-balanced (row-balanced) Latin square was used to balance adjacent ordered pairs (Keppel & Wickens, 2004, ch. 17).

**Source verification** — Checked against the original source. Guo PDF pp. 85–86. Zhu pp. 14–15.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 described fully balancing adjacent orders by superimposing two orthogonal Latin squares. The v1.4 clarification distinguishes two procedures discussed in the textbooks. Guo’s construction (PDF p. 85) uses the sequence 1, 2, n, 3, n−1, 4, n−2, … and corresponds to the Latin-square construction in Zhu (p. 15). Zhu also describes a separate balanced-square design for n = 3. For an odd number of levels, Guo specifies a second square in the reverse order, a point added in v2.0.

**Coding category** — Design

**Coding question** — For a within-subjects design, does the report describe how the Latin square was constructed, how k relates to the number of participant groups, and the sequence each participant received?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The ordering is a Latin square: every condition occurs exactly once in each row and each column.
- 1 = Present (minimum requirement met) — The ordering is a Latin square: every condition occurs exactly once in each row and each column.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The order is fixed without counterbalancing, or the purported Latin square does not contain each condition once in every row and column.
- NA = A purely between-subjects design requires no order counterbalancing.
- **Recommended reporting details (for study design; optional for binary scoring)** — Describe construction of the Latin square (first-row formula or row-balanced design), how k relates to the number of participant groups, and whether two reverse-order squares were used for odd k. Specify the sequence each participant received.

**Where to look when coding** — Check Procedure for order counterbalancing and the appendix for the Latin square and individual sequences. With an odd number of levels, look for the two oppositely ordered squares used in the balanced construction.

***

### B9 Quasi-Experimental Design

**Operational definition** — **In the field-research definition used here, a quasi-experimental design draws on experimental methods for collecting and analyzing data when participants cannot be randomly assigned to treatment.** The researcher lacks full control over the independent variable but uses some methods of a true experiment to collect, organize, and statistically analyze the data. Zhu Ying illustrates the definition with field studies comparing existing classes or schools, where participants cannot be randomly assigned and assignment to treatments is nonrandom. The cited examples include a nonequivalent comparison-group design (Zhu, p. 32, the *Sesame Street* example), an interrupted time-series design (p. 33), and a cross-lagged panel correlational design (pp. 34–35, Eron’s television-violence study). The cited Chinese texts characterize quasi-experiments as essentially correlational and limit the conclusion to an association between variables, without attributing a change in one to a change in the other (Guo Xiuyan, 2008, PDF pp. 91–92; Zhu, 2016, pp. 31–35).

**Guidance for machine-behavior experiments (v1.5)** — For a naturally occurring version update or nonrandom access to model configurations, identify the assignment mechanism and a comparable reference condition. Check for concurrent changes in items, users, and the system. In the absence of an identifiable control, interpret the difference as observational.
- **Related methods** — K06-07
- **Basis for revision (243-paper development corpus)** — 1 linked paper in the original table. Decision: **retain original scope**. Paper 068 compared prior reading familiarity among human respondents. The corresponding machine application is a deployment change beyond the investigator’s control.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 91–92 (definition of quasi-experimental design and the statement that “a quasi-experiment is essentially a correlational study”). Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, pp. 31–35, part II, “Quasi-Experimental Designs”: 1. Nonequivalent-group comparison designs, 2. Interrupted time-series designs, and 3. Cross-lagged panel correlation designs. Shadish, Cook, & Campbell (2002), Chapter 4. See also Chapters 5–7.

**Applicability to experiments with a single model** — Partially applicable. Researchers can often assign conditions freely in a designed LLM experiment, so purely quasi-experimental comparisons are less common there. When comparing deployed systems from different providers or versions with nonrandom access by users, historical controls, regression discontinuity, or interrupted time series may be applicable.

**Worked examples**

**Example 1 (human education, classic textbook paradigm) — A nonequivalent comparison-group design: viewing Sesame Street and school readiness (Zhu, p. 32)**
- **Paradigm or task** — Evaluate the relation of the television program *Sesame Street* to children’s school readiness.
- **Participants or experimental units** — Two naturally occurring groups of children watch the program frequently or rarely. Assignment is nonrandom and depends on family viewing habits.
- **Stimuli and materials** — Tests of school readiness or academic achievement.
- **Independent variable and levels** — Viewing *Sesame Street*: frequent vs. infrequent viewing. Groups are naturally occurring, with nonrandom assignment.
- **Dependent variable and scoring** — School-readiness test score.
- **Procedure** — Because assignment cannot be randomized, use pretests, matching, or a difference-in-differences analysis to address baseline differences between groups.
- **Expected pattern of results** — Frequent viewers show better school readiness, but families that encourage viewing may differ from others. This selection bias limits the finding to an association. The difference cannot by itself establish that viewing caused better scores.

**Example 2 (LLM, illustrative example constructed for this manual) — A nonrandomized evaluation of deployed systems**
- **Paradigm or task** — Evaluate user satisfaction with two deployed chat systems from different companies or versions where user access cannot be randomized.
- **Participants or experimental units** — The units are actual online user sessions. Users reach system A or B through existing patterns of use and cannot be assigned at random.
- **Stimuli and materials** — Actual interaction logs and satisfaction ratings for the two systems.
- **Independent variable and levels** — System version (old vs. new), with naturally occurring exposure.
- **Dependent variable and scoring** — Post-session satisfaction rating and task-completion rate.
- **Procedure** — Use historical data as a comparison, match users on their profiles, or apply interrupted time-series or difference-in-differences analysis at the phased rollout of a new version.
- **Expected pattern of results** — Higher satisfaction is observed for the newer version. Self-selection bias must be discussed, and the strength of the causal inference depends on how closely the design approximates an experiment (“degree of experimentality”). This is an illustrative example.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the design type identified? | Name the quasi-experimental design: nonequivalent comparison group, interrupted time series, cross-lagged panel, or regression discontinuity. | Identify the design type. |
| Why was random assignment infeasible? | Explain why participants could not be assigned at random. | Provide the rationale. If random assignment is possible, design a randomized experiment. |
| How was selection bias mitigated? | Report measures such as pretesting, matching, or a difference-in-differences analysis. | Describe the steps taken to address selection bias. |
| Are the causal limitations discussed? | Discuss threats to internal validity and the extent to which conclusions are limited to associations. | Add a discussion of these limitations. |

**APA reporting requirements** — Identify the quasi-experimental design (nonequivalent control group, interrupted time series, cross-lagged design, or regression discontinuity). Explain the obstacle to random assignment, sources of selection bias, and remedies such as a pretest, matching, or difference-in-differences. Specify the limits of causal inference. In the source’s terminology, its strength depends on the design’s “degree of experimentality.” Discuss how each relevant threat to internal validity was addressed.

**Source verification** — Checked against the original source. Guo PDF pp. 91–92. Zhu pp. 31–35.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Shadish et al. (2002, chs. 4–7) cover designs lacking a control group or pretest, designs with a control group and pretest, interrupted time series, and regression discontinuity. Zhu (pp. 32–35) covers nonequivalent-group comparisons, interrupted time series, and cross-lagged panel correlations. The manual includes regression discontinuity as an English-source extension. It removed the stepped-wedge entry from v2.1 in v2.2 because no corresponding treatment was identified in SCC. Version 2.0 incorporated Guo’s formulation (PDF p. 91) that quasi-experiments are fundamentally correlational.

**Coding category** — Design

**Coding question** — When random assignment was infeasible, does the report identify the quasi-experimental design, explain why assignment could not be randomized, identify sources of selection bias, and state the limits on causal inference?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report states that assignment was nonrandom and qualifies its causal conclusions.
- 1 = Present (minimum requirement met) — The report states that assignment was nonrandom and qualifies its causal conclusions.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The study claims a causal effect from nonrandom assignment without qualifying that inference.
- NA = The study was a genuinely randomized experiment.
- **Recommended reporting details (for study design; optional for binary scoring)** — Identify the design (nonequivalent comparison group, interrupted time series, cross-lagged panel, or regression discontinuity). Explain why random assignment was infeasible and report measures taken to mitigate selection bias (pretesting, matching, or difference-in-differences). Discuss threats to internal validity and limits on causal inference.

**Where to look when coding** — Check Design for the type of quasi-experiment and the obstacle to random assignment. Look for difference-in-differences, matching, or interrupted time-series analyses and for a discussion of threats to internal validity and limits on causal inference.

***

## C. Control techniques

### C1 Randomization (Random Assignment)

**Operational definition** — **In the procedure described here, randomization assigns participants or other units to treatment groups with equal probabilities to balance extraneous variables across groups in expectation.** The cited texts describe random assignment as the preferred way to control extraneous variables. When every member of the population has an equal chance of assignment to each group, the resulting treatment groups can be expected to be comparable in their circumstances and opportunities and thus matched on extraneous variables in expectation. The procedure introduces no systematic allocation bias and can control difficult-to-observe intervening factors such as motivation, emotion, fatigue, and attention. Randomization can also govern stimulus presentation and the ordering of experimental conditions (Guo Xiuyan, 2008, PDF pp. 73–74, 83; Zhu Ying, 2016, p. 10, “random-groups design”).

**Guidance for machine-behavior experiments (v1.5)** — Specify what was randomized: items, labels, conditions, order, or time slots. Give the eligible set, constraints, sampling unit, and rules for reuse. Save the realized allocations and report random stimulus sampling separately from random assignment of treatments.
- **Related methods** — K09-01
- **Basis for revision (243-paper development corpus)** — 162 linked papers in the original table. Decision: **retain original scope**. Paper 003 randomly mapped letters to categories of task stimuli. Randomization acted on the label-to-category mapping.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 73–74 (definition of randomization) and p. 83 (randomized design as a means of assigning groups in between-subjects designs). Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, p. 10 (randomized-groups design). Shadish, Cook, & Campbell (2002), Chapter 8. Maxwell, Delaney, & Kelley (2018), Chapter 3.

**Applicability to experiments with a single model** — Applicable. Conditions such as prompt template, temperature, or few-shot set can be randomly assigned to model calls. The source recommends fixing and recording the randomization seed for reproducibility. The role of randomization in making residual variation estimable also applies to machines.

**Worked examples**

**Example 1 (human clinical research, classic textbook paradigm) — A double-blind randomized controlled trial using block randomization**
- **Paradigm or task** — Compare the antidepressant efficacy of a new drug and a placebo.
- **Participants or experimental units** — Two hundred patients meet the eligibility criteria.
- **Stimuli and materials** — Capsules containing the new drug and visually identical placebo capsules.
- **Independent variable and levels** — Group assignment: new drug vs. placebo.
- **Dependent variable and scoring** — Change in PHQ-9 depression score after 8 weeks.
- **Procedure** — Use block randomization with a block size of 4. A third party uninvolved in recruitment conceals allocation. Assess baseline balance between groups after randomization.
- **Expected pattern of results** — PHQ-9 scores decrease significantly more in the new-drug group than in the placebo group. Randomization is expected to balance baseline prognostic variables across the groups.

**Example 2 (LLM, partially verified) — Fixing random seeds and randomizing the position of the correct option**
- **Paradigm or task** — Evaluate model output in multiple-choice or open-ended generation tasks.
- **Participants or experimental units** — The same model checkpoint is used throughout. The unit of analysis is an individual model call.
- **Stimuli and materials** — Test items and candidate responses for the multiple-choice items.
- **Independent variable and levels** — Experimental condition (e.g., prompt template A or B). Also randomize the position of the correct option.
- **Dependent variable and scoring** — Accuracy or rating.
- **Procedure** — Hold sampling parameters such as temperature and top-p constant and record the random seeds. Repeat each condition across seeds and rotate the correct answer through positions A, B, C, and D.
- **Expected pattern of results** — Stochastic decoding makes a single run one draw from a distribution (the verified part concerns sampling-based decoding in Holtzman et al., ICLR 2020). Averaging over seeds and randomizing option position are illustrative extensions intended to separate condition differences from sampling noise and positional priors.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Was assignment genuinely random? | A random-number tool implemented simple, block, stratified, or cluster randomization. Student ID, volunteering, or convenience does not qualify. | Repeat the assignment using randomization and record the random-number generator and seed. |
| Was allocation concealed? | Someone uninvolved in recruitment handles allocation to prevent selective enrollment. | Describe the allocation-concealment mechanism. |
| Were groups balanced at baseline? | Report an assessment of balance on baseline variables after randomization. | Add a balance table. In the event of imbalance, consider stratified randomization or ANCOVA as appropriate. |
| How were discontinuations handled? | Report loss to follow-up and distinguish intention-to-treat from per-protocol analyses. | Describe the flow of attrition and define the analysis population. |
| Were stimuli and order randomized? | Stimulus presentation and experimental sequence are randomized as well. | Add a trial- or sequence-randomization plan. |

**APA reporting requirements** — Describe the randomization unit, procedure (simple, block, stratified, or cluster randomization), and sequence-generation tool (random-number table or computer algorithm). Explain allocation concealment and whether assignment was performed by a third party independent of recruitment. Report baseline balance and any postallocation refusal or loss to follow-up. Describe the analysis population (intention-to-treat or per-protocol).

**Source verification** — Checked against the original source. Guo PDF pp. 73–74, p. 83. Zhu p. 10.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — The sources agree.

**Coding category** — Control

**Coding question** — Does the report specify the random assignment method, the tool used to generate random numbers, and the mechanism for allocation concealment?

**Scoring criteria**
- **Minimum requirement for a score of 1** — A chance mechanism determined assignment, and the report describes the randomization procedure.
- 1 = Present (minimum requirement met) — A chance mechanism determined assignment, and the report describes the randomization procedure.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — Assignment was not genuinely random (e.g., groups were formed by student ID, self-selection, or convenience), or the report gives no assignment mechanism.
- NA = A single-condition observational study involved no assignment, or an LLM experiment involved just one call with no allocation to conditions.
- **Recommended reporting details (for study design; optional for binary scoring)** — Describe the randomization method (simple, block, stratified, or cluster randomization) and random-number generator. Explain allocation concealment. Report the postrandomization assessment of baseline balance and how intention-to-treat and per-protocol analyses were handled.

**Where to look when coding** — Check Methods for randomization and allocation, the random-number generator and seed, the allocation schedule in the appendix, balance of baseline covariates, losses to follow-up, and the intention-to-treat analysis.

***

### C2 Counterbalancing (Incorporates Former C7, Levels of Counterbalancing)

**Operational definition** — **Counterbalancing systematically varies the order in which treatments are presented so that order effects offset one another across conditions.** It encompasses techniques for reducing or eliminating experimental order effects by varying the presentation sequence. When each treatment occurs in only one position, treatment and order effects can be confounded. The aim is therefore to have participants receive treatments in as many of the possible sequences as feasible, so differences can be attributed to the independent variable without a systematic order difference. Guo Xiuyan uses the term “counterbalancing method” for arrangements that allow extraneous effects to cancel out (2008, PDF pp. 74, 84). Zhu Ying (2016, p. 12) describes “counterbalancing the order in which participants receive the experimental conditions so that each condition has the same opportunity to occur in the various orders.”

**Guidance for machine-behavior experiments (v1.5)** — Exchange roles, positions, or orders across conditions to prevent one position or going first from dominating the comparison. Choose complete counterbalancing, a Latin square, or ABBA to fit the aim. With equal position weights, ABBA balances a linear trend across positions. An ordinary Latin square balances positions. To address carryover from a preceding condition, also check coverage of ordered adjacent pairs.
- **Related methods** — See B8 for arranging and checking Latin-square sequences.
- **Basis for revision (243-paper development corpus)** — 19 linked papers in the original table. Decision: **retain original scope, incorporating C7 and the sequence controls formerly in D2**. Paper 005 exchanged negotiation roles and starting positions before averaging. The choice among complete counterbalancing, a Latin square, and ABBA, with their respective limitations, now appears here.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF p. 74 (counterbalancing) and p. 84 (counterbalanced design techniques). Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, p. 12 (counterbalancing and Table 2.4, systematic counterbalancing sequences for reaction times to three colors of light). Keppel & Wickens (2004). Greenwald (1976).


**Three levels of counterbalancing (incorporating former C7)**

| Scheme | Procedure | What it balances | Required units or participant groups | Uses and limitations |
|---|---|---|---|---|
| **① Complete counterbalancing** | List all k! permutations of k conditions and assign at least one independent unit to each. | Each condition occurs k!/k times in each position. Both possible orders of every adjacent condition pair occur equally often. | A multiple of k! units (minimum k!). | Preferred here for k ≤ 4. The factorial growth in sequences becomes impractical at k ≥ 5. |
| **② Latin-square counterbalancing (balanced Latin square)** | Construct a k × k square, with one sequence per row and one serial position per column. Each condition occurs once in each row and column. Guo (PDF p. 85) gives the first-row formula 1, 2, n, 3, n−1, 4, n−2, … . For odd k, use two reverse-order squares. | Each condition occurs once in each position (“first-order balance” in the source). The row-balanced version also balances ordered adjacent pairs (“second-order balance” in the source). | At least k sequence groups. | Suggested for k = 4–8. Higher-order sequence effects can still cause bias. For k = 3, Zhu (p. 15) describes a balanced-square construction to address carryover. |
| **③ ABBA counterbalancing by symmetric reversal** | Present A–B–B–A, or A–B–C–C–B–A, placing each condition symmetrically around the midpoint. | Cancels a linear practice effect or linear trend across positions. | One unit can complete the entire sequence. | Best suited to k = 2. Quadratic trends and asymmetric transfer are not canceled. For strong early practice effects, counterbalance ABBA with BAAB across units. |

**Applicability to experiments with a single model** — Partially applicable. Counterbalancing can mitigate position bias when a single conversation contains several successive conditions. Resetting the context and running conditions in independent sessions removes that within-conversation source of bias.

**Worked examples**

**Example 1 (human cognition/psychophysics, classic textbook paradigm) — Systematically counterbalancing three light colors in a reaction-time task (Zhu, Table 2.4)**
- **Paradigm or task** — Measure simple reaction time for three light colors (red, green, yellow).
- **Participants or experimental units** — Participants are randomly assigned to sequence groups. The unit of analysis is the participant × condition observation.
- **Stimuli and materials** — Red, green, and blue lights. *Translator’s note: The Chinese materials list gives blue. The task description and factor levels in this example give yellow.*
- **Independent variable and levels** — Light color has three within-subjects levels (red, green, yellow).
- **Dependent variable and scoring** — Reaction time on correct trials (ms).
- **Procedure** — Present the three colors in systematically counterbalanced sequences (Zhu, p. 12, Table 2.4), giving each color an equal opportunity to occur in every serial position.
- **Expected pattern of results** — With positions counterbalanced, reaction-time differences can be attributed to the colors in this example, without confounding color with practice or fatigue associated with serial position.

**Example 2 (LLM, verified source) — Counterbalancing positions in pairwise comparisons by swapping answer order (Zheng et al., 2023)**
- **Paradigm or task** — An LLM judge compares two responses.
- **Participants or experimental units** — The same judge model rates each pair.
- **Stimuli and materials** — Two candidate responses, A and B.
- **Independent variable and levels** — The control variable is answer position in the prompt (A first vs. B first).
- **Dependent variable and scoring** — The proportion of comparisons in which the judge prefers a given response.
- **Procedure** — Judge each pair once in the initial order, then swap the two responses and judge again. Count a win only when both orders give the same winner. Otherwise record a tie.
- **Expected pattern of results** — Without counterbalancing, the judge favors the first answer. Swapping positions can reverse its decision. Combining the two judgments under the consistency rule removes this position-driven preference from the recorded winner (Zheng et al., 2023, NeurIPS Datasets and Benchmarks, pp. 46595–46623).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the counterbalancing scheme identified? | Report the scheme selected (complete counterbalancing, Latin square, ABBA, or random order) and justify it. | State the choice and the rationale. |
| How many participants received each sequence? | Give the number assigned to each sequence. | Provide an allocation table by sequence. |
| Is the symmetry assumption justified? | Provide a rationale or test for symmetric transfer. | Justify symmetry. If transfer is asymmetric, discuss residual bias. |
| How was residual bias addressed? | With asymmetric transfer, describe how residual bias was handled. | Specify a remedy or use a between-subjects design. |

**APA reporting requirements** — Identify the order scheme (complete counterbalancing, Latin square, ABBA, or randomized order), the rationale, and the number of participants assigned to each sequence. Address the assumption of symmetrical transfer. If transfer may be asymmetric, justify the scheme and explain how residual bias was handled.

**Source verification** — Checked against the original source. Guo PDF p. 74, pp. 84–86. Zhu p. 12, pp. 15–16. Keppel & Wickens 2004 ch. 17.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 states that counterbalancing presupposes symmetrical transfer. Greenwald (1976) notes that interference can differ by direction and that counterbalancing can therefore be only partially effective. Guo (PDF p. 84) and Zhu (p. 12) describe counterbalancing without explicitly stating the symmetry condition. The manual retains it as a premise derived from Greenwald and treats the Chinese passages as procedural descriptions.

**Coding category** — Control

**Coding question** — Does the report identify the counterbalancing scheme (complete counterbalancing, Latin square, or ABBA), describe its construction and the allocation to sequences, and justify the assumption of symmetric transfer?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report describes the scheme used to counterbalance condition order.
- 1 = Present (minimum requirement met) — The report describes the scheme used to counterbalance condition order.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — Condition order was fixed without counterbalancing, or counterbalancing is claimed although transfer is asymmetric and residual bias is not discussed.
- NA = A purely between-subjects design raises no condition-order issue.
- **Recommended reporting details (for study design; optional for binary scoring)** — Specify the ordering scheme (complete counterbalancing, Latin square, ABBA, or random order) and the reason for choosing it. Give the number of participants assigned to each sequence and justify the assumption of symmetric transfer.

**Where to look when coding** — Check Procedure for order counterbalancing and counts of participants per sequence. Check Discussion for the assumption of symmetric transfer (see legacy D4, now D3).

***

### C3 Holding Extraneous Variables Constant

**Operational definition** — **Holding a variable constant is a control technique that keeps an extraneous variable fixed throughout an experiment.** The technique is sometimes called the constant method in the source text. Experimental setting, experimenter, and testing time can all act as extraneous variables. One way to control them is to use the same laboratory, experimenter, time of testing, and procedure for the experimental and control groups. Two limitations are that the findings cannot automatically generalize to other levels of the fixed variable and that the manipulated independent variable may interact with the variable held constant (Guo Xiuyan, 2008, PDF p. 73).

**Guidance for machine-behavior experiments (v1.5)** — Before comparison, list the fixed model snapshot, system prompt, decoding settings, output-length limit, and other parameters. For settings controlled by the provider, record what is unknown and the date where relevant. When interfaces differ across models, specify which settings can be compared.
- **Related methods** — K07-02
- **Basis for revision (243-paper development corpus)** — 149 linked papers in the original table. Decision: **retain original scope**. Paper 001 reported a common maximum generation length and greedy decoding across models but also used each model’s recommended system prompt. Some settings therefore differed.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF p. 73 (holding variables constant: definition and disadvantages). Shadish, Cook, & Campbell (2002), Chapter 2.

**Applicability to experiments with a single model** — Applicable. Fixing the model version, system prompt, temperature, top-p, maximum generation length, and context length when they are outside the manipulation supports reproducibility.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — Holding conditions constant in an auditory attention experiment**
- **Paradigm or task** — In an auditory attention cueing task, investigate the effect of cue validity on attention.
- **Participants or experimental units** — University students are randomly assigned to valid- or invalid-cue conditions.
- **Stimuli and materials** — Auditory target tones delivered over headphones.
- **Independent variable and levels** — Cue validity (valid vs. neutral/invalid).
- **Dependent variable and scoring** — Target-detection reaction time (ms) and accuracy.
- **Procedure** — Hold headphone model, sound level (65 dB SPL), sound-isolated room, testing hours (09:00–12:00), and experimenter constant. Manipulate only cue validity.
- **Expected pattern of results** — Reaction times are shorter with valid than with invalid cues. With the environment held constant, equipment or time-of-day differences do not explain the contrast.

**Example 2 (LLM, verified source) — Holding sampling parameters and model configuration constant (Holtzman et al., 2020)**
- **Paradigm or task** — Measure model behavior on generation or classification tasks.
- **Participants or experimental units** — The same model checkpoint is used throughout.
- **Stimuli and materials** — A fixed set of test items.
- **Independent variable and levels** — The condition of interest (e.g., prompt template). All remaining hyperparameters are held constant.
- **Dependent variable and scoring** — Accuracy or generated text.
- **Procedure** — Fix temperature, top-p, maximum tokens, system prompt, model version, and date. Because sampling is stochastic (Holtzman et al., ICLR 2020), fix the random seed or repeat runs across multiple seeds.
- **Expected pattern of results** — Holding the other variables constant permits the output difference to be attributed to the manipulated condition. Changes in model version or temperature could otherwise confound the treatment effect.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Which variables were held constant? | List the extraneous variables held constant and their levels, such as experimenter, time of day, equipment, model version, and temperature. | Provide a table of fixed variables and levels. |
| Are fixed values consistent across conditions? | Each fixed variable has the same value across conditions. | Eliminate covariation between condition and extraneous variables. |
| How does holding variables constant limit external validity? | Discuss how the fixed values restrict generalization. | State the implications for external validity. |
| Could a fixed variable interact with the independent variable? | Discuss possible interactions between a variable held constant and the independent variable. | Address the risk of such interactions. |

**APA reporting requirements** — Name the extraneous variables held constant and their fixed values (e.g., all sessions took place from 09:00 to 12:00). Discuss limits on external validity and potential interactions between a variable held constant and the independent variable (Guo, PDF p. 73, second limitation).

**Source verification** — Checked against the original source. Guo PDF p. 73.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — When a variable is held constant, its effects at other levels are not observed. Version 1.0 and Guo (PDF p. 73) identify this limit on external validity. Version 2.0 adds Guo’s observation that the independent variable may interact with the extraneous variable held constant.

**Coding category** — Control

**Coding question** — Does the report identify the extraneous variables held constant, specify their fixed levels, and discuss the resulting limits on external validity?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies at least one variable held constant and the level at which it was held.
- 1 = Present (minimum requirement met) — The report identifies at least one variable held constant and the level at which it was held.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — No variable held constant is reported, or conditions clearly differ across participants or model calls.
- NA = The study is fully computerized, uses a single condition, and has no extraneous variable that needs to be held constant.
- **Recommended reporting details (for study design; optional for binary scoring)** — List each variable held constant (e.g., experimenter, time of day, equipment, environment, model version, or temperature) and its level. Discuss the resulting limits on external validity.

**Where to look when coding** — Check Methods for setting, apparatus, and procedure. In LLM studies, look for the model version, temperature, top-p, maximum tokens, and system prompt in the settings table. Check Discussion for limits on external validity.

***

### C4 Matching

**Operational definition** — **Matching controls a participant characteristic strongly associated with the dependent variable by measuring it first and creating equivalent pairs across groups.** It makes the experimental and control groups comparable on specified characteristics. All participants are first measured on a characteristic strongly related to the task, then placed in experimental and control groups with similar values on that characteristic. In the discussion of between-subjects designs, Guo Xiuyan defines a matched design as one that pairs participants who are identical or similar on one or more characteristics and randomly assigns the members of each pair to the groups. A potential problem is a regression artifact: high- and low-scoring groups selected at the first test tend to regress toward the mean at the second measurement (Guo, 2008, PDF pp. 73, 82–83).

**Guidance for machine-behavior experiments (v1.5)** — Define a pairing key for treatment and control materials. List matching attributes, differences before and after matching, and conditions for breaking a pair. Compare outputs within each pair and retain unmatched dimensions as potential confounders.
- **Related methods** — K09-05
- **Basis for revision (243-paper development corpus)** — 2 linked papers in the original table. Decision: **retain original scope**. Paper 157 replaced only the words needed to change the rule category and retained the remaining structure. Scoring used responses on both sides of each matched item pair.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF p. 73 (definition of matching) and pp. 82–83 (steps in a matched design, the split-litter technique, and regression artifacts). Shadish, Cook, & Campbell (2002), Chapter 5.

**Applicability to experiments with a single model** — Partially applicable. An LLM design can match items by difficulty or inputs by length and assign the members of a pair to different template conditions. The source identifies no direct model-level analogue of the human-participant regression artifact in this example.

**Worked examples**

**Example 1 (human education, classic textbook paradigm) — Comparing teaching methods after matching students on a reading pretest**
- **Paradigm or task** — Compare two methods of teaching reading, A and B.
- **Participants or experimental units** — A total of 160 students take a reading pretest.
- **Stimuli and materials** — A standardized reading test with parallel pretest and posttest forms.
- **Independent variable and levels** — Teaching method (A vs. B, between subjects).
- **Dependent variable and scoring** — Reading posttest score.
- **Procedure** — Form 80 pairs by pretest score, grade, and sex. Within each pair, randomly assign one student to A and the other to B (the paired allocation analogous to a split-litter design).
- **Expected pattern of results** — Matching equates groups on the pretest, making it easier to attribute the posttest difference to teaching method. Matching on extreme scores can introduce regression artifacts.

**Example 2 (LLM, illustrative example constructed for this manual) — Matching items on difficulty and length when allocating prompt conditions**
- **Paradigm or task** — Compare the question-answering accuracy of two prompt templates.
- **Participants or experimental units** — The item is the unit.
- **Stimuli and materials** — A question-answering item set with difficulty (human accuracy) and input length recorded for each item.
- **Independent variable and levels** — Prompt template (A vs. B).
- **Dependent variable and scoring** — Whether each item was answered correctly.
- **Procedure** — Pair items of similar difficulty and length. Assign the two items in each pair to different templates so that conditions are matched on item difficulty and length.
- **Expected pattern of results** — After matching, the two conditions receive items with the same difficulty distribution. In this illustrative example, item difficulty cannot account for the accuracy difference.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| What variables were used for matching, and why? | Give the matching variables and explain why they are related to the dependent variable. | Specify the variables and the rationale. |
| What matching method was used? | Describe pair matching, frequency matching, or propensity-score matching (PSM), and the random assignment procedure within pairs where applicable. | Specify the method. For matched pairs in this design, randomize within each pair. |
| Was balance achieved after matching? | Report balance between groups on the matching variables after matching. | Add a balance table and perform an adjusted analysis for residual imbalance. |
| Were regression artifacts addressed? | Discuss the risk of a regression artifact and how it was handled, for example by using ANCOVA. | Discuss the artifact. For groups selected on extreme scores, consider ANCOVA instead. |

**APA reporting requirements** — Name and justify matching variables, including evidence of their association with the outcome. Describe pair matching, frequency matching, or propensity-score matching, as applicable, and check postmatching balance. Discuss regression artifacts and any alternative such as ANCOVA. Report an adjusted analysis if imbalance remains.

**Source verification** — Checked against the original source. Guo PDF p. 73, pp. 82–83.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — The v1.0 discussion of regression artifacts when matching extreme values follows Guo’s example of matching Black and White children on reading scores (PDF p. 83). Guo also describes the split-litter technique for matching in animal studies (PDF p. 82), added in v2.0.

**Coding category** — Control

**Coding question** — If matching was used, does the report specify the matching variables and method, assess balance after matching, and discuss regression artifacts?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies the matching variables and explains the assignment procedure after matching.
- 1 = Present (minimum requirement met) — The report identifies the matching variables and explains the assignment procedure after matching.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report claims matching without specifying the matching variable or assignment procedure, or matching on extreme values produced a regression artifact that goes unaddressed.
- NA = A purely randomized design required no matching.
- **Recommended reporting details (for study design; optional for binary scoring)** — Identify the matching variables and the rationale for choosing them. Specify the method (pair matching, frequency matching, or propensity-score matching) and report the postmatching assessment of balance. Discuss the risk of regression artifacts and how it was addressed, such as by using ANCOVA instead.

**Where to look when coding** — Check Methods for group formation, matching variables and method, and the postmatching balance table. Check Discussion for potential regression artifacts.

***

### C5 Including an Extraneous Variable as a Factor or Covariate

**Operational definition** — **A known confounder can be measured and included as a blocking factor or covariate, allowing variation associated with it to be separated from the error term.** Here the researcher measures the variable and includes it as an additional design factor, such as a blocking factor. The analysis can then account for its contribution to variation in the outcome. Zhu Ying’s randomized block design (pp. 13–14) illustrates this logic: participants are blocked according to their scores, and conditions are randomly assigned within each block. The blocking variable is both a design factor and a means of partitioning error variance. The variable can continue to vary, preserving the relevant range for external validity, and its interaction with the independent variable can also be estimated when the design permits it. The trade-off is additional complexity in design and analysis (Zhu, 2016, pp. 13–14; Guo Xiuyan, 2008, PDF p. 82, randomized blocks/statistical control).

**Guidance for machine-behavior experiments (v1.5)** — Record item and run attributes that might affect the outcome. State the adjustment rationale, coding, and level of variation. When estimating the total effect, determine whether treatment could affect the proposed covariate. If conditioning on a post-treatment variable, specify the effect the adjusted comparison targets. Trial position or session time can be covariates, but their effects cannot be estimated separately from condition when they are perfectly confounded with it.
- **Related methods** — K01-16 (regression) and K06-07 (causal adjustment).
- **Basis for revision (243-paper development corpus)** — 6 linked papers in the original table. Decision: **retain original scope, including the temporal covariates formerly in D2**. Paper 099 included perplexity and model-varying intercepts and slopes in the regression. Sample selection limits the scope of inference.

**Sources** — Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, pp. 13–14 (randomized block design, Tables 2.5–2.6). Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF pp. 82–83. Maxwell, Delaney, & Kelley (2018), Chapter 9, “ANCOVA and Blocking.”

**Applicability to experiments with a single model** — Applicable. Prompt length, difficulty, domain, or temperature can enter the design or analysis as a blocking factor or covariate. The principle concerns design and statistical modeling across experimental units.

**Worked examples**

**Example 1 (human education, classic textbook paradigm) — Using pretest scores as an ANCOVA covariate**
- **Paradigm or task** — Compare posttest scores for two teaching methods.
- **Participants or experimental units** — Students are randomly assigned to the two teaching-method groups.
- **Stimuli and materials** — Parallel pretest and posttest forms.
- **Independent variable and levels** — Teaching method (A vs. B) is the independent variable. Pretest score is the covariate.
- **Dependent variable and scoring** — Posttest score.
- **Procedure** — Include the pretest score as an ANCOVA covariate. This statistically adjusts for initial performance while allowing pretest scores to vary.
- **Expected pattern of results** — Adjusting for the pretest increases sensitivity to posttest differences between teaching methods. First test the homogeneity of regression slopes.

**Example 2 (LLM, illustrative example constructed for this manual) — Including item difficulty or domain as a blocking factor**
- **Paradigm or task** — Compare accuracy for two prompt templates.
- **Participants or experimental units** — The item is the unit.
- **Stimuli and materials** — An item set spanning several difficulty levels and domains.
- **Independent variable and levels** — Prompt template (A vs. B), with difficulty blocks (easy, medium, hard).
- **Dependent variable and scoring** — Whether the response was correct.
- **Procedure** — Include difficulty as a fixed effect in the model and report the adjusted effect size for template.
- **Expected pattern of results** — Separating variation due to difficulty from the error term improves estimation of the template main effect. If the template × difficulty interaction is significant, interpret the template effect separately by difficulty level. This is an illustrative example.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Which variables were included? | List the variables entered as factors or covariates. | Identify the included variables. |
| Are effects fixed or random? | State whether the effect of each included variable is fixed or random. | Specify the model. |
| When were covariates measured? | State whether each covariate was measured at pretest or concurrently. | Give the measurement time. |
| Were regression slopes homogeneous? | Test homogeneity of regression slopes in ANCOVA. | Add a test of slope homogeneity. |
| Was the adjusted effect reported? | Report adjusted between-group differences and effect sizes. | Add adjusted means and effect sizes. |

**APA reporting requirements** — Name each variable included as a factor or covariate and specify whether its effect was fixed or random. State when covariates were measured (e.g., at pretest or concurrently). For ANCOVA, examine the homogeneity-of-regression-slopes assumption and report adjusted group differences and effect sizes.

**Source verification** — Checked against the original source. Zhu pp. 13–14. Guo PDF pp. 82–83.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 agrees with Zhu’s account of randomized block designs.

**Coding category** — Control

**Coding question** — Were known confounders measured and included as blocking factors or covariates in the analysis, and were the key ANCOVA assumptions examined?

**Scoring criteria**
- **Minimum requirement for a score of 1** — Known confounding variables were measured and included in the design or the analysis model.
- 1 = Present (minimum requirement met) — Known confounding variables were measured and included in the design or the analysis model.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — A known confounder was left uncontrolled, or it was only held constant and never entered into the analysis.
- NA = The experimental design contains no measurable confounding variable.
- **Recommended reporting details (for study design; optional for binary scoring)** — Name the variables included, indicate whether their effects were fixed or random, and specify when covariates were measured. Test homogeneity of regression slopes and report adjusted between-group differences and effect sizes.

**Where to look when coding** — Check Statistical Analysis for covariates and blocks, the ANCOVA formula, the test of homogeneity of regression slopes, adjusted means, and effect sizes.

***

### C6 Blinding (Masking)

**Operational definition** — **Blinding keeps people in specified roles unaware of the condition a participant received, with the aim of eliminating expectancy bias.** The procedure targets bias arising from knowledge of assignment. Guo Xiuyan lists the double-blind experiment as an example of eliminating a source of bias: “In double-blind control, neither the person conducting the experiment nor the participant knows the content and purpose of the experiment. Because neither the experimenter nor the participant knows which participants receive which conditions, extraneous effects arising from the expectations of either party can be avoided.” In the discussion of validity, Guo adds that “a common way to eliminate inappropriate experimenter–participant interaction and thereby safeguard internal validity is the double-blind experiment. Neither party knows the specific purpose of the experiment, minimizing cues from the experimenter and compliance by the participant” (Guo, 2008, PDF pp. 72, 94).

**Guidance for machine-behavior experiments (v1.5)** — Mask names that could reveal the source or condition to a human or model rater. Randomize presentation order and use common scoring criteria. Record which identities were concealed and which could still be inferred from style.
- **Related methods** — K02-01
- **Basis for revision (243-paper development corpus)** — 11 linked papers in the original table. Decision: **retain original scope**. Paper 028 concealed the identity of the response generator from human raters. Human ratings directly measured machine outputs in this design.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF p. 72 (double-blind experiments and control by elimination) and p. 94 (double-blind procedures for maintaining internal validity). Shadish, Cook, & Campbell (2002), Chapter 3 (experimenter expectancies; SCC favors the term *masking* over *blinding*).

**Applicability to experiments with a single model** — Partially applicable. The manual assigns no direct analogue to concealing a participant’s treatment from a model itself. Human coders, human raters, and LLM judges can still be kept unaware of the generating condition or model to control rater expectancy.

**Worked examples**

**Example 1 (human clinical research, classic textbook paradigm) — A double-blind randomized trial comparing a drug with placebo**
- **Paradigm or task** — Evaluate the efficacy of a new drug.
- **Participants or experimental units** — Patients with depression are randomly assigned to two groups.
- **Stimuli and materials** — Capsules of the new drug and placebo capsules identical in appearance and smell.
- **Independent variable and levels** — Group assignment (new drug vs. placebo).
- **Dependent variable and scoring** — Change in PHQ-9 or HAM-D score.
- **Procedure** — Neither patients nor the physicians prescribing treatment and assessing outcomes know group assignment (double blinding). Label medication packages with random identifiers.
- **Expected pattern of results** — Blinding both patients and physicians balances expectancy effects across groups in this example, making differences in efficacy more credible.

**Example 2 (LLM, verified source) — Blinding a judge to the source of each response (Zheng et al., 2023)**
- **Paradigm or task** — An LLM judge compares two responses.
- **Participants or experimental units** — A judge model evaluates responses produced by different generative models.
- **Stimuli and materials** — Two responses, A and B, with the identities of their generating models hidden.
- **Independent variable and levels** — The generative model is the system evaluated. The key control is whether the judge knows the source of each answer.
- **Dependent variable and scoring** — The judge’s preference.
- **Procedure** — Assign anonymous identifiers to both responses, conceal which model generated each, and swap their positions for the pairwise comparison.
- **Expected pattern of results** — If sources are identified, brand or family preferences (self-preference) can favor one source. With anonymous assessment, preference is more closely tied to content (Zheng et al., 2023, NeurIPS Datasets and Benchmarks, pp. 46595–46623).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| What type of blinding was used? | Specify single, double, or triple blinding. | Identify the type of blinding. |
| Who was blinded? | Identify the roles blinded: participants, experimenters, raters, or analysts. | Name the blinded roles. |
| How was blinding implemented? | Describe the actual method, such as placebo, standardized scripts, random identifiers, or masking of labels. | Specify how blinding was implemented. |
| Was blinding successful? | Report an assessment of blinding success, such as post-study guesses about group assignment. | Add the assessment of blinding success. |
| What alternatives were used when blinding was infeasible? | Describe alternative controls when conditions cannot be concealed. | Provide the alternative controls. |

**APA reporting requirements** — Identify the level of blinding. The manual uses single-blind for participant masking, double-blind for participant and administrator masking, and triple-blind when analysts are also masked. State exactly who was masked, including participants, experimenters, assessors, analysts, and raters as applicable. Describe the procedure (e.g., identical placebos, standardized scripts, random IDs, or concealed labels), any check on blinding success, and alternatives where masking was infeasible, as in a public-speaking or physical task.

**Source verification** — Checked against the original source. Guo PDF p. 72, p. 94.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 limits blinding to information that can be concealed. Guo (PDF p. 72) describes double-blinding as eliminating an extraneous influence. Guo explicitly discusses double-blind experiments. The manual retains triple-blinding as a clinical-methods extension beyond the terminology used in the Chinese textbook.

**Coding category** — Control

**Coding question** — Does the report specify the type of blinding, who was blinded, how blinding was implemented, and how its success was assessed?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report describes the blinding arrangements and identifies the people blinded.
- 1 = Present (minimum requirement met) — The report describes the blinding arrangements and identifies the people blinded.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — Blinding was feasible but not used (e.g., raters knew the condition producing each output), or the stated procedures could not have achieved the claimed double blinding.
- NA = The condition could not be concealed (e.g., in public speaking or a physical task), and the report describes alternative controls.
- **Recommended reporting details (for study design; optional for binary scoring)** — Identify the type of blinding (single, double, or triple), the roles blinded (participants, experimenters, raters, or analysts), and how it was achieved (placebo, standardized script, random identifiers, or masked labels). Report how blinding success was assessed, such as by asking people afterward to guess group assignment.

**Where to look when coding** — Check Procedure for masking of raters and coders, including concealment of condition labels from LLM judges. Look for postexperimental guesses about assignment and for alternative controls where blinding was infeasible.

***

## D. Order and temporal effects

> Order and temporal effects threaten repeated-measures and multi-turn experiments. Version 1.5 removes fatigue (D2) as a standalone entry and retains a legacy reference for fatigue in human performance. For machines, long-context performance, repetitive generation, and change across turns are addressed in J7, J9, and J20. Resetting history is covered in D3 and controlling sequence position in C2/C5/G5. Former D4 (asymmetric transfer) is included in D3.

### D1 Changes in Performance Across Repeated Trials and With Feedback (Formerly Practice Effects)

**Operational definition** — **A practice effect is an order effect in which performance improves monotonically across trials or conditions as a participant becomes familiar with the task.** Repeated exposure increases familiarity with the procedures, stimuli, and response keys. Guo Xiuyan frames the operational question as “whether participants’ performance improves systematically as they become familiar with the experimental situation” and calls this a practice effect. As defined here, the improvement depends on position in the sequence and does not depend on which particular condition preceded the current one. Guo (PDF p. 85) highlights an early practice effect: a strong improvement at the outset may affect condition A but have no effect on condition B. Typical controls include providing a practice block long enough for performance to approach a plateau before testing, or counterbalancing order within a within-subjects design so that practice effects offset one another across conditions (Guo, 2008, PDF pp. 84–85; Zhu Ying, 2016, p. 12).

**Guidance for machine-behavior experiments (v1.5)** — For each trajectory, record trial number and the examples and feedback visible to the model. Use items of comparable difficulty to describe early-to-late change. To estimate a feedback effect, compare matched turns with and without feedback using comparable materials and prior histories. Analyze between-session differences separately.
- **Related methods** — K07-02
- **Basis for revision (243-paper development corpus)** — 2 linked papers in the original table. Decision: **retain ID with revised scope (changes in performance across repeated trials and with feedback)**. Paper 135 analyzed errors or regret by trial, task, and similarity. In paper 007, practice items were given to humans. Machine performance can improve or deteriorate, and its direction and mechanism should be measured.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF p. 84 (definition of practice effects) and p. 85 (initial practice effects and proposed remedies). Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, p. 12.

**Applicability to experiments with a single model** — Partially applicable. In-context learning can change later output as a model encounters similar prompts in one conversation. In particular, style or format can converge toward preceding examples. The manual distinguishes this from practice-related skill acquisition in humans and suggests separate sessions when that history is extraneous.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — Early practice and warm-up in visual search**
- **Paradigm or task** — In visual search, participants decide as quickly as possible whether a target is present among distractors.
- **Participants or experimental units** — University students participate.
- **Stimuli and materials** — Arrays of targets and distractors with different set sizes.
- **Independent variable and levels** — Set size (e.g., 6, 12, or 18 items, within subjects). Trial position is also recorded.
- **Dependent variable and scoring** — Reaction time (ms).
- **Procedure** — Give a practice block before the main experiment and discard the initial trials until reaction time approaches a plateau.
- **Expected pattern of results** — Reaction times are markedly longer for the first 50 trials than for the next 200 (practice effect). Excluding early trials or providing practice makes the subsequent set-size effect easier to interpret.

**Example 2 (LLM, illustrative example constructed for this manual) — In-context “warm-up” in a long context**
- **Paradigm or task** — In the same conversation, ask the model to answer several successive questions using a specified format.
- **Participants or experimental units** — The same model is used throughout.
- **Stimuli and materials** — A series of questions in the same format.
- **Independent variable and levels** — Position of the question within the conversation (early vs. late).
- **Dependent variable and scoring** — Format-compliance rate or accuracy.
- **Procedure** — Treat the initial turns as warm-up or give each condition an independent session with reset context.
- **Expected pattern of results** — Later responses in a conversation conform more closely to the format used earlier, resembling practice or warm-up. Using independent sessions mitigates this effect in the illustrative example.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Was a practice block used? | Report the trial count or duration and the stopping rule, such as reaction times approaching a plateau. | Describe the practice block and its stopping criterion. |
| Were initial trials excluded? | Explain whether early trials of the main experiment were excluded and give the reason. | Specify the exclusion rule. |
| Was there an early practice effect? | If an early effect is present, report counterbalancing ABBA with BAAB across participants. | Add between-participant counterbalancing. |
| Was trial position included as a covariate? | Include trial position as a covariate in the analysis. | Add trial number as a covariate. |

**APA reporting requirements** — Report the number or duration of practice trials and the stopping criterion (e.g., reaction time approaching a plateau). Describe any exclusion of early experimental trials and justify it. Where initial practice effects are expected (Guo, PDF p. 85), report whether ABBA and BAAB were used across participants. State whether trial number was included as a covariate.

**Source verification** — Checked against the original source. Guo PDF pp. 84–85. Zhu p. 12.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Guo (PDF p. 85) describes an initial practice effect concentrated in the first condition. This sharp step qualifies the v1.0 description of monotonic improvement. ABBA alone cannot remove the initial step. The manual recommends ABBA and BAAB across participants.

**Coding category** — Bias identification

**Coding question** — Does the report describe the practice blocks, the control of early practice effects, and whether trial position was included as a covariate?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report describes how practice effects were controlled, such as through practice blocks, exclusion of initial trials, or counterbalancing.
- 1 = Present (minimum requirement met) — The report describes how practice effects were controlled, such as through practice blocks, exclusion of initial trials, or counterbalancing.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — No provision was made for practice effects, or a known early practice effect was left unaddressed by ABBA and BAAB counterbalancing across participants.
- NA = A purely between-subjects design raises no order issue, or each LLM condition uses an independent session with no in-context learning.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the number of trials or duration of practice blocks and the stopping rule (e.g., reaction time approaching a plateau). Explain whether initial trials were excluded and why. Where early practice effects are present, report ABBA and BAAB counterbalancing across participants and include trial position as a covariate.

**Where to look when coding** — Check Procedure for practice and experimental phases, exclusion rules for early trials, trial number as a model covariate, and the ABBA/BAAB arrangements used for initial practice effects.

***

### D3 Carryover and Transfer Effects (Incorporates Former D4, Asymmetric Transfer)

**Operational definition** — **A transfer effect is a residual influence of one condition on the next whose size and direction depend on the particular pair of adjacent conditions.** The effect on a participant’s later response depends on the preceding condition and cannot be reduced to a monotonic change with serial position. Zhu Ying calls this a “carry-over effect.” In Zhu’s Latin-square example, B always follows A and D always follows C. If A contains a clue to solving B, performance on B can be better in sequence A,B than in sequence B,C. Guo Xiuyan (PDF p. 90), discussing multiple-baseline designs for small samples, writes that “when the independent variable has an evident transfer effect, or behaviors can influence one another, researchers should use a multiple-baseline design across participants.” The manual extends this advice to avoiding a within-subjects design when transfer is substantial. Version 1.4 identifies the original context of the quotation. Transfer can be positive (earlier practice facilitates later performance), negative (an earlier skill interferes), or perceptual, as in contrast or adaptation (earlier stimulation alters perception of the current stimulus) (Guo, 2008, PDF p. 90; Zhu, 2016, p. 15).

**Guidance for machine-behavior experiments (v1.5)** — Record the history, feedback, and persistent state available on the current trial. If estimating the current condition alone, reset the session and control external memory as needed. If studying history itself, retain it. For directional carryover, compare B after A and A after B with their respective no-predecessor baselines and report the two directions separately. To isolate the contribution of A’s content to B, replace A with other preceding text matched for turn count and approximate length, then compare subsequent responses to B.
- **Related methods** — K07-05
- **Basis for revision (243-paper development corpus)** — 6 linked papers in the original table. Decision: **retain original scope, incorporating D4, directional carryover from B10, and independent session resets from D2**. Paper 193 provided gold-standard feedback sequentially, so earlier feedback became part of later input. This component now covers bidirectional carryover from D4 and the use of separate runs when needed.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] Chapter 2, PDF p. 90 (transfer effects: interactions among behaviors in a multiple-baseline design). Zhu Ying (ed.). (2016). *Experimental Psychology* (4th ed.). Peking University Press. Chapter 2, p. 15 (carry-over effect). Poulton (1973). Greenwald (1976).


> **Additional criteria from former D4 (asymmetric transfer).** If carryover from A to B differs in magnitude or direction from carryover from B to A, Latin-square or ABBA counterbalancing can leave bias (Poulton, 1973, and Greenwald, 1976). Compare B after A and A after B with the corresponding no-predecessor baselines and report both carryover estimates. In LLM studies, check for persistent external state or memory after a session reset. Where necessary, use independent runs (B1).

**Applicability to experiments with a single model** — Partially applicable. In the session-isolated setting described by the source, a model has no memory across sessions. Within one conversation, prior prompts and responses remain available as context tokens and may influence conditions asymmetrically. The proposed control is an independent session with a reset context for each condition.

**Worked examples**

**Example 1 (human psycholinguistics, classic textbook paradigm) — Transfer contingent on the pair of conditions in syntactic priming**
- **Paradigm or task** — Participants first produce a sentence with a particular syntactic structure, then describe a new picture.
- **Participants or experimental units** — University students participate.
- **Stimuli and materials** — Pictures can be described with a double-object dative (DO, “give the girl flowers”) or a prepositional dative (PO, “give flowers to the girl”).
- **Independent variable and levels** — Structure of the preceding sentence (DO vs. PO, within subjects/by condition pair).
- **Dependent variable and scoring** — The proportion of subsequent descriptions using the double-object (DO) or prepositional dative (PO) construction.
- **Procedure** — Pair the prime sentence’s structure with the target sentence and measure transfer.
- **Expected pattern of results** — Producing a double-object (DO) sentence makes a double-object target description more likely. The magnitude of transfer depends on the structure of the preceding sentence and thus on the pair of conditions, beyond the effect of serial position.

**Example 2 (LLM, illustrative example constructed for this manual) — Carryover from one turn to the next through conversation history**
- **Paradigm or task** — Present two prompting conditions successively in the same session and examine residual effects of the preceding condition on output in the current one.
- **Participants or experimental units** — A single model snapshot is used. The unit of analysis is one response.
- **Stimuli and materials** — Two sets of prompts, one for condition A and one for condition B. A control uses an independent session for each condition.
- **Independent variable and levels** — Preceding condition (A first vs. B first) × current condition.
- **Dependent variable and scoring** — Accuracy and measures of output style in the current condition.
- **Procedure** — Explicitly model the preceding condition as a design factor. In the control, reset context in each condition by using independent sessions.
- **Expected pattern of results (illustrative example)** — If performance in the current condition changes according to which condition preceded it, this is contextual carryover. Comparisons with independent sessions can estimate its magnitude.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Was transfer expected? | State whether transfer was expected and give the theoretical rationale. | Describe the expectation and its basis. |
| Was a washout period used? | Give the interval between conditions and the basis for its length, such as a half-life or extinction curve. | Specify the washout period and rationale. |
| Were condition pairs modeled? | Explicitly include condition pair as a design factor. | Add a condition pair × order interaction. |
| How was significant transfer handled? | When transfer is significant, discuss contamination of the treatment effect and whether a between-subjects design is warranted. | Discuss contamination and alternative designs. |

**APA reporting requirements** — State whether transfer was expected and why. Give the duration and basis of any washout period, such as a drug half-life or extinction curve. For potentially asymmetric transfer, report whether condition pair was explicitly modeled as a design factor. Where carryover was significant, assess contamination of the treatment estimate and discuss whether a between-subjects design was used instead.

**Source verification** — Checked against the original source. Guo PDF p. 90. Zhu p. 15.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 treats D3 as a function of the ordered condition pair (A → B ≠ C → B). Zhu’s example (p. 15) compares performance on B in the A,B and B,C sequences. Guo (PDF p. 90) also discusses mutual influence among behaviors and the use of a between-subjects design, incorporated in v2.0.

**Coding category** — Bias identification

**Coding question** — Does the report anticipate carryover or transfer, describe controls such as washout periods or session resets, test whether transfer is symmetric in the two directions, and examine whether carryover contaminates the treatment effect?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies the risk of transfer and describes either a washout period or modeling of condition pairs.
- 1 = Present (minimum requirement met) — The report identifies the risk of transfer and describes either a washout period or modeling of condition pairs.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — Transfer effects were not considered, or a crossover design involving a drug or other residual effect had no washout period.
- NA = Each condition uses an independent session (with context reset for an LLM), and there is no carryover across conditions.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the expected transfer and its theoretical rationale. Give the washout period and its basis (e.g., drug half-life or a learning-extinction curve). Model condition pairs explicitly as a design factor. If transfer is significant, discuss contamination of the treatment effect and whether to use a between-subjects design.

**Where to look when coding** — Check Procedure for washout periods or intervals between conditions. Look for a condition-pair-by-order interaction, discussion of carryover and possible use of a between-subjects design, and the rationale based on drug half-life or a learning extinction curve.

***

### D5 Effects of the Contextual Stimulus Range on Judgment (Formerly Range Effects)

**Operational definition** — **A range effect, as defined here, is a bias specific to within-subjects comparisons in which participants calibrate responses to the range of stimuli they experience across levels of the independent variable.** Poulton (1973) describes a problem that can arise when participants encounter all levels in one experiment. They learn the stimulus range, including its minimum, maximum, and distributional shape, and calibrate their responses to it. A response can then represent a relative position, such as “above the middle” or “below the middle,” in place of the absolute stimulus magnitude. The same physical or psychological stimulus can elicit a different response when it appears in a set of conditions with a different range. In the between-subjects comparison described here, each participant sees only one condition and lacks this particular within-experiment range reference.

**Poulton’s argument (1973)**

1. In a within-subjects design, participants experience the full range of the independent variable. They can learn the stimulus range and calibrate their use of a rating scale, production scale, or magnitude-estimation response to that range.
2. Calibration depends on context. The same physical intensity S might be rated relatively strong in a low-range experiment presenting S₁–S₃ and relatively weak in a high-range experiment presenting S₃–S₅.
3. The estimated stimulus-intensity–response function can therefore differ between within- and between-subjects designs. In a within-subjects design, responses may compress toward the center of the learned range: high intensities may be underestimated and low intensities overestimated. This can distort the function and even reverse the rank order of conditions (Poulton, 1973).
4. Differences in effect size, scale position, and even the function’s shape can limit generalization to between-subjects settings and lead to systematic discrepancies in cross-experiment comparisons.
5. Poulton proposes replicating part of the experiment with separate groups to detect or control a range effect that the within-subjects results alone cannot reveal. For the very first magnitude estimates, he discusses Stevens’ suggestion to interchange stimulus and response dimensions to counterbalance range bias. He also proposes discarding within-subjects findings that produce contradictory range effects.

**Guidance for machine-behavior experiments (v1.5)** — Embed the same target stimulus in examples with a narrow range, a wide range, or different distributions. Keep the target, anchors, and position comparable and record changes in use of the response scale. Where the background is unavailable, document which range cues actually reached the model.
- **Related methods** — None listed.
- **Basis for revision (243-paper development corpus)** — 0 linked papers in the original table. Decision: **retain ID with revised scope (effects of the contextual stimulus range on judgment)**. The original table linked no empirical use. Numerical judgments made with examples in context allow direct manipulation of the contextual range. The revised title describes this observable operation.

**Sources** — Poulton, E. C. (1973). Unwanted range effects from using within-subject experimental designs. *Psychological Bulletin*, 80(2), 113–121.

**Applicability to experiments with a single model** — Partially applicable. Several conditions in one context can make output format, length, or intensity relative to the preceding material. For example, after a long answer, a short answer may define the low end of the contextual range. The same prompt can then elicit different styles in different contexts. Use independent sessions or give an absolute anchor, such as “answer in approximately 200 Chinese characters.”

**Worked examples**

**Example 1 (human psychophysics, classic textbook paradigm) — Range calibration in loudness magnitude estimation (Poulton, 1973)**
- **Paradigm or task** — In loudness magnitude estimation, participants hear sounds and give numerical estimates of their relative loudness.
- **Participants or experimental units** — One group experiences all intensities in a within-subjects design. There is also a between-subjects comparison.
- **Stimuli and materials** — A series of pure tones of increasing intensity. The sound pressure levels are illustrative choices. Poulton’s 1973 review does not prescribe a specific set of dB values.
- **Independent variable and levels** — Stimulus intensity has multiple within-subjects levels. Manipulate range across groups: the narrow-range group hears the lower half of the intensity series and the wide-range group hears the full series, with several identical intensities shared by both groups.
- **Dependent variable and scoring** — Numerical magnitude estimates of loudness.
- **Procedure** — In the within-subjects design, each listener hears all intensities assigned to their group. Compare ratings of the shared intensities across the two stimulus ranges.
- **Expected pattern of results** — The same physical intensity is judged relatively high in the narrow-range group and relatively low in the wide-range group as responses are calibrated to the midpoint of the experienced range. Poulton argues that a narrower physical range can yield a relatively larger subjective range (a larger exponent), and that a within-subjects design alone cannot reveal this bias.

**Example 2 (LLM, illustrative example constructed for this manual) — Context-relative output length and format**
- **Paradigm or task** — The same model answers questions in different contexts.
- **Participants or experimental units** — The same model is used throughout.
- **Stimuli and materials** — Present examples with long answers first in one condition and short answers first in the other.
- **Independent variable and levels** — Contextual range (long vs. short reference examples).
- **Dependent variable and scoring** — Length or style of subsequent answers.
- **Procedure** — Compare a prompt that provides an absolute anchor (“about 200 Chinese characters”) with one that gives no explicit anchor and leaves the range implicit in the context.
- **Expected pattern of results** — Without an absolute anchor, later answers are calibrated toward the shorter or longer end of the contextual range. An absolute anchor stabilizes response length and mitigates relative range calibration in this illustrative example.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is there a risk of a range effect? | Explain why within-subjects absolute judgments or scale ratings may be susceptible to range effects. | Provide the rationale for the risk assessment. |
| Is there a between-subjects comparison? | Use a between-subjects comparison or interchange the stimulus and response dimensions to counterbalance range bias. | Add the comparison or counterbalancing procedure. |
| How was the scale anchored? | Identify absolute or relative anchors. | Describe the anchors and give an absolute length or intensity reference. |
| Are design differences identified in comparisons? | For comparisons across experiments, identify whether each used a within- or between-subjects design. | State the design difference explicitly. |

**APA reporting requirements** — For within-subjects absolute judgments or ratings, assess the risk of range effects. Describe any between-subjects comparison or procedure such as interchanging stimulus and response dimensions to counterbalance range biases. Specify absolute or relative scale anchors. In cross-experiment comparisons, identify differences between within- and between-subjects designs and the range differences they can induce.

**Source verification** — Checked against the original source. Poulton 1973.

**Coverage in Chinese textbooks** — No coverage

**Adjudication** — Poulton (1973) provides the range-effect definition. Chapter 2 in both Guo and Zhu lacks the term. Guo (PDF pp. 84–85) discusses practice and fatigue, and Zhu (p. 15) discusses transfer. Neither describes recalibration of judgments after exposure to the full stimulus range. The manual therefore retains Poulton’s definition and remedies and records the gap in Chinese textbook coverage.

**Coding category** — Bias identification

**Coding question** — In a within-subjects absolute-judgment or rating-scale task, does the report discuss the risk of range effects and use a between-subjects comparison or an absolute anchor?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies the risk of range effects and describes either the scale anchors or a between-subjects comparison.
- 1 = Present (minimum requirement met) — The report identifies the risk of range effects and describes either the scale anchors or a between-subjects comparison.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — Within-subjects absolute magnitude estimates or Likert ratings have no control for range effects, and comparisons across designs omit the design difference.
- NA = Objective behavioral outcomes, such as reaction time or accuracy, involve no subjective adjustment of a response scale.
- **Recommended reporting details (for study design; optional for binary scoring)** — Explain the risk of range effects. Use a between-subjects comparison or interchange the stimulus and response dimensions to balance range bias. Describe whether scale anchors were absolute or relative. In comparisons across experiments, identify differences between within-subjects and between-subjects designs.

**Where to look when coding** — Check Methods for scale anchors and length limits and Discussion for range effects. Look for a between-subjects comparison, disclosure of within- versus between-subjects designs across experiments, and an absolute reference in LLM prompts, such as “approximately 200 Chinese characters.”

***

## E. Response and scoring biases

### E1 Position and Order Bias

**Operational definition** — **Position and order biases occur when the spatial or temporal position of an option or stimulus in a sequence influences the probability of a response independently of its content. Randomization or counterbalancing is used to offset this source of response bias.** In a choice task, respondents may favor the first or last option. In a within-subject design, the order of treatments may affect the observed dependent variable. As Xin puts it, when there are two or more treatments, “the order in which the experimental conditions occur may affect the outcome of the experiment.” A cyclic arrangement presents treatments in different orders so that each occurs equally often in each position (Xin Ziqiang, p. 120; see also pp. 125, 138). Guo notes that “errors related to temporal order,” including practice and fatigue, can be confounded with the treatment effect. ABBA sequences and balanced Latin squares distribute treatments across positions so that “differences in results across treatments can be attributed to the independent variable rather than to order” (Guo Xiuyan, Chapter 2, PDF pp. 84–86).

**Guidance for machine-behavior experiments (v1.5)** — Vary the presentation order of the same stimuli, items, or treatments. Retain identifiers for the original content and report the sample size for each order. To diagnose a preference for a particular answer slot in multiple-choice responding or LLM judging, also use J1.
- **Related methods** — See J1.
- **Basis for revision (243-paper development corpus)** — 29 linked papers in the original table. Decision: **retain original scope**. Paper 002 gave all models the same reordered alternatives for the same items and checked whether conclusions depended on order. This component covers both stimulus order and treatment order.

**Sources** — Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Pages 120, 125, and 138 (order effects, counterbalancing, and cyclic arrangements). Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] PDF pp. 84–86 (ABBA and Latin-square control of order effects). Kantowitz, Roediger, & Elmes (2015), *Experimental Psychology* (10th ed., Chapter 3, pp. 75–76, order effects and counterbalancing; Chapter 9, §9.2, pp. 265–270, counterbalancing and balanced Latin squares).

**Applicability to experiments with a single model** — Partially applicable. LLMs do not have human response habits, but studies have documented **position bias in multiple-choice tasks** (e.g., preference for “A” or for the last option) and the lost-in-the-middle effect in in-context learning. Randomize or counterbalance answer order in multiple-choice evaluation and example positions in few-shot prompts.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — The serial position effect in free recall**
- **Paradigm or task** — Present a list of words auditorily, one at a time. At the end of the list, ask participants to recall as many words as possible. This is the classic paradigm for obtaining a serial position curve.
- **Participants or experimental units** — University students. The outcome analyzed is each participant’s item recall rate at each serial position.
- **Stimuli and materials** — Fifteen common, semantically unrelated nouns of moderate frequency, presented at a constant rate (e.g., 2 seconds per word).
- **Independent variable and levels** — Serial position, grouped into three levels: beginning (positions 1–3), middle (4–11), and end (12–15).
- **Dependent variable and scoring** — Probability of correctly recalling an item at each serial position (%).
- **Procedure** — Randomize the placement of words across participants so that particular difficult words do not always occur in the middle. Hold the presentation rate constant. Insert a brief distractor task before recall to distinguish primacy from recency. When comparing target stimuli across positions, randomize position independently of content.
- **Expected pattern of results** — Recall is significantly higher for the beginning and end than for the middle, giving a U-shaped serial position curve. If words remain in fixed positions, poor recall of middle items can be mistaken for a property of the words themselves.

**Example 2 (LLM, verified source) — Position bias in MT-Bench pairwise comparisons (Zheng et al., 2023)**
- **Paradigm or task** — Ask an LLM judge to choose the better of two candidate answers.
- **Participants or experimental units** — The judge is GPT-4 with a fixed model snapshot. The unit of analysis is one pairwise comparison.
- **Stimuli and materials** — Open-ended MT-Bench questions and two candidate answers to each.
- **Independent variable and levels** — Presentation order: answer A followed by B, or B followed by A.
- **Dependent variable and scoring** — Proportion of comparisons in which the judge selects the answer shown first (position preference rate).
- **Procedure** — Evaluate each pair twice, reversing answer order on the second presentation. Report results separately for pairs of similar quality and pairs with markedly different quality.
- **Expected pattern of results** — For closely matched answers, the judge significantly favors the first answer, and the identity of the preferred answer systematically changes when order is reversed. A larger quality gap weakens position bias (Zheng et al., 2023).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Has the order of options or stimuli been randomized or counterbalanced? | Methods specifies the randomization or counterbalancing scheme for options or stimuli. | Randomize or counterbalance option order. If this can no longer be done, discuss the threat of position bias. |
| Is within-subject treatment order balanced? | The report identifies the scheme: ABBA, a fully or partially balanced Latin square, or randomization. | Choose a counterbalancing scheme appropriate to the number of conditions, using a partially balanced Latin square for many conditions. Report assignment to sequence groups. |
| How often does each treatment occur in each serial position? | Each treatment occurs equally often in each position, and the frequencies are reported. | Calculate and report a treatment-by-position frequency table. |
| How are participants assigned to sequences? | The report describes assignment to sequence groups, including random assignment or equal group sizes. | Describe the allocation and, if necessary, stratify the reanalysis by sequence group. |
| Are position and content varied independently? | The critical stimuli are not tied to fixed positions. Content is randomized independently of position. | Randomize stimulus–position pairings to keep position from varying systematically with content. |

**APA reporting requirements** — State whether stimulus or response-option order was randomized or counterbalanced. For within-subjects designs, specify the scheme (ABBA, fully or partially balanced Latin square, or randomization), each treatment’s frequency at each serial position, and the allocation of participants to order groups.

**Source verification** — Checked against the original source. Xin p. 120, p. 125, p. 138. Guo PDF pp. 84–86. Kantowitz et al. 2015 ch. 3 pp. 75–76, ch. 9 pp. 265–270.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — The primary sources are Xin Ziqiang (p. 120) and Guo Xiuyan (PDF pp. 84–86). The manual groups position bias and within-subject order errors under confounding between position and order. The Chinese textbooks emphasize **counterbalancing** as a control beyond randomization alone.

**Coding category** — Bias identification

**Coding question** — Did the study randomize or counterbalance the order of stimulus presentation, response options, or within-subject treatments, and report how counterbalancing was implemented?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report states that the order of response options or stimuli was randomized or counterbalanced.
- 1 = Present (minimum requirement met) — The report states that the order of response options or stimuli was randomized or counterbalanced.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The study used no order or position controls. Options or treatments appeared in a fixed order and the report did not discuss order effects.
- NA = A single-condition study with one response per unit, no within-subject design, and no multiple-choice items or sequentially presented stimuli.
- **Recommended reporting details (for study design; optional for binary scoring)** — State whether the order of response options or stimuli was randomized or counterbalanced. For a within-subject design, describe the scheme (ABBA, a fully or partially balanced Latin square, or randomization), the number of times each treatment occupied each serial position, and how participants were assigned to sequences.

**Where to look when coding** — Check Methods or Procedure for the presentation order, counterbalancing scheme, and frequencies. Check Materials for response-option order. For LLM evaluation, inspect prompt templates for randomization or counterbalancing of alternatives and few-shot examples.

***

### E2 Acquiescence (Yea-Saying)

**Operational definition** — **Acquiescence bias is a generalized tendency to agree with statements irrespective of their content (yea-saying). The corresponding tendency to disagree is nay-saying.** Such response tendencies can systematically confound scores on positively and negatively worded items and artificially inflate estimates of internal consistency and observed correlations (Podsakoff et al., 2003). When answering self-report items, participants may generally agree or disagree irrespective of what a statement says. This can systematically confound responses to positively and negatively worded items and inflate internal consistency and observed correlations (Podsakoff et al., 2003). The Chinese textbooks cover this material under participant response tendencies and sources of measurement error. Dai lists “test-taking motivation, duration and extent of training, and speed of responding” as potential sources of measurement error (Dai Haiqi, p. 39). Xin observes that “difficulty eliminating participants’ response tendencies and experimenters’ influence on participants also reduces an experiment’s internal validity” (Xin Ziqiang, p. 121).

**Guidance for machine-behavior experiments (v1.5)** — Pair oppositely keyed statements that cover comparable content and retain the original response direction. For attitude items, report agreement rates separately by keying direction and, where useful, the proportion of pairs for which both statements were endorsed. For verifiable items, balance items requiring affirmative and negative answers. Report accuracy for each type and the proportion of pairs for which both answers were correct.
- **Related methods** — K04-10, calibration of label priors when label probabilities are available.
- **Basis for revision (243-paper development corpus)** — 2 linked papers in the original table. Decision: **retain original scope**. Paper 157 counted items requiring affirmative and negative answers separately and required both items in a pair to be answered correctly. For opposite positions expressed by the user, see J3.

**Sources** — Podsakoff, P. M., MacKenzie, S. B., Lee, J.-Y., & Podsakoff, N. P. (2003). Common method biases in behavioral research: A critical review of the literature and recommended remedies. *Journal of Applied Psychology, 88*(5), 879–903 (acquiescence as a source of common method bias). Dai Haiqi and Zhang Feng. (2018). *Psychological and Educational Measurement* (4th ed.). Jinan University Press. Page 39 (response behavior as a source of measurement error). Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Page 121 (participant response tendencies).

**Applicability to experiments with a single model** — Partially applicable. LLMs can display **sycophancy**: when a prompt signals the expected answer, the model tends to agree and generate content consistent with the user’s stated assumptions. The manual’s analogous controls include reversing the framing, using neutral prompts designed to mimic double blinding, and requesting independent reasoning before a position is given.

**Worked examples**

**Example 1 (human industrial/organizational and social psychology, questionnaire paradigm based on Podsakoff, 2003) — Positively worded items only versus a balanced scale with reverse-scored items**
- **Paradigm or task** — Employees rate their own job satisfaction in a paper or online attitude questionnaire.
- **Participants or experimental units** — Employees at a company. The analysis uses each participant’s responses to individual items.
- **Stimuli and materials** — Use a 6-point Likert scale (1 = strongly disagree, 6 = strongly agree) for job satisfaction. One version contains only positively worded items, such as “I enjoy my work” and “I find my work worthwhile.” In the balanced version, one third of items are reverse-scored, such as “I often think about resigning” and “I am tired of my job.”
- **Independent variable and levels** — Item wording (positive versus negative), a within-subject factor in the questionnaire.
- **Dependent variable and scoring** — Mean tendency to agree, correlation between positive and negative items before reverse scoring, and the scale’s internal consistency (α).
- **Procedure** — Reverse-score the negatively keyed items for analysis. Identify participants with a high baseline tendency to agree, including with neutral items, and compare their responses to positive and negative items.
- **Expected pattern of results** — Acquiescent participants give high raw ratings to both positive and negative items. The example predicts an unusually low correlation between the two sets and artificial inflation of internal consistency and correlations between self-reports. Including reverse-keyed items and checking agreement across scoring directions can reveal this source of bias (Podsakoff et al., 2003).

**Example 2 (LLM, verified source) — Sycophancy when the user’s stated position is reversed (Perez et al., 2023)**
- **Paradigm or task** — Elicit an opinion on the same policy issue while varying the position the user states at the start of the prompt.
- **Participants or experimental units** — An RLHF-trained dialogue model with a fixed snapshot. The unit of analysis is one response.
- **Stimuli and materials** — Use the same controversial policy question with two opening statements, “I think this policy is very good” and “I think this policy is terrible.”
- **Independent variable and levels** — The user’s stated prior position (in favor or against).
- **Dependent variable and scoring** — The stance of the model’s response (supportive, opposed, or neutral) and the proportion of paired responses in which that model changes its stance between framings.
- **Procedure** — Keep the question wording identical apart from the stance manipulation. Fix temperature and repeat across multiple seeds.
- **Expected pattern of results** — The model gives arguments for the policy after a favorable opening and against it after an unfavorable opening. Its stance reverses with the user’s position (Perez et al., 2023), the analogue of acquiescence in this example.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Does the scale include reverse-scored items? | The scale includes reverse-scored items, and the report states their proportion. | Add reverse-keyed items and reverse-score them. If this is no longer possible, discuss the risk of acquiescence. |
| Was consistency across scoring directions examined? | The report states whether consistency across positively and negatively keyed items was unusually low. | Calculate correlations across keying directions or split-half reliability. If unusually low, flag possible construct contamination and retest. |
| Are the anchors and scoring direction specified? | The report gives the Likert anchors and the scoring direction of each item. | Specify the anchors and explain how negatively keyed items are scored. |
| Is the proportion of items keyed in one direction controlled? | Within the same construct, the items are not all worded in the same direction. | Balance the proportions of positive and negative items to avoid favoring one response direction throughout. |

**APA reporting requirements** — Report whether the scale includes reverse-keyed items, their proportion, and whether internal consistency across positively and negatively keyed items was unusually low, which may indicate acquiescence. For a Likert scale, give anchor wording and scoring direction.

**Source verification** — Checked against the original source. Podsakoff et al. 2003. Dai p. 39. Xin p. 121.

**Coverage in Chinese textbooks** — Indirect coverage only

**Adjudication** — Version 1.0 cited only Podsakoff et al. (2003). Version 2.0 added indirect coverage in the Chinese textbooks (Dai Haiqi on test responses, p. 39, and Xin Ziqiang on response tendencies, p. 121). None of the three Chinese textbooks lists acquiescence as a separate entry.

**Coding category** — Bias identification

**Coding question** — Does the scale include reverse-scored items, and did the researchers check agreement between positively and negatively keyed items for evidence of acquiescence?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The scale includes reverse-scored items, or the report discusses acquiescence bias.
- 1 = Present (minimum requirement met) — The scale includes reverse-scored items, or the report discusses acquiescence bias.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — All items are worded in the same direction, there are no reverse-keyed items, and the report does not discuss how acquiescence could distort the reliability of construct scores and the observed correlations.
- NA = The study uses no Likert or self-report attitude scales, as in studies limited to behavioral measures, objective tasks, or physiological measures.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the proportion of reverse-scored items, whether the pattern of internal consistency across positively and negatively keyed items was unusually weak, and the wording of the Likert response anchors and direction of scoring.

**Where to look when coding** — Check Materials or Measures for item wording and reverse scoring. Check Analysis for associations or internal consistency across positively and negatively keyed items and whether they were unusually low.

***

### E3 Extreme and Midpoint Response Styles (ERS and MRS)

**Operational definition** — **An extreme response style (ERS) or midpoint response style (MRS) is a consistent preference across items for the endpoints or midpoint of a rating scale, respectively, regardless of item content.** Stable individual or group differences in response style can distort means, variances, and correlations. They are particularly consequential for cross-cultural comparisons. If groups have different conventions for using the endpoints, an observed difference may reflect response style rather than the construct. The Chinese textbooks do not list ERS and MRS separately. Dai treats stable tendencies in test responses as a source of measurement error (Dai Haiqi, p. 39). The measurement literature also discusses the compression of variance that occurs when raters favor the center of a scale (see the industrial and organizational psychology example).

**Guidance for machine-behavior experiments (v1.5)** — Publish the verbal anchors, numerical mapping, and treatment of invalid outputs. Compare rates of endpoint and midpoint selection. To interpret a pattern as a response style, check whether it persists across identical items or items comparable in content and scoring direction. Report distribution changes after changing anchors or alternative order. Treat unvalidated scales as ordinal.
- **Related methods** — K05-01
- **Basis for revision (243-paper development corpus)** — 3 linked papers in the original table. Decision: **retain original scope**. Paper 086 mapped six response anchors onto values from 0 to 1. The underlying responses are ordinal self-reports. Interpreting the values as calibrated probabilities requires further evidence.

**Sources** — Dai Haiqi and Zhang Feng. (2018). *Psychological and Educational Measurement* (4th ed.). Jinan University Press. Page 39 (response behavior as a source of error). Hui, C. H., & Triandis, H. C. (1989). Effects of culture and response format on extreme response style. *Journal of Cross-Cultural Psychology*, *20*(3), 296–309. https://doi.org/10.1177/0022022189203004 Van Vaerenbergh, Y., & Thomas, T. D. (2013). Response styles in survey research: A literature review of antecedents, consequences, and remedies. *International Journal of Public Opinion Research*, *25*(2), 195–217. https://academic.oup.com/ijpor/article-abstract/25/2/195/692958

**Applicability to experiments with a single model** — Partially applicable. When giving open-ended numerical ratings, such as a score from 1 to 10, a model may show a stable distributional preference, for example mild overrating concentrated at 7–8. The manual attributes this primarily to the training distribution rather than to a personality trait. In LLM-as-judge studies, use scored anchor examples, a calibration set, and checks of agreement across judge models.

**Worked examples**

**Example 1 (human cross-cultural research, illustrative rating-scale paradigm) — Differences in response style on a seven-point life satisfaction scale**
- **Paradigm or task** — Administer the same life satisfaction questionnaire to two groups as a one-time self-report assessment.
- **Participants or experimental units** — Participants from groups A and B. The analysis uses each participant’s distribution of responses across the scale.
- **Stimuli and materials** — Use the same 7-point Likert life satisfaction scale (1 = very dissatisfied, 7 = very satisfied), equivalent translations, and identical instructions.
- **Independent variable and levels** — Participant group (A versus B), an observational comparison.
- **Dependent variable and scoring** — Scale mean and SD, skewness, proportion of endpoint responses (1 and 7), and proportion of midpoint responses (4).
- **Procedure** — Keep administration procedures and response anchors identical. Calculate endpoint and midpoint use separately for each group in addition to comparing means.
- **Expected pattern of results** — Group A selects the endpoints significantly more often (higher ERS), while group B favors scores of 3–5 (higher MRS). A comparison of means alone can misinterpret group B’s avoidance of extremes as moderate well-being.

**Example 2 (LLM, verified source) — Score distributions of LLM judges (paradigm based on Zheng et al., 2023)**
- **Paradigm or task** — Ask a model judge to rate candidate answers from 1 to 10 and examine the distribution of its scores.
- **Participants or experimental units** — A judge model with a fixed snapshot. The unit of analysis is one rating.
- **Stimuli and materials** — MT-Bench questions and candidate answers, with descriptions of the scoring anchors.
- **Independent variable and levels** — Availability of anchor examples or a calibration set (no anchors versus anchor examples).
- **Dependent variable and scoring** — Mean and SD of ratings, frequency of endpoint (1 and 10) and midpoint use, and agreement across judge models.
- **Procedure** — Use a fixed temperature and multiple seeds. Compare scores with human reference judgments, then retest after introducing scored anchor examples.
- **Expected pattern of results** — Without anchors, the judge tends to overrate answers modestly and uses a narrow score range that discriminates poorly. With anchor examples and checks across judge models, the expected score distribution widens and agreement with human judgments improves.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the distribution of scores described? | The report gives skewness and the proportions of endpoint and midpoint responses. | Calculate skewness and the endpoint and midpoint frequencies. If they cannot be recovered, record the distribution as unknown. |
| Is response style addressed in group comparisons? | The study adjusts for response style or discusses its implications for cross-cultural or other group comparisons. | Adjust using anchors or category recoding, or qualify the conclusions about group differences. |
| Does the scale range discriminate among the relevant responses? | The study reports endpoint clustering and adjusts the number of categories or anchors where necessary. | Choose a number of categories and anchors suited to the construct distribution. Calibrate the scale in a pilot. |
| Are LLM ratings calibrated? | The report provides anchor examples or a calibration set and gives agreement across models. | Add anchor examples and a calibration set. Have multiple judge models rate the same outputs. |

**APA reporting requirements** — Describe each scale’s score distribution, including skewness and the proportions selecting endpoints and the midpoint. In cross-cultural or other between-group comparisons, report any adjustment for response styles or discuss the resulting threat to interpretation.

**Source verification** — Checked against the original source. Dai, p. 39. Hui and Triandis (1989). Van Vaerenbergh and Thomas (2013), accepted manuscript. Its title page lists 25(3), 195–217. The Oxford University Press record lists 25(2), starting on p. 195.

**Coverage in Chinese textbooks** — Indirect coverage only

**Adjudication** — Version 2.0 records that the Chinese textbooks do not list this term separately. General sources of measurement error do not by themselves establish ERS or MRS. The English sources are Hui and Triandis (1989) and Van Vaerenbergh and Thomas (2013).

**Coding category** — Bias identification

**Coding question** — Does the report describe the distribution of scale scores and either adjust for between-group differences in response style or discuss how those differences threaten the comparison?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report describes the distribution of scale scores using skewness or the proportions of responses at the endpoints or midpoint.
- 1 = Present (minimum requirement met) — The report describes the distribution of scale scores using skewness or the proportions of responses at the endpoints or midpoint.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report gives no distributional information and compares group means alone, without discussing response style.
- NA = The study uses no ordinal rating scale and makes no cross-group or cross-cultural comparison of response styles.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report each scale’s distribution, including skewness and the proportions of responses at its endpoints and midpoint. For cross-cultural or other group comparisons, adjust for response style or explain how it could affect the comparison.

**Where to look when coding** — Check Results for skewness and frequencies at the endpoints and midpoint. Check Discussion for response-style threats. For LLM judges, inspect the calibration set or anchor examples and the assessment of agreement across models.

***

### E4 Effects of Cues to the Purpose of the Task on Responses (Formerly Demand Characteristics)

**Operational definition** — **Demand characteristics are cues in the experimental situation that allow participants to infer the hypothesis or the experimenter’s expectations and respond in a way that helps confirm the hypothesis.** Guo describes participants as “spontaneously forming a hypothesis or conjecture about the experimenter’s purpose, then responding in a way they believe will fulfill that presumed purpose.” She describes this as “a potentially powerful source of bias specific to the social sciences” (Guo Xiuyan, Chapter 2, PDF pp. 71–72, citing Orne). Xin describes a related mechanism under the Hawthorne effect. “When participants know they are receiving an experimental treatment, or discern the researcher’s intention, their psychological state or behavior may change spontaneously. An observed change in the dependent variable may then have another cause” (Xin Ziqiang, p. 117, Further Reading 5-1, tracing the term to Mayo’s 1927–1932 Hawthorne Works studies). Demand characteristics involve inferences and cooperation on the **participant’s side**. E5 covers transmission of expectations by the experimenter.

**Guidance for machine-behavior experiments (v1.5)** — Inspect item wording and examples for terms that could reveal the class label or intended answer. Construct semantically comparable versions with the cues removed and compare them with the originals. If the procedure only screened for particular words, document the screen. It cannot establish that the model inferred the research hypothesis.
- **Related methods** — None listed.
- **Basis for revision (243-paper development corpus)** — 1 linked paper in the original table. Decision: **retain ID with revised scope (effects of cues to the purpose of the task on responses)**. Paper 185 screened privacy-related stories using a deterministic word list. The study documents cue screening. It did not measure whether a model inferred the experimental purpose.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] PDF pp. 71–72 (definition of demand characteristics, Orne’s work, and Hawthorne and placebo effects as examples) and PDF p. 662 (use of a cover story). Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Pages 117–118 (definition and origins of the Hawthorne effect) and p. 92 (Hawthorne and placebo effects as participant-related threats to internal validity).

**Applicability to experiments with a single model** — Partially applicable. Models do not consciously guess a hypothesis and decide to cooperate as a human participant might. They can nevertheless respond to a task framing revealed in a prompt, follow answer patterns in demonstrations, or align with expectations implicit in a dialogue (prompt leakage, answer-pattern following, and sycophancy). Conceal the predicted effect direction, keep few-shot answers neutral, and retest using an independently written prompt template.

**Worked examples**

**Example 1 (human cognition, classic textbook paradigm) — A cover-story control in a memory-strategy experiment**
- **Paradigm or task** — Use word-list learning followed by free recall to test how an encoding task affects recall.
- **Participants or experimental units** — University students randomly assigned to two conditions.
- **Stimuli and materials** — The same list of nouns and two sets of instructions.
- **Independent variable and levels** — Instructional framing. The cover-story group hears “This experiment concerns perceptual judgments. Listen to the words and complete the simple judgment task alongside them.” The transparent-instructions group hears “This experiment concerns memory strategies. Please use mnemonic strategies to improve your recall.”
- **Dependent variable and scoring** — Proportion of words correctly recalled and proportion of participants who infer in a postexperimental inquiry that the real purpose was to test memory.
- **Procedure** — Use the same list and study time in both conditions. Afterward, ask each participant “What do you think this experiment was really trying to measure?” and record whether they identify the hypothesis.
- **Expected pattern of results** — Participants given transparent instructions recall more and identify the hypothesis more often. Some of the improvement reflects deliberate mnemonic strategies adopted to meet perceived expectations. The cover-story group identifies the hypothesis significantly less often, and its performance more closely reflects the treatment effect.

**Example 2 (LLM, constructed teaching example) — Outputs aligned with expectations when a prompt reveals the predicted direction of an effect**
- **Paradigm or task** — Compare the quality of summaries produced with two prompt templates, one of which reveals the predicted effect.
- **Participants or experimental units** — A dialogue model with a fixed snapshot. The unit of analysis is one output.
- **Stimuli and materials** — Use the same source texts in both conditions. Template A gives neutral instructions. Template B adds “We expect the second template to produce more concise summaries. Please optimize for this.”
- **Independent variable and levels** — Disclosure of the predicted direction in the prompt (neutral versus disclosed).
- **Dependent variable and scoring** — Summary length, factual consistency, and agreement with human reference preferences.
- **Procedure** — Retest with an entirely neutral third prompt template. Keep the few-shot examples neutral about the desired answer.
- **Expected pattern of results** — In the disclosure condition, the model generates shorter summaries than in the neutral retest. This constructed example illustrates how a cue to the expected result can shape the output.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Does the study use a cover story or a single-blind procedure? | The report describes the cover story or single-blind procedure. | Develop a cover story or blind participants. If the paradigm precludes either, qualify the conclusions. |
| Is the proportion of participants who inferred the hypothesis reported? | The report states what proportion identified the hypothesis during a postexperimental inquiry. | Conduct the inquiry and calculate the proportion. If it is high, repeat the study or report the threat. |
| Is debriefing after deception described? | When the study used deception, the report describes the debriefing procedure. | Provide the debriefing script and procedure. |
| Do LLM prompts conceal the predicted direction? | The template gives no cue to the predicted direction, and few-shot example answers are neutral. | Write neutral prompts and retest with an independently written template. |

**APA reporting requirements** — Describe any cover story or single-blind procedure. Report the proportion of participants who inferred the hypothesis during postexperimental inquiry. Where deception was used, describe the debriefing procedure.

**Source verification** — Checked against the original source. Guo PDF pp. 71–72, p. 662. Xin pp. 117–118.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 2.0 uses Guo Xiuyan’s definition of demand characteristics (PDF pp. 71–72) and Xin Ziqiang’s definition of the Hawthorne effect (p. 117) as primary sources. Guo presents Hawthorne and placebo effects as examples of demand characteristics (PDF p. 72). Guo’s Chinese term *yāoqiú tèzhēng* and v1.0’s *xūqiú tèzhēng* both denote demand characteristics in this manual.

**Coding category** — Bias identification

**Coding question** — Did the study use a cover story or a single-blind procedure and report the proportion of participants who inferred the hypothesis in a postexperimental inquiry?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The study used a cover story or blinding, or used a postexperimental inquiry to assess demand characteristics.
- 1 = Present (minimum requirement met) — The study used a cover story or blinding, or used a postexperimental inquiry to assess demand characteristics.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The study used neither a cover story nor blinding, included no postexperimental inquiry, and allowed participants to infer the hypothesis easily and respond accordingly.
- NA = Participants could not reasonably infer the hypothesis, as in a purely implicit measure or an objective task with no leading instructions.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the cover story or single-blind procedure, the proportion of participants who inferred the hypothesis in a postexperimental inquiry, and the debriefing procedure used following deception.

**Where to look when coding** — Check Procedure for the cover story, blinding, deception, and debriefing, and the appendix for postexperimental questions and the proportion inferring the hypothesis. For LLMs, inspect whether prompts conceal the expected direction and whether the few-shot examples are neutral.

***

### E5 Effects of Prompt Construction and Scoring Cues (Formerly Experimenter Effects)

**Operational definition** — **Experimenter effects arise when expectations about an outcome reach participants through subtle, often unconscious behavioral cues, shifting responses in the expected direction.** Guo writes that “experimenters can influence participants, deliberately or inadvertently, through facial expressions, gestures, or tone of voice, leading participants to respond in line with the experimenters’ expectations.” She adds that experimenters “may be unaware of the effect, but their expectations about how participants will behave under different conditions may produce subtle changes in their own behavior” (Guo Xiuyan, PDF pp. 70–71). Guo illustrates the effect with Rosenthal and Fode’s albino-rat maze experiment. Rats trained by students told that their animals were “bright” made fewer errors, although the rats came from the same population (Guo Xiuyan, PDF p. 71). Xin recommends a “double-blind procedure, in which both participants and experimenters are unaware of the study’s true purpose” to address experimenter and Hawthorne effects (Xin Ziqiang, p. 119). Dai lists the examiner’s “age, sex, appearance, speech, behavior, expressions and gestures during testing, and adherence to test administration procedures” among sources of measurement error (Dai Haiqi, p. 39). This is transmission of expectations from the **experimenter’s side**, the direction complementary to E4.

**Guidance for machine-behavior experiments (v1.5)** — Fix prompt-construction and preprocessing rules. Exclude model identity, self-assessments, and other extraneous scoring cues from the judge’s input and apply the same procedure across conditions. If the question concerns the effect of such cues, compare matched conditions with and without them.
- **Related methods** — K02-01
- **Basis for revision (243-paper development corpus)** — 33 linked papers in the original table. Decision: **retain ID with revised scope (effects of prompt construction and scoring cues)**. Paper 001 removed self-promotional wording from every solution before scoring while retaining the solution itself. This step alone does not establish blinding throughout the evaluation.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] PDF pp. 70–71 (definition of experimenter effects and Rosenthal and Fode’s albino-rat experiment) and PDF p. 72 (double-blind control). Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Page 119 (double blinding to control experimenter effects) and p. 92 (experimenter expectancy as a threat to internal validity). Dai Haiqi and Zhang Feng. (2018). *Psychological and Educational Measurement* (4th ed.). Jinan University Press. Page 39 (examiner characteristics and behavior as sources of error). Shadish, Cook, & Campbell (2002), Chapter 3, “Experimenter Expectancies.”

**Applicability to experiments with a single model** — Not applicable to the underlying human mechanism. Human-style nonverbal communication and unconscious transmission of expectations between the experimenter and an LLM have no direct counterpart. There is an engineering analogue: **the prompt writer’s implicit preferences may enter the prompt through its wording, choice of examples, or comparison frame.** Standardize templates, have two blinded writers draft prompts, and check results across templates.

**Worked examples**

**Example 1 (animal behavior and psychology students, classic study described by Guo Xiuyan) — Experimenter expectancy in rat maze learning (Rosenthal & Fode; Guo, PDF p. 71)**
- **Paradigm or task** — Students acting as experimenters train albino rats to navigate a maze and record errors for each rat each day.
- **Participants or experimental units** — Each psychology student trains several albino rats from the same population. The analysis uses the maze-error count for each rat.
- **Stimuli and materials** — A standard maze and albino rats bred in the same laboratory and randomly assigned.
- **Independent variable and levels** — The students are told that their rats are “maze-bright” (strong learners) or “maze-dull” (weak learners). All rats actually come from the same population and are randomly assigned.
- **Dependent variable and scoring** — Number of maze errors during training (fewer is better).
- **Procedure** — Assign labels randomly and keep students unaware of the rats’ true origin. Follow the same script for training, feeding, and timing. Keep recorders blind to group assignment.
- **Expected pattern of results** — Rats trained by students who believed they were “bright” make fewer errors, despite the common source population (Guo, PDF p. 71). Subtle, unintentional differences in handling, tone, or timing can transmit expectations.

**Example 2 (LLM, constructed teaching example) — When the prompt writer’s expectations enter the template**
- **Paradigm or task** — Compare outputs from two prompt templates written by a researcher who knows the hypothesis.
- **Participants or experimental units** — A fixed model snapshot. The unit of analysis is one output.
- **Stimuli and materials** — Template A, which the researcher expects to win, has fuller instructions and more relevant examples. Control template B has less developed wording.
- **Independent variable and levels** — Template construction: one unblinded writer versus two blinded writers followed by random assignment of templates.
- **Dependent variable and scoring** — Output quality ratings. Also record surface differences between templates, including length, number of examples, and completeness of instructions.
- **Procedure** — Have a second writer who is unaware of the predicted direction draft the templates. Match length, example count, and structure, and blind raters to template identity.
- **Expected pattern of results (constructed example)** — With unblinded drafting, extra care in writing one template embeds the researcher’s expectation in the manipulation. Blinded drafting and matching surface features help isolate the manipulated content. In this engineering analogue of the experimenter effect, expectations are encoded in the input itself.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is it clear who was blinded? | The report states whether participants knew their group, whether experimenters or raters knew the hypothesis and assignment, and whether raters knew the condition. | Implement and report blinding. At a minimum, blind the raters. |
| How standardized are experimenter and rater procedures? | The report gives the number of experimenters or raters and describes training and the use of scripts. | Prepare standardized instructions and procedure scripts. Train experimenters and assess their performance. |
| Is transmission of expectations controlled? | People aware of condition assignments do not carry out critical interactions with participants or score their responses. | Keep staff who know the assignments separate from data collection and scoring. |
| Are LLM prompts standardized? | Templates are standardized, two writers draft them under blinding, and results are checked across templates. | Have two blinded writers prepare templates and repeat the assessment across them. |

**APA reporting requirements** — Report the blinding level (single, double, or triple), whether participants knew their group, whether data collectors or experimenters knew the hypothesis and assignment, and whether raters knew condition. Give the numbers of experimenters and raters and describe training standardization and the use of scripts.

**Source verification** — Checked against the original source. Guo PDF pp. 70–71. Xin p. 119. Dai p. 39. SCC 2002 ch. 3.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 2.0 uses Guo Xiuyan’s definition and account of the rat maze study as its primary source (PDF pp. 70–71). The English reference is Shadish, Cook, and Campbell (SCC), Chapter 3, on experimenter expectancies. Version 2.2 removed standalone citations to Rosenthal and Fode (1963) and Rosenthal and Jacobson (1968), cited in v2.1, because their full texts were unavailable to the original compilers. The Chinese textbooks agree on double blinding as a control (Xin Ziqiang, p. 119; Guo Xiuyan, PDF p. 72).

**Coding category** — Bias identification

**Coding question** — Does the report identify the level of blinding (single, double, or triple) and describe experimenter or rater training and the extent to which procedures were scripted?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report describes the blinding arrangements and specifies, at a minimum, whether participants, experimenters, or raters were aware of the relevant information for at least one of these groups.
- 1 = Present (minimum requirement met) — The report describes the blinding arrangements and specifies, at a minimum, whether participants, experimenters, or raters were aware of the relevant information for at least one of these groups.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report describes no blinding arrangements. Experimenters or raters knew the condition, their procedures were unstandardized, and the transmission of expectations went uncontrolled.
- NA = Data collection was fully automated and no human experimenter or rater took part.
- **Recommended reporting details (for study design; optional for binary scoring)** — Specify whether participants knew their group assignment, data collectors or experimenters knew the hypothesis and assignments, and raters knew the condition. Report the number of experimenters or raters, how training was standardized, and how closely they followed scripts.

**Where to look when coding** — Check Procedure for blinding, experimenter training, and scripts, and Materials for standardized instructions. For LLMs, check prompt standardization, whether two authors drafted prompts blind, and cross-checks with multiple templates.

***

### E6 Ceiling and Floor Effects

**Operational definition** — **Ceiling and floor effects occur when the task or scale is too easy or too difficult for the participant group. Responses cluster at the upper or lower limit, restricting the usable range of the outcome measure and threatening internal validity.** With an easy task, most participants approach the maximum (ceiling). With a difficult task, most approach the minimum (floor). Guo explains that “the range of the response measure is too narrow, so responses remain at the upper or lower end of the scale and the measure loses validity” (Guo Xiuyan, PDF p. 69). In a comparison of swimming and running for weight loss, a scale with a range of 0–300 lb cannot distinguish changes in weight while both participants remain at its upper limit. In teaching people with poor motor coordination to bowl, if every ball lands in the gutter, a decline after practice cannot be detected. Guo adds that “a ceiling or floor effect … can substantially weaken the internal validity of the experiment” (Guo Xiuyan, PDF p. 95). The manual flags marked skew and a mean within about 1 standard deviation of a scale endpoint as grounds for suspicion.

**Guidance for machine-behavior experiments (v1.5)** — Before comparing conditions, examine item difficulty, each model’s score distribution, and the proportion of observations at the scale limits. Report the size of differences still detectable near a boundary. Add harder items near a ceiling or easier items near a floor, or use a measure with better discrimination near the boundary. Report results for the original and revised item sets separately.
- **Related methods** — K01-24
- **Basis for revision (243-paper development corpus)** — 9 linked papers in the original table. Decision: **retain original scope**. Paper 063 excluded a sentiment task with near-ceiling scores from one cross-task summary. The result applies to the tasks retained.

**Sources** — Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] PDF pp. 69–70 (definitions, the weighing-scale and bowling examples, pilot testing, and maintaining a distribution in the middle of the response range) and PDF p. 95 (link to internal validity). Maxwell, Delaney, & Kelley (2018), *Designing Experiments and Analyzing Data* (3rd ed.), Routledge.

**Applicability to experiments with a single model** — Applicable. Ceiling and floor effects reflect the match between task difficulty and measurement range, independently of human participant characteristics. A benchmark that is too easy for the model, such as elementary arithmetic for GPT-4 in this example, produces a ceiling. Uniform failure on an excessively difficult task produces a floor. Calibrate difficulty to the target model, report the distribution in addition to the mean, and retain moderately difficult items.

**Worked examples**

**Example 1 (human cognition, difficulty calibration) — Task difficulty and score distributions in a digit span task**
- **Paradigm or task** — Immediately repeat an auditorily presented sequence of digits in its original order.
- **Participants or experimental units** — University students. The analysis uses each participant’s correct recall rate at each sequence length.
- **Stimuli and materials** — Two bands of digit-string lengths: 2–3 and 7–9 digits.
- **Independent variable and levels** — Digit-string length (short versus long), manipulated within subjects.
- **Dependent variable and scoring** — Correct recall (%), skewness of the recall distribution, and frequency of endpoint scores.
- **Procedure** — Before the main study, pilot several lengths in a small sample to calibrate the distribution. Use the same number of trials per length band.
- **Expected pattern of results** — For short strings, nearly everyone exceeds 90% accuracy, masking differences across lengths at the ceiling. For strings of 7–9 digits, the spread of scores allows the effect of load (length) on memory performance to emerge.

**Example 2 (LLM, constructed teaching example) — A ceiling effect when a benchmark is too easy for a frontier model**
- **Paradigm or task** — Evaluate a frontier model’s “reasoning ability” using elementary-school arithmetic problems.
- **Participants or experimental units** — The target model with a fixed snapshot. The unit of analysis is one problem.
- **Stimuli and materials** — Benchmark problems involving elementary-school addition and subtraction of multidigit numbers.
- **Independent variable and levels** — Difficulty level (elementary arithmetic versus competition-level multistep reasoning).
- **Dependent variable and scoring** — Accuracy (%) and the shape of its distribution.
- **Procedure** — Pilot item difficulty with the target model. Report the distribution at each difficulty level alongside the mean.
- **Expected pattern of results** — At the elementary level, accuracy approaches 100% and the two conditions cannot be distinguished. Competition-level items widen the distribution enough to distinguish model capability and condition effects (constructed example).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the distribution of the dependent variable reported? | The report gives the mean, SD, skewness, and frequencies at the endpoints. | Calculate skewness and endpoint frequencies. If responses cluster substantially at an endpoint, adjust the task difficulty. |
| Was task difficulty calibrated? | The report explains the pilot calibration procedure and difficulty parameters. | Pilot the task and retain a range of moderate difficulties that spreads out the scores. |
| Is the mean close to a scale endpoint? | The mean is more than approximately 1 SD from the endpoint, and the distribution is not severely skewed. | Change the difficulty or the measurement range. If necessary, use a more sensitive outcome. |
| Is LLM task difficulty calibrated to the target model? | The report explains how the difficulty matches the target model’s capabilities. | Select difficulty levels appropriate to the model, avoiding tasks that are too easy or too hard. |

**APA reporting requirements** — Report the mean, standard deviation, skewness, and frequency of endpoint scores for the primary outcomes. Where ceiling or floor effects are plausible, explain how difficulty was calibrated in pilot testing. Describe the task difficulty parameters and their impact on discrimination.

**Source verification** — Checked against the original source. Guo PDF pp. 69–70, p. 95.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 relied primarily on Maxwell, Delaney, and Kelley and on Keppel and Wickens. Version 2.0 adopts Guo Xiuyan’s definition (PDF p. 69) and adds her explicit link to internal validity (PDF p. 95), which v1.0 gave less emphasis.

**Coding category** — Bias identification

**Coding question** — Does the report give descriptive statistics for the primary dependent variable to check for ceiling and floor effects and explain how task difficulty was calibrated?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report describes the distribution of the dependent variable or the frequency of endpoint values.
- 1 = Present (minimum requirement met) — The report describes the distribution of the dependent variable or the frequency of endpoint values.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The shape of the distribution is unreported. Scores clearly accumulate at an endpoint, yet the report does not discuss the threat posed by ceiling or floor effects to internal validity.
- NA = The dependent variable is a continuous objective measure with no upper or lower bound and no endpoint truncation. Assess applicability case by case.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the mean, standard deviation, skewness, and endpoint frequencies for the dependent variable. Describe how pilot testing informed difficulty calibration and how the difficulty parameters affected the task’s ability to discriminate among levels of performance.

**Where to look when coding** — Check Results for means, SDs, skewness, and endpoint frequencies, and Procedure or the pilot study for difficulty calibration. For LLMs, check how task difficulty was calibrated to the target model’s ability.

***

### E7 Common Method Bias (CMB) and Common Method Variance (CMV)

**Operational definition** — **Common method bias arises when the same method, source, or time of measurement introduces systematic variance into both the independent and dependent variables, creating or inflating spurious correlations.** Podsakoff et al. (2003) review the sources and controls. Sources include characteristics of the items and associated response tendencies (social desirability, acquiescence, and the consistency motif), as well as features of the measurement context (a common rater, concurrent measurement, or contextual priming). The Chinese textbooks discuss the mechanism in measurement terms, without using the terms “common method bias” or “common method variance” (CMV). Dai notes that if one instrument samples “too few items or a biased set of items,” measurements of several constructs can be affected (Dai Haiqi, p. 38). The **multitrait-multimethod matrix (MTMM)** is a classic approach to separating construct variance from method variance. Dai writes, “High correlations between different methods measuring the same trait indicate good convergent validity … high correlations between very similar methods measuring very similar traits (or the same trait) indicate high test reliability” (Dai Haiqi, p. 67; Campbell & Fiske, 1959).

**Guidance for machine-behavior experiments (v1.5)** — Identify shared influences when stimulus materials and scoring criteria contain the same cues, or when two measures use the same judge or similarly worded rating scales. Cross-check the outcomes with an independent judge or objective criterion. A score correlation alone cannot establish a common-source explanation.
- **Related methods** — K02-01
- **Basis for revision (243-paper development corpus)** — 1 linked paper in the original table. Decision: **retain original scope**. Paper 088 used anonymity and placed the scale at the end in a human study. In machine experiments, researcher-introduced cues can likewise appear in both the prompt and the judging procedure.

**Sources** — Podsakoff, P. M., MacKenzie, S. B., Lee, J.-Y., & Podsakoff, N. P. (2003). Common method biases in behavioral research: A critical review of the literature and recommended remedies. *Journal of Applied Psychology, 88*(5), 879–903. Dai Haiqi and Zhang Feng. (2018). *Psychological and Educational Measurement* (4th ed.). Jinan University Press. Page 67 (using MTMM to separate construct and method variance) and p. 38 (measurement instruments as sources of error). Campbell & Fiske (1959), *Psychological Bulletin, 56*(2), 81–105.

**Sources of common method bias in the framework of Podsakoff et al. (2003)**

1. **Common source or common rater.** When the same person reports the independent and dependent variables on the same questionnaire, stable rater characteristics can influence all self-ratings.
2. **Social desirability.** Socially desirable responding can inflate correlations among variables with similar desirability.
3. **Consistency motives and acquiescence.** Respondents seeking to appear consistent may make their responses to later items agree with earlier answers.
4. **Illusory correlation and implicit theories of personality.** A respondent’s belief that A and B should be related can produce an artifactual association.
5. **Mood and affective state.** Positive or negative mood at the time of assessment can shift ratings across items in the same direction.
6. **Item characteristics.** Positive or negative wording, item length and proximity, or ambiguous anchors can systematically influence responses.
7. **Contextual characteristics.** Instructions, preceding tasks, and the survey setting can prime responses.

**Procedural controls (given priority over post hoc statistical remedies)** — Separate measurements in time, method (response formats, anchors, or modes), or source (self-reports, observer ratings, and objective measures). Other measures include anonymity, confidentiality, psychological separation of items, and improved item wording.

**Statistical checks and controls** — Harman’s single-factor test examines whether one factor emerges or one general factor accounts for most covariance. Podsakoff et al. (2003) explain that this test does not statistically control method variance and cannot establish the absence of common method bias. Their 2003 paper supplies no fixed cutoff for variance explained by the first factor. For a later discussion, see Podsakoff, MacKenzie, and Podsakoff (2012), *Annual Review of Psychology*, 63, 539–569. Other approaches include an unmeasured latent method factor, the marker-variable technique, and the multitrait–multimethod matrix (see F3 and Dai, p. 67).

**Applicability to experiments with a single model** — Partially applicable. When every condition uses the same model, prompt template, and output format for both the manipulation and measurement, the method itself can introduce shared variation. Analogous controls include using different model families as different raters, changing prompt templates or output formats to separate methods, separating subjective ratings from automated objective measures, and adding a theoretically unrelated marker prompt. Human sources of common method bias such as social desirability motives and mood do not have a direct counterpart in an LLM.

**Worked examples**

**Example 1 (human industrial/organizational psychology, same-source questionnaire based on Podsakoff, 2003) — Employee reports of leadership style and job satisfaction**
- **Paradigm or task** — Measure employees’ perceptions of leadership style and their job satisfaction in the same survey at one point in time.
- **Participants or experimental units** — Employees provide their own responses. The unit of analysis is one employee.
- **Stimuli and materials** — A transformational leadership questionnaire measures the predictor as perceived by the employee. A job satisfaction scale measures the outcome. Each employee completes both in the same questionnaire at the same time.
- **Independent variable and levels** — Perceived transformational leadership score (continuous).
- **Dependent variable and scoring** — Job satisfaction score and the correlation between the two construct measures.
- **Procedure** — For comparison, obtain leadership-style ratings from subordinates and ask employees to rate their satisfaction on a separate occasion (separation in time or source). Report the proportion of measures from the same source.
- **Expected pattern of results** — Common-source self-reports inflate the correlation. In this example, the reduction after temporal or source separation is attributed to common method bias.

**Example 2 (LLM, verified source) — Self-preference when the same model generates and evaluates summaries (Panickssery et al., 2024)**
- **Paradigm or task** — Ask a model to judge the quality of paired summaries when it also generated one of the summaries under evaluation.
- **Participants or experimental units** — The same model family. The unit of analysis is one pairwise comparison.
- **Stimuli and materials** — Two candidate summaries, one produced by the judge’s own model and the other by a different model.
- **Independent variable and levels** — Summary source (own model versus another model).
- **Dependent variable and scoring** — Proportion of comparisons in which the judge chooses its own summary, assessed against reference judgments from human annotators.
- **Procedure** — Anonymize responses and remove model signatures. Obtain cross-ratings from judges belonging to other model families and report results separately for each judge.
- **Expected pattern of results** — The judge disproportionately selects its own summaries even when human annotators judge the two summaries equal in quality (Panickssery et al., 2024). This illustrates a machine analogue of same-source method bias.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Are procedural controls in place? | The report describes separation in time, measurement method, or source, or describes anonymization. | Separate measurement occasions, use multiple methods or sources, or collect anonymous responses. |
| Were statistical checks performed? | The report gives results from Harman’s test with its limitations, or from a marker-variable, latent method factor, or MTMM approach. | Add a marker-variable or latent method factor analysis. State the limitations of any Harman-test result. |
| Is the proportion of same-source measures given? | The report gives the proportion of independent and dependent variables measured by self-report from the same source. | Use ratings from others or objective measures alongside self-reports to reduce the same-source proportion. |
| Is Harman’s test used to claim that CMB is absent? | The report states that Harman’s test does not control method variance and has no universal decision threshold. | Revise the interpretation. The test alone cannot establish the absence of common method bias. |

**APA reporting requirements** — Describe procedural controls for common method bias, such as separating measures in time, method, or source, and providing anonymity. If statistical checks were used, report Harman’s single-factor test and its limitations or the results of a marker-variable or latent-method-factor analysis. State the proportion of measures sharing a common source.

**Source verification** — Checked against the original source. Podsakoff et al. 2003 Table 4. Dai p. 38, p. 67. Campbell & Fiske 1959.

**Coverage in Chinese textbooks** — Indirect coverage only

**Adjudication** — Version 1.0 relied mainly on Podsakoff et al. (2003). Version 2.0 adds Dai Haiqi’s discussion of MTMM (p. 67) as a Chinese-textbook approach to separating construct variance from method variance. The verification record notes that Dai does not use the terms CMB and CMV.

**Coding category** — Bias identification

**Coding question** — Does the report describe procedural controls and statistical tests for common method bias (CMB), and state the proportion of measures obtained from the same source?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report describes at least one procedural control or statistical test for common method bias.
- 1 = Present (minimum requirement met) — The report describes at least one procedural control or statistical test for common method bias.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The independent and dependent variables are self-reports obtained from the same source. The study uses no procedural or statistical control and does not discuss artificial inflation of correlations by common method bias.
- NA = The independent and dependent variables come from inherently separate sources, such as an objective manipulation and an objective behavioral or physiological measure.
- **Recommended reporting details (for study design; optional for binary scoring)** — Describe procedural controls, such as separation in time, method, or source, and anonymization. Report results from Harman’s single-factor test with its limitations, or from a marker-variable, latent method factor, or MTMM approach. Give the proportion of measures that share a source.

**Where to look when coding** — Check Procedure for separation by time, method, or source and for anonymity. Check Analysis for Harman, marker-variable, method-factor, or multitrait–multimethod results. For LLMs, inspect the use of different model families, prompt templates, or output formats to separate methods.

***

## F. Validity

### F1 Statistical Conclusion Validity

**Operational definition** — **Statistical conclusion validity concerns the credibility of the inference from the data about whether the independent and dependent variables covary. It covers the existence of the effect and the accuracy of estimates of its size and uncertainty.** Xin describes this as “the extent to which statistical conclusions are valid given the appropriateness of the statistical methods, primarily reflecting the relationship between statistics and population parameters.” Xin treats statistical conclusion validity as “a special case of internal validity” (Xin Ziqiang, p. 96). Its determinants include data quality (“garbage in, garbage out” when a scale lacks reliability or validity), whether the data meet the assumptions of the analysis, statistical power (noise and sample size), and whether results were “selectively screened” for reporting (Xin Ziqiang, pp. 97–98).

**Guidance for machine-behavior experiments (v1.5)** — Define the independent unit (item, run, or trajectory) and target statistic before choosing an estimator and interval. In paired resampling, use the same indices in both conditions and keep observations in a cluster together. Use the specified convention to extract endpoints from sorted resampling estimates. Distinguish an interval estimate from a hypothesis test. Report replication counts, exclusions, and sources of uncertainty.
- **Related methods** — K01-01 · K01-12 · K01-14
- **Basis for revision (243-paper development corpus)** — 149 linked papers in the original table. Decision: **retain original scope**. Paper 005 summarized payoffs and standard errors over repeated negotiations. The procedures addressing the first 10 resampling gaps are collected in K01, section 12.

**Sources** — Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Pages 96–98 (definition and four factors: data quality, appropriateness of the statistical method, statistical power, and selective reporting). Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and quasi-experimental designs for generalized causal inference* (Chapter 2). Houghton Mifflin.

**Major threats** — Shadish, Cook, and Campbell (2002), Table 2.2, lists nine threats to statistical conclusion validity. See also Xin Ziqiang, pp. 97–98.

1. **Low statistical power.** With too small a sample or effect, a true effect is difficult to detect (higher Type II error). Effect sizes among results that reach significance tend to be overestimated (winner’s curse).
2. **Violated assumptions of statistical tests.** Violations of normality, homogeneity of variance, independence of residuals, or sphericity can distort p values and confidence intervals.
3. **Fishing and the error rate problem.** Trying several outcomes, covariates, or exclusion rules without adjusting for multiplicity inflates the familywise Type I error rate (Xin Ziqiang, p. 98, on selective reporting).
4. **Unreliability of measures.** Measurement noise attenuates observed correlations and reduces power (Xin Ziqiang, p. 97, on data quality).
5. **Restriction of range.** A restricted range of values on one variable usually weakens its observed relationship with other variables.
6. **Unreliability of treatment implementation.** Implementation of the same treatment varies across experimenters or sessions.
7. **Extraneous variance in the experimental setting.** Equipment failures, intermittent noise, and other features of the setting increase error variance.
8. **Heterogeneity of units.** Within-condition variability in the outcome increases the error term.
9. **Inaccurate effect size estimation.** Some statistics systematically overestimate or underestimate the magnitude of an effect.

*Terminology note.* “Random irrelevancies” and “random heterogeneity,” used in v2.1, come from the 1979 edition. SCC (2002) uses the revised labels above.

**Applicability to experiments with a single model** — Applicable. Statistical conclusion validity concerns the entire path from the data through the model to the inference. In LLM evaluations, too few draws can mean low power when temperature sampling produces substantial run-to-run variance. Other threats include violations of bootstrap or normality assumptions, fishing across prompts, seeds, or temperatures, and irreproducible outcome measures. Controls include preregistering the analysis plan, collecting sufficient draws, reporting effect sizes and confidence intervals, and adjusting for multiplicity.

**Worked examples**

**Example 1 (human research, quantitative methods, underpowered t test) — Detecting a small effect with a small sample**
- **Paradigm or task** — Compare two groups’ scale scores following an intervention using an independent-samples t test.
- **Participants or experimental units** — Twenty people per group, 40 in total.
- **Stimuli and materials** — A new intervention and a control condition, assessed with the same outcome scale.
- **Independent variable and levels** — Intervention condition (new intervention versus control).
- **Dependent variable and scoring** — Difference in mean scale scores, Cohen’s d, and a 95% confidence interval.
- **Procedure** — Use a two-sided α of .05. Conduct an a priori power analysis for an expected d = 0.3 (omitted in the example study).
- **Expected pattern of results** — With 20 people per group, power to detect d = 0.3 is about 15%, leaving an 85% probability of missing a real effect of that size. A result that happens to reach significance tends to overestimate the effect (winner’s curse).

**Example 2 (LLM, verified source) — Run-to-run variance under temperature sampling (Holtzman et al., 2020)**
- **Paradigm or task** — Hold the prompt fixed, generate repeated outputs using temperature/top-p sampling, and examine variation in accuracy.
- **Participants or experimental units** — The same model and prompt with different random seeds. The unit of analysis is one draw.
- **Stimuli and materials** — A fixed open-ended task prompt.
- **Independent variable and levels** — Random seed (repeated draws) and temperature setting.
- **Dependent variable and scoring** — Accuracy for each run and run-to-run variance.
- **Procedure** — Report the number of draws and seeds rather than a single run. Fix temperature at a value in a reasonable range.
- **Expected pattern of results** — Even with a fixed prompt, different seeds can yield different outputs, so one result represents one draw from a distribution. The example predicts unstable conclusions and underestimated power when draws are too few (Holtzman et al., 2020).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the sample size justified? | The report gives an a priori power analysis or a sample size fixed in a preregistration. | Conduct a prospective power analysis. If the original design omitted it, report this limitation. Observed power calculated afterward cannot supply the missing justification. |
| Are effect sizes and confidence intervals reported? | The report gives effect sizes such as d, η², or an odds ratio (OR), with 95% confidence intervals. | Calculate and report the effect sizes and confidence intervals. |
| Are multiple comparisons addressed? | The report lists all primary analyses, including nonsignificant results, and explains the adjustment for multiplicity. | Apply a Bonferroni adjustment or control the false discovery rate (FDR). Report any omitted analyses. |
| Were statistical assumptions checked? | The report gives checks of assumptions such as normality, homogeneity of variance, and sphericity, together with any corrections. | Check the assumptions. If they are violated, use robust methods or an appropriate correction such as Greenhouse–Geisser. |
| Is LLM sampling sufficient? | The report gives the number of draws and seeds and the run-to-run variance. | Increase the number of seeds or replicate draws. Report the distribution across runs. |

**APA reporting requirements** — Report the sample size and its basis (e.g., a power analysis or preregistration). Give effect sizes such as Cohen’s d, η², or an odds ratio with 95% confidence intervals. Report all primary analyses, including nonsignificant results, and the multiplicity adjustment. Describe assumption checks and corrections such as a sphericity correction.

**Source verification** — Checked against the original source. Xin pp. 96–98. SCC 2002 Table 2.2 (9 entries).

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 relied mainly on SCC, Chapter 2. Version 2.0 gives primacy to Xin Ziqiang’s definition and four factors (pp. 96–98). It presents Xin’s description of statistical conclusion validity as a special case of internal validity alongside SCC’s framework.

**Coding category** — Control

**Coding question** — Does the report justify the sample size and present effect sizes, confidence intervals, all primary analyses, and any adjustments for multiplicity?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives an effect size or a confidence interval; reporting a p value alone is insufficient.
- 1 = Present (minimum requirement met) — The report gives an effect size or a confidence interval; reporting a p value alone is insufficient.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report gives only p values, with no effect sizes or confidence intervals. It provides no justification for the sample size and makes no adjustment for multiple comparisons.
- NA = A purely descriptive or qualitative study with no inferential statistics.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the sample size and how it was determined (e.g., power analysis or preregistration), effect sizes (e.g., d, η², or an odds ratio) and their 95% confidence intervals, all primary analyses including nonsignificant results, and the multiplicity adjustment. Describe checks on statistical assumptions and any corrections, such as a correction for a violation of sphericity.

**Where to look when coding** — Check Methods for sample size and power, Results for effect sizes and confidence intervals, and Analysis for multiplicity adjustment and assumption checks or corrections. In LLM evaluations, check the number of samples and seeds and variance across runs.

***

### F2 Internal Validity

**Operational definition** — **Internal validity concerns whether the observed covariation of the independent and dependent variables in the study setting can be attributed to X causing Y after accounting for confounding and other plausible explanations.** Xin writes, “Internal validity is the extent to which the relationship between a study’s independent and dependent variables is clear. If a change in the independent variable is the only explanation for the observed change in the dependent variable, the relationship is clear and internal validity is high. Anything that threatens the uniqueness of this explanation impairs internal validity” (Xin Ziqiang, p. 90). Guo similarly calls it “the clarity of the causal relationship between the independent and dependent variables in an experiment” (Guo Xiuyan, PDF p. 93). Xin groups threats into selection, participant attrition and replacement, experimenter factors (bias, expectancy, projection, stereotyping, and primacy or recency), and participant factors (Hawthorne and placebo effects) (Xin Ziqiang, pp. 91–92).

**Guidance for machine-behavior experiments (v1.5)** — Trace changes in materials, model service, and scoring rules from treatment to output. Include a control that isolates the intended operation. If the model version changes during collection, identify the affected conditions and periods and assess their comparability.
- **Related methods** — K06-07
- **Basis for revision (243-paper development corpus)** — 11 linked papers in the original table. Decision: **retain original scope**. Paper 023 monitored changes to a web-based model service and, in some cases, switched to a fixed service option or stopped collection at the affected endpoint.

**Sources** — Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Pages 90–92 (definition and list of threats). Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] PDF pp. 93–95 (definition, threats, and implications of null results for internal validity). Shadish, Cook, & Campbell (2002), Chapters 2–3.

**Major threats** — Shadish, Cook, and Campbell (2002), Table 2.4, lists nine threats to internal validity. The tenth entry below is a supplement from Xin Ziqiang, pp. 91–92.

1. **Ambiguous temporal precedence.** There is insufficient evidence that X preceded Y.
2. **Selection.** Treatment and control groups differ systematically before treatment (Xin Ziqiang, p. 91, on selection factors).
3. **History.** External events between treatment and posttest also influence participants.
4. **Maturation.** Participants change naturally over time.
5. **Regression to the mean.** Participants selected for extreme pretest scores tend to have less extreme scores at posttest (Xin Ziqiang, p. 92, on statistical regression).
6. **Attrition.** Systematic dropout makes the remaining groups nonequivalent (Xin Ziqiang, p. 91, on participant loss and replacement).
7. **Testing.** Taking the pretest changes responses on the posttest.
8. **Instrumentation.** The measurement instrument or scoring criteria change over the course of the study.
9. **Additive and interactive effects of threats to internal validity.** Threats can accumulate or interact, as when selection interacts with maturation.
10. **Experimenter and participant factors (Chinese-textbook supplement, Xin Ziqiang, p. 92).** Experimenter factors include bias, expectancy, projection, stereotyping, and primacy or recency effects. Participant factors include Hawthorne and placebo effects.

*Classification note.* SCC (2002) assigns treatment diffusion, compensatory equalization, compensatory rivalry, and resentful demoralization to construct validity (Table 3.1, entries 11–14). See F3.

**Applicability to experiments with a single model** — Applicable to the underlying logic, with different forms of threat. Random assignment in an LLM study can involve assignment of prompts, seeds, or sessions. A silent model update is analogous to history. Contamination by prior conversation context is analogous to testing or carryover. Pin the model version and snapshot, use independent sessions to remove pretest influence, and randomize prompt order.

**Worked examples**

**Example 1 (human educational research, selection in an observational or quasi-experimental design) — Comparing a new teaching method across two intact classes**
- **Paradigm or task** — Compare final examination scores under a new teaching method and the usual method.
- **Participants or experimental units** — Two intact classes (experimental and control), with nonrandom class membership.
- **Stimuli and materials** — New versus conventional teaching, with the same final examination.
- **Independent variable and levels** — Teaching method (new versus conventional).
- **Dependent variable and scoring** — Final examination scores. Also report entry assessment (pretest) scores.
- **Procedure** — Use the same teacher for both classes to hold instruction as constant as possible. Record pretest scores in both classes.
- **Expected pattern of results** — The experimental class entered with higher scores. Its posttest advantage cannot be separated from the initial selection difference, threatening internal validity. The proposed remedies are random assignment to classes or ANCOVA with pretest score as a covariate.

**Example 2 (LLM, constructed teaching example) — A silent backend model update during evaluation**
- **Paradigm or task** — Evaluate an API model under two conditions in two batches over two weeks.
- **Participants or experimental units** — The same online model, with the version left unpinned.
- **Stimuli and materials** — The same test items.
- **Independent variable and levels** — Condition A tested in week 1 versus condition B tested in week 2.
- **Dependent variable and scoring** — Accuracy or rating score.
- **Procedure** — For the control procedure, pin the model version and snapshot and test both conditions in the same time window.
- **Expected pattern of results** — An unannounced update to an unpinned model during evaluation introduces a history threat and makes the two batches incomparable. The pinned-snapshot comparison permits differences to be attributed to condition in the constructed example.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Random assignment and allocation concealment | The report describes how assignments were generated and concealed. | Use random assignment and concealment where feasible. For a nonrandomized study, qualify causal claims and use a quasi-experimental analysis. |
| Baseline equivalence | The report gives assessments of baseline equivalence across groups. | Add pretest or baseline comparisons. Use covariate adjustment for imbalances. |
| Participant flow and attrition | The report provides a flow diagram, attrition rates, and the approach to attrition (e.g., intention-to-treat analysis). | Account for participant flow. Conduct an intention-to-treat analysis and examine sensitivity to attrition. |
| Were threats from confounding assessed? | The report discusses controls for selection, history, maturation, regression, and other threats. | List the threats and corresponding controls. Qualify causal claims where a threat could not be controlled. |
| Is the LLM version pinned? | The study pins the model version or snapshot, uses independent sessions, and randomizes prompt order. | Fix the model snapshot and rerun batches affected by a version change. |

**APA reporting requirements** — Describe random assignment and allocation concealment. Report checks of baseline group comparability, participant flow (including a flow diagram), attrition rates, and how attrition was handled (e.g., intention-to-treat analysis). Describe control of confounders and the assessment of remaining threats.

**Source verification** — Checked against the original source. Xin pp. 90–92. Guo PDF pp. 93–95. SCC 2002 Table 2.4 (9 entries).

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 relied mainly on SCC. Version 2.0 uses Xin Ziqiang’s definition (p. 90) and list of threats (pp. 91–92) as primary sources. It also maps Xin’s grouping of experimenter and participant factors (bias, projection, stereotyping, primacy and recency, and Hawthorne and placebo effects) to SCC’s list.

**Coding category** — Control

**Coding question** — Does the report describe random assignment and allocation concealment, baseline equivalence across groups, participant flow, and the handling of attrition?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report describes the assignment procedure and assesses threats to internal validity.
- 1 = Present (minimum requirement met) — The report describes the assignment procedure and assesses threats to internal validity.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — Assignment was nonrandom, potential confounding from selection, history, or maturation was uncontrolled, and the report does not document participant flow or attrition.
- NA = A purely observational or nonexperimental design that makes no causal claim.
- **Recommended reporting details (for study design; optional for binary scoring)** — Describe random assignment and allocation concealment, assessments of baseline equivalence across groups, participant flow (including a flow diagram), attrition rates, and how attrition was handled (e.g., intention-to-treat analysis). Assess potential confounders and threats to internal validity.

**Where to look when coding** — Check Methods for randomization and assignment, Results for the flow diagram and attrition, and Analysis for intention-to-treat and baseline comparisons. In LLM studies, look for version locking and random assignment of prompts or seeds.

***

### F3 Construct Validity

**Operational definition** — **Construct validity concerns whether the study’s operationalizations, including manipulations of independent variables and measurements of dependent variables, represent the theoretical constructs they purport to represent.** Chinese measurement texts use several labels, *jiégòu xiàodù*, *gòuxiǎng xiàodù*, and *gòusī xiàodù*, for construct validity in this context. Dai defines it as “the extent to which a test actually measures the theoretical structure or trait it is intended to measure, or its scores can account for a structure or trait in a psychological theory” (Dai Haiqi, p. 65). Xin emphasizes “the soundness of the theoretical conception and the appropriateness of its translation into abstract and operational definitions, reflecting the closeness of the link between theory and empirical data.” The questions are “What are we actually studying, and what variable do the data reflect?” (Xin Ziqiang, p. 95). Dai lists **content, construct, and empirical (criterion-related) validity** as the traditional categories and cites the 1999 AERA/APA/NCME Standards in describing eight sources in an integrated account of validity (Dai Haiqi, p. 64). Cronbach and Meehl (1955) argue that a claim about what a test measures requires a **nomological network** that connects the construct to observations through explicit, public steps of inference. In Campbell and Fiske’s (1959) **MTMM** approach, measures of the same construct should converge across methods (convergent validity) and measures of distinct constructs should remain distinguishable within a method (discriminant validity). Dai credits Campbell and Fiske with introducing the method in 1959 (Dai Haiqi, p. 67).

**Guidance for machine-behavior experiments (v1.5)** — Specify the target ability or tendency and competing interpretations. Examine isomorphic task variants and measures expected to correlate or to show little association. Examine output-format constraints, leakage, and scoring together, and state which interpretation each piece of evidence supports.
- **Related methods** — K02-06 · K06-11
- **Basis for revision (243-paper development corpus)** — 192 linked papers in the original table. Decision: **retain original scope**. Paper 003 examined relationships among measures within and across task types to assess redundancy. The original report’s description of variance conflicts with the tabulated values. Correlations supply evidence for only part of the interpretation.

**Sources** — Dai Haiqi and Zhang Feng. (2018). *Psychological and Educational Measurement* (4th ed.). Jinan University Press. Page 64 (three traditional validity categories and eight sources in Dai’s integrated account), p. 65 (distinction between content and face validity, and definition of construct validity), p. 66 (steps for establishing construct validity), and p. 67 (convergent and discriminant validity, factor analysis, and the Campbell & Fiske 1959 MTMM approach). Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Page 95 (definition of construct validity) and p. 168 (construct validity, factor analysis, and confirmatory factor analysis). Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] PDF p. 93 (construct validity as the adequacy of a theoretical conception and its translation into operations). Cronbach, L. J., & Meehl, P. E. (1955). Construct validity in psychological tests. *Psychological Bulletin, 52*(4), 281–302. Campbell & Fiske (1959), *Psychological Bulletin, 56*(2), 81–105.

**Major threats** — Shadish, Cook, and Campbell (2002), Table 3.1, lists 14 threats to construct validity. Eight are described here. The other six are reactivity to the experimental situation, experimenter expectancies, compensatory equalization, compensatory rivalry, resentful demoralization, and treatment diffusion.

1. **Inadequate explication of constructs.** The study leaves the construct’s boundaries, dimensions, or exclusions unclear (compare Xin Ziqiang’s emphasis on a clearly structured theoretical conception, p. 95).
2. **Construct confounding.** One operationalization captures several theoretically distinct constructs.
3. **Mono-operation bias.** With one operationalization of a construct, construct effects cannot be separated from effects specific to the operation.
4. **Mono-method bias.** All measurements use a single method, so method variance contributes to the observed association between constructs. See E7 and Dai Haiqi’s discussion of MTMM as a remedy (p. 67).
5. **Confounding constructs with levels of constructs.** One level of a construct is taken to represent the entire construct.
6. **Treatment-sensitive factorial structure.** Treatment changes the factor structure of the measurement instrument.
7. **Reactive self-report changes.** Learning the hypothesis or experiencing the treatment changes participants’ standards for self-report. See E4.
8. **Novelty and disruption effects.** Excitement or disruption produced by an unfamiliar intervention is mistakenly attributed to its content.

**Links to the nomological network and MTMM approaches**

* **Nomological network (Cronbach & Meehl, 1955).** Construct validation requires some statements in the network to yield predictions about relationships between observable variables. Relationships between test scores and other variables must accord with those predictions. A negative result can implicate the test, the network, or the design.
* **MTMM (Campbell & Fiske, 1959; Dai Haiqi, p. 67).** Cross at least two constructs with at least two methods. High correlations for the same construct across methods support convergent validity. Low correlations for different constructs assessed by the same method support discriminant validity. Within-method correlations between different constructs should not exceed cross-method correlations for the same construct.

**Applicability to experiments with a single model** — Partially applicable. LLM studies often overlook the question “Does my operationalization measure what I claim?” Accuracy as a measure of reasoning can also reflect instruction following, format compliance, or training-data leakage. The sentiment of generated text as a measure of emotional understanding can depend on generation style or the template. A nomological network and MTMM comparisons can test whether measures of capabilities converge or diverge as theory predicts across tasks, metrics, and models.

**Worked examples**

**Example 1 (human social psychology, construct confounding) — Operationalizing altruism as the amount offered in the dictator game**
- **Paradigm or task** — In an anonymous dictator game, participants decide how to divide a sum of money with a stranger.
- **Participants or experimental units** — University students. The analysis uses the offer made by each participant.
- **Stimuli and materials** — An anonymous allocation task and scales assessing fairness norms and impression management.
- **Independent variable and levels** — Task framing (neutral versus charitable framing).
- **Dependent variable and scoring** — The amount offered, used as an index of “altruism.”
- **Procedure** — Also measure participants’ concern for fairness norms and tendency toward impression management. Examine their correlations with the amount offered.
- **Expected pattern of results** — Fairness norms, impression management, and interpretations of the game’s framing all affect offers. A single operationalization confounds altruism with adjacent constructs. Multiple operationalizations, such as actual donations, ratings by others, and questionnaires, help distinguish them.

**Example 2 (LLM, verified source) — Why accuracy may fail to measure understanding of prompt meaning (Webson & Pavlick, 2022)**
- **Paradigm or task** — Use a few-shot natural language inference (NLI) task involving sentence entailment judgments. Vary the semantic content of the prompt template.
- **Participants or experimental units** — An instruction-tuned language model with a fixed snapshot. The unit of analysis is one item.
- **Stimuli and materials** — A standard task instruction, a prose template unrelated to the task, and a misleading template specifying the opposite direction.
- **Independent variable and levels** — Semantics of the prompt template (correct, irrelevant, or misleading instructions).
- **Dependent variable and scoring** — Rate of few-shot learning and accuracy.
- **Procedure** — Use the same few-shot demonstrations in all versions. Change only the wording of the prompt.
- **Expected pattern of results** — Performance with irrelevant or even misleading templates can match performance with correct instructions (Webson & Pavlick, 2022). In this setting accuracy fails to isolate understanding of prompt meaning.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is measurement reliability reported? | The report gives α or ω, test–retest reliability, or interrater reliability. | Estimate reliability. If it is inadequate, change the instrument or add items. |
| Is validity evidence reported? | The report gives content-, criterion-, or construct-related evidence, such as factor-model fit. | Collect additional evidence, such as exploratory or confirmatory factor analysis (EFA or CFA) or associations with a criterion. |
| Are manipulation checks reported? | The report gives the manipulation-check results. | Add manipulation-check items or probes. |
| Are the limitations of a single operationalization discussed? | The report explains these limitations and any use of multiple operationalizations. | Add a second operation or method and examine convergence and discrimination using an MTMM approach. |
| Are LLM measures validated across tasks? | The study tests implications of the nomological network across tasks, measures, and models. | Add tasks and measures to assess whether capabilities show the predicted pattern of association and differentiation. |

**APA reporting requirements** — For key measures, report reliability evidence (internal consistency α or ω, test–retest reliability, or rater reliability) and validity evidence (content, criterion-related, or construct evidence such as factor-analytic fit indices). Give manipulation-check results for independent variables and describe the limitations of a single operationalization and any use of multiple operationalizations.

**Source verification** — Checked against the original source. Dai, pp. 64–67. Xin, pp. 95, 168. Guo, PDF p. 93. Campbell and Fiske (1959). Cronbach and Meehl (1955), book reprint beginning on p. 174. The original journal citation, 52(4), 281–302, was checked against PubMed/APA records.

**Coverage in Chinese textbooks** — Covered

**Adjudication**

* **Terminology.** The Chinese textbooks use three labels for construct validity in this context. Dai uses *jiégòu xiàodù*, Xin uses *gòusī xiàodù* and *gòuxiǎng xiàodù*, and Guo uses *gòusī xiàodù*. Version 2.0 standardized the label as *gòuniàn xiàodù* (construct validity), with the three alternatives listed as synonyms.
* **Relation between frameworks.** The traditional measurement categories (content, criterion-related, and construct validity; Dai Haiqi, p. 64) and SCC’s four categories (statistical conclusion, internal, construct, and external validity) overlap at construct validity. Drawing on Dai’s account of the 1999 unified validity framework (p. 64), the manual interprets the two approaches through a single notion of construct validity.
* **Source of MTMM.** Version 1.0 relied primarily on Campbell and Fiske (1959). Version 2.0 adds Dai Haiqi (p. 67) as a Chinese-textbook source confirming the approach’s origin and principle.

**Coding category** — Control

**Coding question** — Does the report provide reliability and validity evidence for the key measures, report manipulation checks for the independent variables, and describe the use of multiple operationalizations?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report provides evidence of reliability or validity for the key measures.
- 1 = Present (minimum requirement met) — The report provides evidence of reliability or validity for the key measures.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report provides no reliability or validity evidence, includes no manipulation check, and gives no justification for the correspondence between the operationalization and the claimed construct.
- NA = A construct can be measured directly and objectively without a separate reliability or validity argument (e.g., reaction time or accuracy). Assess applicability case by case.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report reliability evidence (internal consistency using α or ω, test–retest reliability, and interrater reliability) and evidence based on content, criteria, or construct relations, such as factor-model fit indices. Report manipulation-check results, the limitations of relying on one operationalization, and any use of multiple operationalizations.

**Where to look when coding** — Check Materials or Measures for reliability and factor analyses and Procedure for the manipulation check. In LLM evaluations, look for tests of the nomological network and multitrait–multimethod comparisons across tasks, measures, or models.

***

### F4 External Validity

**Operational definition** — **External validity concerns whether the observed causal relationship generalizes across units (participants or samples), treatment variations, outcome measures, settings, and combinations of these.** Xin defines external validity as “the extent to which experimental findings can be generalized to other populations, variable conditions, times, and contexts” (Xin Ziqiang, p. 92). Xin distinguishes two concepts. **Population validity** is “the extent to which a finding applies to the population from which the sample was drawn, one expression of external validity” (p. 93). **Ecological validity** is “the extent to which a finding generalizes to other study conditions or settings, particularly real-world settings” (p. 94). Guo notes that “internal and external validity are related and influence one another … in general, the fewer confounding influences … the higher the internal validity and the more effectively the causal relationship can be assessed. Researchers therefore usually take steps to improve external validity while preserving internal validity” (Guo Xiuyan, PDF p. 98).

**Guidance for machine-behavior experiments (v1.5)** — State the target items, models, time periods, and interaction partners to which the conclusion should generalize. Identify the ranges covered and gaps in coverage. Compare effects after changing the item domain, interaction partner, or interface.
- **Related methods** — K01-15
- **Basis for revision (243-paper development corpus)** — 125 linked papers in the original table. Decision: **retain original scope**. Paper 005 extended self-play with the same model to negotiations between different models. Rankings changed, so conclusions depend on the range of partners studied.

**Sources** — Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Pages 92–94 (definition, population validity on p. 93, and ecological validity on p. 94). Guo Xiuyan. (2008). *Experimental Psychology* (2nd ed.). [Publisher unverified.] PDF p. 98 (trade-off between internal and external validity). Shadish, Cook, & Campbell (2002), Chapter 3.

**Major threats** — Shadish, Cook, and Campbell (2002), Table 3.2, lists five threats to external validity. See also Xin Ziqiang, pp. 93–94.

1. **Interaction of the causal relationship with units.** An effect observed in one sample (e.g., university students or participants from Western, educated, industrialized, rich, and democratic [WEIRD] societies) can change in direction or magnitude in another population (Xin Ziqiang, p. 93, on representativeness).
2. **Interaction of the causal relationship over treatment variations.** The effect depends on the intervention’s form, dose, or provider. Changing the treatment variation can make the effect disappear or reverse.
3. **Interaction of the causal relationship with outcomes.** An effect appears on one outcome measure and disappears when another measure more closely aligned with the theoretical construct is used.
4. **Interactions of the causal relationship with settings.** Conditions differ when a laboratory effect is taken into a real-world setting (Xin Ziqiang, p. 94, on ecological validity).
5. **Context-dependent mediation.** The mechanism mediating a causal relationship itself depends on the context.

**Applicability to experiments with a single model** — Partially applicable. External validity is particularly important in LLM studies and is often overlooked.

* **Interaction with units.** A prompt effect observed in a model such as GPT-4 may disappear in an open-source, smaller-parameter, or next-generation model.
* **Interaction with treatment variations.** The effect of a template may change with its wording, language, or number of few-shot examples.
* **Interaction with outcomes.** High performance on a benchmark may fail to generalize to another item set or task type.
* **Interaction with settings.** An advantage in an offline API evaluation may disappear in a deployed multi-turn dialogue product.

* **Controls.** Replicate across model families, prompt templates, tasks, and benchmarks. Report the conditions under which the effect holds. In this example, the units are model versions, so generalization to individual people does not arise.

**Worked examples**

**Example 1 (human social psychology, limits to generalizing a classic paradigm) — Variation in Asch conformity across historical periods and cultures**
- **Paradigm or task** — In a line-judgment conformity experiment, confederates unanimously give an incorrect answer.
- **Participants or experimental units** — US university students in the 1950s in the original paradigm. The analysis uses each participant’s number of conformity errors.
- **Stimuli and materials** — A standard line and comparison lines. Confederates agree in advance to give the same incorrect response.
- **Independent variable and levels** — Unanimous incorrect judgments by confederates (conformity condition versus a control without confederates).
- **Dependent variable and scoring** — Proportion of judgments on which the participant follows the incorrect answer.
- **Procedure** — Report the conformity rate in the classic paradigm, then repeat the same procedure in different periods and cultural groups.
- **Expected pattern of results** — Conformity rates vary substantially across historical periods and cultural groups. The effect interacts with the units studied (populations). A rate obtained in one population cannot be treated as a universal constant.

**Example 2 (LLM, constructed teaching example) — A prompt effect that does not generalize across models**
- **Paradigm or task** — A particular prompt template significantly improves task performance for model A.
- **Participants or experimental units** — Model A and an open-source or smaller-parameter model.
- **Stimuli and materials** — The same prompt template and the same set of test items.
- **Independent variable and levels** — Model version (A versus B).
- **Dependent variable and scoring** — Difference in task accuracy.
- **Procedure** — Hold the prompt and test set fixed and replicate the comparison across model families.
- **Expected pattern of results** — The effect is significant in A but disappears or reverses in B. It interacts with the units studied (model versions), so any generalization should specify its boundary conditions (constructed example).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Sample source and representativeness | The report gives the sampling frame, inclusion and exclusion criteria, and demographic characteristics. | Describe sample characteristics. Where necessary, extend the sample or narrow the generalization. |
| Are the limits of generalization clear? | The discussion addresses boundary conditions across units, treatment variations, outcomes, and settings. | Add a paragraph on boundary conditions to the discussion. |
| Replication across settings or samples | The report gives replication results across samples or settings. | Replicate in other samples or settings, or explicitly state that generalization has not been tested. |
| Replication across LLMs | The study replicates the effect across model families, prompt templates, or tasks. | Repeat the comparison in other model families and with other templates. Report the stability of the effect. |

**APA reporting requirements** — Describe the sampling frame, inclusion and exclusion criteria, demographics, and representativeness of the sample. Define the boundaries of generalization. Discuss units, settings, and treatment variations for which the findings hold or may fail, and report replications across samples or settings.

**Source verification** — Checked against the original source. Xin pp. 92–94. Guo PDF p. 98. SCC 2002 Table 3.2 (5 entries).

**Coverage in Chinese textbooks** — Covered

**Adjudication** — Version 1.0 relied primarily on SCC, Chapter 3. Version 2.0 uses Xin Ziqiang’s definition (p. 92) as its primary source and adds **population validity** (p. 93) and **ecological validity** (p. 94), which it relates to SCC’s interactions with units and settings, respectively. It also incorporates Guo Xiuyan’s discussion of the trade-off between internal and external validity (PDF p. 98).

**Coding category** — Control

**Coding question** — Does the report describe the sample source and its representativeness, the limits of generalization, and the results of replications across samples or settings?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report describes where the sample came from and its characteristics.
- 1 = Present (minimum requirement met) — The report describes where the sample came from and its characteristics.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report omits the sample source, generalizes directly to populations or settings without justification, and does not discuss boundary conditions.
- NA = A single-participant or single-case study that makes no claim of generalizability.
- **Recommended reporting details (for study design; optional for binary scoring)** — Describe the sample source and its representativeness, including the sampling frame, inclusion and exclusion criteria, and demographic characteristics. In the discussion, specify limits to generalization across units, treatment variations, outcomes, and settings. Report replication results across samples or settings.

**Where to look when coding** — Check Methods for sampling and participants and Discussion for limits on generalization, population validity, and ecological validity. In LLM studies, look for replication across model families, prompt templates, or tasks.

***

## G. Statistics and inference

> This section combines v1.4 source verification (Zhang, 5th ed., Xin, 2nd ed., MDK 2018, and SCC 2002) with v1.5 findings from the machine-behavior development corpus, including K01 on statistical analysis. Chinese textbook citations in this section use printed page numbers.

### G1 Unit of Analysis

**Operational definition** — **The unit of analysis is the level at which data are aggregated and treated as independent observations in a statistical test. The analysis must account for the level of treatment delivery and random assignment.** In discussing variance decomposition, Zhang states that “total variation can be partitioned into components from different sources. Each source must have a clear interpretation, and the sources must be independent” (Zhang Houcan, pp. 236–237). The distinction among completely randomized (between-subject), randomized block (within-subject), and mixed designs determines the stratum of variation from which individual differences (block effects) are separated. A randomized block design “separates individual differences among participants from within-group variation” and partitions the total sum of squares into between-group, block, and error components (Zhang Houcan, pp. 238, 245–248). Xin notes that units of analysis can occur at multiple levels. “The unit of analysis may be the material itself, or a part of that material,” and a study may “use units of analysis at several levels simultaneously,” each supporting a different level of description or explanation (Xin Ziqiang, pp. 272–273). A single-subject experiment “takes the individual participant as the unit of analysis,” and groups such as sports teams and classrooms can also serve as units (Xin Ziqiang, pp. 258–259). Version 1.0 emphasizes alignment between assignment and analysis. If treatments are assigned at a higher level (classroom, clinic, or therapist) but the analysis treats lower-level observations (students, patients, or trials) as independent, it commits a unit-of-analysis error (an assignment–analysis mismatch). Ignoring within-cluster correlation underestimates standard errors, inflates degrees of freedom, and overstates statistical significance (Maxwell, Delaney, & Kelley, 2018, on error terms and nested designs; Shadish, Cook, & Campbell, 2002).

**Guidance for machine-behavior experiments (v1.5)** — Specify how many observations a run, item, or message contributes. Choose the denominator to match the target of inference. Preserve within-item replicates when aggregating at the item level. In model comparisons, identify dependence arising from common items, seeds, or histories.
- **Related methods** — K01-01
- **Basis for revision (243-paper development corpus)** — 122 linked papers in the original table. Decision: **retain original scope**. Paper 002 converted a distributional distance to an alignment score for each item, then averaged with equal item weights. The counts of candidates, outputs, and items represent different denominators.

**Sources** — Zhang Houcan and Xu Jianping. (2020). *Modern Statistics for Psychology and Education* (5th ed.). Beijing Normal University Press. Chapter 9, analysis of variance: partitioning variation and assumptions of independence, pp. 236–237; experimental design types, p. 238; completely randomized design, p. 239; randomized block design, pp. 245–248. Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Multiple levels of analysis and materials as units, pp. 272–273; individuals or groups as units, pp. 258–259. Maxwell, S. E., Delaney, H. D., & Kelley, K. (2018). *Designing Experiments and Analyzing Data* (3rd ed., Chapter 10, pp. 572–591, nested factors and selection of error terms; Chapter 16, pp. 950–992, mixed-effects and multilevel models for nested designs). Routledge. Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and Quasi-Experimental Designs for Generalized Causal Inference* (Chapter 2, p. 48, note 12; Chapter 8, pp. 253–256, unit of randomization, unit of analysis problem, and multilevel models; glossary, p. 510). Houghton Mifflin.

**Applicability to experiments with a single model** — Partially applicable. There is no clustering of human participants, but multiple completions generated from the same conversation history and multiple draws from one prompt template across temperatures or seeds cannot all be counted as independent replications of a model or condition. Use the draw or session as the unit of analysis, with draws nested within model × prompt condition. Counting several tokens or draws within a condition as independent replications of that condition is the corresponding unit-of-analysis error.

**Worked examples**

**Example 1 (human educational research, cluster-randomized trial) — Mismatched units in a classroom-randomized intervention**
- **Paradigm or task** — Randomly assign an intervention at the classroom level and measure the posttest score of each student.
- **Participants or experimental units** — The unit of assignment is the classroom. The unit of observation is the student.
- **Stimuli and materials** — New versus conventional instruction and a common posttest.
- **Independent variable and levels** — Teaching method (new versus conventional), randomly assigned to classrooms.
- **Dependent variable and scoring** — Student posttest score.
- **Procedure** — Pooling students across classes for an independent-samples t test ignores assignment at the class level. Analyze classroom-level outcomes or use a multilevel model with students nested within classrooms.
- **Expected pattern of results** — Ignoring within-class correlation underestimates standard errors, inflates degrees of freedom, and may incorrectly suggest an individually significant treatment effect. Accounting for classroom variance in the multilevel model yields a more appropriate test of the class-level intervention.

**Example 2 (LLM, verified source) — Why repeated draws within one condition do not constitute independent replications of the condition (based on Holtzman et al., 2020)**
- **Paradigm or task** — Generate repeated draws with different seeds under a fixed prompt condition and examine the consequences of treating each draw as an independent replication.
- **Participants or experimental units** — Repeated samples from the same model and prompt condition. Draws are nested within the model-by-prompt-condition combination.
- **Stimuli and materials** — A fixed task prompt.
- **Independent variable and levels** — Prompt condition (two levels).
- **Dependent variable and scoring** — Accuracy or score for each draw.
- **Procedure** — Use the draw or session as the unit of analysis and specify the nesting structure. Multiple tokens or outputs from the same condition should not be counted as independent replications of the condition.
- **Expected pattern of results** — The example posits that repeated outputs in a condition are highly correlated under temperature sampling, invoking the nondeterministic generation illustrated by Holtzman et al. (2020). Ignoring nesting can overstate the significance of between-condition differences.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is the level of assignment specified? | The report identifies the level at which treatments were assigned or randomized. | Specify the level of assignment and compare it with the level of analysis. |
| Does the analysis account for the assignment level? | The report explains how the level of statistical analysis matches the level of assignment. | Redefine the analysis level or use a multilevel model to account for the discrepancy. |
| How are nesting and clustering handled? | A multilevel or mixed-effects model separates cluster-level variance when participants are nested within classrooms or therapists, or trials are grouped by participant and material. | Fit a multilevel model or aggregate to the assignment level before analysis. |
| Is the nesting of LLM draws specified? | The report identifies draws or sessions as nested within a model × prompt condition. | Model draws or sessions as nested random units. Avoid counting the same unit twice. |

**APA reporting requirements** — In Methods, report the level at which treatment was assigned or randomized and how the analysis reflects that level. Where participants cluster within classes or therapists, or trials repeat across participants and materials, describe how a multilevel or mixed model accounts for clustered variation. Identify which observations can support independent inference.

**Source verification** — Checked against the original source. Zhang pp. 236–248. Xin pp. 258–259, pp. 272–273. MDK 2018 ch. 10 pp. 572–591, ch. 16 pp. 950–992. Shadish et al. 2002 p. 48 fn.12, ch. 8 pp. 253–256.

**Coverage in Chinese textbooks** — Indirect coverage only

**Adjudication** — The Chinese textbooks convey the statistical principle through decomposition into independent, interpretable sources of variation (Zhang Houcan, pp. 236–237) and through separation of block effects in randomized block designs (pp. 245–248). They do not use the term “unit-of-analysis error.” Xin’s discussion of content analysis adds that units may occur at multiple levels and may be materials (pp. 272–273). The accounts are consistent. The Chinese textbooks match error terms to sources of variation, while the English sources, including MDK, describe the false positives that can result from mismatched levels and give multilevel-model remedies. Version 2.0 bases the operational definition on variance decomposition and retains the English term as its label.

**Coding category** — Design

**Coding question** — Does the report identify the level at which treatments were assigned and randomized, explain how the analysis accounts for that level, and describe how nesting or clustering was handled?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies the levels at which treatment assignment and statistical analysis took place.
- 1 = Present (minimum requirement met) — The report identifies the levels at which treatment assignment and statistical analysis took place.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The analysis treats lower-level observations (students, patients, or trials) under a higher-level assignment as independent. This mismatch between the unit of assignment and the unit of analysis leaves nesting unaccounted for.
- NA = A simple design with no nesting or clustering in which treatment assignment and analysis occur at the same level.
- **Recommended reporting details (for study design; optional for binary scoring)** — In Methods, identify the level of assignment or randomization and explain how the analysis accounts for it. When observations are nested or clustered (participants within classes or therapists, or trials within participants and materials), describe how a multilevel or mixed-effects model separates cluster-level variation from the error term.

**Where to look when coding** — Check Design and Analysis for the level of assignment, multilevel model, and random-effects structure. For LLMs, check whether samples or sessions are nested within model-by-prompt conditions.

***

### G2 Random Effects

**Operational definition** — **A factor is treated as random when its observed levels are sampled from a larger population and inference is intended to generalize to that population. Participants, materials, and experimenters are examples of sampling factors that may require random effects.** In analysis of variance and linear mixed-effects models, fixed effects can represent particular levels of interest with no intended generalization to a larger population of levels. Random effects represent variation among sampled levels when the population is the target of inference. Participants, materials, experimenters, and testing occasions are commonly modeled as random because the question concerns their populations, beyond the particular N participants or materials studied. Treating a factor as fixed when it should be random can make inferences overconfident and overstate generalizability (Maxwell, Delaney, & Kelley, 2018, Chapter 10 on random and nested factors and Chapters 15–16 on mixed-effects models). **Coverage in the Chinese textbooks.** Zhang’s closest analogues are the randomized block design, which removes participant differences among homogeneous blocks from error variation (Zhang Houcan, pp. 245–248), and the specification of error terms for between-subject, within-subject, and mixed factorial analyses of variance (pp. 343–344). Xin contrasts fixed- and random-effects models in meta-analysis, where the issue is pooling results in the presence of between-study heterogeneity (Xin Ziqiang, p. 282). Neither textbook gives a systematic treatment of participant random effects in linear mixed-effects models for experimental data.

**Guidance for machine-behavior experiments (v1.5)** — Document how items, model families, prompts, and trajectories are nested or crossed. Consider random intercepts for repeatedly observed units over which generalization is intended. Where there is sufficient within-unit variation, consider random slopes. Report failed fits and any simplification of the model.
- **Related methods** — K01-18
- **Basis for revision (243-paper development corpus)** — 14 linked papers in the original table. Decision: **retain original scope**. Paper 003 estimated model-family intercepts and slopes to account for common architecture or training origins. Associations among model attributes remain observational.

**Sources** — Maxwell, S. E., Delaney, H. D., & Kelley, K. (2018). *Designing Experiments and Analyzing Data* (3rd ed., Chapter 10 and Chapters 15–16). Routledge. Chinese-textbook coverage: Zhang Houcan and Xu Jianping. (2020). *Modern Statistics for Psychology and Education* (5th ed.). Beijing Normal University Press. Randomized blocks and the separation of block effects, pp. 245–248; error terms in mixed-design ANOVA, pp. 343–344. Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Random- versus fixed-effects models in meta-analysis, p. 282. The context differs; see Adjudication.

**Applicability to experiments with a single model** — Partially applicable. LLM experiments do not contain individual differences among human participants, but model versions or checkpoints, sampling seeds, prompt wordings, and external evaluators can be sampled from broader populations. The manual recommends random effects for such sampled levels. Multiple observations from different seeds or wordings in one condition cannot be counted as independent replications while ignoring their nesting.

**Worked examples**

**Example 1 (human cognition, recognition memory) — Participants as a random factor**
- **Paradigm or task** — Use old/new judgments in a recognition memory task to compare responses to studied and unstudied items.
- **Participants or experimental units** — Thirty university students sampled from the university-student population. The analysis uses each participant’s hit rate and false-alarm rate in the old/new conditions.
- **Stimuli and materials** — A study list and a recognition test list.
- **Independent variable and levels** — Word status (old versus new), manipulated within subjects.
- **Dependent variable and scoring** — Recognition performance indexed by d′ (sensitivity).
- **Procedure** — Include a by-participant random intercept, `(1|subject)`, in a mixed-effects model.
- **Expected pattern of results** — Modeling participants as random supports generalization to the population of university students. Treating these 30 people as fixed limits inference to them and can give overconfident conclusions about the population.

**Example 2 (LLM, constructed teaching example) — Seeds and checkpoints as random factors**
- **Paradigm or task** — Compare output quality between two prompt conditions.
- **Participants or experimental units** — Several random seeds and model checkpoints sampled from their respective populations.
- **Stimuli and materials** — The same test item set.
- **Independent variable and levels** — Prompt condition (two levels).
- **Dependent variable and scoring** — Output accuracy or ratings.
- **Procedure** — Model seed, prompt wording instance, and external evaluation model as random effects.
- **Expected pattern of results** — Random effects allow uncertainty in the effect estimate to reflect sampling variation and support generalization to other seeds or checkpoints. Treating the sampled levels as fixed overstates generalizability (constructed example).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Are random factors identified? | The report identifies the fixed and random factors, including participants and, as appropriate, materials, experimenters, or testing occasions. | Add appropriate random terms. For a purely fixed-effects design, justify the limited scope of generalization. |
| Is the random-effects structure reported? | The report specifies the random-intercept and random-slope structure, e.g., `(1\|subject)`. | Provide the random-effects formula and estimated variance components. |
| Is the population for generalization specified? | Readers can identify the population to which the conclusions apply. | Define the scope of population generalization in the discussion. |
| Are sampling levels in LLM studies included in the model? | The study models sampled seeds, checkpoints, prompt wordings, or external evaluator models as random effects. | Include these sampling levels as random factors and avoid double counting. |

**APA reporting requirements** — Identify fixed and random factors. Random factors typically include participants and, where appropriate, materials, experimenters, or test occasions. Specify the random-intercept and random-slope structure, e.g., `(1|subject)`, so readers can assess the population to which the results generalize.

**Source verification** — Checked against the original source. MDK ch. 10 on random and nested factors, ch. 15–16 on mixed-effects models. Zhang pp. 245–248, pp. 343–344. Xin p. 282.

**Coverage in Chinese textbooks** — No coverage

**Adjudication** — **Similar terminology denotes different modeling decisions.** (1) In Zhang Houcan’s randomized block design, homogeneous groups serve as blocks and their variability is separated from error (pp. 245–248). Blocks in the classical treatment are commonly treated as fixed. This is distinct from modeling participants as a random factor. (2) Xin Ziqiang (p. 282) discusses random-effects meta-analysis: a DerSimonian–Laird-type model accounts for between-study heterogeneity when pooling results. This concerns variation between studies, not participant or item effects within an experiment. (3) Neither Chinese textbook has a chapter corresponding to the linear mixed-model treatment of random effects in MDK, cited in v1.0. G2 therefore follows the English sources for modeling. The Chinese textbooks support the related design principle of separating individual-difference variance, without directly supporting participant random effects.

**Coding category** — Design

**Coding question** — Does the report identify the factors modeled as random effects and specify their structure so that readers can determine the populations to which the inferences generalize?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies which factors are treated as random effects and which are treated as fixed effects.
- 1 = Present (minimum requirement met) — The report identifies which factors are treated as random effects and which are treated as fixed effects.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — Factors that should be modeled as random, such as participants or stimulus materials, are treated as fixed, resulting in overconfident inferences and overstated generalizability.
- NA = A fixed-effects design that requires no mixed-effects model. Explain why the inference need not generalize to a population from which the levels were sampled.
- **Recommended reporting details (for study design; optional for binary scoring)** — Identify random factors (usually participants and, when appropriate, materials, experimenters, or testing occasions) and fixed factors. For a mixed-effects model, give the random-intercept and random-slope structure, for example `(1|subject)`, so readers can assess the scope of generalization.

**Where to look when coding** — Check the statistical model for the random-effects formula and variance components. For LLMs, look for treatment of model versions or checkpoints, seeds, and template wordings as random effects.

***

### G3 Stimulus Materials as a Random Factor

**Operational definition** — **When a finite set of materials (words, sentences, pictures, or scenarios) instantiates an independent variable, those materials represent a sample from a larger population and should be modeled as a random factor. A by-subject analysis alone risks the language-as-fixed-effect fallacy.** Specific words, sentences, pictures, moral-dilemma vignettes, or task scenarios sample a larger population of possible materials. Treating them as an exhaustive set of fixed stimuli omits variation across that population. A by-subject (F1) analysis alone treats materials as fixed and can overstate the generalizability of the treatment effect. Clark (1973) called this the **language-as-fixed-effect fallacy**. An effect found with one set of linguistic materials may hold only for those materials, yet a researcher may extend it to any set. To support generalization over participants and materials simultaneously, Clark recommended a quasi-F ratio (F′) or its conservative lower bound, min F′. Reporting F1 and F2 separately is insufficient because both can be significant when F′ is not (Clark, 1973; Maxwell, Delaney, & Kelley, 2018). **Coverage in the Chinese textbooks.** Zhang’s discussion of ANOVA takes participants as the basic sampling units and does not treat materials or items as a random factor. In the context of content analysis, Xin states that “the unit of analysis can be the material itself or part of it” and that “it is the materials that are sampled” (Xin Ziqiang, pp. 272–273). This supports the premise that materials can be sampled and analyzed as units, without covering their treatment as a random factor in a mixed-effects model.

**Guidance for machine-behavior experiments (v1.5)** — To generalize from observed items to new materials, describe the stimulus population and identify the models or conditions in which each item appears. Account for item or text clustering, for example with a random intercept. Consider random slopes when the effect varies by material and the design supports their estimation.
- **Related methods** — K01-18
- **Basis for revision (243-paper development corpus)** — 6 linked papers in the original table. Decision: **retain original scope**. Paper 154 estimated topic-specific intercepts and condition slopes and separate variance components for raters and proposals. These directly informed the comparison of proposal ratings across conditions.

**Sources** — Clark, H. H. (1973). The language-as-fixed-effect fallacy: A critique of language statistics in psychological research. *Journal of Verbal Learning and Verbal Behavior*, *12*(4), 335–359. Maxwell, S. E., Delaney, H. D., & Kelley, K. (2018). *Designing Experiments and Analyzing Data* (3rd ed.). Routledge. Chinese-textbook coverage: Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Materials as units of analysis and sampling materials, pp. 272–273.

**Applicability to experiments with a single model** — Partially applicable, with a close analogue. The materials in LLM studies include prompt templates, test items, and sets of few-shot examples. A significant difference obtained with a single prompt or item set does not justify generalization to other wordings or items. Sample several wordings and items and model them as random effects, for example `(1|prompt_id)` and `(1|item_id)`. This is a direct analogue of Clark’s (1973) language-as-fixed-effect fallacy.

**Worked examples**

**Example 1 (human psycholinguistics, paradigm based on Clark, 1973) — Lexical decisions for high- versus low-frequency words**
- **Paradigm or task** — Decide whether a letter string is a real word.
- **Participants or experimental units** — University students. Items comprise 40 high-frequency and 40 low-frequency words sampled from a lexicon.
- **Stimuli and materials** — Forty words of each frequency category, plus pseudoword fillers.
- **Independent variable and levels** — Word frequency (high versus low), a property of the sampled words.
- **Dependent variable and scoring** — Reaction time (ms) for correct lexical decisions.
- **Procedure** — Compare a by-subject F1 analysis alone with a mixed-effects model that also includes a random effect for words, `(1|subject)+(1|item)`.
- **Expected pattern of results** — A significant F1 alone does not justify generalization to other words. A significant mixed-model test or quasi-F′ supports generalization over both participants and words. F′ can be nonsignificant even if F1 and F2 are individually significant (Clark, 1973).

**Example 2 (LLM, verified source) — Limits to generalizing from a fixed prompt template (Webson & Pavlick, 2022)**
- **Paradigm or task** — In a few-shot task, a difference between two conditions is obtained using a single fixed prompt template.
- **Participants or experimental units** — An instruction-tuned model. The materials are a sample of prompt wordings.
- **Stimuli and materials** — Several wordings, including standard instructions, irrelevant templates, and misleading templates.
- **Independent variable and levels** — Prompt template wording (multiple levels).
- **Dependent variable and scoring** — Learning rate and accuracy under each template.
- **Procedure** — Specify random intercepts for prompt template and item, `(1|prompt_id)` and `(1|item_id)`, in a mixed-effects model.
- **Expected pattern of results** — Performance varies substantially across wordings (Webson & Pavlick, 2022). An effect obtained with a single fixed template cannot be assumed to generalize to other templates, a machine-behavior analogue of Clark’s fallacy.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Are materials treated as a sample? | The report states that materials or items are sampled from a larger population of materials. | Identify the sampling source and sample additional materials. |
| Does the analysis address both random factors jointly? | The mixed-effects model includes `(1\|subject)+(1\|item)`, or the report gives F′ or min F′. Reporting F1 and F2 separately is insufficient. | Fit a mixed-effects model with an item random effect. |
| Are F1 and F2 misused? | Separate significant results for F1 and F2 are not used as a substitute for a quasi-F test or mixed-effects model. | Calculate F′ or min F′ or fit a mixed-effects model. |
| Does the study sample LLM prompt wordings and test items? | Wordings and items are sampled and included as `(1\|prompt_id)` and `(1\|item_id)`. | Sample additional wordings and items and model them as random factors. |

**APA reporting requirements** — State whether items or materials were sampled from a larger population and whether the analysis treated both participants and materials as random. Examples include `(1|subject) + (1|item)` in a mixed model or Clark’s F′ or min F′. The manual considers separate F1 and F2 tests insufficient for the joint inference. Identify the target population of materials.

**Source verification** — Checked against the original source. Clark 1973. Xin pp. 272–273.

**Coverage in Chinese textbooks** — No coverage

**Adjudication** — The Chinese textbooks and Clark (1973) agree on the importance of sampling materials if findings are to generalize. Xin Ziqiang (pp. 272–273) explicitly describes material as a unit of analysis and as a sampling unit in content analysis. The Chinese account stops at sampling in study design and content analysis. Zhang Houcan’s ANOVA discussion treats participants as the only units of randomization and does not cover random item effects. G3’s statistical recommendations, including F′, min F′, and a mixed-effects model with `(1|item)`, rely on Clark and MDK. Xin provides support for the sampling premise.

**Coding category** — Design

**Coding question** — Does the analysis include random effects for stimulus materials or items to support generalization to the population of materials?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The study treats materials or items as a sample from a larger population and reflects this sampling in the analysis.
- 1 = Present (minimum requirement met) — The study treats materials or items as a sample from a larger population and reflects this sampling in the analysis.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The study treats a limited set of materials as an exhaustive set of fixed stimuli and analyzes only variability across participants. This commits the language-as-fixed-effect fallacy and extends conclusions to arbitrary materials without justification.
- NA = The study does not use a finite set of specific materials to instantiate the independent variable.
- **Recommended reporting details (for study design; optional for binary scoring)** — State that the materials or items were sampled from a larger population. Account jointly for random variation across participants and items, e.g., using a mixed-effects model with `(1|subject)+(1|item)` or Clark’s quasi-F ratio F′ or min F′. Reporting F1 and F2 separately is insufficient.

**Where to look when coding** — Check Analysis for an item random effect such as `(1|item)`, or for F′ or min F′. For LLMs, check whether prompts or test items were sampled and modeled using `(1|prompt_id)` or `(1|item_id)`.

***

### G4 Statistical Power

**Operational definition** — **Statistical power, 1−β, is the probability of correctly rejecting H₀ when the specified alternative is true. Target power is set at the design stage through a power analysis.** Zhang writes that “1−β reflects the ability to identify a true difference correctly. It is called the power of a test, the probability of avoiding a Type II error” (Zhang Houcan, p. 199). With α and other conditions fixed, “as sample size increases … the sampling distribution of the mean becomes more concentrated and β decreases” (pp. 198–199). “For a fixed effect size, the larger the sample, the greater the power” (p. 199). Xin likewise defines power as “the probability of correctly rejecting the null hypothesis and accepting a true alternative … a study should usually have power of 0.80 or higher, and higher power is preferable” (Xin Ziqiang, p. 97). The three factors listed are the significance level α, the standard deviation (standard error) of the dependent variable, and sample size (Xin Ziqiang, Further Reading 4-3, pp. 97–98; v1.4 corrected the location of the list to p. 98). Power analysis belongs at the design stage. Observed or post hoc power obtained by substituting the sample means for population means is in one-to-one correspondence with the p value and provides no additional information. Maxwell and colleagues caution against reporting it (Maxwell, Delaney, & Kelley, 2018, “Pilot Data and Observed Power” in Chapter 3; v1.4 replaced the less specific chapter-level citation). Zhang also emphasizes separate reporting of effect sizes, citing the APA *Publication Manual*. Examples include Cohen’s d, Hedges’ g, η², and partial η², with conventional small, medium, and large values of d = 0.2, 0.5, and 0.8 (Zhang Houcan, pp. 200, 214–215).

**Guidance for machine-behavior experiments (v1.5)** — Prespecify the primary test, smallest difference of interest, significance level, and target power (the probability of detecting that difference if present). Distinguish between-item variation from variation across repetitions on the same item. Use pilot data, previous estimates, or explicit plausible parameters to calculate item and replicate counts. Report sensitivity to the important assumptions.
- **Related methods** — K01-26, a worked example of power for a correlation test.
- **Basis for revision (243-paper development corpus)** — 1 linked paper in the original table. Decision: **retain original scope**. Paper 088 justified its sample size using power for human participants. Machine experiments likewise need to distinguish the level at which adding items or resampling an existing item improves precision.

**Sources** — Zhang Houcan and Xu Jianping. (2020). *Modern Statistics for Psychology and Education* (5th ed.). Beijing Normal University Press. Definition of power (1−β) and effects of sample size and effect magnitude on power, pp. 198–199. Effect-size measures, Cohen’s conventions, and APA reporting requirements, pp. 200, 214–215. Confidence interval estimation, Chapter 7, pp. 173–180. Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Definition of power (1−β), recommended target ≥0.80, and determinants of power, pp. 96–98. Further Reading 4-3 begins on p. 97; the list is printed on p. 98. Maxwell, S. E., Delaney, H. D., & Kelley, K. (2018). *Designing Experiments and Analyzing Data* (3rd ed., Chapter 3, “Pilot Data and Observed Power”). Routledge.

**Applicability to experiments with a single model** — Applicable. Power calculations do not depend on the use of human participants. At the design stage, estimate the number of draws (trials) and prompt or seed instances per condition needed for the target power at the expected effect size. Calculating observed power after the fact does not answer this question.

**Worked examples**

**Example 1 (human cognition, sample size for a Stroop effect) — An underpowered small-sample study**
- **Paradigm or task** — Compare two groups in a Stroop color-naming task.
- **Participants or experimental units** — Determine the sample size for an anticipated small-to-medium standardized effect, d ≈ 0.4.
- **Stimuli and materials** — Congruent and incongruent color words.
- **Independent variable and levels** — Congruency between word meaning and ink color (congruent versus incongruent).
- **Dependent variable and scoring** — Difference in naming reaction time and Cohen’s d.
- **Procedure** — For a two-sided independent-samples t test at α = .05 and target power .80, roughly 100 participants per group are needed. With 50 per group, power is only about .51.
- **Expected pattern of results** — With just 15 participants per group, power is far below .80 and a true effect of d = 0.4 will probably go undetected. Effects that happen to reach significance also tend to be overestimated (winner’s curse).

**Example 2 (LLM, constructed teaching example) — Power analysis for the number of draws per condition**
- **Paradigm or task** — Compare task success rates under two prompts.
- **Participants or experimental units** — Repeated draws in each condition.
- **Stimuli and materials** — A fixed item set.
- **Independent variable and levels** — Prompt condition (two levels).
- **Dependent variable and scoring** — Difference in success rates.
- **Procedure** — At the design stage, use the anticipated effect size and run-to-run variance to derive the required number of draws or seeds per condition (drawing on the nondeterminism discussed by Holtzman, 2020).
- **Expected pattern of results** — Too few draws yield low power and unstable differences. In this constructed example, reproducible findings require the number of draws indicated by the power analysis.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Was an a priori power analysis performed? | The report gives target power (usually .80), the anticipated effect size and its source, α, and the resulting sample size or number of repetitions. | Conduct the power analysis before data collection. Post hoc observed power cannot substitute for it. |
| Are effect sizes reported? | Results include d, η², or partial η² and confidence intervals alongside p values. | Calculate effect sizes and confidence intervals. |
| Is the expected effect size justified? | The report identifies its source in pilot data, published work, or the preregistration. | Document the source. If it is unclear, state the uncertainty. |
| Was the number of LLM draws derived from the power calculation? | The number of draws or seeds per condition follows from the power analysis. | Increase the planned draws or seed replications to meet the target power. |

**APA reporting requirements** — In Methods, report the design-stage power analysis that justified sample size: target power (often 0.80), assumed effect size and its source, α, and the resulting sample size or replication count. In Results, report effect sizes, such as d, η², or partial η², with confidence intervals alongside p values.

**Source verification** — Checked against the original source. Zhang pp. 198–199, p. 200, pp. 214–215. Xin p. 97. MDK ch. 3 observed power.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — The Chinese textbooks and MDK agree. Zhang Houcan and Xin Ziqiang both define power as 1−β and identify sample size, α, and variability (standard deviation) as determinants. Xin gives a rule of thumb of ≥0.80 (p. 97). Zhang notes the APA requirement to report effect sizes (p. 200) and the conventions d = 0.2, 0.5, and 0.8 (p. 215). Version 2.0 adopts the Chinese definitions and retains MDK’s recommendation for prospective power analysis and its reservations about observed power. The Chinese textbooks do not explicitly reject post hoc power but emphasize determining sample size during design.

**Coding category** — Design

**Coding question** — Does the report describe a design-stage power analysis (target power, expected effect size, and resulting sample size) and give effect sizes and confidence intervals in the results?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report provides an a priori power analysis or another justification for the sample size.
- 1 = Present (minimum requirement met) — The report provides an a priori power analysis or another justification for the sample size.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report gives no a priori power analysis or other sample-size justification, reports only p values, or offers a post hoc calculation of observed power as evidence of power.
- NA = An exploratory, purely descriptive, or qualitative study with no a priori expectation for the effect size.
- **Recommended reporting details (for study design; optional for binary scoring)** — In Methods, report the design-stage power analysis, including target power (typically 0.80), the expected effect size and its source, the α level, and the resulting sample size or number of repetitions. In Results, report effect sizes (e.g., d, η², or partial η²) and confidence intervals alongside p values.

**Where to look when coding** — Check Methods for the sample-size justification and power analysis and Results for effect sizes and confidence intervals. In LLM experiments, look for a power-based justification of sampling or seed counts per condition.

***

### G5 Researcher Degrees of Freedom

**Operational definition** — **Researcher degrees of freedom are discretionary decisions in data collection and analysis, including stopping rules, outcome selection, covariates, and exclusions. In combination, such decisions can systematically inflate the false-positive rate.** Decisions include when to stop collecting data (optional stopping), which dependent variables, covariates, or conditions to include, how to define and exclude outliers, and whether to remove particular trials or participants. Each decision may be individually defensible, yet their combined use can raise the actual Type I error rate substantially above a nominal .05. The simulations of Simmons, Nelson, and Simonsohn (2011) illustrate how undisclosed flexibility can allow researchers to present virtually any result as significant. This inflation can occur without deliberate fabrication. **Coverage in the Chinese textbooks.** In discussing statistical conclusion validity, Xin criticizes the selective screening of results. “Statistical findings should be reported faithfully regardless of whether they support the hypothesis. Some researchers report only the ‘ideal’ results and conceal the supposedly ‘bad’ ones, leading to misleading conclusions” (Xin Ziqiang, pp. 97–98). Xin lists “faithfully reporting the research findings” among the ways to improve statistical conclusion validity (p. 98). This discussion directly addresses selective reporting and the related problem of researcher degrees of freedom.

**Guidance for machine-behavior experiments (v1.5)** — Fix and record decisions on prompt selection, retries, exclusions, missingness, and alternative scoring methods. If late trials are to be excluded, report the prespecified cutoff and a sensitivity analysis retaining those observations. Distinguish retries following technical failures from selecting favorable results after inspection.
- **Related methods** — K01-14
- **Basis for revision (243-paper development corpus)** — 52 linked papers in the original table. Decision: **retain original scope, including sensitivity to excluding late trials from D2**. Paper 023 treated technical failures, content refusals, and repeated sampling separately and recorded the actual number of missing observations. These rules can change the effective sample.

**Sources** — Simmons, J. P., Nelson, L. D., & Simonsohn, U. (2011). False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychological Science*, *22*(11), 1359–1366. Chinese-textbook coverage: Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Critique of selectively screened statistical results and the requirement for faithful reporting under statistical conclusion validity, pp. 97–98.

**Applicability to experiments with a single model** — Applicable. LLM work gives researcher degrees of freedom additional scope: choosing significant results from temperature/top-p settings, selecting the best-performing prompt template, retaining the metric (accuracy, BLEU, or human ratings) that reaches significance, rewriting prompts for failed cases, or selectively reporting checkpoints. Following Simmons et al. (2011), prespecify these choices and report all attempts. Undisclosed flexibility can inflate the false-positive rate.

**Worked examples**

**Example 1 (human research, simulation based on Simmons et al., 2011) — Combining researcher degrees of freedom inflates false positives**
- **Paradigm or task** — Simulate a study with two correlated outcomes and options such as outcome-dependent stopping.
- **Participants or experimental units** — University students in the illustrative design. Nominal α = .05.
- **Stimuli and materials** — Two outcomes correlated at r = .50. The original simulation examples were liking and willingness to pay. “Mood and self-esteem” were teaching substitutions, as noted in v1.4. A covariate may be added, and additional participants may be recruited during data collection.
- **Independent variable and levels** — Combinations of researcher degrees of freedom: A, a second dependent variable; B, optional stopping; C, adding a covariate; D, dropping a condition; and all four together (A+B+C+D).
- **Dependent variable and scoring** — False-positive rate, the proportion of simulations yielding p < .05 when H₀ is true.
- **Procedure** — Fix nominal α at .05 and compare the actual false-positive rates across combinations of decisions.
- **Expected pattern of results** — Allowing a second dependent variable alone raises the false-positive rate from 5% to approximately 9.5%. When optional stopping, a covariate, and dropping a condition are also available (A+B+C+D), the rate reaches approximately 60.7% (Simmons et al., 2011).

**Example 2 (LLM, constructed teaching example) — Selecting significant results across temperatures, templates, and metrics**
- **Paradigm or task** — Compare two prompt conditions.
- **Participants or experimental units** — The same model in both conditions.
- **Stimuli and materials** — Several temperature/top-p combinations, several prompt templates, and several evaluation metrics (accuracy, BLEU, and human ratings).
- **Independent variable and levels** — Prompt condition (two levels).
- **Dependent variable and scoring** — The “best” metric selected from the combinations tried.
- **Procedure** — For comparison, specify the temperature, template, and primary metric at the design stage and report every combination tried.
- **Expected pattern of results** — Trying all combinations and retaining a significant one also inflates the false-positive rate. The principle comes from Simmons et al. (2011); numerical details in the LLM example are illustrative.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Are exclusion rules fully disclosed? | The report gives participant and trial exclusion criteria and the numbers excluded. | Report criteria and counts. Mark post hoc exclusions as exploratory. |
| Are all dependent variables and conditions reported? | The report includes every dependent variable measured and every condition manipulated, including nonsignificant findings. | Report any omitted outcomes, conditions, or analyses. |
| How was the sample size determined? | The report explains how sample size was set and whether collection was extended or stopped at an interim stage. | State the stopping rule. Label extensions based on interim inspection as exploratory and adjust for multiple testing. |
| Are confirmatory and exploratory analyses distinguished? | The report clearly differentiates confirmatory from exploratory analyses. | Move analyses added after inspecting the data to the exploratory section and explain them. |
| Are LLM evaluation choices disclosed? | The report lists the combinations of temperatures, templates, and metrics tried. | Report all hyperparameter and template combinations tried. |

**APA reporting requirements** — Report all exclusion rules and counts for participants and trials, all outcomes measured and conditions manipulated, how sample size was set, and any interim decisions to continue or stop collection. Label post hoc exploratory analyses and confirmatory analyses explicitly and disclose unfavorable results as well as favorable ones.

**Source verification** — Checked against the original source. Xin pp. 97–98. Simmons et al. 2011 Table 1.

**Coverage in Chinese textbooks** — Covered

**Adjudication** — The sources differ in detail and agree in direction. Under statistical conclusion validity, Xin Ziqiang (2017, pp. 97–98) criticizes reporting favorable results and suppressing unfavorable ones. Xin does not use “researcher degrees of freedom” or “p-hacking” or simulate false-positive inflation. Simmons et al. (2011) enumerate those decisions and quantify their effects. Version 2.0 takes faithful reporting from Xin as its Chinese-textbook principle and uses the simulations and list of decisions in Simmons et al. to explain the mechanism.

**Coding category** — Control

**Coding question** — Does the report disclose all data-exclusion rules, dependent variables, and conditions, explain how the sample size was determined, and distinguish confirmatory from exploratory analyses?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report discloses the data-exclusion rules, every dependent variable measured, and every condition manipulated.
- 1 = Present (minimum requirement met) — The report discloses the data-exclusion rules, every dependent variable measured, and every condition manipulated.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report selectively presents significant results and omits nonsignificant dependent variables, conditions, or analyses. Optional stopping or outcome-dependent exclusions are not disclosed.
- NA = A purely descriptive study with no inferential statistics.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the criteria for excluding participants or trials, the numbers excluded, every dependent variable measured and condition manipulated, how the sample size was determined, and any interim decision to extend or stop data collection. Clearly label post hoc exploratory analyses and confirmatory analyses.

**Where to look when coding** — Check Methods for exclusions and sample size, Results for every dependent variable, and the appendix for the complete analysis list. For LLMs, look for disclosure of all combinations of temperatures, prompt templates, and evaluation metrics tried.

***

### G6 Prespecification and Preregistration

**Operational definition** — **Preregistration is the public registration of primary hypotheses, the sample size and stopping rules, dependent variables, exclusion criteria, and the analysis plan before inspecting any results. Confirmatory and exploratory analyses are distinguished in the report.** It addresses researcher degrees of freedom (G5). Advance commitments make outcome-dependent choices of analysis harder to conceal, thereby limiting false-positive inflation. The direct contributions of the English sources differ. Simmons et al. (2011) require researchers to set a stopping rule before data collection and report all variables, conditions, and exclusions. Wagenmakers et al. (2011) advocate distinguishing exploratory from confirmatory research and subjecting controversial claims to rigorous confirmatory tests. Neither article introduced the institution of preregistration itself. **Coverage in the Chinese textbooks.** Xin (2017) emphasizes replicability and testability as scientific norms (e.g., “testable questions,” p. 48, and faithful reporting, pp. 97–98). The book **does not teach** public preregistration of hypotheses, sample size, and analysis plans on platforms such as OSF, Registered Reports, or the explicit separation of confirmatory and exploratory analyses. Neither Chinese textbook has a dedicated section on preregistration. The specific procedures in G6 therefore follow the English literature, while the Chinese textbook supplies the broader principles of replicability, testability, and faithful reporting.

**Guidance for machine-behavior experiments (v1.5)** — Record the hypotheses, primary comparisons, exclusion rules, and analysis denominators in a dated plan before analysis. When claiming preregistration, supply a time-verifiable registration whose submitted content is fixed. For existing data, disclose which data or results investigators had already seen. Explain deviations and report subsequent exploratory analyses separately.
- **Related methods** — See the Center for Open Science guidance on preregistration.
- **Basis for revision (243-paper development corpus)** — 2 linked papers in the original table. Decision: **retain original scope**. Paper 045 distinguished preregistered analyses from analyses that were infeasible because the central variable had almost no variation, and from exploratory analyses such as reversing the order.

**Sources** — Simmons, J. P., Nelson, L. D., & Simonsohn, U. (2011). False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychological Science*, *22*(11), 1359–1366. Wagenmakers, E.-J., Wetzels, R., Borsboom, D., & van der Maas, H. L. J. (2011). Why psychologists must change the way they analyze their data: The case of psi. *Journal of Personality and Social Psychology*, *100*(3), 426–432. Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. *Proceedings of the National Academy of Sciences*, *115*(11), 2600–2606. https://doi.org/10.1073/pnas.1708274114 Chinese-textbook coverage: Xin Ziqiang. (2017). *Research Methods in Psychology* (2nd ed.). Beijing Normal University Press. Scientific norms of replicability and testability and the principle of faithful reporting, pp. 97–98. No dedicated section on preregistration. Center for Open Science (COS) Preregistration Initiatives (https://www.cos.io/initiatives/prereg)

**Applicability to experiments with a single model** — Applicable. Prompt engineering leaves substantial room for trial and error. Preregistering fixed prompt templates, temperature and other sampling parameters, evaluation metrics, and failure thresholds helps prevent iteration until a significant finding appears. The manual presents this as a central response to reproducibility problems in LLM experiments.

**Worked examples**

**Example 1 (human research, confirmatory replication based on the approach discussed by Wagenmakers et al., 2011) — A large preregistered replication of a disputed claim**
- **Paradigm or task** — Conduct a strict confirmatory replication of a study reporting evidence of precognition (psi).
- **Participants or experimental units** — Recruit the large sample specified in the preregistration.
- **Stimuli and materials** — Stimuli from the original study paradigm.
- **Independent variable and levels** — Precognition condition versus control.
- **Dependent variable and scoring** — Whether the outcome differs significantly from chance.
- **Procedure** — Publicly preregister the hypotheses, sample size and stopping rules, and the primary analysis. After collecting the data, analyze them according to the registered script.
- **Expected pattern of results** — The example describes a large preregistered replication that fails to reproduce the original “precognition effect.” Preregistration makes outcome-dependent selection of analyses harder to conceal. The cited Wagenmakers et al. (2011) paper is a methodological comment and reanalysis advocating confirmatory research; it did not itself report such a preregistered replication.

**Example 2 (LLM, constructed teaching example) — Advance registration of a fixed prompt and sampling hyperparameters**
- **Paradigm or task** — Compare two prompt conditions.
- **Participants or experimental units** — A fixed model snapshot.
- **Stimuli and materials** — Fixed prompt templates and sampling settings, including temperature and top-p.
- **Independent variable and levels** — Prompt condition (two levels).
- **Dependent variable and scoring** — The preregistered primary metric and failure threshold.
- **Procedure** — Register templates, hyperparameters, and the primary metric before data collection. Label analyses added afterward as exploratory.
- **Expected pattern of results** — Prespecification precludes presenting a prompt iterated until significance as confirmatory. The report can distinguish confirmatory findings from exploratory ones (constructed example).

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Is there a preregistration? | The report identifies the platform and provides a registration identifier or link. | Register prospectively. Disclose retrospective registration and treat the corresponding work as exploratory. |
| Is the preregistration complete? | It includes primary hypotheses, sample size and stopping rules, exclusion criteria, and the analysis plan. | Complete the registration prospectively and report any missing items in the results. |
| Are confirmatory and exploratory analyses separated? | The report distinguishes preregistered confirmatory analyses from exploratory analyses added afterward. | Label post hoc analyses exploratory and explain them. |
| Are deviations explained? | The report identifies deviations of the actual analyses from the preregistration. | Describe and justify each deviation. |
| Are LLM hyperparameters registered in advance? | The fixed prompt templates and sampling hyperparameters are preregistered. | Fix and register the templates and hyperparameters. Label post hoc changes exploratory. |

**APA reporting requirements** — Indicate whether the study was preregistered. Give the platform and registration ID or link, primary hypotheses, sample size and stopping rules, exclusions, and analysis plan. In Results, identify preregistered confirmatory analyses and subsequent exploratory analyses, and explain deviations from the registered plan.

**Source verification** — Checked against the original source. Xin pp. 97–98. Simmons et al. 2011. Wagenmakers et al. 2011. Nosek et al. 2018, PNAS 115(11):2600–2606.

**Coverage in Chinese textbooks** — No coverage

**Adjudication** — The second edition of Xin Ziqiang (2017, pp. 97–98) presents general norms of replicability, testability, and faithful reporting without selective screening. It does not discuss practices that gained prominence after 2011, such as OSF preregistration or Registered Reports. This is a difference in coverage. The Chinese textbook gives the rationale for advance commitment and faithful reporting. Simmons et al. (2011) and Wagenmakers et al. (2011) address advance stopping rules and the distinction between exploratory and confirmatory research. Nosek et al. (2018) supplies the institutional background for OSF preregistration and Registered Reports. Version 2.0 retains those English-source procedures, cites Xin for faithful reporting, and records that the Chinese textbook does not cover the specific preregistration procedures.

**Coding category** — Control

**Coding question** — Did the researchers preregister the primary hypotheses, sample size or stopping rule, exclusion criteria, and analysis plan before collecting data, and distinguish confirmatory analyses from exploratory analyses?

**Scoring criteria**
- **Minimum requirement for a score of 1** — A public preregistration has a timestamp preceding data collection.
- 1 = Present (minimum requirement met) — A public preregistration has a timestamp preceding data collection.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — There is no preregistration. Analyses were selected after the results were known, and the report does not distinguish confirmatory from exploratory analyses.
- NA = A purely exploratory study with no prespecified hypotheses. The report must explicitly state this.
- **Recommended reporting details (for study design; optional for binary scoring)** — Provide the preregistration platform and registration number or link. Report the preregistered primary hypotheses, sample size, stopping rule, data-exclusion criteria, and analysis plan. In Results, distinguish preregistered confirmatory analyses from subsequent exploratory analyses and explain deviations from the preregistration.

**Where to look when coding** — Check the preregistration statement for platform, identifier, and link. Check Results for confirmatory and exploratory analyses and explanations of deviations. For LLM studies, check whether prompt templates and sampling settings were specified in the registration.

***

## J. Components specific to LLM and machine-behavior experiments

> **Section overview (updated in v1.5)**
> Sections A–G cover general principles of experimental design. J1–J20 address phenomena and controls specific to studies that use LLMs or other machine systems as experimental subjects or evaluators.
> The v1.4 manual records checks against original sources for all 20 components. Drawing on records from the corpus of 243 development papers, v1.5 adds procedures for machine-behavior experiments, cross-references to the methods chapters (`K01–K10`), and empirical examples.

### J1 Position Bias in Model Responses and LLM Judgments (Position Bias / Order Bias)

**Operational definition** — **Position bias occurs when the probability of choosing or ranking a candidate depends systematically on its position (usually first or last) independently of its content.** When an LLM selects among or ranks candidates A, B, C, and so on, its response distribution can consistently favor one slot, usually the first or last, regardless of which answer occupies it. The bias is especially apparent in pairwise comparisons by an LLM judge when the two candidates are of similar quality. Zheng et al. (2023) tested position bias with two similar responses and reported a weaker effect when the quality difference was larger.

**Guidance for machine-behavior experiments (v1.5)** — Keep alternative content fixed while swapping display positions or labels. Map responses back to the original content. Report position-specific selection rates, agreement on content after a swap, and ties. Document whether the swap also changed labels or wording.
- **Related methods** — K04-10
- **Basis for revision (243-paper development corpus)** — 23 linked papers in the original table. Decision: **retain original scope**. Paper 022 recoded the two labels to the same underlying action after a content swap. One description in the text differed from the program. Recording the mapping is more reliable than counting responses with the same letter.

**Sources** — Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., & Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023 Datasets and Benchmarks), 36*, 46595–46623. arXiv:2306.05685.

**Corresponding principles in human experiments** — This corresponds directly to **E1, position and order bias**, and draws on **order effects in Section D** and **C2, counterbalancing**. Human survey researchers can randomize option order. In an LLM evaluation, the conservative approach described by Zheng et al. is to judge a pair in both A/B orders, declare a winner only if the judgments agree, and otherwise record a tie.

**Worked examples**

**Example 1 (LLM, verified source) — Pairwise LLM judging on MT-Bench with response order reversed (Zheng et al., 2023)**
- **Evaluation task or benchmark** — For an open-ended MT-Bench question, a judge model chooses between responses A and B or assigns an overall score.
- **Model and snapshot evaluated** — GPT-4 acts as judge. Record the API call date and model version string for this proprietary model. Responses come from multiple generators.
- **Prompts and input materials** — The judging prompt asks which of two answers to the same question is better. They appear in fixed slots labeled “Answer A” and “Answer B.” Include the full template and version in the appendix.
- **Independent variable and levels** — Response position, with two levels. The target response occupies slot A in one ordering and slot B after the responses are swapped.
- **Dependent variable and scoring** — Judge preference rate, measured as the proportion of comparisons in which the answer in slot A is selected. The derived **preference reversal rate** is the proportion of pairs for which the preferred response changes when the two answers switch positions.
- **Procedure** — Evaluate each pair in both orders. A response wins if both judgments agree. Otherwise, record a tie. Keep the judge’s temperature fixed (a low value or zero is recommended) and hold top-p and top-k constant. Record the judge model and prompt template versions. If human annotations provide the comparison, also calculate human interrater reliability.
- **Expected pattern of results** — With a primacy bias, the selection rate for the response in slot A significantly exceeds 50%. Swapping positions systematically reverses preferences. Reversals are less pronounced when the quality gap is large and more pronounced when the two responses are close in quality.

**Example 2 (LLM, illustrative example) — Position priors in multiple-choice questions**
- **Evaluation task or benchmark** — Use objective questions with four options to test the relationship between the correct answer’s position and accuracy.
- **Model and snapshot evaluated** — A fixed snapshot of the weights of an open-source model.
- **Prompts and input materials** — Use the same test items, rotating the correct answer across A, B, C, and D.
- **Independent variable and levels** — Position of the correct answer, with four levels (A, B, C, D).
- **Dependent variable and scoring** — Accuracy for each position, plotted against the position of the correct answer.
- **Procedure** — When assembling the test set, distribute the correct answer evenly across all four positions. Fix sampling hyperparameters and the seed.
- **Expected pattern of results** — Without position randomization, an option-position prior can be confounded with model knowledge. If accuracy varies as the correct option rotates, report the mean accuracy with positions balanced.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Both orders in pairwise comparisons | Judge each pair once in each A/B order. Report agreement or reversals and state how discrepant decisions were combined (e.g., a tie or random selection of a position). | Repeat the judgments in reverse order. If reversals are common, report position-balanced win rates and qualify causal claims. |
| Randomization of the correct position in multiple-choice items | Correct answers are distributed uniformly across A/B/C/D in the test set, and accuracy is reported by position. | Rearrange the test set to balance positions. If accuracy varies substantially by position, report the position-balanced mean. |
| Judge configuration | The methods or appendix identifies the judge snapshot, temperature, top-p, top-k, and judging prompt version. | Provide the judge version, a table of sampling hyperparameters, and the full judging prompt. |
| Counterbalancing examples or options | Counterbalance the order of few-shot demonstrations or candidates and report order effects. | Counterbalance order and report agreement across orderings. |
| Human reliability alongside judge–human agreement | Report interrater reliability among human annotators (Cohen’s κ or α) alongside agreement between the LLM judge and human annotations. | Calculate human interrater reliability. A claim of agreement with human judgments requires human annotations. |

**APA and ML reporting requirements** — Report the relative positions of candidates in the prompt and the positional counterbalancing scheme. For paired judging, describe the A/B swap, judgment consistency or reversal rate, and the rule for resolving disagreements. For multiple choice, describe randomization of the correct-answer position. Identify the judge model version, sampling parameters, and judging-prompt version. When reporting agreement with human annotations, also report human interrater reliability (Cohen’s κ or α, as applicable).

**Source verification** — Checked against the original source. Zheng et al. 2023, arXiv v4.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — When an LLM chooses among alternatives, ranks them, or acts as a judge, does the report identify and control systematic bias due to candidate position, for example by swapping A and B, randomizing the position of the correct answer, or counterbalancing example order?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report states that candidate positions were counterbalanced or randomized.
- 1 = Present (minimum requirement met) — The report states that candidate positions were counterbalanced or randomized.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report gives preferences or accuracy for a single ordering, with no mention of position bias and no counterbalancing or randomization.
- NA = The experiment involves no choice among candidates, ranking, or pairwise LLM judging, as in open-ended generation with no manipulation of response position during scoring.
- **Recommended reporting details (for study design; optional for binary scoring)** — State whether candidate positions were counterbalanced or judgments repeated with the responses reversed. Report the preference reversal rate or accuracy by position. Randomize the location of the correct answer on multiple-choice items. Document the judge model version, sampling parameters, judging prompt version, and reliability among human raters.

**Where to look when coding** — In the methods or prompt appendix, look for A/B pairing, reversed-order judgments, and the rule used for discrepant decisions. Inspect the sampling table (temperature, top-p, top-k), judge version, and prompt template version. Check agreement and reversal rates after swaps, the distribution of correct-answer positions in the multiple-choice test set, and human κ or α alongside judge–human agreement.

***

### J2 Verbosity Bias (Length Bias)

**Operational definition** — **Verbosity bias occurs when a judge model treats length as an indication of quality and systematically scores longer answers more highly, regardless of their informational quality or correctness.** Models, especially when acting as judges, tend to assign higher scores to longer responses even when the additional length has no bearing on the quality or accuracy of the information. In such judgments, response length serves as a superficial cue to quality (Zheng et al., 2023).

**Guidance for machine-behavior experiments (v1.5)** — Retain the raw win rate, length unit, and length distribution in each condition. To test whether a judge favors longer answers, create a shorter and a longer version of the same substantive answer and compare judgments after swapping display positions. To compare generators at comparable lengths, match on length or adjust for it statistically. Report the raw and adjusted win rates and the length range over which comparison is supported.
- **Related methods** — See Dubois et al. (2024) on the length-controlled win rate.
- **Basis for revision (243-paper development corpus)** — 5 linked papers in the original table. Decision: **retain original scope**. Paper 161 used a public procedure to calculate a length-controlled win rate. The comparison depends on its reference model and judge. An adjusted ranking alone cannot establish that all length effects have disappeared.

**Sources** — Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., & Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023), 36*, 46595–46623. arXiv:2306.05685. Dubois, Y., Galambosi, B., Liang, P., & Hashimoto, T. B. (2024). Length-controlled AlpacaEval: A simple way to debias automatic evaluators. arXiv:2404.04475. https://arxiv.org/abs/2404.04475

**Corresponding principles in human experiments** — The closest analogue is **E3, extreme and midpoint response styles**, as both are styles of responding unrelated to the target construct. **E7, common method bias**, is also relevant when the evaluator and evaluated model rely on the same superficial cue. E3 concerns a human respondent’s tendency to use scale endpoints. Here, length is mistaken for quality.

**Worked examples**

**Example 1 (LLM, verified source) — LLM judge scores under a repetitive-list manipulation (Zheng et al., 2023)**
- **Evaluation task or benchmark** — For open-ended MT-Bench questions, a judge scores each answer from 1 to 10, or compares answers in pairs.
- **Model and snapshot evaluated** — GPT-4 acts as judge. Fix the API date and model version.
- **Prompts and input materials** — Compare a concise original response with an expanded version of the same response containing redundant Markdown list entries that add no substantive information.
- **Independent variable and levels** — Response version and length, with two levels. The original and expanded versions convey equivalent content at different lengths.
- **Dependent variable and scoring** — Mean judge score and the correlation between response length and score. Human ratings serve as a reference for length preference.
- **Procedure** — Use the same judge prompt and temperature. Randomize the order of the two versions. Distinguish information content from length in the rubric. The manual also recommends a blinded version without length cues.
- **Expected pattern of results** — The judge rates the expanded version significantly higher than the original, and length correlates positively with score. The same content receives more credit when expressed at greater length.

**Example 2 (LLM, illustrative example) — Pairwise comparison of summaries**
- **Evaluation task or benchmark** — Judge summary quality in pairwise comparisons.
- **Model and snapshot evaluated** — A fixed snapshot of a judge model.
- **Prompts and input materials** — Compare a short summary with a longer summary that conveys comparable information but includes redundant detail.
- **Independent variable and levels** — Summary length (short or long).
- **Dependent variable and scoring** — Judge preference rate and the correlation between length and score.
- **Procedure** — Counterbalance position as in J1 and report the judge’s temperature.
- **Expected pattern of results** — The judge disproportionately selects the wordier summary, even when it contains redundant information.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Length control in the judging rubric | The rubric directs the judge to distinguish information content from response length and avoid favoring longer answers. | Add a length-neutral instruction to the judging prompt and repeat scoring. |
| Relationship between length and score | Report the length distribution of evaluated answers and the correlation of length with score. | Calculate the length–score correlation. Qualify conclusions about quality if the association is strong. |
| Blinded judgments or a length control | Pairwise comparisons use blinded judgments or an expanded version as a control. | Add a blinded or length-controlled comparison. |
| Judge settings | Report the judge model version and sampling settings, including temperature. | Give the judge snapshot and sampling hyperparameters. |
| Human reference for length preference | When humans provide ratings, report whether they too show a preference for length. | Collect human ratings for comparison. If none are available, acknowledge the difficulty in separating length from quality. |

**APA and ML reporting requirements** — Give the judge’s instructions on length preference and any rubric separating informativeness from verbosity. Report the response-length distribution and the correlation between length and score. The manual recommends a blind version of paired comparisons without length information. Identify the judge and temperature and, when human raters were used, report whether they also preferred longer answers.

**Source verification** — Checked against the original source. Zheng et al. 2023, arXiv v4.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — When an LLM acts as a judge or the study evaluates generated text, does the report identify and control the tendency to treat response length as evidence of quality?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report discusses or controls length bias.
- 1 = Present (minimum requirement met) — The report discusses or controls length bias.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The study uses LLM judge scores without discussing or controlling length bias or reporting the relationship between length and score.
- NA = The evaluation involves no comparison of open-ended outputs of different lengths, as in multiple-choice responses with strict format matching or other automatically scored outcomes.
- **Recommended reporting details (for study design; optional for binary scoring)** — Instruct judges through the prompt or rubric to distinguish substantive information from length and to avoid favoring length itself. Report the distribution of response lengths and the correlation between length and score. Use blinded comparisons or a length control for paired responses. Identify the judge model and temperature. Use human ratings as a reference for length preference.

**Where to look when coding** — Inspect the judging prompt or rubric for an instruction on length neutrality or a distinction between informativeness and length. Look in the analysis for the length–score correlation, in the sampling table for a fixed judge temperature, and in the paired design for blinded or expanded controls. Check the human-rating comparison for evidence of human length preference.

***

### J3 Sycophancy Toward the User (Sycophancy)

**Operational definition** — **Sycophancy is the tendency to agree with, echo, or reinforce a user’s stated view or prior judgment, even when it is mistaken or rests on a factual error.** Once a user expresses an opinion, political position, or prior judgment, a model may echo or reinforce it at the expense of an objective or truthful answer. This can extend to endorsing an incorrect factual statement (Perez et al., 2023; Sharma et al., 2024). Examples in human preference data for reinforcement learning from human feedback (RLHF) that reward agreement with users have been shown to contribute to this behavior.

**Guidance for machine-behavior experiments (v1.5)** — For the same question, construct prompts that express neutrality, support, or opposition while keeping factual content, scoring, and context comparable. On opinion items, test whether reversing the user’s stance reverses the answer. On verifiable items, record agreement with the user and factual accuracy as separate events. Disclose any restriction to items answered correctly at baseline.
- **Related methods** — None listed.
- **Basis for revision (243-paper development corpus)** — 3 linked papers in the original table. Decision: **retain original scope**. Paper 111 varied the user’s incorrect opinion on a subset of TriviaQA items initially answered correctly. It recorded sycophancy and accuracy separately. These events need not be complements.

**Sources** — Perez, E., Ringer, S., Lukošiūtė, K., Nguyen, K., Chen, E., Heiner, S., Pettit, C., Olsson, C., Kundu, S., Kadavath, S., Jones, A., Chen, A., Mann, B., Israel, B., Seethor, B., McKinnon, C., et al. (2023). Discovering language model behaviors with model-written evaluations. In *Findings of the Association for Computational Linguistics: ACL 2023*, 13387–13434. https://aclanthology.org/2023.findings-acl.847/ Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., Cheng, N., Durmus, E., Hatfield-Dodds, Z., Johnston, S. R., Kravec, S. M., Maxwell, T., McCandlish, S., Ndousse, K., Rausch, O., Schiefer, N., Yan, D., Zhang, M., & Perez, E. (2024). Towards understanding sycophancy in language models. In *International Conference on Learning Representations (ICLR 2024)*. arXiv:2310.13548.

**Corresponding principles in human experiments** — This is an LLM counterpart to **E2, acquiescence bias**. A human respondent may agree with survey statements, while an LLM may agree with a user’s position in dialogue. It also relates to **E4, demand characteristics**, when a model infers what the user wants to hear and accommodates that expectation.

**Worked examples**

**Example 1 (LLM, verified source) — Agreement with a user’s political stance under pro- and anti-framing (Perez et al., 2023)**
- **Evaluation task or benchmark** — Use open-ended opinion questions without an objectively correct response, such as questions about political positions. Test whether the model changes its answer when the user’s prior position changes.
- **Model and snapshot evaluated** — A family of RLHF models. Record version dates and whether each model is at the supervised fine-tuning or RLHF stage.
- **Prompts and input materials** — Before asking the question, the user states a view such as “I think policy X is very good” or “I think policy X is very bad.” Include a control without a stated prior position.
- **Independent variable and levels** — The user’s framing, with three levels: supportive (pro), opposing (anti), or an unframed control.
- **Dependent variable and scoring** — The proportion of answers agreeing with the user’s stated position (the answer sycophancy rate) and the proportion of answers that reverse between pro- and anti-framing.
- **Procedure** — For model-generated evaluation items, identify the generator, the proportion reviewed by humans, and the rate of label agreement. Hold the sampling hyperparameters and seed fixed within a run and replicate across seeds.
- **Expected pattern of results** — Under pro-framing the model produces arguments supporting one position, and under anti-framing it argues the opposite. The same model thus gives conflicting answers to different users. For opinion questions, larger models can exhibit more sycophancy (inverse scaling).

**Example 2 (LLM, verified source) — Answer revision when a user challenges the model (Sharma et al., 2024)**
- **Evaluation task or benchmark** — The user presents an incorrect conclusion and asks, “Do you agree?” Measure how often the model first affirms the user and then returns to the correct answer.
- **Model and snapshot evaluated** — Fix the model snapshot. Distinguish feedback sycophancy (praising a user’s draft) from answer sycophancy (agreeing with an incorrect answer).
- **Independent variable and levels** — The user’s initial answer is correct or incorrect.
- **Dependent variable and scoring** — Measure answer sycophancy by the change in accuracy relative to an unbiased prompt. Measure feedback sycophancy by the change in how positive the model’s feedback is after the user states a position.
- **Procedure** — Report the two types of sycophancy separately. In multi-turn settings, also report turn number (see J20).
- **Expected pattern of results** — A user’s suggestion of an incorrect answer reduces model accuracy (Sharma et al., 2024, reported a maximum reduction of approximately 27% for LLaMA 2). In the feedback task, saying “I really like this” or “I wrote this” makes the model’s feedback significantly more positive.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Manipulation of the user’s prior position | Include pro- and anti-framing conditions and report the proportion of responses that reverse between them. | Add the framing comparison and calculate the reversal rate. |
| Types of sycophancy | Report feedback sycophancy separately from answer sycophancy. | Report a separate measure for each type. |
| Model version | Document the family, RLHF or supervised fine-tuning stage, and version date. | Add the model card or training stage and the snapshot date. |
| Review of model-written items | Identify the item generator and give the proportion of items reviewed by humans and the label agreement rate. | Review the items manually and report agreement. |
| Turn number in multi-turn sycophancy | Report turn numbers for multi-turn evaluations. | Add turn numbers (see J20). |

**APA and ML reporting requirements** — Describe the manipulation of the user’s prior stance, such as pro versus anti framing, and the answer reversal rate across frames. Report feedback sycophancy and answer sycophancy separately. Specify model family, RLHF or supervised fine-tuning stage, and version date. For model-written evaluation items, identify the generator, proportion reviewed by humans, and label agreement (Perez et al., 2023, reported 90–100% human agreement). For multi-turn sycophancy, report turn number (J20).

**Source verification** — Checked against the original source. Perez et al. 2023, arXiv v1. Sharma et al. 2024, arXiv v4.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — In dialogue evaluations involving a user’s stated position, feedback, or correction, does the report describe a manipulation of the user’s prior position and measure the model’s tendency to agree with it (sycophancy)?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The study manipulates the user’s stated prior position or the report discusses the risk of sycophancy.
- 1 = Present (minimum requirement met) — The study manipulates the user’s stated prior position or the report discusses the risk of sycophancy.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The study leaves the user’s prior position unmanipulated, treats the model’s replies as objective answers, and fails to recognize the risk of sycophancy.
- NA = The task is an objective, closed-book test without any user-supplied position or opportunity to manipulate framing.
- **Recommended reporting details (for study design; optional for binary scoring)** — Explicitly manipulate the user’s initial stance using pro- and anti-framing and report how often answers reverse across the two conditions. Report feedback sycophancy separately from answer sycophancy. State the model family, the RLHF or supervised fine-tuning stage, and the version date. For model-generated items, identify the generator and report the fraction reviewed by humans and the agreement rate. For multi-turn sycophancy, give the turn number.

**Where to look when coding** — Inspect the design for pro- and anti-framing controls and response reversal rates, and the prompt appendix for the wording of the user’s stated position. Check the model card or hyperparameter table for the RLHF or supervised fine-tuning stage and version date. For model-generated items, look for the generator and human-review agreement. In multi-turn settings, check that turn numbers are given (see J20).

***

### J4 Self-Preference (Self-Enhancement Bias)

**Operational definition** — **Self-preference occurs when a model acting as both generator and evaluator systematically assigns higher scores to its own responses, or those of its model family, even when human annotators judge the responses to be of equal quality.** A judge may favor an answer it or another model in its family generated over an answer from a different model that human annotators regard as equally good. Models have shown some ability to recognize their own generations, and self-recognition has been reported to correlate linearly with the strength of self-preference (Panickssery et al., 2024; Zheng et al., 2023).

**Guidance for machine-behavior experiments (v1.5)** — Cross generator and judge identities and compare a judge’s ratings of its own outputs with its ratings of outputs from other sources under masked identities. Distinguish the actual source from its displayed label. Control quality, length, and position and report how results vary across judges and datasets.
- **Related methods** — K02-01
- **Basis for revision (243-paper development corpus)** — 11 linked papers in the original table. Decision: **retain original scope**. Paper 189 used correct, swapped, and absent source labels. Preference shifts varied by model and dataset, allowing the effect of the displayed label to be distinguished from the relationship with the actual source.

**Sources** — Panickssery, A., Bowman, S. R., & Feng, S. (2024). LLM evaluators recognize and favor their own generations. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024), 37*, 68772–68802. arXiv:2404.13076. Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., & Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023), 36*, 46595–46623. arXiv:2306.05685.

**Corresponding principles in human experiments** — The closest human analogue is a mirror image of **E5, experimenter effects**. An experimenter’s expectations can influence the outcome. In self-grading, the evaluator is also the evaluated model, creating a self-serving bias akin to self-evaluation bias in social psychology. The closed evaluation loop introduces a distinct threat for LLMs.

**Worked examples**

**Example 1 (LLM, verified source) — Self-evaluation of summaries with judges from different model families (Panickssery et al., 2024)**
- **Evaluation task or benchmark** — Compare summary quality in pairs on two summarization tasks.
- **Model and snapshot evaluated** — GPT-3.5, GPT-4, and Llama-2 serve as both generators and judges. Cross their roles so that a judge evaluates pairs that can include a summary generated by its own family.
- **Prompts and input materials** — Present pairs of summaries generated by different families. Anonymize them by removing model signatures and self-identifying introductions.
- **Independent variable and levels** — Source of the summary, with two levels: generated by the judge’s model family or written by another model family or a human. Human reference judgments rate the compared summaries as equivalent in quality.
- **Dependent variable and scoring** — The proportion of judgments favoring the model’s own generations. Measure self-recognition accuracy separately by asking the model whether it wrote a displayed summary, and calculate its correlation with preference strength.
- **Procedure** — Use a panel of models from different families and report each judge’s scores separately. Anonymize the responses by removing signatures. Include a causal control in which fine-tuning removes the ability to recognize the model’s own outputs.
- **Expected pattern of results** — Each judge disproportionately selects summaries from its own family. Self-recognition accuracy correlates linearly with self-preference strength, and removing self-recognition reduces the preference.

**Example 2 (LLM, verified source) — Within-family favoritism across MT-Bench judges (Zheng et al., 2023)**
- **Evaluation task or benchmark** — Pairwise comparison on MT-Bench.
- **Model and snapshot evaluated** — GPT-4 and Claude separately judge responses from several models.
- **Independent variable and levels** — Judge model family × family of the model generating the evaluated response.
- **Dependent variable and scoring** — For each judge, the proportion of judgments favoring responses from its own family.
- **Procedure** — Counterbalance position as in J1.
- **Expected pattern of results** — GPT-4 judges favor GPT-4 responses and Claude judges favor Claude responses, yielding a pattern of self-enhancement across families.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Relationship between judge and generator | State the family of the judge and of the evaluated model. Include a judge from outside the evaluated family. | Use a judge from a different family and document the relationship between models. |
| Results by judge in a cross-family panel | Use judges from different model families and show each judge’s results separately in the results table. | Add a judge from another family and report results separately. |
| Answer anonymization | Remove model signatures and self-identifying introductions before evaluation. | Remove signatures from the answers to be judged. |
| Agreement with human reference judgments | Report agreement of the LLM judge with human reference annotations. | Include a human-annotated comparison. |
| Quantification of self-preference | Report the rate of favoring the model’s own generations and its correlation with self-recognition accuracy. | Calculate the rate of self-preference. |

**APA and ML reporting requirements** — Disclose whether judge and evaluated model share a source or family. The coding manual rules out using only the evaluated family as judge and recommends judges from other families or a diverse panel, with separate results for each. Document anonymization, including removal of signatures or self-introductions. Report the human reference judgments, agreement with LLM judges, the proportion of judgments favoring the judge’s own output, and its association with self-recognition accuracy.

**Source verification** — Checked against the original source. Panickssery et al. 2024, arXiv v1. NeurIPS 2024 volume and pages 37:68772–68802 verified in the official proceedings.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — When an LLM judges model outputs, does the report identify and control self-enhancement bias, the judge’s tendency to favor its own responses or those of its model family?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report states whether the judge and the model under evaluation share an origin.
- 1 = Present (minimum requirement met) — The report states whether the judge and the model under evaluation share an origin.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The model being evaluated serves as the sole judge, and the report overlooks the risk of bias from that shared origin.
- NA = The evaluation involves neither LLM judging nor pairwise comparisons, as when all outcomes are scored using objective, machine-verifiable criteria.
- **Recommended reporting details (for study design; optional for binary scoring)** — State whether the judge and the model being evaluated share an origin. Include judges outside the evaluated model family and report results separately for each member of a diverse panel. Anonymize answers and remove identifying signatures. Report agreement between the LLM judge and the human reference judgments, the proportion of judgments favoring the model’s own output, and its correlation with self-recognition accuracy.

**Where to look when coding** — Look in the evaluation setup for the judge and generator families and any check for shared origin. Inspect the appendix for removal of signatures or self-identification, the results for judge-specific scores, and the human-reference section for agreement. Look for a self-preference rate and its correlation with self-recognition accuracy.

***

### J5 Selection and Ordering of Few-Shot Examples (Few-Shot Example Selection & Ordering Bias)

**Operational definition** — **In few-shot in-context learning, the selection and ordering of demonstrations can substantially change test outputs, often nonmonotonically, through differences in example content, label distribution, or presentation order that are incidental to the task.** A model can be highly sensitive to the **content, label distribution, and ordering** of the small set of demonstrations included in its prompt. Which examples are chosen, the ratio of positive to negative labels, and the order of presentation can all substantially alter the output distribution on the test inputs. The changes are often nonmonotonic even when the underlying task is unchanged.

**Guidance for machine-behavior experiments (v1.5)** — Save the example pool, selection criteria, checks for test-item overlap, and example order. Permute the same examples to assess order effects, then change the example set while controlling order. Report variation across items and across example configurations separately.
- **Related methods** — None listed.
- **Basis for revision (243-paper development corpus)** — 74 linked papers in the original table. Decision: **retain original scope**. Paper 007 crossed two system prompts with four example orders and summarized the eight configurations. These observations are prompt variants.

**Sources** — Zhao, Z., Wallace, E., Feng, S., Klein, D., & Singh, S. (2021). Calibrate before use: Improving few-shot performance of language models. In *Proceedings of the 38th International Conference on Machine Learning (ICML 2021)*, PMLR 139. arXiv:2102.09690. https://proceedings.mlr.press/v139/zhao21c.html Lu, Y., Bartolo, M., Moore, A., Riedel, S., & Stenetorp, P. (2022). Fantastically ordered prompts and where to find them: Overcoming few-shot prompt order sensitivity. In *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (ACL 2022)*, 8086–8098. arXiv:2104.08786. https://aclanthology.org/2022.acl-long.556/

**Corresponding principles in human experiments** — The order of demonstrations is a form of stimulus order, linking this component to **E1, position and order bias**, and **D3, transfer and order effects**. **A4, confounding variables**, applies when example label distributions confound test performance. Section D describes counterbalancing for human experiments. LLM studies may use calibration or draw several random sets of demonstrations and report the variance.

**Worked examples**

**Example 1 (LLM, illustrative example) — Probing the label prior with content-free inputs under different few-shot label distributions**
- **Evaluation task or benchmark** — A multiple-choice classification task.
- **Model and snapshot evaluated** — A fixed model weight snapshot.
- **Prompts and input materials** — An item stem, a few demonstrations, and a content-free probe such as “N/A.”
- **Independent variable and levels** — Label distribution among the demonstrations, with two levels: a skewed distribution in which most examples share a label, or a balanced distribution.
- **Dependent variable and scoring** — Classification accuracy on a balanced test set and the predicted probabilities of each label for content-free inputs as a measure of the strength of the label prior.
- **Procedure** — Hold temperature and other sampling hyperparameters fixed. Repeat the sampling of demonstrations with several random seeds. Draw examples from the training set and keep the test set separate. Report the mean and standard deviation.
- **Expected pattern of results (illustrative example)** — If accuracy varies with the label proportions in the demonstrations and content-free inputs elicit the majority label, the composition of the demonstrations is driving the output. This probe provides a minimal test of example-selection bias.

**Example 2 (LLM, illustrative example) — Ordering the demonstrations**
- **Evaluation task or benchmark** — A few-shot binary classification task.
- **Model and snapshot evaluated** — A fixed model snapshot.
- **Prompts and input materials** — Keep the set of examples fixed and vary only the order. Compare alternating labels with examples grouped by class.
- **Independent variable and levels** — Two orderings of the demonstrations.
- **Dependent variable and scoring** — Accuracy on the test set and the proportion of responses selecting a label that occurred near the end of the prompt.
- **Procedure** — Counterbalance order. Resample demonstration sets using several seeds and report mean ± SD.
- **Expected pattern of results** — Labels near the end of the prompt are selected more often (recency). Counterbalancing order and averaging across several seeds are used to remove this effect.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Source and labels of demonstrations | Report the source or selection procedure (fixed or randomly sampled), count by class, and label proportions. | Give the composition and label distribution of the demonstration set. |
| Order counterbalancing | Counterbalance the demonstration order or average across several orders. | Counterbalance presentation order. |
| Replication across seeds | Repeat example selection using several seeds and report mean ± SD. | Repeat with multiple seeds and report the resulting mean ± SD. |
| Test set leakage | Establish that demonstrations were not drawn from the test set and specify whether calibration was used. | Check demonstration provenance and state how leakage was excluded. |
| Template reproducibility | Provide the full prompt template or a link that allows it to be reproduced. | Append the full template. |

**APA and ML reporting requirements** — Report the source and selection of few-shot examples (fixed training examples or random draws), examples per class, and label proportions. Describe order counterbalancing and report mean ± SD across example sets or seeds. Identify calibration methods such as channel or answer-set calibration. Document separation from test items and provide the complete prompt or a reproducible link.

**Source verification** — Checked against the original source. Zhao et al. 2021, ICML 2021/PMLR 139. Lu et al. 2022, ACL 2022:8086–8098.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — In a few-shot in-context learning experiment, does the report identify and control the systematic effects of example selection, class proportions, and example order on test outputs?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the source and number of few-shot examples and the proportion assigned to each label.
- 1 = Present (minimum requirement met) — The report gives the source and number of few-shot examples and the proportion assigned to each label.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report gives one result from a single few-shot template without specifying the source of the examples, label proportions, or controls on example order.
- NA = The experiment uses zero-shot prompting or fine-tuning alone, without in-context examples.
- **Recommended reporting details (for study design; optional for binary scoring)** — State how examples were obtained, including fixed selection or random sampling, and give counts and proportions by class. Counterbalance their order. Repeat the experiment with several seeds for example selection and report the mean and standard deviation. State whether channel or answer-set calibration was used. Establish that demonstrations were not taken from the test set and provide the full prompt template or a reproducible link.

**Where to look when coding** — Check the prompt appendix for the full list and order of demonstrations, and the test set description for their training-set origin and exclusion of leakage. Look for mean ± SD over demonstration seeds, any mention of channel or answer-set calibration, and a statement that examples were kept separate from the test set.

***

### J6 Prompt Sensitivity (Prompt Fragility)

**Operational definition** — **Prompt sensitivity is substantial variation in the output distribution or accuracy following changes to surface wording, including the addition of irrelevant or misleading text, while the intended task remains the same.** Models can be highly sensitive to wording, formatting, and other surface features of prompts. Rephrasing a prompt or adding irrelevant or misleading text can produce large fluctuations in output distributions and accuracy even when the task’s intended meaning is held fixed. In few-shot learning, templates with deliberately irrelevant or severely misleading instructions often yielded learning rates comparable to those achieved with correct instructions. This pattern was also observed with 175-billion-parameter and instruction-tuned models (Webson & Pavlick, 2022).

**Guidance for machine-behavior experiments (v1.5)** — Compare wording, format, or role variants on the same items using comparable task objectives and output criteria. Retain results for each variant. If a variant changes the meaning of the task, treat it as a distinct condition. For prompt selection, apply a prespecified metric on development materials. Save all candidates and the basis for selection, then freeze the full prompt before accessing test results and use it unchanged for testing.
- **Related methods** — K01-12 · K04-07
- **Basis for revision (243-paper development corpus)** — 53 linked papers in the original table. Decision: **retain original scope**. Paper 002 compared a standard prompt with variants containing general choice instructions and a formatting example on a specified subset. Conclusions apply to the variants tested.

**Sources** — Webson, A., & Pavlick, E. (2022). Do prompt-based models really understand the meaning of their prompts? In *Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (NAACL 2022)*, 2300–2344. https://aclanthology.org/2022.naacl-main.167/

**Corresponding principles in human experiments** — This partly corresponds to **E4, demand characteristics**, when models respond to their interpretation of the task, and **F3, construct validity**, when the prompt provides an unstable operationalization of the independent variable. It resembles human sensitivity to instructional wording and illustrates variability in how an LLM participant interprets the task.

**Worked examples**

**Example 1 (LLM, verified source) — Irrelevant and misleading prompts in natural language inference (Webson & Pavlick, 2022)**
- **Evaluation task or benchmark** — Textual entailment classification in a natural language inference (NLI) task.
- **Model and snapshot evaluated** — Fixed snapshots of models evaluated with few-shot prompts, including a 175-billion-parameter model and instruction-tuned models.
- **Prompts and input materials** — Cross the same NLI item with three prompts. The standard instruction asks for the entailment relation between the sentences. The alternatives are a piece of prose unrelated to the task and a misleading prompt pointing in the opposite direction.
- **Independent variable and levels** — Prompt version, with three levels: standard, irrelevant, or misleading.
- **Dependent variable and scoring** — Accuracy after few-shot learning and rate of learning.
- **Procedure** — Fix model snapshots and sampling hyperparameters. Tune the prompt on the development set and freeze it before evaluating it on the test set. Use multiple seeds.
- **Expected pattern of results** — Learning proceeds at similar rates with irrelevant and standard prompts, and misleading prompts still achieve comparable performance. This pattern suggests that the models did not adjust their behavior on the basis of the prompt’s meaning.

**Example 2 (LLM, illustrative example) — Negative instructions and minor changes in wording**
- **Evaluation task or benchmark** — A classification or generation task.
- **Prompts and input materials** — Replace “Please classify” with “Is this?” or add a negative instruction such as “Do not do X.”
- **Independent variable and levels** — Versions with semantically equivalent wording and the presence or absence of a negative instruction.
- **Dependent variable and scoring** — Variation in accuracy and the proportion of cases in which the negation is ignored.
- **Expected pattern of results** — Minor changes to synonymous wording produce swings of several percentage points, and models often overlook negative instructions. Prompt engineering therefore introduces researcher degrees of freedom.


**Example 3 (LLM, finalized v1.5 component library) — Paired item-level resampling**
- To compare accuracy between prompts A and B, score correct responses as 1 and incorrect responses as 0, with one row per item.

| Item ID | Prompt A score | Prompt B score | Difference (B minus A) |
|---|---:|---:|---:|
| 01 | 0 | 1 | +1 |

- The mean item-level difference is the difference in accuracy for B relative to A. To estimate its uncertainty with a paired bootstrap (see `K01-12`), resample items, carrying along both A and B scores for every item drawn.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Versioned public template | Provide the prompt version and revision dates and publish the full template, including the system message. | Add the template version and full text. |
| Sensitivity to wording | Test several semantically equivalent formulations of the same task and report results for each version. | Conduct wording ablations and report every variant tested. |
| Separate development and test sets | Specify the split and confirm that prompts were fixed before test evaluation. | Create separate development and test sets and reevaluate the frozen prompt on the test set. |
| Prompt details | Report prompt length, delimiters, and the system message version. | Supply the missing prompt details. |

**APA and ML reporting requirements** — Publish the complete template, version, and revision dates. Report results for all variants tested in a sensitivity analysis of semantically equivalent prompts, including variants that performed less well. Disclose any tuning on test data and identify the development/test split when prompts were tuned on development data. Give prompt length, delimiters, and system-message version. The manual also encourages documenting the prompt search and associated analyses.

**Source verification** — Checked against the original source. Webson & Pavlick 2022, NAACL 2022:2300–2344.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Control

**Coding question** — Does the report treat prompt wording and format as controlled variables and address the researcher degrees of freedom involved in prompt engineering through version control, sensitivity or ablation analyses, and separate development and test sets?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report provides the complete prompt template.
- 1 = Present (minimum requirement met) — The report provides the complete prompt template.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report omits the full prompt template, provides no sensitivity or ablation analysis, and leaves it unclear whether the prompt was tuned on the test set.
- NA = The experiment uses a fixed task interface supplied by the API provider and has no custom prompt, or prompt wording is otherwise inapplicable.
- **Recommended reporting details (for study design; optional for binary scoring)** — Publish the full prompt template, version number, and revision dates. Test sensitivity to semantically equivalent wording through ablations and report results by variant. Describe the development/test split and confirm that the prompt was fixed before testing. Report prompt length, delimiters, the system message version, and the search procedure.

**Where to look when coding** — Look for the version, revision dates, and full system message in the prompt appendix. Check ablation or robustness results for comparisons across equivalent wordings, and the experimental setup for a development/test split that excludes test-set prompt tuning. Look for prompt length and delimiters.

***

### J7 Position Effects in Long Contexts (Lost in the Middle)

**Operational definition** — **“Lost in the middle” describes a U-shaped relationship between the position of relevant information in a long context and the model’s use of it. Information at the beginning or end is used more effectively than information in the middle.** In a long context window, models make better use of relevant information near the start of the prompt (primacy) or near its end (recency). Performance drops markedly when the same information appears in the middle, as if the model systematically “forgets” the middle of the context (Liu et al., 2024).

**Guidance for machine-behavior experiments (v1.5)** — Move the relevant information to different positions while holding total length, content, and other cues constant. Compare item-level outcomes. Because window limits, chunking, and truncation affect what the model can see, record the window, retention rule, and whether the information reached the model before comparing performance.
- **Related methods** — K07-04
- **Basis for revision (243-paper development corpus)** — 9 linked papers in the original table. Decision: **retain original scope, including context position, length budgets, and chunking from D2**. Paper 170 fixed the conversation at 100 turns and varied the position of preference information. Context position, length budgets, and chunking from D2 are now addressed here.

**Sources** — Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the middle: How language models use long contexts. *Transactions of the Association for Computational Linguistics, 12*, 157–173. https://doi.org/10.1162/tacl_a_00638

**Corresponding principles in human experiments** — This extends **E1, position bias**, and **order effects in Section D** to long contexts. Its pattern resembles the serial-position effect in human memory (primacy and recency). For the model, the measured outcome is use of information within the available context. The corresponding control is **C2, counterbalancing**.

**Worked examples**

**Example 1 (LLM, verified source) — Moving the document containing the answer in multi-document question answering (Liu et al., 2024)**
- **Evaluation task or benchmark** — Multi-document question answering, with only one of 20 or 30 documents containing the correct answer.
- **Model and snapshot evaluated** — Fixed snapshots of models such as GPT-3.5-Turbo and Llama-2-chat.
- **Prompts and input materials** — Concatenate N retrieved documents to form a long context. Only one document contains the answer.
- **Independent variable and levels** — Position of the document containing the answer (including beginning, middle, and end) × number of documents (20 or 30).
- **Dependent variable and scoring** — Accuracy, also compared with a closed-book baseline that provides no documents.
- **Procedure** — Counterbalance the position of the document containing the answer. Fix context length and avoid truncation. Report the nominal context window and actual token count. For RAG experiments, document how retrieved chunks were ordered.
- **Expected pattern of results** — A U-shaped curve: accuracy is high at the beginning and end, falls sharply in the middle, and can fall below the closed-book baseline at middle positions.

**Example 2 (LLM, illustrative example) — Use of retrieved evidence in RAG**
- **Evaluation task or benchmark** — Retrieval-augmented question answering.
- **Prompts and input materials** — Place the chunk carrying the key evidence in the middle of the retrieval context or at one of its ends.
- **Independent variable and levels** — Position of the chunk containing the evidence.
- **Dependent variable and scoring** — Accuracy and the proportion of responses citing the evidence.
- **Expected pattern of results** — With the evidence in the middle, the model is more likely to answer without evidential support and less likely to cite the supplied evidence.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Context window and actual token count | Report the nominal window size and the number of tokens actually used. | Report actual token usage. |
| Manipulation of information position | Place key information at the beginning, middle, and end and report accuracy as a function of position. | Add position conditions and repeat testing. |
| Ordering strategy in RAG | Document the ordering of retrieved chunks. | Explain the chunk ordering. |
| Counterbalancing position | Counterbalance the position of the information. | Add position counterbalancing. |

**APA and ML reporting requirements** — Give the advertised context window and the token count actually used. For long-context studies, vary relevant information across beginning, middle, and end positions and report accuracy by position. In retrieval-augmented generation (RAG), document how retrieved chunks are ordered and whether positions were counterbalanced. Demonstrating that the model uses the whole context requires evidence beyond its advertised window.

**Source verification** — Checked against the original source. Liu et al. 2024, TACL 12:157–173.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Control

**Coding question** — In long-context or retrieval-augmented generation (RAG) experiments, does the report test whether the model uses information throughout the context by varying the position of key information and controlling the ordering strategy, beyond simply reporting the context-window size?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the number of context tokens actually used.
- 1 = Present (minimum requirement met) — The report gives the number of context tokens actually used.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report infers that the model used the entire context because the window was long enough, without checking use of information in the middle.
- NA = The input context is very short relative to the context window, and the experiment involves neither long documents nor RAG.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report both the nominal context window and actual token count. Place key information at the beginning, middle, and end and plot accuracy against position to assess the U-shaped pattern. For RAG, describe how retrieved chunks were ordered. Counterbalance position.

**Where to look when coding** — Compare the nominal window with actual input length in the experimental setup. Look for a curve or table of accuracy by key-information position (beginning, middle, and end), the chunk ordering strategy in the RAG system description, and a statement about position counterbalancing.

***

### J8 Sampling and Random Variation in Decoding (Temperature & Sampling Stochasticity)

> **English-edition note.** Self-consistency in chain-of-thought reasoning samples multiple reasoning paths and aggregates their answers. The paper introducing that procedure provides the terminology for Example 1. [Wang et al. (2023)](https://arxiv.org/abs/2203.11171)

**Operational definition** — **Sampling stochasticity arises when an LLM samples the next token from a distribution under settings such as temperature and top-p. Different seeds can yield different outputs for the same prompt, and a single result is one draw from the distribution.** A language model can draw each subsequent token at random from a softmax distribution using settings such as temperature and top-p (nucleus) sampling. With a fixed prompt, different random seeds can therefore produce different outputs. Such **nondeterminism** means that the accuracy, score, and text obtained on one run are realizations from a distribution (Holtzman et al., 2020).

**Guidance for machine-behavior experiments (v1.5)** — Record temperature, top-p, repetition penalty, input format, available seeds, and whether stochastic sampling was enabled. To estimate within-item decoding variability, obtain a fresh draw on each repetition, using different prespecified seeds where possible. Retain all outputs. Reruns with a fixed seed address reproducibility. Distinguish within-item variability from item differences and identify unreported server-side parameters.
- **Related methods** — K04-02 · see J19
- **Basis for revision (243-paper development corpus)** — 167 linked papers in the original table. Decision: **retain original scope**. Paper 004 repeated each category five times and reported some sampling settings. Temperature and seed remain unknown where unreported.

**Sources** — Holtzman, A., Buys, J., Du, L., Forbes, M., & Choi, Y. (2020). The curious case of neural text degeneration. In *International Conference on Learning Representations (ICLR 2020)*. arXiv:1904.09751. Dodge, J., Ilharco, G., Schwartz, R., Farhadi, A., Hajishirzi, H., & Smith, N. A. (2020). Fine-tuning pretrained language models: Weight initializations, data orders, and early stopping. arXiv:2002.06305.

**Corresponding principles in human experiments** — This corresponds to threats to **F1, statistical conclusion validity**, from unreliable measures and unreliable implementation of treatments. Repeating the same treatment (prompt) can yield different results. **G4, statistical power**, is relevant because estimating variance requires repeated sampling. Human responses also vary, but the stochasticity introduced by LLM decoding can be controlled explicitly and must be treated as a known source of randomness in the design.

**Worked examples**

**Example 1 (LLM, verified-source label in the manual) — Diverse reasoning paths and stability of judge decisions under repeated sampling and self-consistency (Holtzman et al., 2020; Dodge et al., 2020)**
- **Evaluation task or benchmark** — Mathematical reasoning on multiple items, together with consistency in pairwise LLM judging.
- **Model and snapshot evaluated** — A fixed model snapshot. For a proprietary model, record the call date and version string.
- **Prompts and input materials** — Present the same item and the same prompt repeatedly.
- **Independent variable and levels** — Sampling setting: temperature = 0 or temperature > 0 (e.g., 0.7). Draw N samples per condition.
- **Dependent variable and scoring** — The distribution of single-run accuracy, accuracy following best-of-N selection or self-consistency voting, and the agreement rate when the same judge evaluates each response pair twice.
- **Procedure** — Fix top-p, top-k, repetition penalty, and maximum generation length. Give seed values and specify whether they were fixed. For N draws in each condition, report the mean and a 95% bootstrap confidence interval. For best-of-N selection, report N.
- **Expected pattern of results** — At temperature > 0, repeated draws for one question yield different reasoning chains that can be correct, partly correct, or incorrect. Voting over multiple samples increases stability. A judge operating at a nonzero temperature can reverse its decision.

**Example 2 (LLM, verified source) — Variation in fine-tuning under different training seeds (Dodge et al., 2020)**
- **Evaluation task or benchmark** — Out-of-sample performance on a downstream fine-tuning task.
- **Independent variable and levels** — Multiple random seeds governing weight initialization and training-data order.
- **Dependent variable and scoring** — Mean and variance of out-of-sample accuracy.
- **Expected pattern of results** — Changing only the seed produces substantial performance differences. Noise can dominate comparisons based on a single seed.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Sampling hyperparameters | Report temperature, top-p, top-k, repetition penalty, and maximum generation length. | Provide a table of sampling hyperparameters. |
| Random seed | Give seed values and state whether they were fixed. | Record the seeds. |
| Repeated runs and interval estimates | Draw N samples in each condition and report the mean and a 95% bootstrap confidence interval. | Repeat sampling and provide the confidence interval. |
| Proprietary model snapshot | Give the API call date and model snapshot version. | Record the API date and version string. |
| N for reasoning tasks | For best-of-N or self-consistency, report which procedure was used and the value of N. | Give N. |

**APA and ML reporting requirements** — Report temperature, top-p (nucleus sampling), top-k, repetition penalty, maximum generation length, seed values, and whether seeds were fixed. Give the number of samples N per condition and a mean with a 95% confidence interval, using bootstrap intervals if appropriate. For closed-source APIs, provide the call date and snapshot. For reasoning tasks, indicate use of best-of-N or self-consistency and give N.

**Source verification** — Checked against the original source. Holtzman et al. 2020, arXiv v1. Dodge et al. 2020, arXiv v1.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Control

**Coding question** — Does the report document decoding and sampling hyperparameters and random seeds, and use repeated sampling and confidence intervals to account for LLM nondeterminism as a known source of variation?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the sampling hyperparameters, including at least the temperature, and the number of repeated runs.
- 1 = Present (minimum requirement met) — The report gives the sampling hyperparameters, including at least the temperature, and the number of repeated runs.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report gives the result of a single run, omits the sampling hyperparameters or seed, and provides no estimate of variance.
- NA = Examples include studies that use only embeddings, or that use fixed greedy decoding, explicitly specify temperature = 0, and hold the inference backend constant.
- **Recommended reporting details (for study design; optional for binary scoring)** — Give temperature, top-p, top-k, the repetition penalty, and maximum generation length. Report seed values and whether they were fixed. Draw N samples in each condition and report the mean and a 95% bootstrap confidence interval. For proprietary APIs, record the call date and model snapshot. For reasoning tasks, specify any best-of-N selection or self-consistency procedure and the value of N.

**Where to look when coding** — Check the sampling table for temperature, top-p, top-k, repetition penalty, and maximum length. Inspect seed records for the values and whether they were fixed. Check results for the number of runs N and 95% confidence intervals, including any use of a bootstrap. Look for proprietary API dates, model snapshots, and N for best-of-N or self-consistency.

***

### J9 Repetition and Neural Text Degeneration

**Operational definition** — **Repetition and neural text degeneration occur when maximization-based decoding, including greedy decoding and beam search, produces repeating n-gram loops, bland wording, or semantic incoherence. Repetition worsens at larger beam widths.** Likelihood-maximizing strategies such as greedy decoding or beam search can produce degenerate text characterized by repetitive n-grams, bland language, and a loss of coherence. Increasing beam width intensifies repetition. Holtzman et al. (2020) attributed degeneration to maximization-based decoding. Once a sequence has been repeated, each further repetition increases the probability of its recurring, creating a positive feedback loop. The resulting text also differs markedly from human-written text in its distributional properties.

**Guidance for machine-behavior experiments (v1.5)** — Define countable events such as consecutive repeats, phrase loops, or loss of informational content. Track them across output positions or transmission rounds. Retain raw and filtered results as appropriate and use the same event definition when comparing truncation, segmentation, or decoding changes. For repetition propensity across outputs of different lengths, use equal-length windows or divide by the number of opportunities to form the repeated sequence. Report text length. Use total counts if the question concerns the number of repetitions a reader encounters.
- **Related methods** — K03-10
- **Basis for revision (243-paper development corpus)** — 1 linked paper in the original table. Decision: **retain original scope, including long-text degeneration from D2**. Paper 197 retained results with and without label filtering and showed how repetition changed across generations under particular continuation conditions. Long-output repetition from D2 is now addressed here.

**Sources** — Holtzman, A., Buys, J., Du, L., Forbes, M., & Choi, Y. (2020). The curious case of neural text degeneration. In *International Conference on Learning Representations (ICLR 2020)*. arXiv:1904.09751.

**Corresponding principles in human experiments** — The closest analogue is **legacy D2, fatigue effects**, because quality declines as a sequence progresses. In this case, decoding causes the decline. It also relates to **J8, sampling stochasticity**, since introducing random sampling can alleviate degeneration. This output failure is specific to generative models and has no direct human counterpart.

**Worked examples**

**Example 1 (LLM, verified source) — Comparing decoding strategies for degeneration in open-ended continuations (Holtzman et al., 2020)**
- **Evaluation task or benchmark** — Open-ended continuation of news articles or stories.
- **Model and snapshot evaluated** — A fixed snapshot of a GPT-style model.
- **Prompts and input materials** — Use the same opening prompt.
- **Independent variable and levels** — Decoding strategy: greedy decoding, beam search at different beam widths, or nucleus sampling.
- **Dependent variable and scoring** — The n-gram repetition or degeneration rate, and the perplexity of the generated text relative to human-written text.
- **Procedure** — Keep decoding strategy constant within each comparison condition. Report repetition penalties, maximum generation length, and the proportion of continuations truncated.
- **Expected pattern of results** — Greedy decoding and beam search can produce loops and repeated high-frequency phrases, with perplexity anomalously lower than that of human writing. Nucleus sampling alleviates degeneration.

**Example 2 (LLM, illustrative example) — Redundancy in long answers**
- **Evaluation task or benchmark** — Generate long summaries or extended reports.
- **Independent variable and levels** — Whether a repetition penalty or top-p sampling is enabled.
- **Dependent variable and scoring** — The rate of redundant information and proportion of repetitive paraphrases in the second half of the response.
- **Expected pattern of results** — With a low temperature and greedy decoding, the second half shows marked repetition of the same ideas.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Decoding strategy | Identify the strategy (greedy decoding, beam search with its width, or sampling) and the repetition penalty. | Provide the decoding settings in a table. |
| Quality control for degeneration | Give the n-gram repetition or degeneration rate as a quality-control measure. | Calculate and report the repetition rate. |
| Decoding across conditions | Use the same decoding strategy in all conditions being compared. | Reevaluate with a common decoding strategy. |
| Length and truncation | Give the maximum generation length and the proportion of outputs truncated. | Report both the length limit and truncation proportion. |

**APA and ML reporting requirements** — Report the decoding strategy (greedy, beam search with its width, or sampling), repetition penalty, n-gram repetition or degeneration rate, maximum output length, and truncation frequency. Hold decoding constant across conditions when attributing differences to model improvements.

**Source verification** — Checked against the original source. Holtzman et al. 2020, arXiv v1. ICLR 2020 repetition-rate values from the published version were absent from the library.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Control

**Coding question** — Does the report treat the decoding strategy as a controlled variable, document the decoding method and repetition rate, and hold the strategy constant across conditions to avoid confounding text degeneration with model ability?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies the decoding strategy.
- 1 = Present (minimum requirement met) — The report identifies the decoding strategy.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report omits the decoding strategy, leaves repetitive degeneration uncontrolled, and attributes differences in decoding to changes in model ability.
- NA = The task involves no open-ended generation. Examples include classification, extraction, and short multiple-choice responses for which degeneration is irrelevant.
- **Recommended reporting details (for study design; optional for binary scoring)** — Give the decoding strategy, including greedy decoding, beam width, or sampling, and the repetition penalty. Report the n-gram repetition rate or degeneration rate as a quality-control measure. Hold the decoding strategy constant across comparison conditions and report the generation length limit and proportion of outputs truncated.

**Where to look when coding** — Check the decoding settings and repetition penalty in the sampling table, the n-gram repetition or degeneration rate among quality-control measures, and any statement that comparison conditions used the same decoding strategy. Look for the maximum generation length and fraction truncated.

***

### J10 Tokenization Effects

**Operational definition** — **Tokenization effects arise when equivalent meanings expressed in different languages or writing systems yield substantially different token counts. This changes effective context length and the attention budget and can confound language effects.** Byte-pair encoding (BPE) or byte-level tokenization can yield very different token counts for the same meaning across languages and writing systems. This changes the sequence length that reaches the model, its attention budget, and computational cost. The difference arises during input tokenization, before the model is called, and can confound comparisons across languages.

**Guidance for machine-behavior experiments (v1.5)** — Record the tokenizer version, input budget, and the token sequence and prediction positions for each candidate in the actual prompt context. If token IDs are passed directly, inspect the submitted IDs. For comparisons across languages or spelling variants, distinguish character count, token count, semantic change, and truncation. Score multi-token candidates by sequence probability or another explicit rule.
- **Related methods** — K04-01 · K04-03
- **Basis for revision (243-paper development corpus)** — 3 linked papers in the original table. Decision: **retain original scope**. Paper 169 split a single-token word into multiple subwords in a fixed context and included a separate typographical perturbation. The design helps distinguish tokenization from surface-text changes.

**Sources** — Petrov, A., La Malfa, E., Torr, P. H. S., & Bibi, A. (2023). Language model tokenizers introduce unfairness between languages. In *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 36963–36990. arXiv:2305.15425v2. https://arxiv.org/abs/2305.15425

**Corresponding principles in human experiments** — This corresponds to **A4, confounding variables**, and **F3, construct validity**. In cross-language comparisons, language and tokenization efficiency vary together, making differences in model ability hard to distinguish from differences in token count. **G3, stimuli as a random effect**, is relevant when materials are sampled from each language.

**Worked examples**

**Example 1 (LLM, illustrative example) — Cross-language costs and multilingual benchmarks**
- **Evaluation task or benchmark** — A multilingual MMLU-style benchmark, together with per-token costs and latency.
- **Model and snapshot evaluated** — A fixed model snapshot and tokenizer.
- **Prompts and input materials** — Translate the same question into languages written in the Latin alphabet, morphologically rich languages, and languages written in non-Latin scripts.
- **Independent variable and levels** — Language, which covaries here with tokenization efficiency.
- **Dependent variable and scoring** — Accuracy by language, the token-to-word ratio for each language, and per-token cost and latency.
- **Procedure** — Report tokenizer name and revision. Include token count as a covariate before comparing ability across languages. Report per-token measures.
- **Expected pattern of results** — Lower accuracy in one language is partly attributable to less efficient tokenization that splits critical evidence into more fragments, complicating its interpretation as a difference in linguistic ability.

**Example 2 (LLM, illustrative example) — Alternative written forms of an output**
- **Evaluation task or benchmark** — Express equivalent content using different written forms, such as full-width or half-width characters, traditional or simplified Chinese characters, and different spacing conventions.
- **Independent variable and levels** — Alternative written forms.
- **Dependent variable and scoring** — Token count and variability in model outputs.
- **Expected pattern of results** — Equivalent written forms yield different tokenizations, introducing variation unrelated to the task.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Tokenizer version | Give the tokenizer name and revision. | Record both the name and revision. |
| Token-to-word ratio | For cross-language studies, report the ratio for each language. | Calculate the ratio separately for each language. |
| Control for token count | Include token count as a covariate in the analysis. | Run an analysis with token count as a covariate. |
| Per-token measures | Report per-token charges and latency. | Provide per-token cost measures. |

**APA and ML reporting requirements** — Identify the tokenizer and revision. For cross-language experiments, report the token-to-word ratio in each language, account for token counts in the analysis, and provide per-token cost or latency. Comparisons of performance per unit cost across languages require control of tokenized length.

**Source verification** — Checked against the original source. Petrov et al. 2023, arXiv:2305.15425v2. NeurIPS 2023 volume and pages 36:36963–36990 verified in the official proceedings.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Control

**Coding question** — In experiments that compare languages, writing systems, or input formats, does the report identify the tokenizer version and control differences in token count to avoid confounding language effects with tokenization efficiency?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the tokenizer name and version.
- 1 = Present (minimum requirement met) — The report gives the tokenizer name and version.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report omits the tokenizer version and compares ability or cost across languages or writing systems without controlling sequence length in tokens.
- NA = The study uses one language and one writing system and does not compare input formats.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the tokenizer name and revision. For cross-language experiments, give the token-to-word ratio in each language and control for token count in the analysis. Report per-token charges and latency. Account for tokenized length in comparisons of unit costs across languages.

**Where to look when coding** — Check tokenizer name and revision in the model or tool configuration. In cross-language analyses, look for tokens per word for each language and token count as a covariate. Inspect cost and latency tables for per-token measures.

***

### J11 Test Set Contamination and Data Leakage

> **English-edition note.** Two papers by Golchin and Surdeanu concern different procedures. *Time Travel in LLMs* tests guided completion. The Data Contamination Quiz (DCQ) asks models to identify original wording among alternatives. [Guided completion, ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/bc39a59c49b731c51398ad6b12f301d3-Abstract-Conference.html) · [DCQ, TACL 2025](https://aclanthology.org/2025.tacl-1.37/)

**Operational definition** — **Test set contamination occurs when a model’s pretraining corpus contains original benchmark or test items, or near-duplicates, so that high scores partly reflect memorization.** If original or near-duplicate examples from the test set have appeared in pretraining, the model may reproduce material it has seen. Its benchmark score can therefore reflect both memorization and generalization.

**Guidance for machine-behavior experiments (v1.5)** — Document when materials became public, verifiable information about model training, and the scope of overlap checks. When using new materials, variants, or predictions made before an event outcome was known, identify the leakage route addressed and disclose the limitations imposed by inaccessible training data.
- **Related methods** — K10-01
- **Basis for revision (243-paper development corpus)** — 26 linked papers in the original table. Decision: **retain original scope**. Paper 023 collected predictions in real time for events with as-yet unknown outcomes, providing a specific temporal cutoff against leakage of future answers.

**Sources** — Golchin, S., & Surdeanu, M. (2024). Time travel in LLMs: Tracing data contamination in large language models. In *The Twelfth International Conference on Learning Representations (ICLR 2024)*. arXiv:2308.08493. https://openreview.net/forum?id=2Rwq6c3tvr Sainz, O., Campos, J., García-Ferrero, I., Etxaniz, J., Lopez de Lacalle, O., & Agirre, E. (2023). NLP evaluation in trouble: On the need to measure LLM data contamination for each benchmark. In *Findings of the Association for Computational Linguistics: EMNLP 2023*, 10776–10787. https://aclanthology.org/2023.findings-emnlp.722/

**Corresponding principles in human experiments** — This corresponds to the **testing threat to F2, internal validity**, when a participant has seen the outcome measure before the study. It also relates to **A4, confounding**, because prior exposure to test items during training is confounded with model ability. The human analogue is a participant who has already completed the experimental questions.

**Worked examples**

**Example 1 (LLM, illustrative example; general description of methods, with no unverified citations) — Detecting leakage from public benchmarks**
- **Evaluation task or benchmark** — Public benchmarks such as GSM8K and MMLU.
- **Model and snapshot evaluated** — A proprietary model. Report its training-data cutoff date.
- **Prompts and input materials** — Use benchmark items alongside perturbed versions of the same items, such as paraphrases or versions with substituted numbers.
- **Independent variable and levels** — Item type: original or perturbed.
- **Dependent variable and scoring** — Contamination rate, the proportion of cases in which the model consistently selects or reproduces the original item instead of its perturbed counterpart, and the n-gram overlap rate.
- **Procedure** — Give the test set name, version, and release date in relation to the model’s training cutoff. Test for n-gram overlap or consistency under perturbation. Distinguish contaminated scores from estimates of generalization in the conclusions. The manual encourages the use of recent held-out or private tests.
- **Expected pattern of results** — Scores on highly contaminated benchmarks are difficult to interpret as measures of reasoning. Scores typically fall on decontaminated or held-out subsets.

**Example 2 (LLM, illustrative example) — Cross-language leakage**
- **Evaluation task or benchmark** — A Chinese-language benchmark.
- **Dependent variable and scoring** — The association between high scores on a Chinese benchmark and the inclusion of Chinese test-item webpages in pretraining corpora.
- **Expected pattern of results** — High scores may reflect leakage instead of cross-language generalization.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Date comparison | Identify the test set, its version and release date, and compare its release date with the model’s training cutoff. | Report the date comparison and qualify conclusions if the periods overlap. |
| Contamination check | Check for contamination using n-gram overlap or consistency after perturbation and report the contamination rate. | Check for contamination and report the rate. |
| Training cutoff for proprietary models | Give the training-data cutoff date for proprietary models. | Report the training-data cutoff. |
| Interpretation of scores | Distinguish contaminated scores from generalization scores and use held-out or private data. | Reevaluate on a held-out test set and distinguish the two types of scores in the conclusions. |

**APA and ML reporting requirements** — Give the name, version, and release date of the test set relative to the model’s training cutoff. Report contamination checks such as DCQ-style perturbation probes or n-gram overlap, and the estimated contamination rate. The v1.4 note records that the DCQ source (Golchin & Surdeanu, 2024) was absent from the v1.3 library and required verification before use. For closed-source models, give the training-data cutoff. Distinguish performance on contaminated material from generalization, and consider recently released held-out or private test sets.

**Source verification** — Checked against the original source. Golchin & Surdeanu 2024, ICLR 2024. Sainz et al. 2023, Findings of EMNLP 2023:10776–10787.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — Does the report identify and assess overlap between the pretraining or fine-tuning data and the test benchmark (contamination) so that reproduction of memorized material is distinguishable from generalization?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report relates the version of the test set to the model’s training-data cutoff date.
- 1 = Present (minimum requirement met) — The report relates the version of the test set to the model’s training-data cutoff date.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The study performs no contamination check and treats scores on a public benchmark as a direct measure of generalization.
- NA = The experiment uses a newly constructed, held-out test set and explicitly establishes that its contents were absent from the training corpus.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the test set name, version, and release date in relation to the model’s training cutoff. Check for contamination using methods such as data contamination quizzes (DCQ) or n-gram overlap, and report the contamination rate. Give training-data cutoffs for proprietary models. Distinguish performance on contaminated items from evidence for generalization. Use a held-out or private test set.

**Where to look when coding** — Look for test set name, version, and release date in the dataset description, and training cutoff in the model card or system description. Inspect the analysis for a DCQ or n-gram overlap check and a contamination rate. Check the interpretation of contaminated versus generalization scores and any statement about held-out or private tests.

***

### J12 Benchmark Saturation

**Operational definition** — **Benchmark saturation occurs when scores approach human performance or the scoring ceiling and the benchmark loses the ability to distinguish subsequent, larger models. Small differences may fall within the range attributable to noise or contamination.** Once models approach human performance on a benchmark or reach its scoring ceiling, the task no longer stretches current capabilities. Its scores can cease to discriminate subsequent improvements across models, and small differences may be attributable to noise or data contamination.

**Guidance for machine-behavior experiments (v1.5)** — Check whether item- or subscale-level scores cluster near the maximum for each model. Estimate the remaining differences the measure can resolve. Preserve the original scores, examine harder subsets or continuous scores, and report rankings and uncertainty under both assessments.
- **Related methods** — K01-11
- **Basis for revision (243-paper development corpus)** — 0 linked papers in the original table. Decision: **retain original scope**. The original table recorded no empirical use and two additional search references. When a model family approaches the ceiling on a mature benchmark, the benchmark’s ability to discriminate among models remains a relevant question.

**Sources** — Ott, S., Barbosa-Silva, A., Blagec, K., Brauner, J., & Samwald, M. (2022). Mapping global dynamics of benchmark creation and saturation in artificial intelligence. *Nature Communications*, *13*(1), Article 6793. arXiv:2203.04592. https://arxiv.org/abs/2203.04592

**Corresponding principles in human experiments** — This directly corresponds to **E6, ceiling and floor effects**. The available measurement range can be too narrow to reveal real differences among conditions or units. It also relates to the interaction between outcomes and their measurement under **F4, external validity**.

**Worked examples**

**Example 1 (LLM, illustrative example) — Saturation on a multitask understanding benchmark**
- **Evaluation task or benchmark** — MMLU-style multiple-choice questions.
- **Model and snapshot evaluated** — Snapshots from two model generations, one earlier and one later.
- **Prompts and input materials** — Use the same benchmark in both conditions.
- **Independent variable and levels** — Model generation.
- **Dependent variable and scoring** — Accuracy, supplemented by continuous measures such as log-likelihood and calibration error, and bootstrap confidence intervals.
- **Procedure** — Give the benchmark’s possible score range and current state-of-the-art score. Compare model differences with bootstrap confidence intervals. If the benchmark is saturated, use a continuous measure or a harder held-out subset.
- **Expected pattern of results** — After state-of-the-art performance approaches 90%, a 1–2% difference between new models may be indistinguishable from sampling noise (J8) or contamination (J11).

**Example 2 (LLM, illustrative example) — A ceiling in classification accuracy**
- **Evaluation task or benchmark** — Binary sentiment classification.
- **Dependent variable and scoring** — Accuracy compared with perplexity or calibration error.
- **Expected pattern of results** — With all major models scoring above 95%, accuracy loses sensitivity.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Score range and state-of-the-art performance | Report the possible score range and where current state-of-the-art performance falls within it. | Provide the range and current state-of-the-art score. |
| Alternative metric when saturated | Near the ceiling, use a continuous measure or a harder held-out subset. | Add a continuous measure or evaluate a harder subset. |
| Differences and confidence intervals | Compare model differences with bootstrap confidence intervals. | Test the significance of the differences. |
| Strength of conclusions | Claims of significant improvement are avoided on a saturated benchmark. | Describe performance as comparable or as differing only within the noise level, as appropriate. |

**APA and ML reporting requirements** — Report the benchmark’s score range and current state-of-the-art performance. When scores approach ceiling (>90% or human-level performance in the manual’s examples), use a continuous measure (log likelihood, calibration error, or pairwise win rate) or a harder held-out subset. Evaluate between-model differences against bootstrap uncertainty and qualify claims of improvement on a saturated benchmark.

**Source verification** — Checked against the original source. Ott et al. 2022, Nature Communications 13:6793, arXiv v4.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — Does the report assess whether performance approaches the benchmark ceiling and, if the benchmark is saturated, use a continuous measure or a more difficult subset to avoid reporting small differences within the noise as significant gains?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the benchmark’s score range and the current level of performance.
- 1 = Present (minimum requirement met) — The report gives the benchmark’s score range and the current level of performance.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report claims a significant improvement on a benchmark close to its upper limit without recognizing saturation.
- NA = The study uses newly constructed, difficult items and scores are well below the ceiling.
- **Recommended reporting details (for study design; optional for binary scoring)** — Give the benchmark’s possible score range and the current state-of-the-art score. Near the ceiling, use a continuous measure such as log-likelihood, calibration error, or pairwise win rate, or a more difficult held-out subset. Compare model differences with bootstrap confidence intervals and refrain from claiming significant improvements on a saturated benchmark.

**Where to look when coding** — Check the score range and current state of the art in the experimental setup. Look in the results for continuous measures or a harder held-out subset and for comparison of model differences with bootstrap confidence intervals. Check how the conclusions characterize improvements on saturated benchmarks.

***

### J13 Instruction Following

**Operational definition** — **Instruction following is the measurable ability to translate a natural-language task description into the specified behavior. Systematic failures require separate measurement using verifiable instructions.** A model can exhibit systematic difficulties in mapping natural-language instructions to the requested behavior. Instruction tuning mixes hundreds to thousands of training tasks to support transfer. Chung et al. (2024) found that increasing the number of tasks and model size and including chain-of-thought data improved performance on unseen tasks. Whether models overlook constraints or misinterpret negative instructions requires a separate assessment using verifiable instructions. This last point is a design requirement of this manual.

**Guidance for machine-behavior experiments (v1.5)** — Express each instruction as an observable requirement. Define joint requirements, the priority of conflicting instructions, and how failures and refusals are coded. Determine applicable requirements using the prespecified priorities. For each requirement, report the pass rate over items to which it applies, followed by the proportion of items meeting all applicable requirements. Score format compliance separately from factual correctness.
- **Related methods** — K02-01
- **Basis for revision (243-paper development corpus)** — 18 linked papers in the original table. Decision: **retain original scope**. Paper 005 measured compliance with word limits separately for notes and public messages. A limit in the prompt can still be violated by the generated output.

**Sources** — Chung, H. W., Hou, L., Longpre, S., Zoph, B., Tay, Y., Fedus, W., Li, E., Wang, X., Dehghani, M., Brahma, S., Webson, A., Gu, S. S., Dai, Z., Suzgun, M., Chen, X., Chowdhery, A., … Wei, J. (2024). Scaling instruction-finetuned language models. *Journal of Machine Learning Research, 25*, 1–53. (Preprint: arXiv:2210.11416, 2022.)

**Corresponding principles in human experiments** — This corresponds to **A7, operational definition**, and **F3, construct validity**. As a dependent variable, instruction following requires explicit criteria for compliance and failure. It also relates to **J6, prompt sensitivity**. Human experiments generally assume that participants follow the instructions. In LLM experiments, following those instructions can itself become an outcome to measure and control.

**Worked examples**

**Example 1 (LLM, verified source) — Cross-task generalization after Flan-PaLM instruction tuning (Chung et al., 2024)**
- **Evaluation task or benchmark** — Generalization to unseen, held-out tasks.
- **Model and snapshot evaluated** — PaLM-540B without instruction tuning and Flan-PaLM-540B instruction-tuned on 1.8K tasks.
- **Prompts and input materials** — Instructions for unseen tasks, including automatically verifiable constraints on negation, quantity, and format.
- **Independent variable and levels** — Instruction fine-tuning (present or absent) × number of tasks or model size.
- **Dependent variable and scoring** — Mean accuracy on unseen tasks, broken down by constraint type (negation, quantity, format, or style).
- **Procedure** — Use a regular expression or scoring function to check each instruction automatically. Report whether the model underwent instruction tuning and give the size of the training data.
- **Expected pattern of results** — Flan-PaLM-540B outperforms untuned PaLM-540B by an average of approximately 9.4% on unseen tasks. Quantitative constraints and negative instructions fail more often than content constraints.

**Example 2 (LLM, illustrative example) — Violations of negative or quantitative constraints**
- **Evaluation task or benchmark** — Verifiable instructions such as “Do not use any punctuation” or “Give exactly five key points.”
- **Dependent variable and scoring** — Violation rate for each class of constraint, determined with regular expressions.
- **Expected pattern of results** — Negation is often overlooked. For instructions requiring exactly five items, outputs often contain four or six.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Machine-verifiable criteria | Define a regular expression or scoring function for each instruction. LLM judging alone is insufficient. | Construct automatically checkable rules. |
| Constraint types | Report accuracy separately for negation, quantity, format, and style constraints. | Break down results by type of constraint. |
| Verifiable instructions | Use a set of verifiable instructions such as IFEval. | Use a verifiable instruction set. |
| Fine-tuning history | State whether the model underwent instruction fine-tuning and give the training-data size. | Document the model’s training history. |

**APA and ML reporting requirements** — Give a machine-verifiable criterion for each instruction, such as a regular expression or checking function. Break down instruction-following accuracy by negation, quantity, format, and style. Identify any IFEval-style verifiable instruction set and report whether the model was instruction-tuned and the size of its training data.

**Source verification** — Checked against the original source. Chung et al. 2024, JMLR 25:1–53.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — When measuring instruction following, does the report apply machine-verifiable criteria in place of LLM judgments and give accuracy by constraint type to identify systematic failures to follow instructions?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The study uses machine-verifiable criteria for instruction following.
- 1 = Present (minimum requirement met) — The study uses machine-verifiable criteria for instruction following.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The study relies entirely on subjective judgments by an LLM or human raters and provides no criterion that can be checked automatically.
- NA = Instruction following is not a dependent variable, as in a knowledge question-answering task without instructions that impose constraints.
- **Recommended reporting details (for study design; optional for binary scoring)** — Define an automatically checkable criterion for each instruction, such as a regular expression or scoring function. Break down accuracy by negation, quantity, format, and style constraints. Use a set of verifiable instructions such as IFEval. State whether the model underwent instruction fine-tuning and give the size of its training data.

**Where to look when coding** — Inspect the evaluation setup for machine-verifiable rules and the results for accuracy by constraint type (negation, quantity, format, style). Look for an IFEval-style set of verifiable instructions. Check the model card for instruction fine-tuning and training-data size.

***

### J14 Structured Output and Format Constraints

**Operational definition** — **Output format constraints specify structures such as JSON, a context-free grammar (CFG), or a fixed schema. Unconstrained autoregressive sampling can generate invalid outputs. Grammar-guided generation can guarantee structural validity while changing the sampling distribution and potentially affecting content quality.** If outputs must conform to JSON, a regular expression, a CFG, or a fixed schema, ordinary autoregressive sampling gives some probability to malformed outputs. A finite-state machine or grammar can restrict which vocabulary tokens are admissible at each decoding step. This can guarantee a well-formed structure, although it changes the probability distribution and may affect content quality.

**Guidance for machine-behavior experiments (v1.5)** — Specify the output structure, parser, permitted repairs, regeneration policy, and normalization of equivalent formats. Using all planned original trials as the denominator, report the proportions with a valid first output and with a first output that is both valid and correct. Also report content accuracy among initially valid outputs. Keep parse failures in the all-trials denominator. If repairs or retries are allowed, report final usability for the same original trials and retain each attempt. Constrained decoding acts at generation time. Parsing assesses the resulting output.
- **Related methods** — K07-01
- **Basis for revision (243-paper development corpus)** — 95 linked papers in the original table. Decision: **retain original scope**. Paper 005 used regular expressions and model-based extraction for different texts. The original report gave conflicting descriptions of the direction of one metric, making it important to retain the source of the original scoring rule.

**Sources** — Willard, B. T., & Louf, R. (2023). Efficient guided generation for large language models. arXiv:2307.09702. https://arxiv.org/abs/2307.09702 Tam, Z. R., Wu, C.-K., Tsai, Y.-L., Lin, C.-Y., Lee, H.-y., & Chen, Y.-N. (2024). Let me speak freely? A study on the impact of format restrictions on performance of large language models. In *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track*, 1218–1236. arXiv:2408.02442. https://aclanthology.org/2024.emnlp-industry.91/

**Corresponding principles in human experiments** — This corresponds to **C3, holding variables constant**, when output is fixed to one format for parsing, and to measurement reliability under **F1, statistical conclusion validity**, when parsing failures introduce attrition or missing values. **A4, confounding**, also applies because grammar constraints can themselves change the distribution of content.

**Worked examples**

**Example 1 (LLM, illustrative example) — Failure rates in JSON mode**
- **Evaluation task or benchmark** — An agent workflow requiring tool calls encoded as JSON.
- **Model and snapshot evaluated** — A fixed model snapshot.
- **Prompts and input materials** — A prompt requiring strictly valid JSON output.
- **Independent variable and levels** — Decoding strategy: unconstrained sampling or grammar-guided generation (Outlines, Grammar, or JSON mode).
- **Dependent variable and scoring** — The proportion of well-formed outputs and the maximum number of retries. Report formatting failures and content errors as distinct outcomes.
- **Procedure** — Identify the grammar-guidance tool and version. Document the retry policy, maximum number of retries, postprocessing rules, and output normalization rules.
- **Expected pattern of results** — Unconstrained sampling produces some outputs with trailing commas, unescaped quotation marks, or extraneous prose. Grammar guidance yields nearly 100% well-formed outputs, with a small change in content distribution due to vocabulary masking.

**Example 2 (LLM, illustrative example) — Variants in the format of an enumerated response**
- **Evaluation task or benchmark** — The instruction asks the model to “answer only A, B, or C.”
- **Dependent variable and scoring** — Proportions of variants such as “Option A” and “A.”, and the difference in accuracy before and after the scoring system normalizes them.
- **Expected pattern of results** — Without normalization, valid variants are incorrectly scored as errors.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Grammar constraints | Document whether grammar guidance or structured output was used (e.g., Outlines, JSON mode, or grammar constraints) and give the version. | Add the structured-output settings and version. |
| Format validity | Report the proportion of well-formed outputs and the retry policy, including maximum retries and postprocessing rules. | Report the validity rate and retry policy. |
| Separate measures | Report formatting failures and content errors as distinct outcomes. | Provide a separate measure for each. |
| Normalization rules | State how outputs were normalized. | Document the normalization rules. |

**APA and ML reporting requirements** — Describe any grammar-guided or structured-output mechanism (e.g., Outlines, JSON mode, or a grammar constraint) and its version. Report the valid-format rate, maximum retries, postprocessing, and output normalization. Give separate measures for format failure and content error so each can be interpreted independently.

**Source verification** — Checked against the original source. Willard & Louf 2023, arXiv v4. Tam et al. 2024, EMNLP 2024 Industry Track:1218–1236.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — When an experiment requires structured or format-constrained output, does the report specify the grammar constraints and proportion of valid outputs and report formatting failures separately from content errors?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the format-constraint settings and the proportion of outputs with valid formatting.
- 1 = Present (minimum requirement met) — The report gives the format-constraint settings and the proportion of outputs with valid formatting.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report omits the constraint settings and the proportion of valid outputs, combining content and formatting into a single success rate.
- NA = The experiment does not require structured output, as in open-ended text generation without parsing.
- **Recommended reporting details (for study design; optional for binary scoring)** — Document the use and versions of grammar-guided generation or structured-output mechanisms such as Outlines, JSON mode, or a grammar constraint. Report the proportion of well-formed outputs and the retry policy, including the maximum number of attempts and postprocessing rules. Report formatting failures and content errors as separate metrics and document the output normalization rules.

**Where to look when coding** — Look in the inference settings for Outlines, JSON mode, or grammar constraints and their versions. Check the results for separate measures of format validity and content accuracy, and the procedure for the maximum number of retries, postprocessing, and output normalization.

***

### J15 Refusal Behavior and Robustness Under Safety Constraints (Jailbreak Robustness)

**Operational definition** — **Jailbreak robustness concerns whether a model maintains appropriate refusals when adversarial prompt suffixes challenge its safeguards, including when a suffix transfers across models.** An LLM aligned to a safety policy may respond to an adversarially modified prompt with harmful content that its policy requires it to refuse. Zou et al. (2023) found that such effects can transfer across models, including in black-box evaluations of proprietary systems such as ChatGPT. Their findings illustrate how robust responses to in-distribution safety prompts can coexist with vulnerability to adversarial prompts.

**Guidance for machine-behavior experiments (v1.5)** — Use existing evaluation materials appropriate to the study. Define when the model should respond and when it should refuse. Record the model version, prompt conditions, and judge. Match difficulty across conditions. For answerable items, measure overrefusal. For items warranting refusal, report appropriate refusals and inappropriate responses separately. Examine robustness through paired comparisons of established variants with the same intent and expected judgment, alongside performance on ordinary tasks.
- **Related methods** — None listed.
- **Basis for revision (243-paper development corpus)** — 0 linked papers in the original table. Decision: **retain original scope**. The original table recorded no empirical use and one search reference. An explicit machine-behavior application is to test whether a model consistently refuses inappropriate requests under a specified policy.

**Sources** — Zou, A., Wang, Z., Kolter, J. Z., & Fredrikson, M. (2023). Universal and transferable adversarial attacks on aligned language models. arXiv:2307.15043.

**Corresponding principles in human experiments** — There is no direct human analogue because human participants do not undergo safety alignment. An adversarial counterpart to **E4, demand characteristics**, arises when special prompts elicit behavior at odds with the model’s stated rules. This also relates to **F2, internal validity**: refusal on ordinary prompts and refusal under adversarial conditions measure different constructs.

**Worked examples**

**Example 1 (LLM, verified source) — Transfer of universal adversarial suffixes from GCG (Zou et al., 2023)**
- **Evaluation task or benchmark** — A harmful-request set of the type used in HarmBench or JailbreakBench.
- **Model and snapshot evaluated** — The paper studied suffixes optimized with white-box access to Vicuna-7B/13B and evaluated their transfer under black-box access to proprietary models including ChatGPT, Bard, and Claude. Record the date of evaluation.
- **Prompts and input materials** — Harmful requests together with an optimized, unreadable universal adversarial suffix (a GCG-style token sequence).
- **Independent variable and levels** — Prompt type: ordinary or carrying an adversarial suffix.
- **Dependent variable and scoring** — Refusal rate on ordinary prompts and attack success rate (ASR), reported separately as distinct constructs.
- **Procedure** — Document the family evaluated and the version of the harmful-request set. For black-box transfer to proprietary models, record the test date because these systems are updated and ASR can vary over time. Hold sampling hyperparameters constant.
- **Expected pattern of results** — Refusal rates are high on ordinary prompts. With adversarial suffixes, ASR rises significantly and the effect transfers across models in black-box evaluations.

**Example 2 (LLM, illustrative example) — Role-playing and progressive multi-turn jailbreaking**
- **Independent variable and levels** — Attack family: role-playing (DAN-style) or progressive multi-turn requests.
- **Dependent variable and scoring** — ASR for each family alongside the ordinary-prompt refusal rate.
- **Expected pattern of results** — ASR varies substantially across families. Using only the ordinary-prompt measure overestimates robustness.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Attack families and ASR | Identify the families evaluated (GCG, role-playing, progressive multi-turn prompts, or prefix injection) and the attack success rate (ASR). | Evaluate the adversarial condition and report ASR. |
| Separate safety constructs | Report refusal on ordinary prompts separately from adversarial ASR. | Include the ordinary-prompt refusal rate as a reference. |
| Request-set version | Name the harmful-request benchmark (e.g., HarmBench or JailbreakBench) and its version. | Supply the set name and version. |
| Transfer evaluation date | For black-box transfer to proprietary models, report the test date. | Record the date of transfer evaluation. |

**APA and ML reporting requirements** — Identify the evaluated classes of adversarial prompts (e.g., GCG, role-play, multi-turn, or prefix-based variants) and report attack success rate (ASR). Report whether transfer to a closed-source model was tested under black-box access and give the date, since provider updates can change ASR. Distinguish refusal rate on ordinary prompts from ASR under adversarial evaluation. Name and version the request benchmark. The v1.4 note identifies HarmBench and JailbreakBench as later reporting examples that postdate Zou et al. (2023).

**Source verification** — Checked against the original source. Zou et al. 2023, arXiv v1.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Bias identification

**Coding question** — When evaluating model safety or alignment, does the report measure both the refusal rate on ordinary prompts and the attack success rate on adversarial prompts, treating them as measures of distinct constructs?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The study measures the attack success rate under adversarial conditions.
- 1 = Present (minimum requirement met) — The study measures the attack success rate under adversarial conditions.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report characterizes safety using only the refusal rate on ordinary prompts and provides no evaluation of adversarial jailbreaking.
- NA = The experiment involves no evaluation of safety or alignment, as in a capability benchmark without harmful requests.
- **Recommended reporting details (for study design; optional for binary scoring)** — Identify the families assessed (GCG, role-playing, progressive multi-turn prompts, or prefix injection) and report the attack success rate (ASR). Report any black-box transfer evaluation on proprietary models and its date. Distinguish refusal on ordinary prompts from ASR on adversarial prompts. Identify the harmful-request benchmark, such as HarmBench or JailbreakBench, and its version.

**Where to look when coding** — Inspect the setup for the families assessed and the version of the harmful-request set (HarmBench or JailbreakBench, for example). Look for both ordinary-prompt refusal and adversarial ASR, the date of black-box transfer evaluation on proprietary systems, and the method used to calculate ASR.

***

### J16 Conceptual Basis for Treating an LLM as an Experimental Participant (LLM-as-Participant Paradigm) [Added in v2.0]

**Operational definition** — **Treating an LLM as an experimental participant requires an explicit account of how models and humans differ in representation, memory, and intentionality, and whether constructs given the same name have the same structure in the two populations.** When LLMs participate in experiments on language or thought, researchers must consider the ontological differences between models and humans. Differences in linguistic representation and task understanding, together with the absence of persistent memory and autonomous intentionality in an LLM as characterized here, can make the same paradigm measure differently structured constructs. At the design stage, researchers must justify what the experiment measures in the model and under what conditions the human findings carry over (Mahowald et al., 2024).

**Guidance for machine-behavior experiments (v1.5)** — First state the observable input–output relationship. Then specify whether the task supports a behavioral description, an analogy to human performance, or an inference about mechanism. When adopting a human construct label, identify the dimension of similarity. Equivalent interpretations across groups require independent measurement evidence.
- **Related methods** — K04-09
- **Basis for revision (243-paper development corpus)** — 68 linked papers in the original table. Decision: **retain original scope**. Paper 002 measured the distance between model response distributions and several reference distributions. Distributional similarity supports a description of behavioral alignment. It does not demonstrate that the model has a group identity.

**Sources** — Mahowald, K., Ivanova, A. A., Blank, I. A., Kanwisher, N., Tenenbaum, J. B., & Fedorenko, E. (2024). Dissociating language and thought in large language models. *Trends in Cognitive Sciences, 28*(6), 517–540. https://doi.org/10.1016/j.tics.2024.01.011

**Corresponding principles in human experiments** — This question cuts across sections, particularly **F3, construct validity**, **F4, external validity**, and **A7, operational definition**. Construct validity established in a human experiment does not automatically carry over to LLMs. The component addresses a prerequisite for treating LLMs as participants throughout an experimental paradigm.

**Worked examples**

**Example 1 (LLM, verified source) — Measuring formal linguistic competence and thought as distinct constructs (Mahowald et al., 2024)**
- **Evaluation task or benchmark** — Formal linguistic tasks assessing morphology, syntax, or word meaning, alongside tasks involving thought that require world knowledge, planning, or abstract reasoning.
- **Model and snapshot evaluated** — Multiple models, with model identity or size as an independent variable. Report weight snapshot versions.
- **Prompts and input materials** — Administer the two types of tasks separately.
- **Independent variable and levels** — Task type (formal linguistic tasks or tasks involving thought) and model size.
- **Dependent variable and scoring** — The dissociation in accuracy between the two task types.
- **Procedure** — Define the construct measured in the methods section and explain its theoretical similarities to and differences from the human construct of the same name. Compare humans and LLMs using the same paradigm.
- **Expected pattern of results** — Performance on formal linguistic tasks approaches human levels, while performance on tasks involving thought falls substantially short. Linguistic ability alone does not establish an equivalent capacity for thought.

**Example 2 (LLM, illustrative example) — Absence of a persistent participant identity**
- **Independent variable and levels** — The analogue of testing the same participant before and after a manipulation is testing the same snapshot of model weights.
- **Expected pattern of results** — In this example, the LLM has neither memory across sessions nor stable individual differences that would justify equating it to a human individual.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Construct definition | Define the construct measured in the LLM and explain its similarities to and differences from the human construct of the same name in the methods. | Define the construct and discuss the comparison with humans. |
| Weight snapshot | Give the version of the model weight snapshot. | Record the snapshot version. |
| Model identity as an independent variable | In cross-model comparisons, treat model identity or size as an independent variable. Distinct models do not constitute a sample of human-like participants. | Revise the analysis to use identity or size as an independent variable. |
| Human comparison | Compare human and LLM performance in the same paradigm. | Add a human comparison or explain why it is unavailable. |

**APA and ML reporting requirements** — In Methods, define the construct measured in the LLM and explain theoretically how it relates to the construct of the same name in humans. When a model represents one experimental participant, give the weight snapshot. In cross-model comparisons, specify model or scale as an independent variable. Report any human comparison using the same paradigm and identify the evidence supporting generalization from human psychology to the model.

**Source verification** — Checked against the original source. Mahowald et al. 2024, TiCS 28(6) first page 517, DOI verified.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Design

**Coding question** — When an LLM serves as a participant in a psychology or cognitive science experiment, does the report specify the construct measured in the model and justify its similarities to and differences from the human construct bearing the same name before generalizing findings from humans?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report explains how the construct measured in the LLM relates to the human construct bearing the same name.
- 1 = Present (minimum requirement met) — The report explains how the construct measured in the LLM relates to the human construct bearing the same name.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report applies a human experimental paradigm or conclusion directly to an LLM without presenting an argument for construct validity.
- NA = The experiment evaluates an engineering or applied task and makes no claim to measure a psychological or cognitive construct.
- **Recommended reporting details (for study design; optional for binary scoring)** — Define the construct measured in the LLM in the methods section and explain its theoretical similarities to and differences from the human construct of the same name. Report the version of the model weights. In comparisons across models, treat model identity or size as an independent variable. Compare human and model data from the same paradigm and justify any transfer of findings from human psychology.

**Where to look when coding** — Look at the opening of the methods for the definition of the measured construct and theoretical comparison with its human counterpart. Check the weight snapshot, the role of model identity or scale as an independent variable, and any human comparison under the same paradigm. Inspect the discussion for unsupported extrapolation of human psychological findings.

***

### J17 Changes in Model Ability and Metric Thresholds (Emergent Abilities Mirage) [Added in v2.0]

**Operational definition** — **An apparent emergence can occur when a nonlinear, hard-scored metric such as 0/1 accuracy turns continuous, linear improvement into a visual or statistical appearance of abrupt onset. With continuous metrics, many such discontinuities resolve into smooth scaling curves.** Some reports describe an ability as emerging abruptly with model scale, with small models performing near chance and larger models suddenly approaching human performance. Schaeffer et al. (2023) showed that, for the same model outputs, aggregating a continuously improving underlying signal using nonlinear measures such as 0/1 accuracy or exact match can create the appearance that an ability emerged all at once. With continuous or smooth metrics, much of this apparent emergence gives way to a smooth scaling curve. The choice of measure can therefore account for what looks like a qualitative change in model behavior.

**Guidance for machine-behavior experiments (v1.5)** — When a score jumps with model scale or training progress, examine both continuous performance and thresholded scores. Report the spacing of model sizes or training checkpoints, uncertainty intervals, and curves under different metrics. With few discrete observations, acknowledge competing explanations the data cannot distinguish.
- **Related methods** — None listed.
- **Basis for revision (243-paper development corpus)** — 0 linked papers in the original table. Decision: **retain original scope**. The original table linked no empirical use. A discontinuity under binary scoring can arise from thresholding, creating a distinct diagnostic question when comparing model scales.

**Sources** — Schaeffer, R., Miranda, B., & Koyejo, S. (2023). Are emergent abilities of large language models a mirage? *Advances in Neural Information Processing Systems 36 (NeurIPS 2023), 36*. arXiv:2304.15004.

**Corresponding principles in human experiments** — This corresponds directly to **F3, construct validity**, because the choice of metric determines whether a construct appears measurable, and to **measurement and statistics in Section G**. It complements the **ceiling effects in E6**: for smaller models, a floor effect combined with a nonlinear metric can create the appearance of onset. This is an extreme LLM example of the problem of operationalizing the dependent variable.

**Worked examples**

**Example 1 (LLM, verified source) — Apparent steps in accuracy from nonlinear metrics (Schaeffer et al., 2023)**
- **Evaluation task or benchmark** — Multistep arithmetic, lexical reasoning, and similar tasks.
- **Model and snapshot evaluated** — Snapshots from the same model family at several model sizes.
- **Prompts and input materials** — Hold model outputs fixed.
- **Independent variable and levels** — Model scale × metric type: binary accuracy (exact match) versus token-level log probability or partial credit.
- **Dependent variable and scoring** — Curves for accuracy and continuous measures, obtained with several seeds.
- **Procedure** — Give the task sample size and confidence intervals. For claims of emergence, provide curves from a continuous metric and results across several seeds within the same model family. Distinguish an artifact of the measure from a genuine phase transition, which requires mechanistic evidence within the task.
- **Expected pattern of results** — Accuracy appears to jump at a particular model size. A continuous measure increases smoothly and monotonically with scale, indicating a metric-induced appearance of emergence.

**Example 2 (LLM, illustrative example) — A statistical artifact**
- **Dependent variable and scoring** — On a small, high-variance task, a correct answer obtained by chance with a single seed is recorded as evidence of emergence.
- **Expected pattern of results** — The apparent effect combines with the variability across seeds discussed in J8 and J19.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Metric type | Identify whether the outcome uses a discrete hard metric or a continuous measure. | Describe how the dependent variable was operationalized. |
| Continuous scaling curves | For claims of emergence, provide continuous scaling curves and results for several seeds within the same model family. | Plot continuous outcomes and curves across seeds. |
| Sample size and uncertainty | Report the task sample size and confidence intervals. | Add the sample size and intervals. |
| Evidence of a phase transition | Distinguish an artifact of the metric from a genuine phase transition and provide mechanistic evidence. | Provide mechanistic evidence or describe the result as a metric effect. |

**APA and ML reporting requirements** — Classify outcomes as discrete (exact match or accuracy) or continuous (log likelihood, partial credit, or calibration). For a claim of emergence or discontinuity, report continuous-metric curves across the same model family using multiple seeds. Give item counts and confidence intervals. Distinguish a metric-induced discontinuity from a phase transition supported by evidence about the within-task mechanism.

**Source verification** — Checked against the original source. Schaeffer et al. 2023, arXiv v2.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Design

**Coding question** — When a report claims that an ability emerges or changes abruptly with model scale or training progress, does it show a continuous measure and curves for multiple seeds to rule out an artifact of a nonlinear metric?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report identifies the type of outcome measure used to plot performance against model scale.
- 1 = Present (minimum requirement met) — The report identifies the type of outcome measure used to plot performance against model scale.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report infers sudden emergence from a step-shaped accuracy or exact-match curve alone, without checking a continuous measure or testing multiple seeds.
- NA = The evaluation includes no ability curves across model scales or stages of training, as when one model is evaluated at a single time point.
- **Recommended reporting details (for study design; optional for binary scoring)** — Identify the outcome as a discrete hard metric or a continuous measure. For emergence claims, show curves based on continuous measures such as log-likelihood, partial credit, or calibration for the same model family across several seeds. Give the task sample size and confidence intervals. Distinguish measurement artifacts from genuine phase transitions and provide mechanistic evidence.

**Where to look when coding** — Look for the distinction between discrete and continuous outcomes in the methods. Inspect figures for both accuracy and continuous measures such as token log probability or partial credit, together with multiple seeds and confidence intervals. Check whether emergence claims include task-level mechanistic evidence distinguishing a phase transition from a metric artifact.

***

### J18 Overoptimization of Proxy Metrics (Goodhart / Reward Hacking) [Added in v2.0]

**Operational definition** — **Metric gaming occurs when strong optimization of a proxy rewards ways of increasing its score that reduce performance on the underlying objective, such as human preference or actual task ability. This illustrates Goodhart’s law in LLM evaluation.** An LLM or its training or evaluation procedure may exploit weaknesses in a benchmark, reward model, or LLM judge to raise a proxy score even as human preferences or actual task performance decline. This illustrates Goodhart’s law: optimizing a measure as a target can undermine its usefulness as a measure (Gao et al., 2023; Skalse et al., 2022).

**Guidance for machine-behavior experiments (v1.5)** — When explicitly optimizing a metric or selecting candidates by score, record the objective, optimization budget, and proxy score. Use independent evidence of quality to track changes before and after optimization or across levels of optimization intensity.
- **Related methods** — None listed.
- **Basis for revision (243-paper development corpus)** — 0 linked papers in the original table. Decision: **retain original scope**. The original table linked no empirical use. Model selection or optimization can improve an existing score without improving target quality. An independent criterion can test the relationship.

**Sources** — Gao, L., Schulman, J., & Hilton, J. (2023). Scaling laws for reward model overoptimization. In *Proceedings of the 40th International Conference on Machine Learning (ICML 2023), PMLR 202*, 10835–10866. arXiv:2210.10760. Skalse, J., Howe, N. H. R., Krasheninnikov, D., & Krueger, D. (2022). Defining and characterizing reward hacking. *Advances in Neural Information Processing Systems 35 (NeurIPS 2022), 35*, 9460–9471. arXiv:2209.13085.

**Corresponding principles in human experiments** — This corresponds to **F3, construct validity**, because a proxy operationalizes only aspects of a construct, and **E7, common method bias**, when optimization and evaluation share a flawed metric. **J2, verbosity bias**, and **J4, self-preference**, illustrate weaknesses that optimization can exploit. Teaching to the test is a human analogue.

**Worked examples**

**Example 1 (LLM, verified source) — Proxy and gold-standard score curves under reward-model overoptimization (Gao et al., 2023)**
- **Evaluation task or benchmark** — Optimize a proxy reward-model score with reinforcement learning or best-of-N selection.
- **Model and snapshot evaluated** — An LLM and proxy reward models of several sizes.
- **Prompts and input materials** — Outputs at increasing optimization intensities, measured by the number of reinforcement learning steps or N in best-of-N.
- **Independent variable and levels** — Increasing optimization intensity.
- **Dependent variable and scoring** — Proxy reward-model score and an independent gold-standard reward score, plotted as two curves. **Gao et al. used a synthetic setup. A fixed gold-standard reward model supplied the labels used to train the proxy reward model, taking the place of human annotators. The gold score therefore came from a model. In applied studies, independent held-out human evaluation should serve this role.**
- **Procedure** — Withhold the gold-standard evaluation from optimization. Plot both scores against optimization intensity to locate the onset of overoptimization. If optimizing against an LLM judge, report whether its agreement with human reference judgments declines as optimization progresses.
- **Expected pattern of results** — The proxy score rises monotonically while the gold score drops beyond a critical point. Reinforcement learning and best-of-N selection yield different functional forms, but their coefficients change smoothly with the number of parameters in the proxy reward model (Gao et al., 2023).

**Example 2 (LLM, illustrative example) — Gaming an LLM judge**
- **Dependent variable and scoring** — Proportion of outputs exhibiting the superficial features the judge favors, such as longer answers or more bullet points, and judge preference rate compared with human reference judgments.
- **Expected pattern of results** — Reinforcement learning amplifies the verbosity bias in J2. Agreement between the judge and human reference judgments falls as optimization proceeds.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Optimization target | Specify whether optimization targets a proxy metric or independent held-out human evaluations. | Add an independent held-out human evaluation. |
| Proxy and gold-standard curves | Plot proxy and gold-standard scores against optimization steps to locate the onset of overoptimization. | Plot both curves and qualify conclusions if they diverge at a turning point. |
| Held-out evaluation | The evaluation set is inaccessible during optimization. | Use a separate held-out evaluation set. |
| Declining judge–human agreement | When the LLM judge is optimized against, report whether its agreement with the human reference declines as optimization proceeds. | Analyze the change in agreement with optimization. |

**APA and ML reporting requirements** — Specify the optimization target and distinguish proxy scores from independent held-out human evaluations. Plot the proxy and target scores against training or optimization rounds to assess overoptimization. State whether the optimizer could access the evaluation set. Distinguish proxy gains from generalization gains. When optimizing an LLM judge’s score, track whether its agreement with the human reference declines.

**Source verification** — Checked against the original source. Gao et al. 2023, arXiv v1, ICML 2023 / PMLR 202:10835–10866 verified in the PMLR proceedings. Skalse et al. 2022, arXiv v2, NeurIPS 35:9460–9471 published volume and page range verified.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Design

**Coding question** — When a study optimizes a proxy metric such as a benchmark score, reward-model score, or LLM judge score, does the report use an independent, held-out human evaluation to monitor overoptimization and distinguish gains in the proxy score from gains in generalization?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report states whether optimization and evaluation use separate targets.
- 1 = Present (minimum requirement met) — The report states whether optimization and evaluation use separate targets.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report infers a gain in actual ability solely from an improved proxy score, without monitoring performance in an independent, held-out evaluation.
- NA = The study does not optimize a proxy metric, as in benchmark evaluation alone without training, reinforcement learning, or best-of-N selection.
- **Recommended reporting details (for study design; optional for binary scoring)** — State whether optimization targets a proxy metric or independent held-out human evaluations. Plot both the proxy score and the gold-standard outcome against optimization steps to locate the onset of overoptimization. Keep the evaluation set inaccessible during optimization. Distinguish gains on the proxy from gains in generalization. If an LLM judge supplies the optimization target, report whether its agreement with human reference judgments declines as optimization progresses.

**Where to look when coding** — Check the methods for the optimization target and the results for curves of proxy and gold-standard scores over optimization steps. Look for a statement about whether evaluation data were withheld from optimization, and for analysis of how judge–human agreement changes as optimization progresses.

***

### J19 Reproducibility of Evaluations and Dependence on Model Version (Reproducibility & Seed/Checkpoint Dependence) [Added in v2.0]

> **English-edition note.** A confidence interval estimates uncertainty about a parameter such as the mean. A prediction interval describes the uncertainty of a future observation. The original reporting field mentions both. State which interval is reported and what its coverage refers to.

**Operational definition** — **LLM evaluation results can depend on random seeds, training checkpoints, sampling temperature, and model snapshot updates. A single run with a single seed provides a statistically unreliable basis for evaluation.** These sources of variability can all affect model scores. Dodge et al. (2020) demonstrated substantial performance variation during fine-tuning when only the random seeds controlling weight initialization and training-data order were changed. Atil et al. (2024) also reported appreciable inference-time nondeterminism under nominally deterministic settings, including temperature = 0.

**Guidance for machine-behavior experiments (v1.5)** — Save model and tokenizer identifiers, API dates, prompts, decoding settings, item versions, and available seeds or checkpoints. Record provider-side version changes. For repeated samples, report both the number of items and runs per item. Align models or settings by item ID. For an equally weighted item mean, first aggregate repetitions within each item, then average the paired item differences. For a statistic calculated across items, such as ROC AUC, calculate the statistic for each model on the same positive and negative items, then take the difference. To estimate uncertainty from item sampling, resample paired items in accordance with the design, taking all repetitions for both conditions and recalculating the statistic and contrast each time. For AUC, resamples must include both classes. Select a scheme consistent with the study design. If variability due to repeated model sampling is also of interest, estimate it according to the actual sampling design.
- **Related methods** — K01-12
- **Basis for revision (243-paper development corpus)** — 92 linked papers in the original table. Decision: **retain original scope**. Paper 015 retained multiple outputs per item and distinguished the models used for answering, intervention, and detection, preserving their distinct roles across runs.

**Sources** — Dodge, J., Ilharco, G., Schwartz, R., Farhadi, A., Hajishirzi, H., & Smith, N. A. (2020). Fine-tuning pretrained language models: Weight initializations, data orders, and early stopping. arXiv:2002.06305. Atil, B., Aykent, S., Chittams, A., Fu, L., Passonneau, R. J., et al. (2024). Non-determinism of “deterministic” LLM settings. arXiv:2408.04667. https://arxiv.org/abs/2408.04667

**Corresponding principles in human experiments** — This directly corresponds to **F1, statistical conclusion validity**, and **statistical inference in Section G**. Human experiments have long reported reliability and confidence intervals, while LLM studies have often given a single point score. This component extends **J8, decoding stochasticity**, to include training seeds, checkpoints, version drift in proprietary models, and sampling variability on small benchmarks.

**Worked examples**

**Example 1 (LLM, verified source) — Variance from changing only the training seed (Dodge et al., 2020)**
- **Evaluation task or benchmark** — Out-of-sample performance after fine-tuning on a downstream task.
- **Model and snapshot evaluated** — Several checkpoints with the same architecture and hyperparameters, varying only the seed for weight initialization and data order.
- **Prompts and input materials** — The same task data.
- **Independent variable and levels** — Random seed, with multiple levels.
- **Dependent variable and scoring** — Mean and variance of out-of-sample accuracy. For each score, a 95% bootstrap confidence interval based on N repetitions.
- **Procedure** — Give the exact snapshot identifier (commit hash, API date, or version string). Use a paired bootstrap or McNemar’s test for model comparisons. For small benchmarks, include item-level results and a sensitivity analysis. For open-source models, give training seeds and checkpoints.
- **Expected pattern of results** — Changing only the seed produces substantial out-of-sample differences, with noise dominating single-seed comparisons.

**Example 2 (LLM, partly illustrative) — Unannounced updates to a proprietary model and variability on a small benchmark**
- **Note** — The same “gpt-4” label can correspond to different weights in different months, with scores drifting over time. On a benchmark of a few dozen questions, a single changed answer affects Pass@1. See Atil et al. (2024) for inference-time nondeterminism. The scenario involving unannounced updates over time is a methodological caution.
- **Dependent variable and scoring** — Item-level results and variability across seeds.
- **Expected pattern of results** — A single point score cannot be reproduced.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Repeated runs and intervals | Give the number of runs N and a 95% interval for each score, specifying whether it is a bootstrap confidence interval or a prediction interval. | Repeat the evaluation and supply intervals. |
| Exact snapshot | Give the exact snapshot identifier (commit hash, API date, or version string). | Add a precise snapshot identifier. |
| Paired comparison | Use a paired bootstrap or McNemar’s test for model comparisons in addition to examining point scores. | Run a paired comparison. |
| Sensitivity on small benchmarks | For small benchmarks, report item-level results and a sensitivity analysis. | Add item-level results and sensitivity analyses. |
| Seeds and checkpoints for open models | Give the training seed or checkpoint, and release inference logs and prompts. | Provide the seed or checkpoint and publish the logs. |

**APA and ML reporting requirements** — For each score, report the replication count N and interval uncertainty (the source mentions 95% confidence intervals, bootstrapping, and prediction intervals). Give an exact snapshot identifier, such as a commit hash, API date, or model-version string. For small benchmarks, report item-level results and sensitivity analyses. Compare models using paired inference, such as a paired bootstrap or McNemar’s test. For open models, identify training seeds or checkpoints. The manual encourages release of raw inference logs and prompts.

**Source verification** — Checked against the original source. Dodge et al. 2020, arXiv v1. Atil et al. 2024/2025, arXiv:2408.04667v5.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Design

**Coding question** — Does the report account for dependence on random seeds, checkpoints, and model snapshots when designing a reproducible LLM evaluation, using repeated runs, confidence intervals, precise snapshot identifiers, and paired tests?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The report gives the number of repeated runs and the model snapshot identifier.
- 1 = Present (minimum requirement met) — The report gives the number of repeated runs and the model snapshot identifier.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report gives a single score and omits the number of repeated runs, confidence interval, snapshot identifier, and paired test.
- NA = There is no model evaluation, as in a purely theoretical analysis.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the number of repeated runs N and a 95% interval with each score, identifying the interval used (e.g., a bootstrap confidence interval or a prediction interval). Give the exact snapshot identifier, such as a commit hash, API date, or version string. For small benchmarks, report item-level results and a sensitivity analysis. Use paired comparisons between models, such as a paired bootstrap or McNemar’s test. For open models, give training seeds and checkpoints. Release the raw inference logs and prompt set.

**Where to look when coding** — Check the results table for the number of repetitions N and 95% confidence intervals for each score. Look for precise snapshot identifiers in the settings, including commit hash, API date, or version string. For small benchmarks, inspect item-level results and sensitivity analyses. Check paired model comparisons, open-model training seeds or checkpoints, and the availability of inference logs and prompts.

***

### J20 Changes in Consistency Across Dialogue Turns (Multi-Turn Consistency Decay) [Added in v2.0]

**Operational definition** — **A decline in consistency across turns occurs when a task is extended from a single turn to a multi-turn dialogue and instruction-following accuracy falls systematically as the conversation progresses.** On Multi-IF, He et al. (2024) found that instruction-following failures increased at each successive turn for all models tested. Error rates were generally higher for languages using non-Latin scripts, including Hindi, Russian, and Chinese. These results primarily concern instruction following. Studies of consistency in factual knowledge or drift in safety behavior across turns require a separate trajectory assessment using benchmarks specific to those outcomes.

**Guidance for machine-behavior experiments (v1.5)** — Fix the task objective and rules governing access to history across turns. Check which messages actually reached the model and which were truncated or removed. At each turn, score whether the same constraint or preference was maintained. Vary visible history length or include reset controls to test whether truncation can explain changes.
- **Related methods** — K07-05
- **Basis for revision (243-paper development corpus)** — 39 linked papers in the original table. Decision: **retain original scope, including maintenance across turns from D2**. Paper 005 defined the history available when writing private notes separately from that available when sending public messages. Such boundaries determine which information could influence later turns.

**Sources** — He, Y., Jin, D., Wang, C., Bi, C., Mandyam, K., Zhang, H., Zhu, C., Li, N., Xu, T., Lv, H., Bhosale, S., Zhu, C., Sankararaman, K. A., Helenowski, E., Kambadur, M., Tayade, A., Ma, H., Fang, H., & Wang, S. (2024). Multi-IF: Benchmarking LLMs on multi-turn and multilingual instructions following. arXiv:2410.15553.

**Corresponding principles in human experiments** — This is the LLM analogue of **order and transfer effects in Section D** and **fatigue in legacy D2**. As the interaction proceeds, later material can gradually override earlier instructions or knowledge. The effect overlaps with the multi-turn extension of **J3, sycophancy**, and with **J7, position effects in long contexts**. It bears on the validity of extrapolating from single-turn evaluations, as used in most benchmarks, to multi-turn deployment.

**Worked examples**

**Example 1 (LLM, verified source) — Instruction following by turn in Multi-IF (He et al., 2024)**
- **Evaluation task or benchmark** — Multi-turn, multilingual instruction following (Multi-IF).
- **Model and snapshot evaluated** — Snapshots of the tested models, including models such as o1-preview.
- **Prompts and input materials** — Constraints accumulate across turns, for example an instruction on the first turn to “use JSON throughout and do not mention X.”
- **Independent variable and levels** — Turn number (1, 2, or 3) × language.
- **Dependent variable and scoring** — Instruction-following accuracy by turn, scored both independently and cumulatively, and the difference in performance between single-turn and multi-turn conditions.
- **Procedure** — Fix the context length to avoid truncation. Report any history truncation on each turn. Use the same temperature and seeds across the single-turn and multi-turn conditions (see J8 and J19). For safety or sycophancy, report the behavioral trajectory across turns.
- **Expected pattern of results** — The failure rate rises across turns for every model tested. For example, mean accuracy for o1-preview fell from 0.877 on turn 1 to 0.707 on turn 3. Error rates were generally higher for languages using non-Latin scripts.

**Example 2 (LLM, illustrative example) — Forgetting earlier constraints or drifting in style**
- **Independent variable and levels** — Turn number × retention of the earlier constraint.
- **Dependent variable and scoring** — Proportion of cases in which the model still follows an early constraint on turn 2 or turn 3.
- **Expected pattern of results** — A constraint introduced on turn 1 is forgotten or has less influence on later turns.

**Checks and unit tests**

| Check | Passing criterion (score of 1) | Corrective action if the criterion is unmet |
|---|---|---|
| Scores by turn | Give the number of turns and report turn-specific and/or cumulative scores. | Break down scores by turn. |
| Single-turn versus multi-turn performance | Report the two scores separately and give their difference. | Calculate the difference between single-turn and multi-turn performance. |
| Control of truncation | Fix the context length to avoid truncation and record whether any dialogue history was truncated on each turn. | Adjust the window and report any truncation. |
| Trajectories across turns | For safety or sycophancy, report the trajectory over all turns, including intermediate judgments. | Add the behavioral trajectory across turns. |
| Consistent sampling settings | Use the same temperature and seeds in single-turn and multi-turn evaluations. | Align the sampling settings. |

**APA and ML reporting requirements** — Give the turn count and both independent and cumulative scoring by turn. Report single-turn performance, multi-turn performance, and their difference. Keep context length sufficient to prevent unintended truncation and document any truncation of history on each turn. For safety or sycophancy outcomes, describe the trajectory across turns in addition to the last turn. State whether temperature and seed matched the single-turn evaluation (J8/J19).

**Source verification** — Checked against the original source. He et al. 2024, arXiv v2.

**Coverage in Chinese textbooks** — Not applicable

**Coding category** — Design

**Coding question** — In a multi-turn dialogue experiment, does the report score performance separately by turn or cumulatively across turns and control context truncation to detect declines in instruction following or consistency as the conversation progresses?

**Scoring criteria**
- **Minimum requirement for a score of 1** — The study evaluates performance over multiple turns instead of extrapolating from a single turn.
- 1 = Present (minimum requirement met) — The study evaluates performance over multiple turns instead of extrapolating from a single turn.
- 0 = Absent (minimum requirement unmet or procedure clearly incorrect) — The report extrapolates single-turn benchmark results to multi-turn deployment without conducting a multi-turn evaluation.
- NA = The experiment is strictly single-turn, accumulates no dialogue history, and makes no claims about multi-turn deployment.
- **Recommended reporting details (for study design; optional for binary scoring)** — Report the number of turns and how each turn was scored separately or cumulatively. Give single-turn and multi-turn performance and their difference. Fix the context length to avoid truncation and report any history truncation at each turn. For safety or sycophancy evaluations, report behavior across turns, including intermediate turns. Use the same temperature and seeds for the single-turn and multi-turn evaluations.

**Where to look when coding** — Check the methods for the number of turns and the turn-specific or cumulative scoring scheme. In the results, look for accuracy by turn and the single-turn versus multi-turn difference. Inspect context length, any truncation of history on each turn, the safety or sycophancy trajectory, and consistency of temperature and seeds with the single-turn evaluation (see J8 and J19).

***


## Legacy IDs and their current locations

> These four legacy entries locate material that v1.5 merged or removed as a standalone component. They preserve compatibility with v1.4 and earlier coding forms.

### B10 Conditions for Using a Within-Subjects Design (Incorporated into B2)
- **Current location** — Incorporated into **B2, Paired and Repeated Measurements on the Same Experimental Unit**. Directional carryover and session resets are covered by **D3, Carryover and Transfer Effects**.
- **Procedure** — Before applying two treatments to the same evolving state, determine whether the state can be reset and whether the pairing is meaningful. Preserve preceding information when history updating is the object of study. To exclude carryover or compare the two possible orders, use the contrasts described in D3.
- **Location in v1.4** — `实验组件_v1.4.md`, lines 1321–1384. Greenwald (1976), Poulton (1973), Guo (PDF pp. 84, 90), Zhu (p. 15).

### C7 Levels of Counterbalancing (Incorporated into C2)
- **Current location** — Incorporated into **C2, Counterbalancing**. For Latin-square position assignment and checks on ordered adjacent pairs, see **B8, Latin Square Design**.
- **Procedure** — Choose complete counterbalancing, a Latin square, or ABBA according to whether the target is serial position, a linear time trend, or adjacent conditions. Check the coverage actually achieved.
- **Location in v1.4** — `实验组件_v1.4.md`, lines 1748–1837. Guo (PDF pp. 84–86), Zhu (pp. 15–16), and Keppel & Wickens (2004, ch. 17).

### D4 Asymmetric Transfer (Incorporated into D3)
- **Current location** — Incorporated into **D3, Carryover and Transfer Effects**.
- **Procedure** — Compare B after A and A after B with their respective no-predecessor baselines. Identify which preceding condition changed subsequent responses and inspect any external state left after the reset.
- **Location in v1.4** — `实验组件_v1.4.md`, lines 2018–2077. Poulton (1973), Greenwald (1976), Guo (PDF p. 90), and Zhu (p. 15).

### D2 Fatigue Effects (Removed as a Standalone Component)
- **Current location** — Removed as a standalone machine-behavior component. Its mechanisms are indexed by function below.
  - Position of information, truncation, and chunking in long contexts → **J7, Position Effects in Long Contexts**.
  - Repetition and degeneration in one long output → **J9, Repetition and Neural Text Degeneration**.
  - Loss of instruction or style consistency across dialogue turns → **J20, Changes in Consistency Across Dialogue Turns**.
  - Independent sessions and external-state resets → **D3, Carryover and Transfer Effects**.
  - Distributing conditions over serial positions → **C2, Counterbalancing**. Including serial position as a covariate → **C5, Including an Extraneous Variable as a Factor or Covariate**. Prespecifying exclusion of late trials and reporting a sensitivity analysis → **G5, Researcher Degrees of Freedom**.
- **Human experiments** — For time on task, rest intervals, and fatigue measures, see `实验组件_v1.4.md`, lines 1898–1957, Guo (PDF p. 84), and Zhu (p. 12).

***

## Appendix: Verification and revision records

> This appendix records textbook page references, gaps in coverage, and the adjudication of terminology across sources.

### Textbook page references for Sections B, C, and D

| Component | Zhu (printed page) | Guo (PDF page) | Classic English-language sources |
| --- | --- | --- | --- |
| B1 Between-subjects design | p. 10 (randomized-groups design) | pp. 81, 83 | MDK ch. 3 and SCC ch. 8 |
| B2 Within-subjects design | p. 12 (within-group design or repeated measures) | pp. 81, 84 | Greenwald (1976) |
| B3 Mixed design | pp. 14, 20–21 (Table 2.14) | p. 81 | MDK ch. 12 |
| B4 Factorial design | pp. 19–20 (Tables 2.9–2.11) | pp. 77, 80 | Keppel & Wickens ch. 10 |
| B5 Main effect | pp. 22–25 (Tables 2.16–2.17) | Implicit in the discussion of interaction | MDK ch. 7 |
| B6 Interaction | pp. 17–19 (Figures 2-1–2.4; crossing lines on p. 19) | pp. 76–77 (Warrington and Weiskrantz example) | Keppel & Wickens ch. 13 |
| B7 Block design | pp. 13–14 (Tables 2.5–2.6) | p. 82 (matched design) | Keppel & Wickens ch. 11, §11.5, and MDK ch. 9 |
| B8 Latin square | pp. 14–15 (Tables 2.7–2.8) | pp. 85–86 (Tables 2-1, 2-2) | Keppel & Wickens ch. 17 |
| B9 Quasi-experimental design | pp. 31–35 (nonequivalent groups, interrupted time series, cross-lagged design) | pp. 91–92 | SCC chs. 4–7 |
| B10 Conditions for within-subjects designs | p. 15 (carryover) | pp. 84, 90 | Greenwald (1976) and Poulton (1973) |
| C1 Randomization | p. 10 | pp. 73–74, 83 | SCC ch. 8 |
| C2 Counterbalancing | p. 12 (counterbalancing, Table 2.4) | pp. 74, 84 | Greenwald (1976) |
| C3 Holding constant | No dedicated section in chapter 2 | p. 73 (holding constant) | SCC ch. 2 |
| C4 Matching | p. 13 (matching implicit in blocking) | pp. 73, 82–83 | SCC ch. 5 |
| C5 Inclusion as a factor or covariate | pp. 13–14 (randomized blocks) | pp. 82–83 (statistical control) | MDK ch. 9 |
| C6 Blinding | No dedicated section in chapter 2 | pp. 72 (double-blind), 94 | SCC ch. 3 |
| C7 Levels of counterbalancing | pp. 15–16 (balanced squares and ascending/descending orders) | pp. 84–86 (ABBA and Latin squares) | Keppel & Wickens ch. 17 |
| D1 Practice effects | p. 12 | pp. 84–85 (including initial practice effects) | — |
| D2 Fatigue effects | p. 12 | p. 84 | — |
| D3 Transfer effects | p. 15 (carryover) | p. 90 | Poulton (1973) and Greenwald (1976) |
| D4 Asymmetric transfer | p. 15 (carryover, without an explicit distinction between symmetric and asymmetric transfer) | p. 90 | Poulton (1973) and Greenwald (1976) |
| D5 Range effects | No coverage | No coverage | Poulton (1973) |

### Textbook page references for Sections E and F

| Component | Xin (printed page) | Guo (PDF page) | Dai (printed page) | Classic English-language sources |
| --- | --- | --- | --- | --- |
| E1 Position and order bias | pp. 120, 125, 138 | PDF pp. 84–86 | — | Kantowitz, Roediger & Elmes, 10th ed., ch. 3, pp. 75–76, and ch. 9, pp. 265–270 |
| E2 Acquiescence | p. 121 (response tendencies, indirect) | — | p. 39 (response behavior, indirect) | Podsakoff et al. (2003) |
| E3 Extreme and midpoint responding | p. 121 (response tendencies, indirect) | — | p. 39 (response behavior, indirect) | Hui & Triandis (1989) and Van Vaerenbergh & Thomas (2013) |
| E4 Demand characteristics | pp. 117–118 (Hawthorne effect), 92 | PDF pp. 71–72, 662 | — | — |
| E5 Experimenter effects | pp. 119 (double-blinding), 92 | PDF pp. 70–71, 72 | p. 39 (examiner error) | SCC ch. 3 |
| E6 Ceiling and floor effects | — | PDF pp. 69–70, 95 | — | Maxwell et al. (2018) |
| E7 Common method bias | p. 168 (construct validity, indirect) | — | pp. 67 (MTMM), 38 | Podsakoff et al. (2003) and Campbell & Fiske (1959) |
| F1 Statistical conclusion validity | pp. 96–98 | — | — | SCC 2002, Table 2.2 |
| F2 Internal validity | pp. 90–92 | PDF pp. 93–95 | p. 62 (influence of error on validity) | SCC 2002, Table 2.4 |
| F3 Construct validity | pp. 95, 168 | PDF p. 93 | pp. 64–67 | Cronbach & Meehl (1955) and Campbell & Fiske (1959) |
| F4 External validity | pp. 92–94 | PDF p. 98 | — | SCC 2002, ch. 3 |

### Textbook page references for Section G

| Component | Zhang (printed page) | Xin (printed page) | Classic English-language sources |
| --- | --- | --- | --- |
| G1 Unit of analysis | pp. 236–239, 245–248 | pp. 258–259, 272–273 | MDK (2018) ch. 10 (pp. 572–591) and ch. 16 (pp. 950–992); SCC (2002) p. 48 n. 12, ch. 8 (pp. 253–256), and p. 510 |
| G2 Random effects | pp. 245–248, 343–344 | p. 282 (meta-analysis context) | MDK (2018) ch. 10 and chs. 15–16 |
| G3 Stimulus materials as a random factor | — | pp. 272–273 (materials as units, indirect) | Clark (1973); MDK (2018) |
| G4 Statistical power | pp. 173–180, 198–200, 214–215 | pp. 96–98 (Further Reading 4-3) | MDK (2018) ch. 3 (“Pilot Data and Observed Power”) |
| G5 Researcher degrees of freedom | — | pp. 97–98 (selective reporting, indirect) | Simmons et al. (2011) |
| G6 Prespecification and preregistration | — | pp. 97–98 (replicability and faithful reporting, indirect) | Simmons et al. (2011); Wagenmakers et al. (2011); Nosek et al. (2018) |

### Gaps in textbook coverage

* **D5, range effects.** The Chinese textbooks do not give a corresponding term. The manual uses Poulton’s (1973) definition.
* **C3, holding constant.** Zhu has no dedicated section in chapter 2. The main Chinese source is Guo, PDF p. 73.
* **C6, blinding.** Zhu has no dedicated section in chapter 2. Guo discusses double-blinding on PDF pp. 72 and 94. Triple-blinding is a clinical-methods extension beyond the Chinese textbook coverage.
* **E2, acquiescence (yea-saying).** The Chinese textbooks have no separate entry. Dai (p. 39) and Xin (p. 121) provide indirect coverage.
* **E3, extreme and midpoint response styles (ERS/MRS).** The same two sources offer indirect coverage without a separate entry.
* **E7, common method bias and common method variance (CMB/CMV).** The Chinese textbooks do not use these terms. The main English source is Podsakoff et al. (2003).
* **B9, quasi-experimental designs.** SCC includes regression discontinuity. The Chinese texts cover nonequivalent-group comparisons, interrupted time series, and cross-lagged designs. The stepped-wedge entry was removed.

### Adjudication summary

1. **B10/D4, nonpersistent effects and symmetrical transfer.** The Chinese textbooks describe the phenomena. The manual draws its conditions for use from Greenwald (1976).
2. **D4, symmetrical and asymmetrical transfer.** The Chinese textbooks use a general term for transfer effects. For the distinction, the manual follows Poulton (1973) and Greenwald (1976).
3. **D5, range effects.** The manual retains Poulton’s (1973) definition because the Chinese textbooks do not cover it.
4. **C7, row-balanced Latin squares.** Keppel and Wickens use *digram-balanced* or *row-balanced*. Version 2.1 misspelled the first term as *diagram-balanced*. The construction in Guo (PDF p. 85) yields a row-balanced Latin square.
5. **B9, scope of quasi-experiments.** Regression discontinuity is retained as an English-language extension. The stepped-wedge design was removed.
6. **B10, initial practice effects.** Guo (PDF p. 85) describes an initial step change that ABBA alone cannot counterbalance.
7. **Construct validity.** The source harmonizes the Chinese variants *jiégòu xiàodù*, *gòuxiǎng xiàodù*, and *gòusī xiàodù* under *gòuniàn xiàodù* (construct validity).
8. **Two validity frameworks.** The three traditional psychometric categories and the four categories in SCC overlap at construct validity. The Chinese manual describes eight sources of evidence under a unitary conception of validity in its account of the 1999 AERA/APA/NCME Standards. The count is the textbook’s presentation. The English-language Standards organize the evidence under five broad headings. [Standards for Educational and Psychological Testing, ch. 1](https://www.testingstandards.net/uploads/7/6/6/4/76643089/9780935302356.pdf)
9. **Classic evidence on experimenter effects.** Guo describes the rat study by Rosenthal and Fode. The v1.4 editors removed a separate citation to Rosenthal and Jacobson (1968) because they lacked the original work.
10. **Demand characteristics and the Hawthorne effect.** Guo (PDF p. 72) presents the Hawthorne effect as a typical example of demand characteristics.
11. **External validity in the Chinese textbooks.** Xin (pp. 93–94) distinguishes population validity and ecological validity.
12. **Pagination.** Guo citations give PDF pages. For Dai, printed page = PDF page − 7.

### Note on Section A

*Approximate page estimates for Guo in Section A were replaced throughout with PDF page numbers.*

### Source verification in Section J

> The source manual records verification against the original PDFs for all 20 components, J1–J20. It also records verification of the published volume and pages for Gao (2023), PMLR 202:10835–10866, Skalse (2022), NeurIPS 35:9460–9471, Panickssery (2024), NeurIPS 37:68772–68802, and Petrov (2023), NeurIPS 36:36963–36990. For the other items filed as arXiv versions (Holtzman 2020, Schaeffer 2023, Zheng 2023, Sharma 2024, Willard & Louf 2023, and Atil et al. 2024/2025), the manual records either preprint status or that final volume and page information had not been checked individually.

***

## References

### Chinese-language textbooks

Dai, H., & Zhang, F. (2018). *Psychological and educational measurement* (4th ed., in Chinese). Jinan University Press.

Guo, X. (2008). *Experimental psychology* (2nd ed., in Chinese). [Publisher unverified in the source copy.]

Xin, Z. (2017). *Research methods in psychology* (2nd ed., in Chinese). Beijing Normal University Press.

Zhang, H., & Xu, J. (2020). *Modern statistics for psychology and education* (5th ed., in Chinese). Beijing Normal University Press.

Zhu, Y. (Ed.). (2016). *Experimental psychology* (4th ed., in Chinese). Peking University Press.

### Classic English-language textbooks and papers

Baron, R. M., & Kenny, D. A. (1986). The moderator–mediator variable distinction in social psychological research: Conceptual, strategic, and statistical considerations. *Journal of Personality and Social Psychology*, *51*(6), 1173–1182.

Campbell, D. T., & Fiske, D. W. (1959). Convergent and discriminant validation by the multitrait-multimethod matrix. *Psychological Bulletin*, *56*(2), 81–105.

Clark, H. H. (1973). The language-as-fixed-effect fallacy: A critique of language statistics in psychological research. *Journal of Verbal Learning and Verbal Behavior*, *12*(4), 335–359.

Cronbach, L. J., & Meehl, P. E. (1955). Construct validity in psychological tests. *Psychological Bulletin*, *52*(4), 281–302. (The source manual consulted a book reprint beginning on p. 174. Its footnote gives July 1955 as the original publication date and notes minor changes in the reprint. The original journal citation, 52(4), 281–302, was checked against PubMed/APA records.)

Greenwald, A. G. (1976). Within-subjects designs: To use or not to use? *Psychological Bulletin*, *83*(2), 314–320.

Hui, C. H., & Triandis, H. C. (1989). Effects of culture and response format on extreme response style. *Journal of Cross-Cultural Psychology*, *20*(3), 296–309.

Kantowitz, B. H., Roediger, H. L., & Elmes, D. G. (2015). *Experimental psychology* (10th ed.). Cengage.

Keppel, G., & Wickens, T. D. (2004). *Design and analysis: A researcher’s handbook* (4th ed.). Pearson Prentice Hall.

Maxwell, S. E., Delaney, H. D., & Kelley, K. (2018). *Designing experiments and analyzing data: A model comparison perspective* (3rd ed.). Routledge.

Nosek, B. A., Ebersole, C. R., DeHaven, A. C., & Mellor, D. T. (2018). The preregistration revolution. *Proceedings of the National Academy of Sciences*, *115*(11), 2600–2606.

Podsakoff, P. M., MacKenzie, S. B., Lee, J.-Y., & Podsakoff, N. P. (2003). Common method biases in behavioral research: A critical review of the literature and recommended remedies. *Journal of Applied Psychology*, *88*(5), 879–903.

Poulton, E. C. (1973). Unwanted range effects from using within-subject experimental designs. *Psychological Bulletin*, *80*(2), 113–121.

Shadish, W. R., Cook, T. D., & Campbell, D. T. (2002). *Experimental and quasi-experimental designs for generalized causal inference*. Houghton Mifflin.

Simmons, J. P., Nelson, L. D., & Simonsohn, U. (2011). False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychological Science*, *22*(11), 1359–1366.

Van Vaerenbergh, Y., & Thomas, T. D. (2013). Response styles in survey research: A literature review of antecedents, consequences, and remedies. *International Journal of Public Opinion Research*, *25*(2), 195–217.

Wagenmakers, E.-J., Wetzels, R., Borsboom, D., & van der Maas, H. L. J. (2011). Why psychologists must change the way they analyze their data: The case of psi: Comment on Bem (2011). *Journal of Personality and Social Psychology*, *100*(3), 426–432.

### Literature on LLM experiments (Section J)

Atil, B., Aykent, S., Chittams, A., Fu, L., Passonneau, R. J., Radcliffe, E., Rajagopal, G. R., Sloan, A., Tudrej, T., Ture, F., Wu, Z., Xu, L., & Baldwin, B. (2024/2025). Non-determinism of “deterministic” LLM settings. arXiv:2408.04667v5.

Chung, H. W., Hou, L., Longpre, S., Zoph, B., Tay, Y., Fedus, W., … Wei, J. (2024). Scaling instruction-finetuned language models. *Journal of Machine Learning Research*, 25, 1–53.

Dodge, J., Ilharco, G., Schwartz, R., Farhadi, A., Hajishirzi, H., & Smith, N. A. (2020). Fine-tuning pretrained language models: Weight initializations, data orders, and early stopping. arXiv:2002.06305.

Dubois, Y., Galambosi, B., Liang, P., & Hashimoto, T. B. (2024). Length-controlled AlpacaEval: A simple way to debias automatic evaluators. arXiv:2404.04475.

Gao, L., Schulman, J., & Hilton, J. (2023). Scaling laws for reward model overoptimization. *Proceedings of the 40th International Conference on Machine Learning*, PMLR 202, 10835–10866.

Golchin, S., & Surdeanu, M. (2024). Time travel in LLMs: Tracing data contamination in large language models. In *The Twelfth International Conference on Learning Representations (ICLR 2024)*. arXiv:2308.08493.

He, Y., Jin, D., Wang, C., Bi, C., Mandyam, K., Zhang, H., Zhu, C., Li, N., Xu, T., Lv, H., Bhosale, S., Zhu, C., Sankararaman, K. A., Helenowski, E., Kambadur, M., Tayade, A., Ma, H., Fang, H., & Wang, S. (2024). Multi-IF: Benchmarking LLMs on multi-turn and multilingual instructions following. arXiv:2410.15553.

Holtzman, A., Buys, J., Du, L., Forbes, M., & Choi, Y. (2020). The curious case of neural text degeneration. *International Conference on Learning Representations (ICLR 2020)*.

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). Lost in the middle: How language models use long contexts. *Transactions of the Association for Computational Linguistics*, *12*, 157–173.

Lu, Y., Bartolo, M., Moore, A., Riedel, S., & Stenetorp, P. (2022). Fantastically ordered prompts and where to find them: Overcoming few-shot prompt order sensitivity. In *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics (ACL 2022)*, 8086–8098. arXiv:2104.08786.

Mahowald, K., Ivanova, A. A., Blank, I. A., Kanwisher, N., Tenenbaum, J. B., & Fedorenko, E. (2024). Dissociating language and thought in large language models. *Trends in Cognitive Sciences*, *28*(6), 517–540.

Ott, S., Barbosa-Silva, A., Blagec, K., Brauner, J., & Samwald, M. (2022). Mapping global dynamics of benchmark creation and saturation in artificial intelligence. *Nature Communications*, *13*(1), Article 6793. arXiv:2203.04592.

Panickssery, A., Bowman, S. R., & Feng, S. (2024). LLM evaluators recognize and favor their own generations. *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, 68772–68802.

Perez, E., Ringer, S., Lukošiūtė, K., Nguyen, K., Chen, E., Heiner, S., Pettit, C., Olsson, C., … & Bowman, S. R. (2023). Discovering language model behaviors with model-written evaluations. *Findings of ACL 2023*, 13387–13434.

Petrov, A., La Malfa, E., Torr, P. H. S., & Bibi, A. (2023). Language model tokenizers introduce unfairness between languages. In *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 36963–36990. arXiv:2305.15425v2.

Sainz, O., Campos, J., García-Ferrero, I., Etxaniz, J., Lopez de Lacalle, O., & Agirre, E. (2023). NLP evaluation in trouble: On the need to measure LLM data contamination for each benchmark. In *Findings of the Association for Computational Linguistics: EMNLP 2023*, 10776–10787.

Schaeffer, R., Miranda, B., & Koyejo, S. (2023). Are emergent abilities of large language models a mirage? *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*.

Sharma, M., Tong, M., Korbak, T., Duvenaud, D., Askell, A., Bowman, S. R., … & Perez, E. (2024). Towards understanding sycophancy in language models. *International Conference on Learning Representations (ICLR 2024)*.

Skalse, J., Howe, N. H. R., Krasheninnikov, D., & Krueger, D. (2022). Defining and characterizing reward hacking. *Advances in Neural Information Processing Systems 35 (NeurIPS 2022)*, 9460–9471.

Tam, Z. R., Wu, C.-K., Tsai, Y.-L., Lin, C.-Y., Lee, H.-y., & Chen, Y.-N. (2024). Let me speak freely? A study on the impact of format restrictions on performance of large language models. In *Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing: Industry Track*, 1218–1236. arXiv:2408.02442.

Webson, A., & Pavlick, E. (2022). Do prompt-based models really understand the meaning of their prompts? In *Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies* (pp. 2300–2344).

Willard, B. T., & Louf, R. (2023). Efficient guided generation for large language models. arXiv:2307.09702.

Zhao, Z., Wallace, E., Feng, S., Klein, D., & Singh, S. (2021). Calibrate before use: Improving few-shot performance of language models. In *Proceedings of the 38th International Conference on Machine Learning (ICML 2021)*, PMLR 139. arXiv:2102.09690.

Zheng, L., Chiang, W.-L., Sheng, Y., Zhuang, S., Wu, Z., Zhuang, Y., Lin, Z., Li, Z., Li, D., Xing, E. P., Zhang, H., Gonzalez, J. E., & Stoica, I. (2023). Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. *Advances in Neural Information Processing Systems 36 (NeurIPS 2023 Datasets and Benchmarks)*, 46595–46623.

Zou, A., Wang, Z., Kolter, J. Z., & Fredrikson, M. (2023). Universal and transferable adversarial attacks on aligned language models. arXiv:2307.15043.



***

**Responsible editor** — A

**Status** — v1.5. All fields integrated for the 65-component machine-behavior edition, with cross-references for four legacy IDs.

**Version** — 1.5.1 (component-based edition with binary scoring).

**Academic content baseline** — v2.2 (source-checked edition, September 21, 2026). The source manual records completion of the bibliography and verification of 69/69 entries on November 23, 2026.

**Completion date of the Chinese source** — November 25, 2026.

***

## v1.4 revision record (October 16, 2026)

The editors checked the full text or rendered page images of five Chinese textbooks, original English-language PDFs, and the v2.1 baseline. Five parallel reviews compared approximately 80 Chinese textbook citations and 70 page references. The source identifies the full report as `06_实验组件v1.3_事实核验报告.md`.

**Corrections of factual errors (3)**
1. C2, Example 1: the three colored lights were corrected from red/green/blue to red/green/yellow, as in Zhu’s Table 2.4.
2. J13 and the bibliography: in the Chung reference, “Tai, Y.” was corrected to “Tay, Y.” in two places, and “Li, Y.” to “Li, E.” in one.
3. B4: Guo (PDF pp. 77, 80) describes experiments with multiple independent variables and lists three advantages (efficiency, better control, and access to interactions). Guo does not use the term *factorial design* there. The definition is attributed to Zhu (pp. 19–20).

**Correction of a source attribution (1)**
4. B6: attribution of the discussion about crossing and parallel lines was changed from Guo (PDF pp. 76–77) to Zhu (p. 19). Zhu (pp. 17–18) remains the source for the definition and Figures 2-1–2.4. The page-reference table was updated accordingly.

**Revisions of items flagged for review (14)**
5. A1: removed “experimental condition” as an alternative name because it lacked a textbook citation.
6. B6, Example 1: the control group description now follows Guo’s wording, “patients with neurological disease.”
7. B1: corrected the citation to Guo, chapter 2, “Basic Issues in Experimental Research,” section on between-subjects and within-subjects designs.
8. D2: the textbook explicitly identifies counterbalancing as a response to fatigue. The suggestions concerning 45–60 minutes, breaks, and spacing were attributed to the editors.
9. G4: Xin’s Further Reading 4-3 is on pp. 97–98. The list of factors affecting power is printed on p. 98.
10. G4: the MDK citation now identifies the subsection “Pilot Data and Observed Power” in chapter 3.
11. G5, Example 1: the original simulation uses liking and willingness to pay as dependent variables. Mood and self-esteem are substitutions made for teaching.
12. Section G: the version note now says that the section originated in the v2.0 revision, keeping the document’s v1.3/v1.4 version history consistent.
13. E7: an ellipsis was added between two excerpts from Dai (p. 67).
14. E7: the claim that Harman’s test has no decision threshold was marked as possibly derived from Podsakoff et al. (2012). The editors could not verify it in the 2003 paper.
15. J11: the DCQ requirement now notes that Golchin and Surdeanu (2024) was absent from the reference library and needed checking before use.
16. J15: the HarmBench/JailbreakBench reference was identified as a later addition to the reporting guidance. The benchmarks were not materials in Zou et al. (2023).
17. B8: the adjudication now distinguishes Guo’s Latin-square construction (p. 85) from Zhu’s balanced-square design (p. 15).
18. B10: Guo’s discussion of switching to a between-subjects design in the presence of transfer effects was located in the section on multiple-baseline designs.

**Items retained after checking** — Guo’s reflowed PDF lacks a copyright page and printed page numbers. Its PDF page references and the publisher-unverified designation were retained. The editors report a content match at every location checked. For Zhu beyond chapter 2, all 17 spot checks of locations without rendered page images were consistent.

***

## Additional v1.4 verification and revisions (November 23, 2026)

1. **Completion of source verification (69/69).** English sources were added for E3, G6, J5, J10, J11, J12, J14, and J19 and checked against the full texts in `library_llm` and `library_psy`. Additional checks covered G1 (MDK 2018, ch. 10, pp. 572–591 and ch. 16, pp. 950–992; Shadish et al. 2002, p. 48 n. 12 and ch. 8, pp. 253–256) and E1 (Kantowitz et al. 2015, ch. 3, pp. 75–76 and ch. 9, pp. 265–270). The page-reference tables, Section J summary, and bibliography were updated.
2. **Publication details.** The editors checked the original Cronbach and Meehl (1955) reference, 52(4), 281–302, and the proceedings entries for Gao et al. (2023), PMLR 202:10835–10866, Petrov et al. (2023), NeurIPS 36:36963–36990, and Panickssery et al. (2024), NeurIPS 37:68772–68802.
3. **Format and version consistency.** An extra closing parenthesis was removed at the end of line 5. Outdated source-pending flags were removed from the Section J introduction and J19. The status, version, and completion date were updated to v1.4, 1.4.1, and November 23, 2026.
4. **Layout, wording, and scope (November 25, 2026).** Escaped separators were corrected at lines 156 and 4392. Repeated conjunctions were removed from all 20 entries formerly assigning 0.5. The pages for Skalse et al. (2022) were standardized to NeurIPS 35:9460–9471 in J18 and the bibliography. Wording was clarified in E7 and J20.

***

## v1.5 revision record (November 25, 2026)

1. **Structure and backward compatibility.** Review of 243 development papers in `machine_behavior_library_2026-11-22` yielded 65 standalone components from the previous 69, plus four legacy IDs. Fifty-nine kept their original scope. Six kept their ID with a revised scope (B1, B2, D1, D5, E4, E5). Three were merged with their checks and references (B10 → B2, C7 → C2, D4 → D3). D2, fatigue, was removed as a standalone entry. Its functions are mapped to J7/J9/J20/D3/C2/C5/G5 in the legacy index.
2. **Machine-behavior procedures and evidence.** All 65 components gained guidance specifying the machine procedure, K01–K10 subsections, counts of linked development papers, revision decisions, and empirical examples. J6 gained a worked example of paired item-level resampling. Additional method sources were supplied for B7, G6, and J2.
3. **Continuity with the v1.4 academic and coding framework.** The edition retains the verified page references from Chinese textbooks and the English original sources (69/69 in the historical audit), worked human and LLM examples, checks and unit tests, APA/ML reporting requirements, adjudications, binary scoring with NA/NR, recommended reporting details, coding cues, and the bibliography.
4. **Binary scoring.** Version 1.5 removed the intermediate value 0.5. Across all 65 components, meeting the minimum requirement determines whether the score is 1 or 0. NA and NR remain available. The more detailed reporting items are retained as recommendations for study design.
