# Reader-Facing Acceptance Checklist

Tracks all 25 required public deliverables (`complete | partial | blocked | pending`), linked paths, and remaining evidence gaps.

| # | Deliverable | Status | Path | Evidence Gap / Next Action |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Five-minute introduction | pending | `docs/QUICK_START.md` | Wave 5 synthesis |
| 2 | Fifteen-minute explanation | pending | `docs/QUICK_START.md` | Wave 5 synthesis |
| 3 | Executive summary | pending | `docs/EXECUTIVE_SUMMARY.md` | Wave 5 synthesis |
| 4 | Full investigation | partial | [`docs/chapters/`](chapters/) | Chapters 2–5 complete (`02`–`05`); Ch. 1, 6–9 in Waves 3–5 |
| 5 | Historical timeline | partial | [`graph/events.csv`](../graph/events.csv) | 60 verified Wave 1–2 milestones live; expand in Waves 3–4 |
| 6 | Current status dashboard | complete | [`docs/CURRENT_STATUS.md`](CURRENT_STATUS.md) | Verified as of `2026-12-24` (refresh in Wave 5 / updates) |
| 7 | Master knowledge graph / mind map | partial | [`graph/graph.json`](../graph/graph.json), `site/` | 385 nodes / 45 edges (`430` rows) compiled & validated; interactive `site/` in Wave 5 |
| 8 | Document register | partial | [`graph/documents.csv`](../graph/documents.csv), [`documents/`](../documents/) | 28 canonical docs (`13` primary PDFs archived + `3` verbatim Palace/FSI captures); missing Annex A (`QST-001`) |
| 9 | International & ASEAN comparison | partial | [`graph/countries.csv`](../graph/countries.csv) | 26 signatories + Taiwan + 9 ASEAN peers seeded (`2/11` ASEAN); Wave 3 geopolitics/ASEAN & case studies in Clash Gate 3 |
| 10 | Financial model & interpretation | complete | [`models/fiscal_jobs_model.py`](../models/fiscal_jobs_model.py), [`docs/chapters/04-finance-jobs-and-distribution.md`](chapters/04-finance-jobs-and-distribution.md) | Cross-family audited & refined (`APPROVED_WITH_MINOR_FIXES`, `21/21` tests passing) |
| 11 | Energy, water & environmental assessment | complete | [`models/power_model.py`](../models/power_model.py), [`models/water_model.py`](../models/water_model.py), [`docs/chapters/03-energy-water-and-environment.md`](chapters/03-energy-water-and-environment.md) | Cross-family audited & refined (DOE/NGCP/Shin Clark/PAGASA/Maynilad/El Niño/gross-storage bounds) |
| 12 | Distributional assessment & household examples | complete | [`models/households_model.py`](../models/households_model.py), [`docs/chapters/04-finance-jobs-and-distribution.md`](chapters/04-finance-jobs-and-distribution.md) | 9 hypothetical profiles anchored to PIDS DP 2026-01 & NWPC Wage Order III-27; cross-family audited |
| 13 | Stakeholder analysis | partial | [`graph/stakeholders.csv`](../graph/stakeholders.csv), [`docs/chapters/05-communities-and-indigenous-rights.md`](chapters/05-communities-and-indigenous-rights.md) | 14 core stakeholders live (incl. Capas LGU, Aeta Hungey, Binyayan farmers, IBON, SEIPI); full steelmen in Wave 4 |
| 14 | Sentiment research & sampling limits | partial | [`runs/pulse/`](../runs/pulse/), [`runs/intake/grok-web/`](../runs/intake/grok-web/), [`docs/chapters/05-communities-and-indigenous-rights.md`](chapters/05-communities-and-indigenous-rights.md) | SWS Dec 3 primary survey (`SRC-118`), Chrome X/Reddit pulse, 900-post Grok X audit, and Chrome PH Facebook pulse collected; Wave 4 synthesis running |
| 15 | Claim verification database | partial | [`graph/claims.csv`](../graph/claims.csv) | 32 cross-family verified claims live (`CLM-001`–`CLM-032`); expand viral & geopolitical claims in Waves 3–4 |
| 16 | Unresolved questions | partial | [`graph/open_questions.csv`](../graph/open_questions.csv) | 16 tracked primary-record gaps live (`QST-010`, `QST-012` partially answered; `QST-013`–`016` added) |
| 17 | Primary source index | partial | [`graph/sources.csv`](../graph/sources.csv) | 140 cross-verified canonical sources live (expanding Waves 3–4) |
| 18 | Counterfactual scenario comparison (Cases A–J) | pending | `docs/chapters/09-counterfactuals.md` | Wave 5 |
| 19 | Philippine negotiating position (term sheet) | pending | `docs/negotiating-term-sheet.md` | Wave 5 |
| 20 | Independent recommendation | pending | `docs/final-assessment.md` | Wave 5 |
| 21 | Navigable public GitHub repo | partial | [`README.md`](../README.md) | Waves 1–2 graph, models & chapters live; Wave 3–5 chapters & `site/` pending |
| 22 | Reproducible datasets, models & tests | complete | [`models/`](../models/), [`scripts/`](../scripts/), [`tests/`](../tests/) | 4 offline stdlib Python models + graph pipeline (`21/21` deterministic unit tests passing) |
| 23 | Living maintenance plan & agent skill | partial | [`skills/pax-silica-update/SKILL.md`](../skills/pax-silica-update/SKILL.md) | Skill live; living update protocol finalized in Wave 5 |
| 24 | Limitations & corrections log | partial | [`updates/CORRECTIONS.md`](../updates/CORRECTIONS.md), [`clash/disputes.csv`](../clash/disputes.csv) | 16 cross-family disputes (`DSP-001`–`DSP-016`) & 3 audited corrections logged |
| 25 | Findings most likely to change & watchlist | pending | `docs/WHAT_WE_DONT_KNOW.md` | Wave 5 |
