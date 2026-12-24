# Pax Silica — Public Research & Knowledge Graph

> **Central question:** If Filipinos contribute land, power, water, labor, public money, or strategic alignment to Pax Silica, what do they receive in return, who receives it, and could they get a better deal?

**Pax Silica** is a public, living, adversarially audited research repository and structured knowledge graph examining the U.S.-led Pax Silica initiative — anchored on the Philippines and benchmarked across ASEAN and partner nations.

This repository is built for readers who are **simultaneously open to AI-driven development and skeptical of unverified promises or knee-jerk opposition**. Every factual claim is linked to primary records where accessible, separated from interpretation and opinion, and cross-examined across independent AI research lanes.

---

## Current Status

- **Phase:** Repository architecture & primary-source pipeline initialized (`2026-12-24`, Manila time / `Asia/Manila`).
- **Next milestone:** Wave 1 — Primary Paper Trail & Verified Baseline (official BOI/BCDA/DFA/US State PDFs, Nov–Dec 2026 statements, signed-vs-proposed ledger, full chronology, and verified Philippine sites).

---

## Architecture (4 Layers)

```text
PaxSilica/
├── runs/           # Layer 1 — Independent blind AI research & raw browser/web intakes
│   ├── astra/      #   Codex Astra independent dossiers (ID prefix: AST-)
│   ├── neon/       #   Gemini Neon independent dossiers (ID prefix: NEO-)
│   ├── pulse/      #   X / Grok-on-X / Reddit / social pulse logs (ID prefix: PLS-)
│   └── intake/     #   Gemini Web / ChatGPT Web Deep Research & manual public captures (INT-)
├── clash/          # Layer 2 — Adversarial cross-examination & reconciliation (Astra ↔ Neon)
├── graph/          # Layer 3 — Canonical Typed Knowledge Graph (CSV tables + compiled graph.json)
├── documents/      # Public primary government PDFs (SHA-256 verified) + extracted text companions
├── models/         # Reproducible Python calculators (grid MW/PUE, water WUE, fiscal NPV, jobs)
├── docs/           # Public reader-facing synthesis, status dashboard, term sheet, final verdict
├── opinions/       # Clearly labeled commentary, steelman cases & minority perspectives
├── site/           # Layer 4 — Static GitHub Pages interactive graph & claim-verdict explorer
├── updates/        # Append-only dated updates, changelog, and corrections log
├── prompts/        # Ready-to-run Deep Research, X/Grok pulse, and public-document capture prompts
├── scripts/        # Graph validator, graph compiler, and public-PDF provenance fetcher (MIT)
├── tests/          # Automated schema, referential integrity, and model tests (MIT)
├── skills/         # Portable living-research skill (`pax-silica-update`) for periodic updates
└── assets/         # Verified maps, diagrams, charts, and public visual evidence
```

---

## Epistemic Standards

1. **Primary records first.** Official PDFs, diplomatic notes, legislation, regulatory filings, grid/water data, and full transcripts beat press summaries. Two models agreeing on one press release still equals **one source**.
2. **Stage discipline.** Never blur *ambition, proposal, negotiation, signature, legal force, funding, disbursement, construction, operation,* and *measured outcome*.
3. **Facts vs. opinions.** Verified facts and verdicts live in [`graph/`](graph/) and [`docs/`](docs/). Perspective essays, advocacy steelmen, and model commentary live strictly in [`opinions/`](opinions/).
4. **Unknown ≠ zero.** Missing figures stay blank (`""`) with a tracked row in [`graph/open_questions.csv`](graph/open_questions.csv) naming the custodian and required document.
5. **Adversarial scrutiny.** Independent research runs happen blind before cross-examination in [`clash/`](clash/). Disagreements reopen primary sources; unresolved minority views are preserved with evidence.

See [`AGENTS.md`](AGENTS.md) and [`RESEARCH_PLAYBOOK.md`](RESEARCH_PLAYBOOK.md) for the full multi-AI operating protocol, and [`CONTRIBUTING.md`](CONTRIBUTING.md) for public contributions and corrections.

---

## Validation & Build Commands

```bash
python3 scripts/validate_graph.py
python3 scripts/build_graph.py
python3 -m unittest discover -s tests -v
```

---

## Citation & Licensing

- **Citation:** See [`CITATION.cff`](CITATION.cff) or GitHub’s **Cite this repository** button.
- **Research, graph data, documentation, and visual assets:** [CC BY 4.0](LICENSE-CC-BY-4.0)
- **Code, scripts, models, tests, and site code:** [MIT License](LICENSE-MIT)
- **Third-party & government documents:** External sources remain under their original rights/terms. Only public official documents or permitted materials are archived in [`documents/`](documents/); paywalled or copyrighted works are cited and summarized without committing full copies.

See [`LICENSE`](LICENSE) for full details.
