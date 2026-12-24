# RESEARCH_PLAYBOOK.md — Multi-AI Wave Plan & Investigation Scope

This playbook adapts a 35-domain investigative framework into **5 focused execution waves** designed to maximize primary-source depth, prevent shallow checklist padding, and pit independent AI engines against one another before canonical synthesis.

---

## Team Division of Labor

| Engine | Primary Strength | Assigned Role |
| :--- | :--- | :--- |
| **Gemini Neon** (Lead & Adversarial `high`) | Fast open-web discovery through Dec 2026, direct open gov PDF/HTML extraction (`pdftotext`), long-context collation | Lead Collator, Graph Compiler, Primary Docs & ASEAN Benchmarking (`runs/neon/`), and **Adversarial Reconciliation** (`clash/`) |
| **Codex Astra** (`medium`/`high`) | Forensic legal/financial synthesis, reproducible Python models & unit tests, rigorous code/data verification | Independent PH Forensics & Quantitative Modeling (`runs/astra/`, `models/`), and **Adversarial Cross-Examination** (`clash/`) |
| **Codex Astra** (`low`, Chrome) | Signed-in Chrome access to X/Grok, Reddit, Facebook, paywalled journalism, Gemini Web & ChatGPT Web Deep Research | Social Pulse Collector (`runs/pulse/`) & Web Deep Research Intake (`runs/intake/`) |
| **Claude Opus 5.5** (`AgPro` → `AgUltra`) | Distinct independent perspective, original framing, and deep critical commentary | **Reserved strictly for its own independent commentary, ideas, and perspective on the topic** (`opinions/` / final independent lens) — NOT used for routine reconciliation or scraping |
| **Human Reviewer (Owner)** | CAPTCHA-gated public `.gov.ph` portals (`pco.gov.ph`, `fsi.gov.ph`), triggering/downloading Web Deep Research exports, final editorial calls | Public CAPTCHA/PDF Queue (`prompts/04-owner-captcha-and-pdf-queue.md`) |

---

## Wave Structure (Mapping All 35 Investigative Domains)

### Wave 0 — Foundation & Schema Audit *(Current)*
- Build 4-layer repo, typed `graph/` CSV schemas, `scripts/validate_graph.py`, `scripts/build_graph.py`, `scripts/fetch_public_pdf.py`, and Deep Research prompt packs.
- Run a compact **Opus 5.5 (`AgPro`) Gate-0 Audit** on the schema and methodology before Wave 1 begins.

### Wave 1 — The Hard Paper Trail, Timeline & Verified Baseline
*Covers Brief §§3–7, §25 (initial), §28.*
- **Deliverables:**
  - Archive verified public official PDFs into `documents/pdfs/` + extracted text into `documents/text/` (starting with the April 2026 PH Embassy Note Verbale + BCDA letter to U.S. State Dept, US State Dept declarations, congressional resolutions, BCDA/BOI/DEPDev releases).
  - Exact clause-by-clause document register (`documents.csv`): 4,000 acres / 1,618 ha, 2-year lease-free grace period, Year 3+ *"To be discussed"* rate, reversion clause, missing Annex A map, December 2026 BCDA Chief Ariel Nepomuceno statement, Nov 18 Marcos non-signing, Dec 3 $126M+ US–PH DEPDev agreement, Jacob Helberg resignation effective Jan 5, 2027.
  - Full chronology (`events.csv`) distinguishing historical antecedents (former Clark base, RA 7227 / BCDA, New Clark City, CHIPS Act, Luzon Economic Corridor) from Pax Silica actions.
  - Verified Philippine site & parcel inventory (`projects.csv`) — requiring documentary links before attributing any pre-existing development to Pax Silica.
- **Blind runs:** Astra (`high`) + Neon (`high`) independently; plus Astra (`low`) kicks off Web Deep Research & X/Grok Pulse prompts.
- **Clash Gate 1:** Cross-family verification (Astra audits Neon & Gemini Web outputs; Neon `high` audits Astra & ChatGPT Web outputs), 10% random spot-audit of **agreed** rows + 100% audit of headline numbers (acres, rent, $126M, jobs, taxes), and Lead reconciliation of contradictions and missing primary documents.

### Wave 2 — Philippines Domestic Reality, Law & Quantitative Models
*Covers Brief §§8–15, §24.*
- **Law, Land & Sovereignty:** Philippine Constitution, foreign lease statutes (RA 7652 / amendments), BCDA charter (RA 7227), PEZA (RA 7916), IPRA (RA 8371 / FPIC), environmental/ECC rules, treaty vs. executive agreement & Senate concurrence, clause-by-clause comparison with EDCA, VFA, and former US bases.
- **Why Data Centers Dominate + Quantitative Models (`models/`):**
  - **Electricity (`models/power_model.py`):** DOE, ERC, NGCP, IEMOP Luzon baselines; hypothetical 50/100/250/500/1,000/2,000 MW cases distinguishing IT vs. facility load (`MWh = IT_MW * utilization * PUE * 8760`, never double-counting PUE), peak coincidence, tariff allocation, dedicated vs. pooled grid costs.
  - **Water & Environment (`models/water_model.py`):** Capas/Bamban/Tarlac watersheds, dry-season stress, cooling WUE (air/evaporative/liquid/closed-loop/recycled), indirect power-generation water, wastewater/diesel/emissions.
  - **Follow the Money & Jobs (`models/fiscal_jobs_model.py`):** Announced vs. binding vs. disbursed capital (no double-counting), PHP & USD with dated FX, cost per lasting job, revenue/jobs per hectare & per MW, domestic value retained vs. repatriated profit, opportunity cost of public funds/land/power/water.
- **Communities & Distribution:** Affected Ayta/Aeta communities (preferred names, ancestral domain/CADT, FPIC, prior Clark displacement vs. incremental impact), farmers, neighbors; distributional table across Philippine income strata + clearly labeled hypothetical household profiles built on documented PSA/regional baselines (zero fabricated testimony).
- **Clash Gate 2:** Cross-family audit of Python formulas, units, legal citations (incl. Art. XII §3 1,000-ha cap, RA 7917/9400, RA 12252, NGCP/State Grid RA 9511, *Saguisag*/*Chavez*), 10% consensus spot-check + 100% headline numbers; Lead reconciles legal traps & distributional blind spots.

### Wave 3 — Geopolitics, ASEAN Benchmarking & International Case Studies
*Covers Brief §§16–18, §22.*
- **US Objectives & Leverage:** Official strategy vs. inferred commercial/security incentives, what Washington loses without the Philippines, substitute hosts, Manila's actual bargaining leverage, lock-in & conflict exposure.
- **China & Strategic Autonomy:** Refining dominance, bilateral trade/investment/West Philippine Sea/Taiwan contingencies, testing US vs. Chinese/Japanese/Korean/EU/domestic alternatives against identical legal/fiscal/environmental criteria.
- **Country-by-Country Comparison (`countries.csv`):** Every confirmed signatory, partner, observer, and ASEAN peer (Singapore, Malaysia/Johor, Vietnam, Indonesia, Thailand, Japan, South Korea, Australia, UK, Israel, etc.) normalized for agreement type, concessions, safeguards, and local resistance — directly testing *"is the Philippines giving more for less?"*
- **International Case Studies:** Ireland, Singapore, Johor, Taiwan, South Korea, Vietnam, Indonesia, Thailand, India, Japan, Chile, Uruguay, Mexico, US states, African mineral agreements — matched by climate, grid, and development stage before drawing lessons.
- **Intake merge:** Fold verified primary sources from Gemini Web Deep Research & ChatGPT Web Deep Research into `runs/intake/` and `graph/` (never trusting an unverified web-AI citation without inspecting or flagging it).

### Wave 4 — Public Discourse, Protests & Claim Verification Engine
*Covers Brief §§19–21, §25.*
- **Social Pulse (`runs/pulse/`):** Astra (`low`) + signed-in Chrome captures X / Grok-on-X, `r/Philippines`, public Facebook agency/advocacy pages, and news discussions — explicitly documenting search terms, sampling period, access limits, and why national sentiment stays `unknown` without representative polling.
- **Opposition & Supporter Mapping (`stakeholders.csv`):** Community, Ayta, farmer, environmental, labor, student, legislative, and international voices (verifying claims such as Greta Thunberg from primary statements); officials, investors, BCDA/BOI/DTI, business groups, economists. Strongest steelman for each side, tested against strongest counterevidence.
- **Fact-Check Database (`claims.csv`):** Rigorous verdicts (`supported`, `mixed`, `misleading`, `false`, `outdated`, `insufficient_evidence`) on all major viral claims (free/ceded land, US ownership, disguised military bases, constitutional violations, city-scale electricity, bill spikes, drained aquifers, displacement figures, 190k jobs / ₱75B taxes, AI leadership, etc.).
- **Transparency & FOI Requests:** Exact public-record requests naming custodian, date range, annexes, and acceptable redactions (drafted for public use, never submitted automatically).

### Wave 5 — Grand Adversarial Clash, Counterfactuals, Negotiating Position, Interactive Graph & Living Loop
*Covers Brief §§23, §§26–27, §§29–35.*
- **10 Counterfactual Pathways (Cases A–J):** 5-, 10-, and 20-year structured comparison (Decline, Documented terms, Renegotiate, Selective participation, Data-center host, Domestic strategy, Partial implementation, AI downturn, Regional crisis, Industrial upgrading) — zero invented probabilities.
- **Philippine Negotiating Term Sheet (`docs/negotiating-term-sheet.md`):** Non-negotiables, strongly recommended clauses, desirable gains, negotiable concessions, monitoring triggers, clawbacks, and investor-deterrence tradeoffs.
- **Grand Adversarial Review & Final Verdict:** Full 8-perspective quality audit (supporter, critic, economist, engineer, legal analyst, affected-community lens, source auditor, bias auditor) led by **Astra ↔ Neon (`high`)** and Lead reconciliation. Direct answer to *"Should I support Pax Silica, oppose it, demand changes, or reserve judgment?"* plus clearly labeled independent commentary & perspective columns in `opinions/` (including **Claude Opus 5.5's** own independent ideas and commentary on the evidence).
- **Interactive Knowledge Graph (`site/`):** Zero-backend GitHub Pages explorer compiled directly from `graph/graph.json` (interactive node/edge graph, filterable claim-verdict table, Philippines vs. ASEAN matrix, and live MW/water/fiscal calculator).
- **Living Research Autopilot:** Verify `skills/pax-silica-update/SKILL.md` and configure optional periodic pulse/update runs so new filings, hearings, and X pulse append cleanly into `updates/`.

---

## Reader Acceptance Checklist (25 Deliverables)

Tracked continuously in `docs/CHECKLIST.md` (`complete | partial | blocked | pending`):
1. Five-minute introduction · 2. Fifteen-minute explanation · 3. Executive summary · 4. Full investigation · 5. Historical timeline · 6. Current status dashboard · 7. Master knowledge graph / mind map · 8. Document register · 9. International & ASEAN comparison · 10. Financial model & interpretation · 11. Energy, water & environmental assessment · 12. Distributional assessment & household examples · 13. Stakeholder analysis · 14. Sentiment research & sampling limits · 15. Claim verification database · 16. Unresolved questions · 17. Primary source index · 18. Counterfactual scenario comparison · 19. Philippine negotiating position · 20. Independent recommendation · 21. Navigable public GitHub repo · 22. Reproducible datasets, models & tests · 23. Living maintenance plan & agent skill · 24. Limitations & corrections log · 25. Findings most likely to change & citizen watchlist.
