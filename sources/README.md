# Sources (`sources/`)

Central registry of primary and secondary sources referenced across this repository.

## Files

- [`sources-index.csv`](sources-index.csv) — Master tabular index of all tracked sources (`SRC-001`, `SRC-002`, ...).
- [`bibliography.bib`](bibliography.bib) — BibTeX entries for academic papers, official documents, and reports.

## Source Summaries

For important reports, treaties, statements, or papers, add a dedicated summary under `sources/summaries/` using [`templates/source-summary.md`](../templates/source-summary.md), named after its ID (e.g., `SRC-001-short-title.md`).

## Verification Status Values

Use consistent values in the `verification_status` column of `sources-index.csv`:

- `primary` — Official government, institutional, or first-hand source
- `verified` — Secondary source corroborated by primary evidence
- `unverified` — Needs independent corroboration
- `disputed` — Conflicting accounts exist (explain in `notes`)
