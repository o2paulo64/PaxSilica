# Contributing to PaxSilica

Thank you for contributing to this research repository. To keep research notes, sources, and datasets consistent and verifiable, please follow these guidelines.

## Research Hygiene

1. **Cite primary sources whenever possible.** Record every referenced source in [`sources/sources-index.csv`](sources/sources-index.csv) with a unique `source_id` (e.g., `SRC-001`) and include an archive link (e.g., Wayback Machine or archive.today) when available.
2. **Distinguish facts from interpretation.** Clearly separate verified observations, quotes, and data from hypotheses, commentary, or open questions.
3. **Preserve raw data.** Never overwrite files in [`data/raw/`](data/raw/). Document transformations via scripts in [`analysis/`](analysis/) and write derived outputs to [`data/processed/`](data/processed/).
4. **Respect third-party rights.** Do not commit paywalled full-text PDFs or copyrighted works without permission. Link to them and write your own structured summary instead.

## File & Naming Conventions

- Use **lowercase `kebab-case`** for filenames (no spaces or special characters).
- Prefix dated notes with **ISO 8601 dates**: `YYYY-MM-DD-topic-slug.md`.
- Start new Markdown files from the relevant template in [`templates/`](templates/).
- Keep YAML frontmatter fields (`title`, `date`, `status`, `tags`, `sources`) up to date.

## Branch & Pull Request Workflow

1. Create a descriptive branch (e.g., `note/topic-name`, `source/add-report`, `data/clean-dataset`).
2. Make focused, well-scoped commits with clear messages.
3. Open a Pull Request and complete the checklist in the PR template.
4. For open research questions or source suggestions before drafting, open an Issue using the templates under `.github/ISSUE_TEMPLATE/`.

## Licensing of Contributions

By contributing to this repository, you agree that:
- Research notes, documentation, datasets, and visual assets are licensed under **CC BY 4.0** ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)).
- Code, scripts, and analytical notebooks are licensed under the **MIT License** ([`LICENSE-MIT`](LICENSE-MIT)).
