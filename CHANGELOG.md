# Changelog

Versions of the framework, as documented on [mglytics.be](https://mglytics.be/cadre_fact_checking_ia-en#nouveautes), where the full comparison tables are published.

## Repository

### 2026-12-27
- Fact-checking framework updated to version 2026.12 (skills and instructions, French and English). The academic sources framework stays at 2026.11-02.
- Public archive of evaluation 3 added (`evaluation-cadre-ia-2026-12`), as published on mglytics.be.
- README: December results and a note on how to read the "(snippet)" flag.
- After release v2026.12: result excluding failed page openings added, with its script and the list of openings in the December archive; measure "verified errors" renamed "confirmed errors" in the README (the archive keeps the former name); link to the glossary. The framework itself is unchanged.
- After release v2026.12: scripts of the evaluation archives now under the MIT licence (`LICENSE-CODE`); texts and data stay under CC BY 4.0. The scripts themselves are unchanged. Wording clarified: reference version of the 24%, small number of errors, estimated cost against a short instruction.

### 2026-12-13
- First publication on GitHub of the material already published on mglytics.be: skills and instructions version 2026.11-02 (French and English), annotated examples, and the public evaluation archive of November 2026 (`evaluation-cadre-ia-2026-11`), unchanged.
- README: quick start section added; clarified that earlier versions are described in this changelog and that versions are tracked in the repository from 2026.11-02 onwards.

## Framework

### 2026.12 (current)
Evaluated on 216 automated runs (3 and 4 December 2026, two models), in French.

- **Reading rule**: for each major fact (figure, date, rule, study result), the model opens at least one page that supports it; a search result snippet is not enough.
- **Flag**: pages not opened are marked "(snippet)" ("(extrait)" in French). It is reliable when present but not when absent: about one unread source in three is not flagged.
- **Measured effect**: sourced numerical claims backed by an opened page rise from 24% (version 2026.11-02) to 61%, or 57% excluding pages that could not be accessed (+32.8 points [+20.9; +42.8]). No increase in confirmed errors detected (0.000 [−0.042; +0.042], on only 6 errors in 144 answers), almost identical key-fact coverage (−0.2 points [−3.1; +2.9]; a drop slightly beyond 3 points is not ruled out), cost × 1.43.

### 2026.11-02
Evaluated on 744 automated runs (24–26 November 2026). The changes come from repeated tests on the Mistral API: each new rule answers a defect observed from one run or one model to another.

- **Framing**: interpretation stated up front, then the answer; clarification requested only if no reasonable interpretation allows an answer; premise checked and corrected first; assumptions made explicit.
- **Primary source**: defined by its function, as the body responsible for producing, recording or publishing the data point, for that data point only.
- **Ceiling**: a single study, even peer-reviewed, does not allow “I can confirm”; computed indicators, projections and model-based estimates excluded; a relay is not one more source; certainty also covers the figures.
- **Vintage**: latest published vintage for all the years compared, without mixing vintages; revision flagged if it changes a ranking or a conclusion.
- **References**: exact link of the page consulted (or DOI), never reconstructed or shortened; for a rule or public decision, the official text rather than a relay.
- **Audit**: references [n] in the text pointing to a row of the table; 3 to 5 main queries copied, including the refutation query.
- **Compact mode**: on request, a shorter display; the protocol does not change.
- **Closing statement**: a final line refers to the methodology.

### 2026.11
- **Framing**: neutral rephrasing, requests for clarification, flagging of capability limits.
- **Certainty**: four levels (*I can confirm / Probable / Possible / Uncertain*), each defined by its evidence.
- **Cross-checking**: 2 to 3 sources per major fact, except for an authoritative primary source's own data.
- **Self-critique**: mandatory refutation query, opposing argument mentioned, no false balance.
- **Causality**: retro-causality excluded, but anticipation documented at the date of the facts accepted as a cause.
- **Fast-moving fields**: without a recent source, certainty lowered by at least one notch.
- **Relative judgements**: explicit baseline required.
- **References**: only sources consulted, never from memory.
- **Reporting**: explicit correction of an earlier position; another instruction's format respected; multi-model comparison for high stakes; optional “Tier” column.

### 2026.08
- First version: cross-checking (2 to 3 sources per major fact), search for counter-arguments, exclusion of retro-causality, three certainty levels (*Confirmed / Probable / Uncertain*), single report format.
