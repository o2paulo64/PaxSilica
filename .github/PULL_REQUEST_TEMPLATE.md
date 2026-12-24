## Summary

<!-- Briefly describe what this pull request adds, disputes, or corrects. -->

## Type of Change

- [ ] Canonical knowledge graph update (`graph/`)
- [ ] Primary public document / PDF archive (`documents/`)
- [ ] Independent AI run or social pulse (`runs/`)
- [ ] Adversarial clash / judge ruling (`clash/`)
- [ ] Quantitative model or test (`models/`, `tests/`)
- [ ] Reader dossier or labeled opinion (`docs/`, `opinions/`)
- [ ] Dated update or correction (`updates/`)
- [ ] Scripts, site, prompts, or living skill (`scripts/`, `site/`, `prompts/`, `skills/`)

## Verification Checklist

- [ ] `python3 scripts/validate_graph.py` passes with zero errors
- [ ] `python3 scripts/build_graph.py` regenerated `graph/graph.json` cleanly
- [ ] `python3 -m unittest discover -s tests -v` passes
- [ ] Every factual claim cites a valid `source_id` and locator; syndicated echoes link `upstream_id`
- [ ] Unknown numbers are left blank (never `0`) and logged in `graph/open_questions.csv`
- [ ] Facts (`graph/`, `docs/`) are cleanly separated from commentary (`opinions/`)
- [ ] No paywalled/copyrighted third-party files, private personal info, or secrets are included
