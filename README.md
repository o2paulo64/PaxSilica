# PaxSilica

> Public research repository for **PaxSilica**.
>
> _Replace this section with your research scope, objectives, and key questions._

---

## Repository Structure

```text
PaxSilica/
├── docs/          # Research notes, briefs, literature reviews, and working drafts
├── sources/       # Source index (CSV), BibTeX bibliography, and source summaries
├── data/          # Raw (immutable) and processed datasets
│   ├── raw/
│   └── processed/
├── analysis/      # Reproducible scripts, notebooks, and data pipelines (MIT)
├── timeline/      # Chronological log of events and milestones (CSV)
├── assets/        # Figures, charts, diagrams, and maps
├── templates/     # Reusable Markdown templates for notes, sources, and profiles
├── .github/       # Issue forms and pull request checklist
├── CITATION.cff   # Machine-readable citation metadata
├── CONTRIBUTING.md
└── LICENSE        # Dual license: CC BY 4.0 (research/docs) & MIT (code/scripts)
```

## Quick Start

1. **Add a research note:** Copy [`templates/research-note.md`](templates/research-note.md) into [`docs/`](docs/) using `YYYY-MM-DD-short-topic-slug.md`.
2. **Log a source:** Add an entry to [`sources/sources-index.csv`](sources/sources-index.csv) (and [`sources/bibliography.bib`](sources/bibliography.bib) if using BibTeX), and optionally create a summary from [`templates/source-summary.md`](templates/source-summary.md).
3. **Track milestones:** Append dated entries to [`timeline/events.csv`](timeline/events.csv) linked to a `source_id`.
4. **Store datasets:** Keep original, unmodified files in [`data/raw/`](data/raw/) and derived outputs in [`data/processed/`](data/processed/).
5. **Add scripts or notebooks:** Place analysis code under [`analysis/`](analysis/) with clear dependency and reproduction steps.

## Conventions

- **Dates:** Use ISO 8601 (`YYYY-MM-DD`) in filenames, frontmatter, and CSV tables.
- **Filenames:** Use lowercase `kebab-case` (e.g., `2026-12-24-initial-scoping.md`).
- **Source attribution:** Link claims in research notes to verifiable entries in [`sources/sources-index.csv`](sources/sources-index.csv) using stable `source_id` keys (e.g., `SRC-001`).
- **Status tags:** Mark drafts clearly in frontmatter (`seed`, `draft`, `review`, `published`).

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for full guidelines.

## Citation

If you reference material from this repository, see [`CITATION.cff`](CITATION.cff) or use GitHub's **Cite this repository** button in the sidebar.

## License

- **Research notes, documentation, datasets, and visual assets:** [CC BY 4.0](LICENSE-CC-BY-4.0)
- **Code, scripts, and notebooks:** [MIT License](LICENSE-MIT)

See [`LICENSE`](LICENSE) for full details.
