# AI Fact-Checking & Debiasing Framework

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
![Version](https://img.shields.io/badge/version-2026.11--02-blue)

Context instructions for language models with web search. They make answers **traceable, dated and proportionate to the evidence**: cross-checked sources, an active refutation query, temporal checks on causality, an explicit certainty level and a closing audit table that lists every source used.

Author: **Maxime Goelff** ([MgLytics](https://mglytics.be)), Namur, Belgium. Current version: **2026.11-02**.

> 🇫🇷 Le cadre a été conçu et évalué en français. A short French summary is given [below](#en-français).

## Documentation

The full documentation lives on mglytics.be. This repository holds the files themselves. Earlier versions of the framework are described in [CHANGELOG.md](CHANGELOG.md); from version 2026.11-02 onwards, each version is also tracked here, through commits and [releases](https://github.com/maxime-mglytics/cadre-fact-checking-ia/releases).

| Topic | French | English |
|:--|:--|:--|
| AI methodology (overview) | [methodologie_ia](https://mglytics.be/methodologie_ia) | [methodologie_ia-en](https://mglytics.be/methodologie_ia-en) |
| Fact-checking framework | [cadre_fact_checking_ia](https://mglytics.be/cadre_fact_checking_ia) | [cadre_fact_checking_ia-en](https://mglytics.be/cadre_fact_checking_ia-en) |
| Academic sources framework | [cadre_sources_academiques](https://mglytics.be/cadre_sources_academiques) | [cadre_sources_academiques-en](https://mglytics.be/cadre_sources_academiques-en) |
| Evaluation of the framework | [evaluation_cadre_ia](https://mglytics.be/evaluation_cadre_ia) | [evaluation_cadre_ia-en](https://mglytics.be/evaluation_cadre_ia-en) |

## Quick start (5 minutes)

1. **Copy the instruction**: open [`instructions/en/instruction-ai-fact-checking-framework.txt`](instructions/en/instruction-ai-fact-checking-framework.txt) (English) or [`instructions/fr/instruction-cadre-fact-checking-ia.txt`](instructions/fr/instruction-cadre-fact-checking-ia.txt) (French, the evaluated version) and copy the whole text.
2. **Paste it** into the instructions field of a project or assistant with web search enabled (ChatGPT, Claude, Mistral, Perplexity…). If your tool supports Agent Skills, import the folder [`skills/en/ai-fact-checking-framework`](skills/en/ai-fact-checking-framework) or [`skills/fr/cadre-fact-checking-ia`](skills/fr/cadre-fact-checking-ia) instead.
3. **Ask a question that can be checked**, for example one of the evaluation questions:
   > Depuis l'arrêt de la Cour de justice de l'UE de 2019, les employeurs belges sont-ils obligés d'enregistrer le temps de travail de tous leurs salariés ?
   >
   > *(Since the 2019 ruling of the EU Court of Justice, are Belgian employers required to record the working time of all their employees?)*
4. **Compare** with the same question asked without the instruction. Two real answers from GLM 5.3 are provided: [without the framework](examples/temps-travail_glm-5-3_sans-cadre.txt) and [with the framework](examples/temps-travail_glm-5-3_avec-cadre.txt).

What to look for: a certainty level justified by the sources, links to the pages actually consulted, a refutation query, dated sources and a closing audit table. Answers vary from one model and one run to another. On the questions tested, the framework mainly improves traceability; no gain in accuracy has been demonstrated (see the evaluation below).

## Repository contents

| Folder | Contents |
|:--|:--|
| [`skills/`](skills/) | The two frameworks as skills (open Agent Skills format, `SKILL.md`), in French (`fr/`) and English (`en/`). |
| [`instructions/`](instructions/) | The same frameworks as plain text, to paste into the instructions field of a project or assistant (ChatGPT, Claude, Mistral, Perplexity…). |
| [`examples/`](examples/) | Full model answers used as annotated examples on the site, with and without the framework. |
| [`evaluation/`](evaluation/evaluation-cadre-ia-2026-11/) | The public evaluation archive of November 2026: protocols, tested instructions, scripts, per-run data, reference grids, grader scores, adjudications, results, errata and Power BI reports. Start with its [`LISEZMOI.md`](evaluation/evaluation-cadre-ia-2026-11/LISEZMOI.md). |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history. |
| [`CITATION.cff`](CITATION.cff) | Citation metadata (GitHub shows a “Cite this repository” button). |

Every file comes from material already published on mglytics.be, without changes.

## The two frameworks

- **Fact-checking framework** (`cadre-fact-checking-ia` / `ai-fact-checking-framework`): framing of the question, cross-checking (2 to 3 independent sources, or one authoritative primary source for its own data), mandatory refutation query, causality and timing of evidence, data vintages, a four-level certainty scale (*I can confirm / Probable / Possible / Uncertain*) and an exhaustive audit table.
- **Academic sources framework** (`sources-academiques` / `academic-sources`): restricts or prioritises academic sources and ranks each source in four tiers, with a bounded exception for recent market data. It is designed to be loaded together with the fact-checking framework.

**Which format?** Use the skill if your tool supports Agent Skills. Otherwise paste the instruction text. Check that your tool accepts the full text (fact-checking framework: 10,037 characters in English, 10,803 in French): a truncated instruction loses its last rules, including the audit table.

**Which language?** The evaluation used the French version with questions asked in French. The English translation (same version) has not been evaluated separately.

## Evaluation in brief (November 2026)

744 automated runs, with **Mistral Large 4** and **GLM 5.3**, both queried through the Mistral API with web search enabled: 12 questions in French covering 5 domains (economics, AI, law, health, science) and 7 instructions compared, from no instruction to reduced versions of the framework.

- **More traceable.** 2 to 3 times fewer links to pages the model never saw in its search results, more claims backed by a page actually read, a certainty level and an audit table.
- **Not clearly more accurate.** A short verification instruction already gives very good answers on these questions. Key-fact coverage gains about 4 points (descriptive evaluation), with no demonstrated effect on errors.
- **Cost.** About 1.5 to 1.6 times that of a short instruction.

Results, limitations and published corrections: [evaluation page](https://mglytics.be/evaluation_cadre_ia-en).

Notes on the archive:

- The folder `Evaluation_comparative_2026-12` contains **evaluation 2 (ablation), run on 26 November 2026**, despite its name.
- The reduced five-rule version in the archive is published as an object of the evaluation, not as a recommended variant.
- Raw model answers (over 1,500 files) and copies of third-party source pages are not included. The SHA-256 fingerprint files let anyone check that the data analysed have not changed. Raw answers are available from the author on request.

Further evaluation work is in progress. It will be added here once published on mglytics.be.

## How to cite

> Goelff, M. (2026). *Cadre de fact-checking & débiaisage IA* (version 2026.11-02). MgLytics. https://mglytics.be/cadre_fact_checking_ia

## Licence

[CC BY 4.0](LICENSE): free reuse, including commercial, with credit to the author: **Maxime Goelff, mglytics.be**.

Version 2026.08 was produced with Perplexity, prepared with the help of Gemini 3.7 Flash Thinking, with a comparative evaluation documented with GPT-5.6 Terra Raisonnement. Versions 2026.11 and 2026.11-02, the evaluation and the documentation were produced with the help of Claude (Anthropic), under the author's supervision.

## En français

Instructions de contexte pour modèles de langage avec recherche web : vérification croisée, requête de réfutation, contrôle de la temporalité des preuves, échelle de certitude et tableau d'audit des sources. Ce dépôt contient les skills et les instructions (FR et EN), les exemples commentés et l'archive publique de l'évaluation de novembre 2026 (744 essais). Documentation complète : [mglytics.be/methodologie_ia](https://mglytics.be/methodologie_ia). Licence CC BY 4.0, avec mention de l'auteur (Maxime Goelff, mglytics.be).
