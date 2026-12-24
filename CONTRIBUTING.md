# Contributing to Pax Silica

Thank you for helping verify, challenge, or expand this public research repository. Every contribution — human or AI-assisted — must meet the same evidence standards.

## Research Hygiene

1. **Primary sources first.** Record every cited source in [`graph/sources.csv`](graph/sources.csv) with a unique `source_id` (`SRC-001`, ...) and include an archive link (Wayback Machine / archive.today) when available. Link syndicated/derivative articles to their `upstream_id`.
2. **Distinguish facts from interpretation and opinion.** Factual claims belong in [`graph/claims.csv`](graph/claims.csv) and [`docs/`](docs/) with locators (page, clause, timestamp). Commentary, steelmen, and perspective columns belong strictly in [`opinions/`](opinions/).
3. **Never blur project stage.** Always tag whether something is a proposal, negotiation, signed instrument, funded project, under construction, operational, stalled, or withdrawn.
4. **Preserve public provenance & respect copyright.** Only commit official public-domain government documents or explicitly permitted files to [`documents/pdfs/`](documents/pdfs/) (with SHA-256 hash and source URL). Never commit paywalled PDFs, copyrighted full texts, private personal information, or credentials.
5. **Unknown ≠ zero.** Leave missing numbers blank (`""`) and log the gap in [`graph/open_questions.csv`](graph/open_questions.csv).

## Validation Before Submitting a Pull Request

Run all checks locally and include the output in your PR description:

```bash
python3 scripts/validate_graph.py
python3 scripts/build_graph.py
python3 -m unittest discover -s tests -v
```

## Corrections & Disputes

Found a factual error, misread clause, broken unit conversion, or missing counterevidence?
- Open an issue using `.github/ISSUE_TEMPLATE/`, or submit a PR adding a dated entry to [`updates/CORRECTIONS.md`](updates/CORRECTIONS.md) and updating the affected `graph/claims.csv` row without erasing historical records.

## Licensing of Contributions

By contributing to this repository, you agree that:
- Research notes, graph datasets, documentation, and visual assets are licensed under **CC BY 4.0** ([`LICENSE-CC-BY-4.0`](LICENSE-CC-BY-4.0)).
- Code, models, scripts, tests, and site code are licensed under the **MIT License** ([`LICENSE-MIT`](LICENSE-MIT)).
