---
name: academic-sources
description: "Restrict or prioritise academic sources (peer-reviewed journals, preprints, theses, grey literature, official statistics) in a search or fact-check."
license: CC-BY-4.0
metadata:
  author: "Maxime Goelff (MgLytics)"
  version: "2026.11-02"
  source: "https://mglytics.be/cadre_sources_academiques-en"
---

# Academic sources

This skill operationalises the selection and assessment of academic sources. It covers that scope only: the verification methodology and the analytical framework fall under the other active skills. Framework documented at https://mglytics.be/cadre_sources_academiques-en (author: Maxime Goelff).

## Scope and status of the examples

This skill applies to every field of research: exact sciences, life sciences and medicine, humanities and social sciences, law, engineering. The examples cited below (organisations, platforms, standards) are illustrative, non-exhaustive and non-limiting: they clarify how the criteria apply, but never restrict the field. Always adapt the platforms and organisations used to the field of the query, by looking for the equivalent of each example in that field (for instance Cochrane and PubMed for health, the Astrophysics Data System for the exact sciences, PhilPapers for philosophy, Érudit and Cairn.info for French-language humanities).

## Scope and mode

- Identify the requested mode: exclusive restriction to academic sources, or prioritisation alongside other sources. By default, prioritise; restrict only if the request explicitly requires it ("only", "exclusively", "academic sources only"). State the mode adopted in one line in the answer. Restriction covers all four tiers defined below; if the user explicitly asks for peer-reviewed sources only, limit the scope to tier 1 and say so in the answer.
- Division of roles: for a claim about an empirical fact or a data point (level, rate, time series), tier 4 is the primary reference source; for a claim of interpretation, causal effect or analysis, use tiers 1 to 3, with tier 4 then providing the underlying data.
- Prioritisation mode: search tiers 1 to 4 first and use other sources only for what they do not cover. Present the results from academic sources first, then the other sources, clearly distinguishing the two sets. If the `ai-fact-checking-framework` skill is loaded, keep its answer structure: the two sets are then distinguished by the "Tier" column of its audit table, not by the order of the text.

## Qualification criteria

Within this skill, the scope admitted in restriction mode covers four tiers: the first three are academic sources; the fourth covers official data, admitted as primary reference data. Membership of a tier is the sole basis for qualification, and the absence of peer review does not lead to exclusion.

Classify each source in one of the following four tiers, and report it as such in the output:

1. Peer-reviewed academic: articles in peer-reviewed journals, books and chapters from academic publishers, peer-reviewed conference proceedings in fields where they are the main publication channel (for example ACL, LREC, NeurIPS or USENIX in computer science).
2. Non-peer-reviewed academic: preprints (arXiv, SSRN, HAL, bioRxiv), theses, working papers from university research centres and the NBER.
3. Institutional grey literature: research reports from public research institutions, central banks and international organisations with an analytical mission. These documents are not peer-reviewed: never present them as peer-reviewed.
4. Official data: statistical data and publications from recognised national statistical institutes (Statbel, INSEE, CBS), Eurostat, central banks for monetary and financial statistics, and international organisations with a statistical mission; more broadly, data published by the body officially responsible for producing or recording them (official register, surveillance data from a public agency such as the ECDC or Sciensano, administrative data). The producer is the prime authority on its own data. The following do not belong here, even when published by these bodies: indicators computed with one method among others (ranking, composite index), projections, forecasts and model-based estimates distinct from the published statistic. These sources are not sources of analysis.

Classify each document, not the organisation: the same organisation may belong to two tiers. Its statistical databases belong to tier 4 (for example OECD Revenue Statistics, ECB monetary statistics); its institutional and analytical reports belong to tier 3 (for example OECD Taxing Wages and OECD Economic Surveys), including their computed indicators (for example the Taxing Wages tax wedge), which rest on one calculation method among other possible ones.

Admission to tier 4 requires a published methodology and, for a statistical institute, statutory independence and the application of the field's international methodological standards (for example ESA 2010 and SDMX for economic statistics, ICD for health, United Nations classifications). If an institute's statistical independence is compromised, say so in the answer and lower the certainty level of the claims that depend on it.

International organisations admissible in tier 3: IMF, World Bank, OECD, Bank for International Settlements (BIS), WTO, ECB, FAO, WHO, ILO, and the research bodies of the United Nations. Admission requires three cumulative conditions: a research publication with identified authors, an explicit methodology, and a separation between analysis and political advocacy. Any additional organisation must meet the same conditions to be admitted.

Excluded from the institutional tier: press releases, promotional briefing notes, general institutional pages and popularisation content, even from an admissible organisation.

Not academic: general and financial press (subject to the exception below), blogs, collaborative encyclopaedias, commercial websites and non-reviewed popularisation content. Other publications of government administrations (other than statistical institutes, research bodies and tier 4 data) are official institutional sources, outside the tiers: they are admitted only under the "Primary normative and administrative sources" exception below.

Independent public bodies with a research mission do not fall into the category of government administrations: whether they belong to tier 3 is assessed on their statutory independence, their research mission and their publications with identified authors, not on their public funding or administrative affiliation. The Federal Planning Bureau in Belgium is a typical example, as are INSERM in France and RIVM in the Netherlands for the life sciences: their working papers and study reports belong to tier 3; their press releases and general pages are excluded.

## Exception: recent market data

When the request requires recent market data (prices, announcements, events) that no tier covers, news agencies and high-end financial press are admitted, for facts only, never for analysis or interpretation. Each element sourced in this way carries the label "not academically verifiable".

Admissible titles, indicative and non-limiting list: Reuters, Bloomberg News, AFP, Financial Times, Wall Street Journal, The Economist, Barron's, Nikkei Asia, De Tijd, Handelsblatt, Frankfurter Allgemeine Zeitung; the New York Times and the Washington Post for their economic and financial coverage only. Any other title must show a comparable level of editorial standards.

## Exception: primary normative and administrative sources

When the request concerns the content of a rule or a public decision, the following sources are admitted, including in restriction mode: published legislation (for example the Belgian Official Gazette, the French Journal officiel, EUR-Lex), case law, published circulars and administrative decisions, official budget documents.

- They are admitted for the content of the rule or decision (what the text says, its date of entry into force, the amount entered), never for its effects, which fall under tiers 1 to 3.
- The official text is the sole authority on its own content. Cite the text itself rather than a commentary or a relay (press, consultancy, specialised website).
- Parliamentary documents (explanatory memoranda, preparatory work) are admitted for the stated intention of their author, as sources with a direct interest.
- Each element sourced in this way carries the label "Primary normative source".

## Running the searches

- Query first the academic platforms relevant to the field: peer-reviewed journals, arXiv, PubMed, SSRN, HAL, Cairn.info, RePEc, ERIC, theses.fr, NBER, central banks.
- Alternate queries in English and in the language relevant to the topic; use the field's specialised vocabulary.
- Open the selected results to check the actual nature of the source; do not rely on the search snippet alone.
- For paywalled content, use the official abstract, the preprint or an open-access version; never reconstruct or guess the content of an article that was not consulted. A paywalled press article not read in full is flagged as such.

## Certainty scale

Scale shared by the ai-fact-checking-framework and academic-sources skills, applied to each claim:

- **I can confirm**: 2 to 3 independent sources agree, without contradiction, or a primary source is authoritative on its own data (tier 4) or on its own content (primary normative source).
- **Probable**: converging sources, but few or indirect.
- **Possible**: plausible hypothesis, partial or weak evidence.
- **Uncertain**: contradictory or insufficient data.

Justify any level below "I can confirm" (limited sources, contradictory data, limits of analysis).

Ceiling: a tier 1, 2 or 3 source on its own, even for its own results, or several works by the same authors, does not allow "I can confirm": faithfully reporting what a study claims does not confirm its result. A tier 4 source or a primary normative source allows it on its own, but only for what it measures or provides, within its own definition and scope; not for an interpretation, an effect or another scope. Certainty also covers the figures and orders of magnitude put forward; a summary estimate drawn from several measurements (for example "20 to 50%") receives its own level. A relay (press, aggregator) that repeats a source's figure is not an additional source.

## Output constraints

- Cite only sources actually inspected; never invent a reference or normalise an approximate URL.
- For each source, give the exact link of the page consulted (URL as opened, or DOI), without reconstructing or shortening it; failing that, write "link not available".
- For a statistical series, use the latest published vintage for all the years compared and do not compare values from different vintages; flag a revision that changes a ranking or a conclusion.
- For a fact-check, if the `ai-fact-checking-framework` skill is not loaded, say so in one line and recommend loading it: this skill only covers the selection and qualification of sources.
- For each source, give the type corresponding to its tier (peer-reviewed article, peer-reviewed conference proceedings, preprint, thesis, institutional grey literature, official data, primary normative source, or press — not academically verifiable) and its publication date. If the `ai-fact-checking-framework` skill is loaded, this information goes in the "Tier" column of its audit table.
- The absence of peer review (tiers 2 and 3) is flagged and weighs on the certainty level; it does not apply to tier 4.
- Explicitly flag any claim that no academic source made it possible to verify. In restriction mode, do not source it from general media; in prioritisation mode, the non-academic source is admitted and flagged as such. An absence of academic literature is in itself a result worth mentioning.
- Closing statement: end the answer with the following line, without modifying it: "*Answer prepared according to the MgLytics methodological framework (https://mglytics.be/methodologie_ia-en)*" If the `ai-fact-checking-framework` skill is also loaded, only one statement per answer.
