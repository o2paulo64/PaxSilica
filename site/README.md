# Interactive Knowledge Graph & Explorer (`site/`)

Layer 4 of the Pax Silica architecture: a **zero-backend static web application** (GitHub Pages ready, zero build step, zero external CDN dependencies) powered dynamically by [`graph/graph.json`](../graph/graph.json) and client-side formulas mirroring [`models/`](../models/).

## Files

- [`index.html`](./index.html) — Semantic 4-view explorer shell (`#graph`, `#claims`, `#countries`, `#calculator`).
- [`styles.css`](./styles.css) — High-contrast archival editorial stylesheet using system serif/sans/mono stacks.
- [`app.js`](./app.js) — Dynamic `graph.json` loader (`./graph.json` with automatic fallback to `../graph/graph.json`), SVG force-directed graph with pan/zoom/drag and Inspector Drawer, searchable Claim Verdict Explorer, Philippines vs. ASEAN & Global Matrix, and audited Impact Calculator.

## Views

1. **Overview & Interactive Knowledge Graph (`#graph`):** Displays the central civic question, dynamic live counts from `graph.json`, an interactive pan/zoom/drag SVG graph (showing connected non-source nodes by default, with toggles for raw sources and isolated nodes), edge-certainty filters (`verified`, `documented_proposal`, `indirect`, `disputed`), and an Inspector Drawer with `verified_by`/`run_ref` provenance, clickable canonical source citations, and incoming/outgoing edges.
2. **Claim Verdict Explorer (`#claims`):** Searchable verification ledger bound to `tables.claims` with verdict, topic, and confidence filters plus expandable rows showing `locators`, `counterevidence`, `uncertainty`, `revision_trigger`, echo-chain `independent_root_count`, and linked canonical sources.
3. **Philippines vs. ASEAN & Global Matrix (`#countries`):** Filterable across **ASEAN (11 States)**, **Pax Silica Signatories + Taiwan**, and **All Jurisdictions**, highlighting the Philippines and strictly rendering blank numeric fields as `Unknown / Unspecified` (never `0`).
4. **Interactive Philippines Impact Calculator (`#calculator`):** Mirrors the audited formulas in [`models/power_model.py`](../models/power_model.py), [`models/water_model.py`](../models/water_model.py), [`models/fiscal_jobs_model.py`](../models/fiscal_jobs_model.py), and [`models/households_model.py`](../models/households_model.py) with zero PUE double-counting and explicit `Unknown ≠ 0` markers.

## Preview Locally

From the repository root:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000/site/` (fetches `../graph/graph.json` automatically).

## Deploying on GitHub Pages

Copy or publish `graph/graph.json` alongside `site/` (so `./graph.json` sits next to `index.html`), or serve from the repository root with GitHub Pages pointing to `/site` (with `graph.json` copied into `site/` during the Pages build step). `app.js` tries `./graph.json` first and falls back to `../graph/graph.json`.
