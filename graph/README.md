# Canonical Typed Knowledge Graph (`graph/`)

This directory is the **single source of truth** for verified facts, documents, actors, projects, investments, events, claims, country comparisons, stakeholders, tracked unknowns, and typed relationships across Pax Silica.

All CSVs are UTF-8, pipe-separated (`|`) for multi-value reference fields, use strict calendar-valid ISO 8601 dates (`YYYY-MM-DD`, or `YYYY-MM` / `YYYY` when finer precision is unavailable), leave unknown numeric fields **blank (`""`) — never `0` or `"TBD"`**, and compile into [`graph.json`](graph.json) via [`scripts/build_graph.py`](../scripts/build_graph.py).

---

## Tables & ID Prefixes

| File | Node Prefix | One Row Per |
| :--- | :--- | :--- |
| `sources.csv` | `SRC-` | Unique verifiable source URL/record (with multi-hop `upstream_id` echo-chain resolution) |
| `entities.csv` | `ENT-` | Country, agency, company, community, NGO, coalition, official, or statute |
| `documents.csv` | `DOC-` | Official letter, diplomatic note, declaration, bill, law, briefing, permit, or annex |
| `projects.csv` | `PRJ-` | Specific site, parcel, data center, corridor, power plant, or water infrastructure project |
| `investments.csv` | `INV-` | Distinct capital commitment, announcement, disbursement, or fiscal figure (with `double_count_group`) |
| `events.csv` | `EVT-` | Dated historical or current milestone |
| `claims.csv` | `CLM-` | Verifiable factual assertion or disputed public/viral claim (append-only via `superseded_by`) |
| `countries.csv` | `CTY-` | Country-level participation & normalized deal-terms benchmark (Philippines, ASEAN, global peers) |
| `stakeholders.csv` | `STK-` | Organized supporter, critic, community, or institutional position |
| `open_questions.csv` | `QST-` | Tracked missing document, unresolved contradiction, or unanswered empirical question |
| `edges.csv` | `EDG-` | Typed, sourced, locator-backed directed relationship between valid node types |

---

## Provenance & Locator Format

- **Cross-family provenance (`run_ref`, `verified_by`, `last_verified`):** Canonical rows record which independent run (`AST-...`, `NEO-...`, `PLS-...`, `INT-...`) drafted them and which **different model family** verified the primary citation before promotion.
- **Structured locators (`locators` / `locator`):** Cite exact addressable targets using pipe-separated tokens such as `DOC-001#p2`, `DOC-001#§4`, `DOC-001#AnnexA`, `SRC-003@para4`, `SRC-010@12:34`. Free-text vague locators like `"web"` are unacceptable.

---

## Controlled Vocabularies (Enforced by `scripts/validate_graph.py`)

- **`source_type` (`sources.csv`):**
  - *Primary-eligible types:* `official_document`, `diplomatic_note`, `legislation`, `court_ruling`, `regulatory_filing`, `briefing_transcript`, `official_statement`, `dataset`
  - *Secondary/public-discourse types (cannot be marked `verification_status=primary`):* `academic_paper`, `think_tank`, `news_reporting`, `advocacy_report`, `social_post`, `video_transcript`, `other`
- **`verification_status` (`sources.csv`):** `primary`, `verified_secondary`, `unverified`, `disputed`, `blocked_access`
- **`stage` (`documents.csv`, `projects.csv`, `investments.csv`):** `ambition`, `proposal`, `negotiation`, `signed`, `legally_effective`, `funded`, `disbursed`, `under_construction`, `operational`, `measured_outcome`, `stalled`, `rejected`, `superseded`, `withdrawn`, `unknown`
- **`amount_basis` (`investments.csv`):** `announced`, `expression_of_interest`, `binding_commitment`, `approved_budget`, `disbursed`, `fiscal_estimate`, `unknown`
- **`country_role` (`countries.csv`):** `founding_signatory`, `signatory`, `partner`, `observer`, `attendee`, `non_signatory_benchmark`, `declined`
- **`counterparty_type` (`countries.csv`):** `gov_to_gov`, `gov_to_company`, `multilateral`, `mixed`, `none`, `unknown`
- **`evidence_type` (`claims.csv`):** `verified_fact`, `documented_proposal`, `official_statement`, `contractual_commitment`, `independent_estimate`, `inference`, `allegation`, `speculation`, `value_judgment`
- **`verdict` (`claims.csv`):**
  - `supported` — confirmed by primary evidence or ≥2 independent upstream roots
  - `mixed` — partly true, partly misleading or missing decisive context
  - `misleading` — factually distorted, cherry-picked, or omits material qualifiers
  - `false` — contradicted by primary evidence or ≥2 independent upstream roots
  - `outdated` — previously accurate but superseded by a newer event/document (link `superseded_by`)
  - `insufficient_evidence` — **checked**, and public primary records genuinely do not exist or remain undisclosed
  - `unverified` — **not yet checked** against primary sources (temporary intake state only)
- **`confidence` (`claims.csv`, `events.csv`):** `high`, `medium`, `low`
- **`certainty` (`edges.csv`):** `verified`, `documented_proposal`, `indirect`, `disputed`, `conjectural`
- **`relation` (`edges.csv`):** `PROPOSED`, `TRANSMITTED`, `SIGNED`, `SUPERSEDES`, `AMENDS`, `LOCATED_IN`, `OVERLAPS`, `REGULATES`, `OPERATES`, `FUNDS`, `COMMITS_TO`, `IMPACTS`, `DISPLACES_RISK`, `SUPPORTS`, `OPPOSES`, `DISPUTES`, `CONTRADICTS`, `CITES`, `DERIVED_FROM`, `PARTICIPATES_IN`, `COMPARABLE_TO`, `DEPENDS_ON`, `ANSWERS`, `BLOCKS`

---

## Validation & Build

```bash
python3 scripts/validate_graph.py
python3 scripts/build_graph.py
python3 -m unittest discover -s tests -v
```
