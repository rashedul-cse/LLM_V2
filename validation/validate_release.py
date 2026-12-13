#!/usr/bin/env python3
"""Validate the v2.0.0 evidence package using only Python's standard library."""
from pathlib import Path
from collections import Counter, defaultdict
import csv, json, sys

ROOT = Path(__file__).resolve().parents[1]


def read_csv(rel):
    path = ROOT / rel
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {name}" + (f" — {detail}" if detail else ""))
    return bool(condition)


ok = True

core = read_csv("data/core_studies_92.csv")
evidence = read_csv("data/capability_evidence_460.csv")
effects = read_csv("data/forensic_effects_40.csv")
meirc = read_csv("data/meirc_mapping_40.csv")
search = read_csv("search/search_log.csv")
fulltext = read_csv("search/full_text_decisions.csv")
prisma = read_csv("data/prisma_flow.csv")

ok &= check("Core study count", len(core) == 92, f"observed={len(core)}, expected=92")

roles = Counter(r["Primary role"] for r in core)
expected_roles = {"Attack/failure": 40, "Defence/system": 34, "Benchmark": 18}
ok &= check("Role counts", dict(roles) == expected_roles, f"observed={dict(roles)}")

status = Counter(r["Status"] for r in core)
expected_status = {"Peer-reviewed": 32, "Preprint": 53, "Workshop": 7}
ok &= check("Publication-status counts", dict(status) == expected_status, f"observed={dict(status)}")

cap_cols = {
    "Provenance / lineage": "Prov.",
    "Source attribution": "Attr.",
    "Causal reconstruction": "Causal",
    "Blast-radius analysis": "Blast",
    "Recovery support": "Recovery",
}
expected_yes = {
    "Provenance / lineage": 24,
    "Source attribution": 29,
    "Causal reconstruction": 28,
    "Blast-radius analysis": 25,
    "Recovery support": 13,
}
for cap, col in cap_cols.items():
    n = sum(r[col] == "Y" for r in core)
    ok &= check(f"Explicit Yes count — {cap}", n == expected_yes[cap], f"observed={n}, expected={expected_yes[cap]}")

ok &= check("Capability evidence row count", len(evidence) == 460, f"observed={len(evidence)}, expected=460")

pair_counts = Counter((r["Workbook ID"], r["Capability"]) for r in evidence)
ok &= check("Capability evidence uniqueness", all(v == 1 for v in pair_counts.values()) and len(pair_counts) == 460,
            f"unique study×capability pairs={len(pair_counts)}")

per_study = Counter(r["Workbook ID"] for r in evidence)
ok &= check("Five evidence rows per core study", len(per_study) == 92 and all(v == 5 for v in per_study.values()),
            f"studies={len(per_study)}")

ok &= check("Forensic-effect rows", len(effects) == 40, f"observed={len(effects)}, expected=40")
ok &= check("MEIRC mapping rows", len(meirc) == 40, f"observed={len(meirc)}, expected=40")

# Search totals from TOTAL row.
total_rows = [r for r in search if r["Database"] == "TOTAL"]
if total_rows:
    t = total_rows[0]
    ok &= check("S1-S6 family-level search total", int(t["S1-S6 total"]) == 1677, f"observed={t['S1-S6 total']}")
    ok &= check("S7 sensitivity total", int(t["S7 sensitivity"]) == 2116, f"observed={t['S7 sensitivity']}")
else:
    ok &= check("Search TOTAL row present", False)

# Full-text decision accounting beyond the frozen submitted/refresh corpus.
ft_status = Counter(r["Eligibility decision"] for r in fulltext)
ok &= check("New full-text includes", ft_status["Include core"] == 20, f"observed={ft_status['Include core']}, expected=20")
ok &= check("New full-text exclusions", ft_status["Exclude from core"] == 3, f"observed={ft_status['Exclude from core']}, expected=3")
ok &= check("Unretrieved report", ft_status["Report sought, not assessed"] == 1, f"observed={ft_status['Report sought, not assessed']}, expected=1")

# PRISMA key stages.
prisma_counts = {r["Stage"]: int(r["Count"]) for r in prisma if r.get("Stage") and r.get("Count")}
expected_prisma = {
    "Focused database records identified (S1-S6)": 1677,
    "Other-method records identified": 77,
    "Duplicates removed": 1256,
    "Records screened": 498,
    "Records excluded": 402,
    "Reports sought": 96,
    "Reports not retrieved": 1,
    "Full-text reports assessed": 95,
    "Full-text exclusions": 3,
    "Core studies included": 92,
}
for stage, expected in expected_prisma.items():
    observed = prisma_counts.get(stage)
    ok &= check(f"PRISMA — {stage}", observed == expected, f"observed={observed}, expected={expected}")

# Cross-file IDs: all attack/failure IDs should be represented in both deep-analysis files.
attack_ids = {r["Workbook ID"] for r in core if r["Primary role"] == "Attack/failure"}
effect_ids = {r["ID"] for r in effects}
meirc_ids = {r["ID"] for r in meirc}
ok &= check("Forensic-effect attack ID coverage", effect_ids == attack_ids,
            f"effects={len(effect_ids)}, attacks={len(attack_ids)}")
ok &= check("MEIRC attack ID coverage", meirc_ids == attack_ids,
            f"MEIRC={len(meirc_ids)}, attacks={len(attack_ids)}")

print()
if ok:
    print("ALL CHECKS PASSED")
    sys.exit(0)
print("VALIDATION FAILED")
sys.exit(1)
