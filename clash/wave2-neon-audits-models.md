# Clash Gate 2 Quantitative Model Audit — Neon (`high`) Audits Astra (`high`) Wave 2 Models & Tests

---

## 1. Audit Metadata, Scope & Executive Verdict

- **Auditor Role:** Clash Gate 2 Quantitative Model Auditor (`neon-high`)
- **Repository Base Commit:** `0ad3197`
- **Evidence Cutoff & Audit Date:** `2026-12-24` (`Asia/Manila`, `UTC+8`)
- **Writable Lane:** `/mnt/omarchy-data/PaxSilica/clash/wave2-neon-audits-models.md` *(strictly disjoint; zero edits to `models/`, `tests/`, `graph/`, `runs/`, `docs/`, or `clash/disputes.csv`; zero Git commands; zero subagents)*
- **Targets Audited:**
  1. `models/power_model.py` (`140` lines)
  2. `models/water_model.py` (`98` lines)
  3. `models/fiscal_jobs_model.py` (`202` lines)
  4. `models/households_model.py` (`108` lines)
  5. `models/README.md` (`87` lines)
  6. `tests/test_wave2_models.py` (`197` lines)
- **Ground-Truth Cross-Checks:** `AGENTS.md`, `RESEARCH_PLAYBOOK.md`, `clash/intake-neon-audits-chatgpt.md` (`INT-CHATGPT-001`–`020`), `clash/disputes.csv` (`DSP-005`, `DSP-006`), `graph/sources.csv`, `graph/investments.csv`, `graph/open_questions.csv`, `runs/intake/owner-captures/CAP-009-pco-briefing-2026-07-23.txt`, `runs/neon/wave2-law-sovereignty-and-communities.md`, and direct visual inspection of archived `DOC-008` (`HB 11758` pp. 14, 21–22).

### Executive Verdict: **`APPROVED_WITH_MINOR_FIXES`** *(Zero formula errors, zero unsourced constants, zero PUE double-counting, zero silent zero-substitutions — ready to commit to `main` after minor Wave 2 cross-reconciliation notes and two defensive edge-case guards)*

Astra High's Wave 2 quantitative model suite is **mathematically spotless, exceptionally disciplined, and 100% reproducible offline**. Every single core formula across all four modules was independently recomputed in Python across all scenario grids (`126` power load rows, `315` cooling water rows, `126` off-site thermal water rows, `8` TRAIN tax inversions, `18` CREATE MORE corporate tax rows, `42` employment rows, and `9` household/enterprise exposure profiles) with **zero arithmetic discrepancies**, **zero unsourced constants**, **zero network calls**, and **zero silent zero-substitutions for unknowns**.

Our adversarial cross-examination uncovered **no blocking calculation defects**, **two minor defensive edge-case gaps in `fiscal_jobs_model.public_npv()`**, and **three substantive Wave 2 cross-reconciliation nuances** where Neon High's parallel legal dossier (`runs/neon/wave2-law-sovereignty-and-communities.md` + direct inspection of archived `DOC-008` `HB 11758`) and reservoir-engineering stress tests sharpen model boundaries:

1. **`HB 11758 §19` taxpayer/Authority transmission-subsidy pathway (`power_model.py`, `models/README.md`):** `power_model.py` accurately models current law (`DOE DC2025-04-0008 §3.4`, `applicant_connection_in_TNP_RAB = False`), but does not yet flag archived **`HB 11758 §19`** (`DOC-008` p. 14, proposed bill), which explicitly permits **GAA taxpayer funding of Zone-to-grid interconnection** and **Authority-defrayed Locator transmission charges exempted from EPIRA (`RA 9136`) cross-subsidy bans**.
2. **`HB 11758 §27(f) & §28` halving of Capas's direct SCIT share from `2%` to `1%` (`fiscal_jobs_model.py`, `households_model.py`, `models/README.md`):** Both models display `RA 9400 §2`'s `3%` National / `2%` host LGU split (`₱20,000` per `₱1M` gross earned) and `RA 12066`'s `2%` RBE local tax, without noting that proposed **`HB 11758 §28`** (`DOC-008` pp. 21–22) would cut Capas's direct SCIT share in half to **`1%`** (`2%` National / `1%` Tarlac Province / `1%` Capas / `1%` AIDA) and cap Capas's ITH/EDR local tax at **`1%`** (`§27(f)`), while carving the zone out of `CREATE MORE` / FIRB oversight.
3. **Dry-season evaporation & dead-storage sensitivity (`water_model.py`):** `storage_m3()` supports `losses_mld` and `inflow_mld`, but `results()` only emits the zero-loss/zero-inflow usable-storage table (`7.8–10.8M m³` for `65–90 MLD × 120d`) without a non-zero loss/dead-storage sensitivity row (a realistic `+10 MLD` tropical evaporation/seepage loss plus `20%` dead/lahar-sediment storage raises gross impounding volume to **`11.25–15.00M m³`**).
4. **Defensive edge cases in `fiscal_jobs_model.public_npv()`:** (a) Passing a non-`dict` `terms` object raises `AttributeError` instead of `ValueError`; (b) extreme negative discount rates over long horizons (e.g., `discount_rate = -0.99`, `duration_years = 500`) underflow `(1 + discount_rate)**t` to `0.0` and raise an uncaught `ZeroDivisionError`.

---

## 2. Independent Execution, Determinism & Isolation Audit

Executed independently from `/mnt/omarchy-data/PaxSilica` with Python `3.10+` (`-B` no bytecode writes, in-memory JSON comparison, zero temp files):

| Check | Command / Verification | Observed Result | Verdict |
| :--- | :--- | :--- | :--- |
| **Full Unit Test Suite** | `python3 -m unittest discover -s tests -v` | **`20/20` tests `OK` in `0.308s`** (`17` Wave 2 model tests + `3` graph pipeline tests) | **PASS** |
| **`power_model.py` CLI** | Summary + `--json` × 2 runs | Clean exit `0`; byte-identical JSON (`51,245` bytes); strict JSON (`allow_nan=False`) valid | **PASS** |
| **`water_model.py` CLI** | Summary + `--json` × 2 runs | Clean exit `0`; byte-identical JSON (`126,088` bytes); strict JSON (`allow_nan=False`) valid | **PASS** |
| **`fiscal_jobs_model.py` CLI** | Summary + `--json` × 2 runs | Clean exit `0`; byte-identical JSON (`23,309` bytes); strict JSON (`allow_nan=False`) valid | **PASS** |
| **`households_model.py` CLI** | Summary + `--json` × 2 runs | Clean exit `0`; byte-identical JSON (`26,211` bytes); strict JSON (`allow_nan=False`) valid | **PASS** |
| **AST Import & Network/IO Audit** | Parsed AST of all 4 models + `test_wave2_models.py` | Models import **only Python stdlib** (`argparse`, `json`, `math`, `itertools`) + sibling model functions. **Zero network libraries, zero file reads/writes, zero third-party deps.** | **PASS** |

---

## 3. Line-by-Line Formula, Unit & Edge-Case Forensics

### 3.1 `models/power_model.py`

#### Formula & Unit Audit
- **Strict IT MW vs. Facility MW separation & zero PUE double-counting (`lines 64–78`):**
  - `it_average = rated_IT_MW * utilization`
  - `annual_IT_MWh = it_average * 8760`
  - `annual_facility_MWh = it_average * pue * 8760` (`= IT_MW * utilization * PUE * 8760`)
  - `facility_peak_MW = rated_IT_MW * pue` (explicitly documented in `models/README.md` as full IT load at constant PUE)
  - `coincident_MW = facility_peak_MW * coincidence`
  - Independently recomputed across all **`126`** rows (`7 IT × 3 util × 3 PUE × 2 coincidence`): exact match to `<1e-12` relative tolerance; zero PUE double-counting anywhere.
- **Luzon Peak, Dependable Capacity & May 14 Alert Stress (`lines 17–29, 68–78`):**
  - `share_of_May_YTD_peak = coincident / 14359` (`IEMOP_peak_MW_through_2026_05`).
  - `alert_balance_MW_if_all_grid_no_new_supply = 12479 - (12595 + coincident)` (`= -116 - coincident`). At `100 MW IT, 0.75 util, 1.40 PUE, 0.85 coinc` (`119 MW` coincident), balance drops from `-116 MW` to **`-235 MW`**.
  - `alert_margin_fraction_if_all_grid = (available - stressed) / stressed` (exact; `stressed >= 12,595 > 0`, so division by zero is impossible).
  - **Analytical observation (reserve-margin bridge):** `load()` evaluates `coincident_MW` against May 2026 YTD peak (`14,359 MW`) and May 14 alert balance (`12,479` vs `12,595 MW`), while `solar()` evaluates flat `3,000 MW` against Aug 2026 dependable (`20,458 MW` → `14.66%`) and 2025 annual peak (`13,839 MW` → `21.68%`). For completeness, note that nominal Luzon gross reserve margin (`20,458 MW` Aug 2026 dependable vs `14,359 MW` May 2026 peak) is **`42.48%`** before forced outages/derating, and adding `3,000 MW` flat load compresses that nominal gross margin to **`17.85%`** even before accounting for outages, hydro derating, or evening solar drop-off.
- **`500 MW` Solar vs. Flat `3,000 MW` Hub Stress (`lines 82–89`):**
  - Correctly treats BCDA's `3,000 MW` planning estimate (`CAP-009` L171–187) as **already facility/hub-wide MW** (never applies PUE on top!).
  - `flat_demand_TWh_year = 3000 * 8760 / 1e6 = 26.28 TWh/yr`.
  - At `CF ∈ {0.18, 0.20, 0.22}`: `solar_mean_MW ∈ {90, 100, 110 MW}`, `mean_shortfall_MW ∈ {2910, 2900, 2890 MW}`, `night_solar_MW_without_storage = 0`, `night_backup_MW = 3000 MW`. Exact!
- **Tariff-Incidence & `HB 11758 §19` Legal Cross-Check (`lines 28, 92–113`):**
  - `incidence()` arithmetic verified exact: `bill_delta = (wesm_delta * exposed_fraction + shared_network_php_year / billed_kwh_year) * customer_kwh_month`; properly guards `billed_kwh_year > 0`, allows negative `wesm_delta`, and leaves `actual_bill_delta_PHP_month = None`.
  - **Substantive Wave 2 Legal Nuance (`HB 11758 §19`):** `power_model.py:28` sets `"applicant_connection_in_TNP_RAB": False` citing `DOE DC2025-04-0008 §3.4` (`G05`), and `incidence()`'s docstring states *"Shared cost excludes applicant assets."* Under **current law**, that is completely accurate. However, direct visual inspection of archived **`DOC-008` (`HB 11758`, filed `2026-10-26`, p. 14, `SEC. 19`)** reveals two proposed statutory overrides not mentioned in `power_model.py` or `models/README.md`:
    > *"The cost of interconnection facilities between the Zone and the grid may be funded by the National Government, subject to appropriation by the Congress. The Authority may defray, out of its retained income, the transmission charges payable by Locators: Provided, That the grid operator shall be paid its full approved rate, and that no such payment shall constitute a cross-subsidy under Republic Act No. 9136."*
    - **Why this matters quantitatively:** Even when `applicant_connection_in_TNP_RAB = False` protects electric **ratepayers** from paying for applicant connection assets in NGCP's RAB, `HB 11758 §19` would shift interconnection capex onto **national taxpayers** via GAA appropriations and allow **public Authority retained income** to subsidize private locators' transmission bills via a statutory EPIRA cross-subsidy carve-out. Because `HB 11758` is a **filed bill (not enacted law)**, `G05` must remain the baseline, but `models/README.md` (and a non-binding caveat note in `power_model.py`) should explicitly flag `HB 11758 §19` so readers see the taxpayer-vs-ratepayer subsidy channel.
- **Minor Code/Data Observations:**
  - `tariffs()` omits Shin Clark's fixed monthly `69 kV` customer charges (`₱19,185.62` supply + `₱39,522.93` metering from `G26`), which `models/README.md:42` transparently notes as *"other charges."*
  - Line `111` encodes the pooled network cost as `SHOCKS[0] * 1e6` (`= 250_000` PHP per GWh billed); using literal `250_000` avoids implicit coupling to `SHOCKS[0]`.
  - `check()` uses `type(value) not in (int, float)` — cleanly rejecting `bool` (`True`/`False`), `None`, `NaN`, `±inf`, and strings.

---

### 3.2 `models/water_model.py`

#### Formula & Unit Audit
- **Strict WUE Denominator Separation & PUE Invariance (`lines 39–48`):**
  - `volume_m3 = annual_IT_MWh * wue`: exact unit identity because `1 MWh × (1 L / kWh) = 1,000 kWh × (1 L / kWh) = 1,000 L = 1 m³`.
  - `mld = volume_m3 / 365_000`: exact because `1 MLD = 1,000 m³/day × 365 days = 365,000 m³/year`.
  - Verified across all **`315`** rows (`5 architectures × 7 IT × 3 util × 3 PUE`): `water_MLD`, `reclaimed_MLD`, and `remaining_makeup_MLD` are **100% invariant to `PUE`**, while `annual_facility_MWh` scales linearly with `PUE`.
  - Reference checks at `100 MW IT` continuous (`u=1`): AWS Singapore (`1.57 L/kWh IT`) = **`3.768 MLD`**; Microsoft APAC (`0.25 L/kWh IT`) = **`0.600 MLD`**. Exact!
  - Note on `CASES["closed_loop_liquid"]`: uses Microsoft APAC's `0.25` magnitude strictly as a proxy (with explicit code comment and README caveat that companies are not being classified by technology and closed loops still require heat rejection).
- **Basin-Separated Off-Site Generation Water (`lines 51–58, 84–88`):**
  - `indirect_generation_water()` enforces `0 <= consumption_l_mwh <= withdrawal_l_mwh` via nested `check(withdrawal_l_mwh, check(consumption_l_mwh))`.
  - `consumption_MLD = generated_mwh_year * consumption_l_mwh / 365e6` (`MWh/yr × L/MWh ÷ (365 × 10⁶ L/ML) = MLD`). Exact!
  - Uses exact NIST conversion `L_PER_US_GAL = 3.785411784` on Macknick et al. (2012) `L38` Tables 2–3 cooling-tower medians (`coal: 687/1005`, `gas_CCGT: 205/255` US gal/MWh).
  - Strictly tagged `"scope": "off-site / grid-basin"` and never added to Capas/Bamban local water demand.
  - **Engineering caveats:** (1) `results()` labels the sweep `"off_site_single_fuel_no_line_losses"` — actual plant-gate generation is ~2–10% higher once T&D losses are included (properly disclosed); (2) Macknick `TOWERS` figures are US inland freshwater cooling-tower medians, whereas many Luzon coastal coal/gas plants use seawater once-through cooling (near-zero freshwater consumption, high saline withdrawal), making Macknick tower values an upper-bound freshwater proxy (properly caveated in `models/README.md:50`).
- **Dry-Season Storage Math & Evaporation / Dead-Storage Sensitivity (`lines 61–64, 76–78`):**
  - `storage_m3()` computes `1000 * days * max(0, demand_mld + losses_mld - inflow_mld)`. Exact (`1 MLD = 1,000 m³/day`).
  - Verified baseline table against PAGASA Clark `13.6 mm` Jan normal vs `2,454.5 mm` annual normal (`L30`):
    - `65 MLD × 90/120d` = **`5.85M / 7.80M m³`**
    - `90 MLD × 90/120d` = **`8.10M / 10.80M m³`**
    - `120 MLD × 90/120d` = **`10.80M / 14.40M m³`**
    - `130 MLD × 90/120d` = **`11.70M / 15.60M m³`**
  - **Minor Fix / Sensitivity Gap:** Although `storage_m3()` already accepts `losses_mld` and `inflow_mld`, `results()` emits **only** `inflow_mld=0, losses_mld=0` (`Jan_Apr_no_inflow_no_losses`), and `storage_m3()` has no `dead_storage_fraction` parameter for gross reservoir sizing. In dry-season Tarlac (Clark mean `27.2°C`, Jan `13.6 mm` rain, Pinatubo lahar-bearing catchments), open-water evaporation + seepage (`~10 MLD` on a ~150–200 ha impoundment) plus a `20%` dead/sediment-storage reserve increases gross storage needed to deliver `65–90 MLD` over `120 days` from **`7.80–10.80M m³` usable** to **`11.25–15.00M m³` gross** (`+44%` / `+39%`). While `water_model.py` accurately names its output `usable_storage_m3` and `README.md:59` lists evaporation and sediment as needed design inputs, adding one illustrative loss/dead-storage stress case in `results()` (or `README.md`) would prevent under-sizing misinterpretation.

---

### 3.3 `models/fiscal_jobs_model.py`

#### Formula & Unit Audit
- **`RA 10963` TRAIN Law Brackets & `DSP-006` Inversions (`lines 19–40`):**
  - Independently verified all 6 statutory brackets (`NIRC §24(A)(2)(a)`, effective `2023-01-01`): `(0, 0, 0%)`, `(250k, 0, 15%)`, `(400k, 22.5k, 20%)`, `(800k, 102.5k, 25%)`, `(2M, 402.5k, 30%)`, `(8M, 2.2025M, 35%)`. Exact continuity at every kink!
  - Independently verified all 8 horizon/worker/target inversions (and round-trip `tax(12 * monthly) * workers * years == total`):
    - **1-year annual (`190k–130k` workers, `₱68B–₱75B`):** `₱357,894.74–₱576,923.08/yr` tax → **`₱151,798.25–₱215,117.52/mo`** equal taxable pay (`₱151,798–₱215,118/mo`).
    - **25-year cumulative (`190k–130k` workers, `₱68B–₱75B`):** `₱14,315.79–₱23,076.92/yr` tax → **`₱28,786.55–₱33,573.72/mo`** equal taxable pay (`₱28,787–₱33,574/mo`).
    - **PSA `₱65,806/mo` (`E13`, preliminary) × `190,000` workers:** `tax(789,672) = ₱100,434.40/yr` × `190,000` = **`₱19,082,536,000/yr`** (`₱19.083B/yr`).
  - Edge-case check: even under extreme positive float underflow (`monthly_equivalent(1e-320, 1e10, 1)`), `reversed(TAX)` matches `(250_000, 0, 0.15)` before `(0, 0, 0)` — zero `ZeroDivisionError`.
- **`DSP-005` Commercial Lease Math & Strict `None` Guards (`lines 11–14, 43–65`):**
  - `AREA_M2 = 4000 * 4046.8564224 = 16,187,425.6896 m²` (`1,618.74256896 ha`). Exact!
  - `IE1_linear_comparator` (`SRC-047`, `SRC-048`):
    - `PHP_m2_year_incl_VAT = 80`, `quoted_PHP_m2_year_ex_VAT = 71.43` (cleanly separates rounded `Draft Art. IV §1` quote from exact `/ 1.12` arithmetic!).
    - `advance_PHP_incl_VAT = ₱3,884,982,165.504` (`₱3.885B`); `advance_PHP_ex_VAT = ₱3,468,734,076.343` (`₱3.469B`).
    - `two_year_face_rent_PHP_incl_VAT = ₱2,589,988,110.336` (`₱2.590B`); `ex_VAT = ₱2,312,489,384.229` (`₱2.312B`).
    - `scaled_floor_PHP = 2.7e9 * AREA_M2 / 1e6 = ₱43,706,049,361.92` (`₱43.706B`).
    - `executed_advance_credit_years = None` (honors IE1 TOR vs Draft internal inconsistency!).
  - **`DOC_001` unspecified terms (`TERMS`):** All 6 fields (`year_3_plus_PHP_m2_year`, `duration_years`, `advance_PHP`, `capex_floor_PHP`, `escalation_fraction`, `sublease_share`) are **strictly `None` — NEVER `0`**, complying 100% with `DSP-005` and `AGENTS.md` §3.5.
  - `flat_60B_implied_PHP_m2_year_by_paid_years`: `23 paid yrs = ₱161.16/m²/yr`; `25 paid yrs = ₱148.26/m²/yr`. Exact!
- **`RA 12066` CREATE MORE Corporate Tax & LGU Split vs. `HB 11758 §§27–28` (`lines 69–106`):**
  - `threshold_met()` implements exact 3-valued logic (`True / False / None`) on `≥₱50B` capital OR `≥10,000` direct local jobs by Year 3.
  - `corporate_tax()` enforces `1 <= years <= 40`, `0 <= ith_years <= min(10, years)` (rejecting `bool`), `0 <= local_rate <= 0.02`, `25%` ordinary CIT, `20%` EDR CIT, `5%` SCIT, and **zero RBE local surcharge during SCIT**. All 18 rows in `results()` verified exact. (`models/README.md:67` transparently discloses that ordinary local business tax/RPT are omitted from `ordinary_CIT_PHP`.)
  - **Substantive Wave 2 Legal Nuance (`HB 11758 §27(f) & §28`):** `clark_split()` (`lines 103–106`) implements only `RA 9400 §2` (`3%` National / `2%` host LGU, `actual_Capas_PHP = None`). Direct visual inspection of archived **`DOC-008` (`HB 11758`, pp. 21–22)** confirms:
    - **`§27`:** Carves the Capas zone **out of CREATE MORE / FIRB** (`7-yr` ITH + `5%` SCIT or `20%` EDR up to `20 yrs`), and **`§27(f)`** caps Capas's local tax during ITH/EDR at **`1%`** of gross income earned (while separately allowing Tarlac Province up to `1%`).
    - **`§28`:** Splits the `5%` SCIT into **`2%` National / `1%` Tarlac Province / `1%` Capas / `1%` AIDA** — **cutting Capas's direct SCIT share in half compared to `RA 9400`'s `2%`**!
    - **Recommendation:** Retain `RA 9400` and `RA 12066` as current-law baselines, and add a clearly labeled `proposed_HB_11758_split` comparison (strictly tagged proposed bill, not enacted law) in `fiscal_jobs_model.py` / `models/README.md`.
- **Employment & Retention (`lines 136–156, 173–185`):**
  - `1.8 FTE/MW` KPMG Ireland operating proxy (`C23`) yields **`5,400 FTE`** at `3,000 MW` all-DC (`remaining_FTE_required = 124,600–184,600`); zero-division guarded (`None` when `remaining_ha == 0` or `remaining_mw == 0`).
  - NW Indiana `1 GW` model (`14,651` regional construction job-years, `300` on-site ops workers, `C27`) kept strictly separate from Irish FTEs.
  - CBI `1/3` retention (`C25`) leaves `profit_repatriated_PHP = None` and explicitly notes imported equipment accounts for part of outward payments.
  - Capital stages (`$40–70B` ambition including `$10B` initial infra; `binding_USD = None`, `disbursed_USD = None`, `cost_per_lasting_job_USD = None`) obey strict anti-double-counting discipline.
- **Two Minor Edge-Case Bugs Caught in `public_npv()` (`lines 109–133`):**
  1. **Non-dict `terms` input (`line 111`):** Calling `public_npv(terms="bad")` raises `AttributeError: 'str' object has no attribute 'get'` instead of `ValueError`. **Fix:** Add `if not isinstance(contract, dict): raise ValueError("terms must be a mapping")` before line `112`.
  2. **Extreme discount-rate underflow (`line 131`):** Calling `public_npv()` with `duration_years = 500` and `discount_rate = -0.99` passes `discount_rate > -1` (`line 128`), then evaluates `(1 + (-0.99))**t = 0.01**t` which underflows to `0.0` at `t >= 162`, raising an uncaught `ZeroDivisionError: division by zero`! **Fix:** Check `factor = (1 + discount_rate)**t; if factor == 0 or not math.isfinite(factor): raise ValueError("Discount factor overflow/underflow")` inside the NPV calculation.

---

### 3.4 `models/households_model.py`

#### Formula, Provenance & Epistemic Audit
- **PIDS DP 2026-01 Table 9 Thresholds (`lines 11–12, 82–88`):**
  - `CUTS = (13_873, 27_746, 55_492, 97_111, 166_476, 277_460)` — verified 100% exact against `E07` (`I052`–`I057`) and exact `1×, 2×, 4×, 7×, 12×, 20×` multiples of the `₱13,873` 2023 poverty line for a family of five.
  - Explicitly kept in constant 2023 PHP (`if_shocks_also_in_2023_PHP`) with zero invented CPI inflation adjustment to 2026.
- **NWPC Region III Wage Order III-27 (`line 14`):**
  - `DAILY = {"non_agriculture": (600, 645), "agriculture": (570, 615), "retail": (590, 635)}` — verified 100% exact against `E05` / `DR-36` (`at_cutoff` `2026-12-24` vs prospective `from_2026-12-30`, statutory `₱45/day` step explicitly separated from project hiring).
- **HRW `₱300,000/ha` O'Donnell Benchmark (`line 16, 59–61, 73`):**
  - Verified exact against `L04` (HRW `2026-11-16`, one farmer's reported offer in Sitio Binyayan, Brgy. O'Donnell).
  - Kept strictly outside recurring monthly cash flow (`one_time_farm_offer_analogue_PHP`), applied only to the irrigated farm profile (`sector == "agriculture"`), and **never** applied to the Indigenous Ayta household (`farm_hectares = None`).
- **Electricity-Bill Shock Arithmetic & Zero Fabrication (`lines 21–76`):**
  - Per `100 kWh/month`, tariff shocks of `₱0.25 / ₱0.50 / ₱1.00/kWh` add `₱25 / ₱50 / ₱100/month`. Exact!
  - Households compute `partial_monthly_change_PHP = daily_pay - extra_bill` (`₱575 / ₱550 / ₱500` at `₱600/day`; `₱620 / ₱595 / ₱545` from Dec 30); enterprises correctly treat the extra workday as a **payroll expense** (`margin_needed_to_cover_bill_and_payroll_PHP = bill + labor`, `partial_monthly_change_PHP = None` unless `incremental_margin` is supplied).
  - **Zero fabricated household quotes, zero invented testimony, zero guessed occupational salaries or kWh usage.** All 9 profiles explicitly set `observed_monthly_income_or_margin_PHP`, `observed_kWh_month`, `actual_compensation_PHP`, and `actual_transfer_PHP` to `None`, and label all outputs `hypothetical_profiles`.
- **Minor Nuances:**
  1. **`HB 11758 §28` Capas split nuance (`lines 94–96`):** `"if_Capas_were_eligible_host_per_million_PHP_gross"` calls `clark_split(1e6)` (`₱20,000` host LGU share under `RA 9400`'s `2%`) without noting that proposed `HB 11758 §28` would halve Capas's direct share to `₱10,000` (`1%`).
  2. **Sign asymmetry in `exposure()` (`line 46`):** `check(shock)` enforces `shock >= 0`, whereas `power_model.incidence()` permits negative WESM price changes. Acceptable for a tariff-increase stress screen; note explicitly if negative tariff deltas are ever piped in.

---

### 3.5 `models/README.md` & `tests/test_wave2_models.py`

- **`models/README.md`:** Concise, honest, directly matches every formula and constant in all 4 scripts, properly links `clash/intake-neon-audits-chatgpt.md`, `clash/disputes.csv`, `CAP-009`, and `graph/open_questions.csv`, and transparently marks preliminary WAF-gated inputs (`G25`, `G27`, `E13` `₱65,806`). Recommend adding brief notes on `HB 11758 §19` (GAA interconnection / Authority-defrayed transmission), `HB 11758 §27(f)–§28` (`1%` vs `2%` Capas share), and dry-season evaporation/dead-storage sizing.
- **`tests/test_wave2_models.py`:** Strong regression coverage (`17` tests) testing the 126-row power sweep, PUE invariance, basin separation, storage losses, invalid inputs (including `bool` and `NaN`), TRAIN bracket kinks & inversions, `DSP-005` lease unknowns, `public_npv()` completeness guards, `RA 12066` limits, 9 household profiles, and deterministic CLI `--json` output. Recommend adding tests for the two `public_npv()` edge cases and any added `HB 11758` / reservoir-loss comparators.

---

## 4. 100% Constant & Source Provenance Audit

Every hardcoded constant across all four Python modules was audited against verified primary records in `clash/intake-neon-audits-chatgpt.md`, `runs/intake/chatgpt-web/Pax-Silica-Track-B/inputs.csv`, `graph/sources.csv`, `clash/disputes.csv`, and `CAP-009`:

| Module | Constant(s) / Parameter(s) | Hardcoded Value(s) | Primary Citation / Audit ID | Status |
| :--- | :--- | :--- | :--- | :--- |
| **`power_model.py`** | `CUTOFF`, `HOURS` | `2026-12-24 Asia/Manila`, `8760` (`365×24`) | Repo cutoff; standard non-leap year | **VERIFIED** |
| `power_model.py` | `IT_MW`, `UTILIZATION`, `PUE`, `COINCIDENCE`, `SHOCKS` | `(50..3000)`, `(.60,.75,.85)`, `(1.25,1.40,1.60)`, `(.85,1.)`, `(.25,.50,1.)` | Wave 2 brief / `RESEARCH_PLAYBOOK.md` hypothetical stress axes | **VERIFIED** *(explicitly hypothetical)* |
| `power_model.py` | `DOE_installed_dependable_MW` (`2024`, `2025`, `2026-08-31`) | `[21232,18770]`, `[23344,20340]`, `[23410,20458]` MW | `INT-CHATGPT-006` (`G11`, `G13` DOE Power Stats / LoEPP) | **VERIFIED** |
| `power_model.py` | `DOE_annual_peak_MW` (`2024`, `2025`) | `14016`, `13839` MW | `INT-CHATGPT-006` (`G12` DOE Power Stats) | **VERIFIED** |
| `power_model.py` | `IEMOP_peak_MW_through_2026_05`, `WESM_2026_05` | `14359` MW, `₱7.02/kWh` | `INT-CHATGPT-006` (`G20` IEMOP May 2026) | **VERIFIED** |
| `power_model.py` | `alert_2026_05_14_available_MW`, `projected_MW` | `12479` MW, `12595` MW | `INT-CHATGPT-006` (`G23` DOE May 14, 2026 release) | **VERIFIED** |
| `power_model.py` | `PH_coal_gross/net_import_ratio_2024` | `21299.76`, `4157.47`, `24632.45` ktoe (`86.47%` / `69.59%`) | `INT-CHATGPT-006` (`G15` DOE 2024 Energy Situationer) | **VERIFIED** |
| `power_model.py` | `Capas_planned`, `new_direct_connection_min_kV`, `applicant_connection_in_TNP_RAB` | `230 kV`, `[300,300] MVA`, `2035-06`; `69 kV`, `False` | `INT-CHATGPT-006` (`G10` TDP 2026–2050; `G05` `DC2025-04-0008 §§3.4,4.3`) | **VERIFIED** *(add `HB 11758 §19` caveat)* |
| `power_model.py` | `RATES` (Meralco & Clark Electric 2024–2025) | Meralco `12.14/10.14/8.86` & `13.42/11.48/10.04`; CEDC `6.70/6.65/6.50` & `6.71/6.64/6.48` | `INT-CHATGPT-007` (`G24` Meralco 2025 Integrated Report p. 75) | **VERIFIED** |
| `power_model.py` | `Shin_Clark_2026_12_ex_VAT` | `6.6980` PHP/kWh, `0.6831` PHP/kWh, `246.02` PHP/kW | `INT-CHATGPT-007` (`G26` Shin Clark Dec 2026 PNG OCR) | **VERIFIED** |
| `power_model.py` | `BSP` FX (`2024`, `2025`, `2026-05`, `2026-12-01/17`) | `57.2907`, `57.5051`, `61.441`, `64.029` PHP/USD | `INT-CHATGPT-020` (`G25` Table 13, `G27` SEFI; corroborated preliminary) | **VERIFIED (PRELIMINARY)** *(properly tagged)* |
| `power_model.py` | `solar()` defaults & CFs | `facility_MW=3000`, `solar_MW=500`, `CF=(.18,.20,.22)` | `CAP-009` L171–187 (`SRC-031`); hypothetical solar CFs | **VERIFIED** |
| **`water_model.py`** | `Clark_1997_2020_rain_mm` | `annual: 2454.5`, `January: 13.6`, `August: 695.1` mm | `INT-CHATGPT-008` (`L30` PAGASA Clark Normals) | **VERIFIED** |
| `water_model.py` | NCC 2018 IAESP water/wastewater & rivers | `200,000` / `150,000 m³/d`; Cutcut, O'Donnell, Bangut | `INT-CHATGPT-008` (`L25` BCDA IAESP p. 1) | **VERIFIED** |
| `water_model.py` | Wells, BCDA hub demand, impounding design, SRN 547 | `20` MLD; `[65,90]` MLD; `[120,300]` MLD; `130` MLD / `600,000` hh | `INT-CHATGPT-008` (`L27`, `CAP-009` L85–87, `G32` / `DOC-012` p. 2) | **VERIFIED** |
| `water_model.py` | `REFERENCES`, `CASES` | MS APAC `(1.28, 0.25)`, AWS SG `(1.30, 1.57)`, dry `0–0.2` | `INT-CHATGPT-008` (`L33`, `L43`); hypothetical dry stress range | **VERIFIED** |
| `water_model.py` | `TOWERS`, `L_PER_US_GAL` | coal `(687, 1005)`, gas CCGT `(205, 255)` gal/MWh; `3.785411784` | `L38` Macknick et al. 2012 Tables 2–3 (`I174`–`I177`); exact NIST gal | **VERIFIED** |
| **`fiscal_jobs_model.py`** | `AREA_M2`, `AREA_HA`, `DOC_001` grace & `TERMS` | `4000 × 4046.8564224 m²`, `grace_years=2`, 6 `None`s | `DOC-001` (`SRC-001`), `DOC-007` (`SRC-003`), `DSP-005` | **VERIFIED** |
| `fiscal_jobs_model.py` | `JOBS`, `TARGETS`, `DSP_006`, `capital`, `60B` lease | `(130k,190k)`, `(68e9,75e9)`, `200e9` PHP vs USD, `$40–70B` incl. `$10B`, `₱60B` (`23/25` yrs) | `CAP-009` (`SRC-031`), `SRC-071`/`072`, `DSP-006`, `INV-007`/`008`/`009` | **VERIFIED** |
| `fiscal_jobs_model.py` | `TAX` (`RA 10963`), `65,806` PSA sensitivity | 6 exact 2023+ NIRC §24(A)(2)(a) brackets; `₱65,806/mo` | `INT-CHATGPT-011` (`A30` `RA 10963 §5`); `INT-CHATGPT-020` (`E13` preliminary) | **VERIFIED** *(`E13` tagged preliminary)* |
| `fiscal_jobs_model.py` | `IE1_linear_comparator` | `100 ha`, `3` yr grace, `₱80` incl. VAT (`1.12`), `₱71.43` ex VAT, `7.5%` / `3` yr, `3%` share, `3` yr advance, `₱2.7B/100ha`, Yr `2`/`3` deadlines | `SRC-047` (IE1 TOR pp. 3–6, 41–42), `SRC-048` (Res. 2024-11-11), `DSP-005` | **VERIFIED** |
| `fiscal_jobs_model.py` | `RA 12066` CREATE MORE & `RA 9400` CFZ split | `₱50B` / `10,000` jobs, `40` yr max, `10` yr max ITH, `25%` CIT, `20%` EDR, `5%` SCIT, `≤2%` RBE local; `3%` / `2%` CFZ | `INT-CHATGPT-001` (`A22` `RA 12066`); `SRC-054` (`A07` `RA 9400 §2`) | **VERIFIED** *(add `HB 11758 §§27–28` comparator)* |
| `fiscal_jobs_model.py` | `1.8 FTE/MW`, `1/3` retention, NW Indiana `1 GW` | `1.8`, `1/3`, `14,651` job-years, `300` on-site workers | `INT-CHATGPT-010` (`C23` KPMG Ireland p. 145, `C25` CBI Q4 2026 Box B, `C27` NW Indiana pp. 2–3) | **VERIFIED** |
| **`households_model.py`** | `CUTS`, `STRATA` | `13,873 / 27,746 / 55,492 / 97,111 / 166,476 / 277,460` (2023 PHP) | `INT-CHATGPT-009` (`E07` PIDS DP 2026-01 Table 9) | **VERIFIED** |
| `households_model.py` | `DAILY` (Tarlac wages at cutoff vs `2026-12-30`) | non-agri `600/645`, agri `570/615`, retail `590/635` | `INT-CHATGPT-009` (`E05` / `DR-36` NWPC RTWPB-III-27) | **VERIFIED** |
| `households_model.py` | `FARM_OFFER_PHP_HA` | `300,000` PHP/ha | `INT-CHATGPT-009` (`L04` HRW `2026-11-16` Binyayan/O'Donnell) | **VERIFIED** |

**Constant Audit Summary:** **`100%` sourced (`0` unsourced constants, `0` stale/mismatched FX rates, `0` unit mismatches, `0` silent zero-substitutions for unknowns).**

---

## 5. Structured Cross-Family Sign-Off Table

| Target File | Verdict | Blocking Issues | Exact Minor Fixes / Follow-Ups Recommended Before or Alongside Commit to `main` |
| :--- | :--- | :--- | :--- |
| **`models/power_model.py`** | **`APPROVED_WITH_MINOR_FIXES`** | None | 1. Add a brief non-binding caveat note in `BASELINE` / `models/README.md` documenting archived **`HB 11758 §19`** (`DOC-008` p. 14, proposed bill — not law): GAA taxpayer funding of Zone-to-grid interconnection and AIDA-defrayed Locator transmission charges exempted from EPIRA (`RA 9136`) cross-subsidy bans.<br>2. *(Optional polish)* Replace `SHOCKS[0] * 1e6` at `line 111` with explicit `250_000`; optionally add Aug 2026 dependable vs May 2026 peak nominal reserve-margin ratio. |
| **`models/water_model.py`** | **`APPROVED_WITH_MINOR_FIXES`** | None | 1. Add at least one illustrative non-zero dry-season loss/evaporation sensitivity row (e.g., `losses_mld=10`) or document the `11.25–15.00M m³` gross-volume sensitivity (with `20%` dead/lahar-sediment storage) in `models/README.md` alongside the zero-loss usable-storage table (`lines 76–78`).<br>2. *(Optional polish)* Note in `README.md` that Luzon coastal thermal plants often use seawater once-through cooling (making Macknick inland freshwater tower medians an upper-bound freshwater proxy). |
| **`models/fiscal_jobs_model.py`** | **`APPROVED_WITH_MINOR_FIXES`** | None | 1. **`public_npv()` (`line 111`):** Validate `isinstance(contract, dict)` before calling `.get(k)` so non-dict `terms` raises `ValueError` instead of `AttributeError`.<br>2. **`public_npv()` (`line 131`):** Guard `factor = (1 + discount_rate)**t` against float underflow/overflow (`factor == 0 or not math.isfinite(factor)` → `ValueError`) so extreme inputs (e.g., `500` yrs @ `-0.99`) cannot raise `ZeroDivisionError`.<br>3. **`clark_split()` / `results()` (`lines 103–106, 178`):** Add a clearly labeled proposed-bill comparator for **`HB 11758 §27(f) & §28`** (`DOC-008` pp. 21–22: `2%` National / `1%` Tarlac Province / **`1%` Capas** / `1%` AIDA SCIT split, and `1%` Capas ITH/EDR cap — halving Capas's direct share relative to `RA 9400`'s `2%`), strictly tagged proposed bill (not enacted law). |
| **`models/households_model.py`** | **`APPROVED_WITH_MINOR_FIXES`** | None | 1. Pair `"if_Capas_were_eligible_host_per_million_PHP_gross"` (`lines 94–96`) with a brief caveat or proposed-bill comparator noting **`HB 11758 §28`** (`₱10,000` direct Capas share per `₱1M` gross earned vs `₱20,000` under `RA 9400`).<br>2. *(Optional polish)* Note in docstring/README that `exposure()` restricts `shock >= 0` (tariff-hike screen). |
| **`models/README.md`** | **`APPROVED_WITH_MINOR_FIXES`** | None | Add concise 2–3 sentence notes covering `HB 11758 §19` (GAA/AIDA transmission subsidy pathway), `HB 11758 §27(f)–§28` (`1%` vs `2%` Capas share & FIRB carve-out), and dry-season evaporation/dead-storage uplift on impounding sizing. |
| **`tests/test_wave2_models.py`** | **`APPROVED_WITH_MINOR_FIXES`** | None | Add 2–3 small regression assertions once the minor fixes land: `public_npv()` non-dict `terms` & extreme discount-factor underflow `ValueError`, plus `HB 11758 §28` `1%` split comparator if added. |

---

## 6. Overall Sign-Off Statement

**Cross-Family Sign-Off (`neon-high` auditing `astra-high`):** All four Wave 2 quantitative models and their unit test suite pass independent execution, formula forensics, unit/boundary checks, epistemic hygiene (`Unknown ≠ zero`, zero fabricated testimony, zero PUE double-counting), and 100% constant provenance verification. **Cleared for Lead Collator final polish (minor fixes in Section 5) and commit to `main`.**
