# Forensic Readiness of Persistent-Memory LLM Agents — Evidence and Reproducibility Package

**Release:** v2.0.0  
**Evidence cut-off:** 12 December 2026  
**Repository:** https://github.com/rashedul-cse/LLM_Agent  
**Author:** Md Rashedul Islam, Deakin University

This repository contains the evidence, search records, coding decisions, retrospective MEIRC mappings, and lightweight proof-of-concept supporting the revised survey:

> *Forensic Readiness of Persistent-Memory LLM Agents: Provenance, Incident Reconstruction, Recovery, and Open Challenges*

The revised quantitative core contains **92 primary studies**: **40 attack/non-adversarial failure**, **34 defence/provenance/system**, and **18 benchmark** studies. Across the five forensic capabilities, explicit (Yes) support is coded in **24** studies for provenance/lineage, **29** for source attribution, **28** for causal reconstruction, **25** for blast-radius analysis, and **13** for recovery.

## What is in this repository

- `data/core_studies_92.csv` — authoritative 92-study census and frozen five-capability codes.
- `data/capability_evidence_460.csv` — all **460** study×capability decisions with source/PDF locator, page/section evidence, and coding rationale.
- `data/forensic_effects_40.csv` — forensic-effect coding for all **40** attack/failure studies.
- `data/meirc_mapping_40.csv` — eight-layer MEIRC mapping and causal-confidence level for all **40** attack/failure studies.
- `data/version_changes.csv` — material version/title/status/role changes resolved during revision.
- `data/prisma_flow.csv` and `data/summary.json` — final flow and corpus-level counts.
- `search/` — search log, title/abstract screening decisions, full-text decisions, audit workbooks, and raw database exports.
- `evidence/Persistent_Memory_LLM_Agents_FINAL_PRISMA_Evidence_92.xlsx` — formatted master evidence workbook.
- `proof_of_concept/` — standalone MEIRC hash-chained JSON reference logger and the reported timing/storage output.
- `figures/` — editable Draw.io, PDF, and PNG versions of the final PRISMA-ScR flow.
- `independent_coding/` — blinded 12-study optional independent-coding packet. No inter-rater statistic is pre-populated.
- `validation/validate_release.py` — automated consistency checks for the release.

A file-by-file description is provided in `REPOSITORY_MANIFEST.csv`.

## Search and PRISMA-ScR summary

Focused S1–S6 searches were executed in IEEE Xplore, ACM Digital Library, Scopus, and Web of Science on 12 December 2026. They produced **1,677 family-level hits** and **427 unique database records** after DOI/title deduplication. After reconciliation with the submitted/targeted-refresh corpus and supplementary discovery channels, **498 records** were screened by title/abstract, **96 reports** were sought, **95 full texts** were assessed, **3 full-text reports** were excluded, and **92 primary studies** were included.

S7 is retained separately as a deliberately broader terminology-robustness sensitivity search (**2,116 family-level hits**); three S7-only candidates progressed to full-text assessment.

See `METHODS.md` and `search/search_log.csv` for details.

## Coding convention

The five capabilities are coded **Y / P / N**:

- **Y (Yes):** explicit evaluated or formally specified support for the capability.
- **P (Partial):** relevant but incomplete support or indirect evidence.
- **N (No):** no dedicated support under the frozen operational criterion.

The operational definitions are in `CODEBOOK.md`. The authoritative evidence/rationale trail is `data/capability_evidence_460.csv` and the master workbook.

## Reproducibility and AI-assisted tooling

AI-assisted tooling was used only as a supplementary aid for terminology-sensitive discovery, organisation of exports/candidates, locating candidate passages, bibliographic/version checking, consistency checking, language/structural editing, and diagram drafting. The author executed the named database searches, inspected full texts against the eligibility/codebook criteria, and verified source identity, frozen version, inclusion/exclusion status, locators, evidence notes, and final codes. AI-generated suggestions or summaries were not accepted as evidence without checking the underlying source.

This is a **single-author coding exercise**. No inter-rater statistic is claimed in this release. The optional blinded packet is provided to enable a later independent check without exposing the primary codes in advance.

## Proof-of-concept scope

The MEIRC PoC tests deterministic JSON serialisation, eight-layer event ordering, and SHA-256 hash chaining. The reported benchmark uses 1,000 synthetic incidents per run (8,000 records) over 20 repeated runs. It does **not** constitute a deployed-agent security evaluation and does not measure database/storage I/O, network latency, LLM inference, or resilience to compromise of the logging plane.

## Raw papers

Full-text article PDFs are **not redistributed in this repository** because publisher/copyright permissions vary. The evidence tables retain identifiers, versions, source filenames, and page/section locators so that decisions can be checked against legally obtained copies.

## Citation and archive DOI

Citation metadata are provided in `CITATION.cff`. Metadata for a Zenodo deposit are provided in `.zenodo.json`.

**Important:** the persistent DOI must be inserted only after this exact release has been deposited and Zenodo (or another archive) has minted the DOI. No placeholder DOI is claimed here.

## Validation

Run:

```bash
python validation/validate_release.py
```

A successful run should report `ALL CHECKS PASSED` and verify the 92-study corpus, role/status totals, 460 decisions, five capability totals, 40-study forensic-effect/MEIRC matrices, and PRISMA counts.
