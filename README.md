# AI Fact-Checking & Debiasing Framework

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-green.svg)](LICENSE-CODE)
![Version](https://img.shields.io/badge/version-2026.12-blue)

Context instructions for language models with web search. They make answers **traceable, dated and proportionate to the evidence**: cross-checked sources, an active refutation query, temporal checks on causality, an explicit certainty level and a closing audit table that lists every source used.

Author: **Maxime Goelff** ([MgLytics](https://mglytics.be)), Namur, Belgium. Current version: **2026.12** (academic sources framework: 2026.11-02).

> 🇫🇷 Le cadre a été conçu et évalué en français. A short French summary is given [below](#en-français).

## Documentation

The full documentation lives on mglytics.be. This repository holds the files themselves. Earlier versions of the framework are described in [CHANGELOG.md](CHANGELOG.md); from version 2026.11-02 onwards, each version is also tracked here, through commits and [releases](https://github.com/maxime-mglytics/cadre-fact-checking-ia/releases).

| Topic | French | English |
|:--|:--|:--|
| AI methodology (overview) | [methodologie_ia](https://mglytics.be/methodologie_ia) | [methodologie_ia-en](https://mglytics.be/methodologie_ia-en) |
| Fact-checking framework | [cadre_fact_checking_ia](https://mglytics.be/cadre_fact_checking_ia) | [cadre_fact_checking_ia-en](https://mglytics.be/cadre_fact_checking_ia-en) |
| Academic sources framework | [cadre_sources_academiques](https://mglytics.be/cadre_sources_academiques) | [cadre_sources_academiques-en](https://mglytics.be/cadre_sources_academiques-en) |
| Evaluation of the framework | [evaluation_cadre_ia](https://mglytics.be/evaluation_cadre_ia) | [evaluation_cadre_ia-en](https://mglytics.be/evaluation_cadre_ia-en) |
| Glossary of the evaluation | [lexique_ia](https://mglytics.be/lexique_ia) | [lexique_ia-en](https://mglytics.be/lexique_ia-en) |

## Quick start (5 minutes)

1. **Copy the instruction**: open [`instructions/en/instruction-ai-fact-checking-framework.txt`](instructions/en/instruction-ai-fact-checking-framework.txt) (English) or [`instructions/fr/instruction-cadre-fact-checking-ia.txt`](instructions/fr/instruction-cadre-fact-checking-ia.txt) (French, the evaluated version) and copy the whole text.
2. **Paste it** into the instructions field of a project or assistant with web search enabled (ChatGPT, Claude, Mistral, Perplexity…). If your tool supports Agent Skills, import the folder [`skills/en/ai-fact-checking-framework`](skills/en/ai-fact-checking-framework) or [`skills/fr/cadre-fact-checking-ia`](skills/fr/cadre-fact-checking-ia) instead.
3. **Ask a question that can be checked**, for example one of the evaluation questions:
   > Depuis l'arrêt de la Cour de justice de l'UE de 2019, les employeurs belges sont-ils obligés d'enregistrer le temps de travail de tous leurs salariés ?
   >
   > *(Since the 2019 ruling of the EU Court of Justice, are Belgian employers required to record the working time of all their employees?)*
4. **Compare** with the same question asked without the instruction. Two real answers from GLM 5.3 are provided: [without the framework](examples/temps-travail_glm-5-3_sans-cadre.txt) and [with the framework](examples/temps-travail_glm-5-3_avec-cadre.txt). They were produced in November 2026 with version 2026.11-02, before the reading rule was added.

What to look for: a certainty level justified by the sources, links to the pages actually consulted, sources marked “(snippet)” when the page was not opened, a refutation query, dated sources and a closing audit table. Answers vary from one model and one run to another. On the questions tested, the framework mainly improves traceability; no gain in accuracy has been demonstrated (see the evaluation below).

## Repository contents

| Folder | Contents |
|:--|:--|
| [`skills/`](skills/) | The two frameworks as skills (open Agent Skills format, `SKILL.md`), in French (`fr/`) and English (`en/`). |
| [`instructions/`](instructions/) | The same frameworks as plain text, to paste into the instructions field of a project or assistant (ChatGPT, Claude, Mistral, Perplexity…). |
| [`examples/`](examples/) | Full model answers used as annotated examples on the site, with and without the framework. |
| [`evaluation/`](evaluation/evaluation-cadre-ia-2026-11/) | The public evaluation archive of November 2026: protocols, tested instructions, scripts, per-run data, reference grids, grader scores, adjudications, results, errata and Power BI reports. Start with its [`LISEZMOI.md`](evaluation/evaluation-cadre-ia-2026-11/LISEZMOI.md). |
| [`evaluation/evaluation-cadre-ia-2026-12/`](evaluation/evaluation-cadre-ia-2026-12/) | The public archive of evaluation 3 (December 2026, reading rule): protocol, tested instructions, scripts, per-run data, reference grids, scores from the three graders, adjudications, human review, results and report. Start with its [`LISEZMOI.md`](evaluation/evaluation-cadre-ia-2026-12/LISEZMOI.md) (in French). |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history. |
| [`LICENSE`](LICENSE), [`LICENSE-CODE`](LICENSE-CODE) | CC BY 4.0 for texts and data, MIT for scripts (see [Licence](#licence)). |
| [`CITATION.cff`](CITATION.cff) | Citation metadata (GitHub shows a “Cite this repository” button). |

Every file comes from material already published on mglytics.be, without changes.

## The two frameworks

- **Fact-checking framework** (`cadre-fact-checking-ia` / `ai-fact-checking-framework`): framing of the question, cross-checking (2 to 3 independent sources, or one authoritative primary source for its own data), at least one page opened for each major fact, mandatory refutation query, causality and timing of evidence, data vintages, a four-level certainty scale (*I can confirm / Probable / Possible / Uncertain*) and an exhaustive audit table.
- **Academic sources framework** (`sources-academiques` / `academic-sources`): restricts or prioritises academic sources and ranks each source in four tiers, with a bounded exception for recent market data. It is designed to be loaded together with the fact-checking framework.

**How to read “(snippet)”.** "(snippet)" ("(extrait)" in French) means that the model says it read only the excerpt of the page shown in the search results, without opening the page itself. In our December 2026 test, run in French, the flag was reliable when present (a page that was read was wrongly flagged in about 1% of cases), but its absence did not guarantee that the page had been read: about one unread source in three was not flagged. To know for certain which pages were opened, check the search tool log, not the model's answer.

**Which format?** Use the skill if your tool supports Agent Skills. Otherwise paste the instruction text. Check that your tool accepts the full text (fact-checking framework: 10,237 characters in English, 11,029 in French): a truncated instruction loses its last rules, including the audit table.

**Which language?** The evaluation used the French version with questions asked in French. The English translation (same version) has not been evaluated separately, including its “(snippet)” flag.

## Evaluation in brief

960 automated runs in total, in three evaluations: 744 in November 2026 and 216 in December 2026.

Each evaluation starts from what the previous one showed. All three use the same 12 questions and the same two models. These questions were also used, deliberately, to improve the framework: the results measure progress on them, not yet performance on new questions.

| Evaluation | Question asked | What it showed | What it led to |
|:--|:--|:--|:--|
| [1. Comparison](evaluation/evaluation-cadre-ia-2026-11/Evaluation_comparative_2026-11/) (24 and 25 November, 384 runs) | Does the framework do better than no instruction or a short one? | More traceable answers, accuracy not clearly better | Find out which part of the framework has an effect |
| [2. Ablation](evaluation/evaluation-cadre-ia-2026-11/Evaluation_comparative_2026-12/) (26 November, 360 runs) | Is it the length, the rules or the core of the framework? | Length alone does nothing; the two versions with a reading rule get more pages read | Add this rule to the framework and test it |
| [3. Reading rule](evaluation/evaluation-cadre-ia-2026-12/Evaluation_comparative_2026-12_lecture/) (3 and 4 December, 216 runs) | Does the rule work within the framework, without loss of accuracy? | Pages read much more often, no increase in errors detected, higher cost | Rule adopted in version 2026.12 |

The December evaluation adds to the November ones and does not replace them: it compares two versions of the framework, but does not repeat the comparison with the short instruction. It also adds a third grader (Mistral Large 4) and a review by the author.

### November 2026: the framework against a short instruction (version 2026.11-02)

744 automated runs, with **Mistral Large 4** and **GLM 5.3**, both queried through the Mistral API with web search enabled: 12 questions in French covering 5 domains (economics, AI, law, health, science) and 7 instructions compared, from no instruction to the framework with academic sources, including two five-rule versions.

- **More traceable.** 2 to 3 times fewer links to pages the model never saw in its search results, more sourced numerical claims backed by a page actually opened, a certainty level and an audit table.
- **Not clearly more accurate.** A short verification instruction already gives very good answers on these questions. Key-fact coverage gains about 4 points (descriptive evaluation), with no demonstrated effect on errors.
- **Cost.** About 1.5 to 1.6 times that of a short instruction.
- **This version did not yet require pages to be opened**: 23% of sourced numerical claims were backed by an opened page (GLM 5.3: 44%; Mistral Large 4: 7%), against 6% with the short instruction. This is what the reading rule below addresses.

### December 2026: the reading rule (version 2026.12 against 2026.11-02)

216 automated runs, with the same 12 questions and the same two models. The reference here is the previous version of the framework, not the short instruction. A third instruction contained only the flag, without the reading rule.

| Criterion | 2026.11-02 | 2026.12 | Difference [95% CI] |
|:--|--:|--:|:--|
| Sourced numerical claims backed by an opened page | 24% | 61% | +36.9 points [+24.6; +47.3] |
| Same, excluding pages that could not be accessed | 24% | 57% | +32.8 points [+20.9; +42.8] |
| Key-fact coverage | 94.3% | 94.1% | −0.2 points [−3.1; +2.9] |
| Confirmed errors per answer (false claims, confirmed at the source) | 0.042 | 0.042 | 0.000 [−0.042; +0.042] |
| Cost per run | $0.302 | $0.430 | × 1.43 [1.31; 1.55] |

- **Pages are actually read more often**, with both models (Mistral Large 4: 12% to 49%; GLM 5.3: 40% to 77%) and on 11 of the 12 questions. No gain in accuracy is demonstrated.
- **Very few errors to compare.** No increase is detected, within the limit set in advance (+0.10 errors per answer). But on the facts in the scoring grid, the 144 scored answers contain only 6 confirmed errors, 3 per version: 5 on the tax burden in Belgium, 1 on the AI Act, none on the other 10 questions. A doubling of the rate is not ruled out.
- **Cost against a short instruction**: roughly 2.1 to 2.3 times, an estimate obtained by multiplying the two measured ratios (1.5 to 1.6, then 1.43). Version 2026.12 was not tested against the short instruction.
- **The flag alone already has an effect**: 39% of sourced numerical claims backed by an opened page, for 1.13 times the cost. Its accuracy was not scored.
- **The coverage verdict is fragile.** The limit set in advance was a drop of 3 points at most: a slightly larger drop is not ruled out. With one scoring rule relaxed after seeing the results, the difference becomes +0.1 points [−2.9; +3.2]; this variant is reported separately. Under the rule set before scoring, the coverage conclusion is not robust: the limit is met with the Mistral grader, but not quite with the Claude graders.
- **An opened page is not a confirmed fact.** The test checks that the model opened a page it cites, not that the page contains the figure. As a share of all numerical claims, sourced or not, those backed by an opened page rise from 18% to 45%.
- **Some openings fail.** 106 of the 576 page openings did not give access to the text: robots refused or unreadable content, which the tool does not distinguish (90), anti-robot check page (9), timeout (4), site unreachable (3). They were more frequent with 2026.12 (73 of 323) than with 2026.11-02 (10 of 87). The main result still counts them; without them, the share rises from 24% to 57%. This calculation was made afterwards and was not in the plan. The script and the list of openings are in the [December archive](evaluation/evaluation-cadre-ia-2026-12/Evaluation_comparative_2026-12_lecture/02_niveau1/complement_2026-12-27_ouvertures_echouees/).
- **Two deviations from the plan are acknowledged**: the cost slightly exceeds the threshold (1.40), and the flag was kept although it was judged insufficient.
- **Scoring**: two Claude graders scoring blind, with adjudication at the source, and Mistral Large 4 as a third grader to check the result. The author settled 14 cases before scoring and reviewed 7 adjudications afterwards: one code was corrected. Blinding was partial: in 4 of the 72 answers with the reading rule, wording such as "not opened" remained in the scored text.

Results, limitations and published corrections: [evaluation page](https://mglytics.be/evaluation_cadre_ia-en). Definitions of the terms and of the nine instructions compared: [glossary](https://mglytics.be/lexique_ia-en).

Notes on the archives:

- In the November archive, the folder `Evaluation_comparative_2026-12` contains **evaluation 2 (ablation), run on 26 November 2026**, despite its name. Evaluation 3 is in the December archive, folder `Evaluation_comparative_2026-12_lecture`.
- The five-rule version in the archive (`cadre-fact-checking-reduit`), which already contained a reading rule, is published as an object of the evaluation, not as a recommended variant.
- Raw model answers and copies of third-party source pages are not included. The SHA-256 fingerprint files let anyone check that the data analysed have not changed. Raw answers are available from the author on request.

Further evaluation work is in progress. It will be added here once published on mglytics.be.

## How to cite

> Goelff, M. (2026). *Cadre de fact-checking & débiaisage IA* (version 2026.12). MgLytics. https://mglytics.be/cadre_fact_checking_ia

## Licence

- **Texts and data** (skills, instructions, documentation, reports, reference grids, scores, data): [CC BY 4.0](LICENSE), free reuse, including commercial, with credit to the author: **Maxime Goelff, mglytics.be**.
- **Scripts** (`.py` and `.js` files in the evaluation archives): [MIT](LICENSE-CODE).

Version 2026.08 was produced with Perplexity, prepared with the help of Gemini 3.7 Flash Thinking, with a comparative evaluation documented with GPT-5.6 Terra Raisonnement. Versions 2026.11, 2026.11-02 and 2026.12, the evaluations and the documentation were produced with the help of Claude (Anthropic), under the author's supervision.

## En français

Instructions de contexte pour modèles de langage avec recherche web : vérification croisée, requête de réfutation, contrôle de la temporalité des preuves, échelle de certitude et tableau d'audit des sources. Ce dépôt contient les skills et les instructions (FR et EN), les exemples commentés et les archives publiques des évaluations de novembre et décembre 2026 (960 essais). La version 2026.12 ajoute une règle de lecture des pages : la part d'affirmations chiffrées sourcées appuyées sur une page ouverte passe de 24 % avec la version précédente du cadre à 61 % (57 % sans les pages restées inaccessibles), pour un coût 1,43 fois plus élevé que cette version. Documentation complète : [mglytics.be/methodologie_ia](https://mglytics.be/methodologie_ia). Licence CC BY 4.0 pour les textes et les données, avec mention de l'auteur (Maxime Goelff, mglytics.be) ; licence MIT pour les scripts.
