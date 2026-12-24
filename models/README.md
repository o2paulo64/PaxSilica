# Quantitative Models (`models/`)

Reproducible Python models and unit-tested sensitivity calculations supporting the Pax Silica investigation (licensed under [MIT](../LICENSE-MIT)).

## Planned Modules (Wave 2)

- `models/power_model.py` — Luzon grid capacity, peak coincidence, hypothetical 50–2,000 MW IT/facility load cases (`MWh = IT_MW * utilization * PUE * 8760`, never double-counting PUE), dedicated vs. pooled grid upgrade tariff impacts.
- `models/water_model.py` — Capas/Bamban/Tarlac watershed & aquifer baselines, dry-season stress, cooling WUE (air, evaporative, liquid, closed-loop, recycled), indirect power-generation water.
- `models/fiscal_jobs_model.py` — PHP & USD capital accounting (dated FX, real/nominal discount rates), domestic value retained vs. repatriated profit, cost per lasting job, revenue/jobs per hectare & per MW, opportunity-cost comparisons.
- `models/households_model.py` — Documented PSA/regional baselines for clearly hypothetical Philippine household profiles (zero fabricated testimony).

## Standards

- Keep unobserved inputs explicitly `None` / blank (`""`) rather than inventing `0` or placeholder guesses.
- Pair every model file with unit tests in [`tests/`](../tests/) checking known simple cases and unit conversions.
