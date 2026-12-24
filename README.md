# Pax Silica — Public Research & Knowledge Graph

> **Central question:** If Filipinos contribute land, power, water, labor, public money, or strategic alignment to Pax Silica, what do they receive in return, who receives it, and could they get a better deal?

**Pax Silica** is a public, living, adversarially audited research repository, reproducible quantitative model suite, and typed knowledge graph examining the U.S.-led Pax Silica initiative — anchored on the Philippines and benchmarked across **26 signatories + Taiwan**, all **11 ASEAN states**, and **24 international case studies**.

Built for an **AI-enthusiastic Filipino reader** who wants the unvarnished truth — neither hype nor blanket anti-AI/anti-US outrage. Every factual claim is cross-examined across independent model families (`Codex Astra ↔ Gemini Neon`), backed by archived official PDFs and verbatim captures, separated strictly from opinion (`opinions/`), and tested via offline Python models.

---

## Start Reading

- **Short on time?** Start with the [**5-Minute & 15-Minute Quick Start**](docs/QUICK_START.md), [**Executive Summary**](docs/EXECUTIVE_SUMMARY.md), or [**Current Status Dashboard (`2026-12-24`)**](docs/CURRENT_STATUS.md).
- **Want the bottom line & action plan?** Read the [**Independent Final Assessment**](docs/final-assessment.md), [**10 Counterfactual Pathways (`Cases A–J`)**](docs/chapters/09-counterfactuals.md), and the 12-clause [**Philippine Negotiating Term Sheet**](docs/negotiating-term-sheet.md).
- **Want to explore the data yourself?** Open the zero-backend [**Interactive Knowledge Graph & Impact Calculator (`site/`)**](site/) or run the offline Python models in [`models/`](models/).
- **Want an independent dissenting/creative voice?** Read [**Claude Opus 5.5's Independent Perspective (`OPU-001`–`006`)**](opinions/opus-5-5-independent-perspective.md).

---

## Complete Investigation Snapshot (`2026-12-24`, `Asia/Manila`)

| Layer / Asset | Verified Scale | Key Links |
| :--- | :--- | :--- |
| **Canonical Knowledge Graph** | **`558` rows → `493` nodes, `65` typed edges** across 11 validated CSV tables (`213` verified sources, `59` reconciled claims, `36` normalized countries, `19` stakeholders, `16` open questions) | [`graph/`](graph/) · [`graph/graph.json`](graph/graph.json) |
| **Primary Public Archive** | **`15` official government PDFs** (SHA-256 + text/OCR, incl. `NCIP AO 3 s.2026` & `BSP SEFI 2026-12-23`) + **`6` verified text captures** (Palace/FSI/PSA/IEA/BHRRC) | [`documents/pdfs/`](documents/pdfs/) · [`runs/intake/owner-captures/`](runs/intake/owner-captures/) |
| **Adversarial Audit Trail** | **Waves 1–5 blind dossiers + reciprocal audits** reconciling **`28` formal disputes** (`DSP-001`–`028`) & transparent corrections log | [`clash/disputes.csv`](clash/disputes.csv) · [`updates/CORRECTIONS.md`](updates/CORRECTIONS.md) |
| **Reproducible Models & Tests** | **4 offline stdlib Python calculators** (power, water, fiscal/jobs, households) + graph pipeline — **`21/21` unit tests passing** | [`models/`](models/) · [`tests/`](tests/) |
| **Full Public Dossier** | **Chapters 1–9** + Term Sheet + Final Assessment + Quick Start + What We Know / Don't Know + 2027 Watchlist + Living Maintenance Plan | [`docs/CHECKLIST.md`](docs/CHECKLIST.md) · [`docs/chapters/`](docs/chapters/) |
| **Interactive Web Explorer** | **Zero-backend GitHub Pages app** (force-directed graph, claim ledger, ASEAN matrix, live calculator matching Python to `1e-9`) | [`site/`](site/) · [`site/index.html`](site/index.html) |

### Chapters 1–9 Index
1. [Ch. 1 — Introduction, Paper Trail & Verified Chronology](docs/chapters/01-introduction-and-timeline.md)
2. [Ch. 2 — Philippine Law, Sovereignty, Land Tenure & `HB 11758`](docs/chapters/02-law-sovereignty-and-land.md)
3. [Ch. 3 — Electricity, Water, Climate & Environmental Engineering](docs/chapters/03-energy-water-and-environment.md)
4. [Ch. 4 — Public Finance, Lease Benchmarks, Jobs, Upgrading & Household Distribution](docs/chapters/04-finance-jobs-and-distribution.md)
5. [Ch. 5 — Communities, Indigenous Rights, Local Governance & Public Opinion](docs/chapters/05-communities-and-indigenous-rights.md)
6. [Ch. 6 — Geopolitics, U.S. Tariffs & Export Controls, China & ASEAN Benchmarking](docs/chapters/06-geopolitics-us-china-and-asean.md)
7. [Ch. 7 — International Case Studies: What Host Economies Actually Kept](docs/chapters/07-international-case-studies.md)
8. [Ch. 8 — Public Discourse, Stakeholder Steelmen & Viral Fact-Checks](docs/chapters/08-public-discourse-stakeholders-and-fact-checks.md)
9. [Ch. 9 — Counterfactual Pathways (`Cases A–J`)](docs/chapters/09-counterfactuals.md)

Also see: [What We Know](docs/WHAT_WE_KNOW.md) · [What We Don't Know & 2027 Watchlist](docs/WHAT_WE_DONT_KNOW.md) · [Living Maintenance Plan](docs/MAINTENANCE.md)

---

## Architecture (4 Layers)

```text
PaxSilica/
├── runs/           # Layer 1 — Independent blind AI research, social pulses & audited web intakes
├── clash/          # Layer 2 — Reciprocal cross-family audits & disputes.csv (Astra ↔ Neon)
├── graph/          # Layer 3 — Canonical Typed Knowledge Graph (11 CSV tables + graph.json)
├── documents/      # Public primary official PDFs (SHA-256 verified) + extracted text
├── models/         # Reproducible offline Python calculators (power, water, fiscal/jobs, households)
├── docs/           # Reader-facing synthesis, Chapters 1–9, Term Sheet & Final Assessment
├── opinions/       # Clearly labeled independent commentary (incl. Claude Opus 5.5 essay)
├── site/           # Layer 4 — Zero-backend static GitHub Pages interactive explorer
├── updates/        # Append-only changelog and transparent corrections log
├── prompts/        # Deep Research, social-pulse & owner CAPTCHA/PDF capture queue
├── scripts/        # Graph validator, compiler (syncing graph.json & site/graph.json), PDF archivist
├── tests/          # Automated schema, epistemic-guard, and quantitative model unit tests
└── skills/         # Living update skill (`pax-silica-update`) for periodic updates
```

---

## Run & Verify Locally

```bash
# 1. Validate canonical CSVs, compile graph/graph.json + site/graph.json, and run all 21 unit tests
python3 scripts/validate_graph.py
python3 scripts/build_graph.py
python3 -m unittest discover -s tests -v

# 2. Run any quantitative model directly (append --json for deterministic machine output)
python3 models/power_model.py
python3 models/water_model.py
python3 models/fiscal_jobs_model.py
python3 models/households_model.py

# 3. Preview the zero-backend interactive GitHub Pages explorer locally
python3 -m http.server 8000
# Open http://localhost:8000/site/
```

---

## Epistemic Standards & Licensing

1. **Primary records first.** Official PDFs, laws, filings, grid/water data, and full transcripts beat press summaries. Echoes are deduplicated via `upstream_id`.
2. **Stage discipline.** Never blur *ambition, proposal, negotiation, signature, legal force, funding, disbursement, construction, operation,* and *measured outcome*.
3. **Unknown ≠ zero.** Missing terms stay blank (`""`) with a tracked row in [`graph/open_questions.csv`](graph/open_questions.csv).
4. **Facts vs. opinions.** Verified facts live in [`graph/`](graph/) and [`docs/`](docs/); signed commentary lives strictly in [`opinions/`](opinions/).

- **Citation:** See [`CITATION.cff`](CITATION.cff)
- **Research, graph data & documentation:** [CC BY 4.0](LICENSE-CC-BY-4.0)
- **Code, scripts, models, tests & site:** [MIT License](LICENSE-MIT)
- **Third-party & government documents:** See [`LICENSE`](LICENSE). Only public official government PDFs are archived; paywalled sources are cited without committing full copies.
