# Search, screening, coding, and version-freezing record

## Evidence cut-off

12 December 2026.

## Identification

The formal database identification set comprises six focused search families (S1–S6) executed on 12 December 2026 in:

- IEEE Xplore
- ACM Digital Library
- Scopus
- Web of Science

The combined family-level total is 1,677 hits. DOI/title deduplication reduced the database set to 427 unique records. Exact database-level counts are in `search/search_log.csv`; raw exports are preserved in `search/raw/`.

S7 deliberately broadens state/memory terminology and is retained as a separate terminology-robustness sensitivity search rather than merged into the focused S1–S6 denominator. It produced 2,116 family-level hits; three direct S7-only candidates progressed to full-text assessment.

## Screening flow

After reconciliation with the submitted/targeted-refresh corpus and supplementary discovery channels:

- records screened by title/abstract: 498
- records excluded at title/abstract: 402
- reports sought: 96
- report not retrieved: 1 (MemoryShield)
- full-text reports assessed: 95
- full-text exclusions: 3
- final core primary studies: 92

The machine-readable flow is in `data/prisma_flow.csv`. Screening decisions are in `search/title_abstract_screening_s1_s6.csv`, `search/s7_sensitivity_candidates.csv`, and `search/full_text_decisions.csv`.

## Eligibility boundary

A study is counted in the quantitative core when it:

1. concerns an LLM-based agent/assistant with persistent operational memory or closely coupled durable state that can affect a later response, plan, tool action, user, agent, or recovery decision; and
2. contributes empirical, formal, evaluated-system, or benchmark evidence relevant to attack, failure, defence, provenance, attribution, reconstruction, propagation, governance, forgetting, or recovery.

Static operator-curated RAG, parametric-memory-only attacks, generic observability, surveys/standards/opinion pieces, and capability papers without direct security/forensic evidence are retained only as adjacent/background material.

## Version freezing

Quantitative-corpus preprints are frozen to the latest version available on or before 12 December 2026. When a peer-reviewed version was available by the cut-off, the final publication record was preferred. Material version/title/status/role changes are recorded in `data/version_changes.csv`.

## Coding

All 92 core studies receive five Y/P/N capability codes:

- provenance/lineage
- source attribution
- causal reconstruction
- blast-radius analysis
- recovery

All 460 decisions are accompanied by frozen-source/PDF identity, page/section locator, evidence note, and rationale in `data/capability_evidence_460.csv`.

Attack/failure studies additionally receive:

- six forensic-effect dimensions (`data/forensic_effects_40.csv`); and
- an eight-layer retrospective MEIRC mapping (`data/meirc_mapping_40.csv`).

## AI-assisted tooling

AI-assisted tooling was supplementary: terminology-sensitive discovery, organisation of exports/candidates, locating candidate passages, bibliographic/version checking, consistency checking, language/structural editing, and diagram drafting. The author executed the database searches, inspected full texts against the eligibility/codebook criteria, and verified identifiers, versions, eligibility, locators, evidence notes, and final codes. AI-generated suggestions or summaries were not accepted as evidence without source verification.

## Single-author limitation

This release reflects single-author coding. No inter-rater statistic is claimed. A blinded 12-study stratified packet is provided under `independent_coding/` for an optional future independent check.
