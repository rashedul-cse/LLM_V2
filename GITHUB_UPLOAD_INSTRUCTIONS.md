# GitHub upload instructions — v2.0.0

Repository: `https://github.com/rashedul-cse/LLM_Agent`

## Replace the stale v1.0.0 repository state

The existing public repository contains the earlier 43-study data. For the resubmission, the repository should expose only the current v2.0.0 evidence package (plus any history retained by Git itself).

Recommended sequence:

1. Download/keep a local backup of the current repository if desired.
2. Replace the working-tree contents with **all files and folders from this package**.
3. Do not re-add the old `core_studies.csv`, old count summaries, or stale provisional coding files.
4. Commit with a message such as:
   `v2.0.0: 92-study PRISMA-ScR evidence and reproducibility release`
5. Push to the repository default branch.
6. Run `python validation/validate_release.py` from the repository root and confirm `ALL CHECKS PASSED`.
7. Create a GitHub tag/release named **v2.0.0**.
8. Attach the release ZIP if desired.
9. Deposit this exact release in Zenodo (or an equivalent persistent archive). The prepared `.zenodo.json` uses publication date **2026-12-12**.
10. After the DOI is actually minted, insert that exact DOI into the manuscript, response letter, README, and `CITATION.cff`. Do not use a placeholder DOI.

## Quick reviewer-facing checks after upload

Verify on the public GitHub page that:

- README says **92** core studies, not 43;
- `data/core_studies_92.csv` has 92 rows;
- `data/capability_evidence_460.csv` has 460 decisions;
- `data/forensic_effects_40.csv` and `data/meirc_mapping_40.csv` each have 40 study rows;
- `search/search_log.csv` reports S1–S6 = 1,677 and S7 = 2,116;
- the PRISMA Draw.io/PDF/PNG files open correctly;
- the proof-of-concept code and results are visible;
- the final evidence workbook downloads correctly.
