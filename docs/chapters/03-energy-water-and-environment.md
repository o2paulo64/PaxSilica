# Chapter 3 — Electricity, Water, Climate & Environmental Engineering

**Evidence cutoff:** `2026-12-24` (`Asia/Manila`, `UTC+8`) · **Cross-family verified:** `astra-high | neon-high` ([Power Model](../../models/power_model.py) · [Water Model](../../models/water_model.py) · [Clash Gate 2 Audits](../../clash/wave2-neon-audits-astra.md))

---

## Key Takeaways

1. **The physical scale is massive relative to the Luzon grid.** BCDA's July 23 full-development planning estimate of **3 GW** (`CAP-009` L171–187) equals **`20.89%`** of Luzon's May 2026 YTD peak demand (**`14,359 MW`**, `SRC-105`), **`14.66%`** of Luzon's August 31, 2026 dependable capacity (**`20,458 MW`**, `SRC-104`), and **`26.28 TWh/year`** if run flat — **`29.33%`** of Luzon's entire 2025 gross electricity generation (`89.614 TWh`).
2. **Near-term grid and solar capacity cannot cover a multi-GW hub.** NGCP's August 2026 Transmission Development Plan (`TDP 2026–2050`, `SRC-103`) slipped the **Capas 230 kV substation** (`2×300 MVA`, `~285 MW` N−1 firm, `₱10.703B`) **68 months** from October 2029 to **June 2035** (`CLM-025`). Meanwhile, **ACWA Power's** June 2, 2026 agreement (`SRC-110`) is a signed 500-ha land lease for up to `500 MW` solar+BESS with zero commissioned output or exclusive Pax Silica firm allocation: at 18–22% capacity factors, `500 MW` solar averages **`90–110 MW`** (`3.3%` of `26.28 TWh/yr`) and delivers **`0 MW`** after dark without multi-GWh storage (`CLM-024`).
3. **Ratepayer protection under current law (`DOE DC2025-04-0008 §3.4`) faces a proposed taxpayer-subsidy bypass (`HB 11758 §19`).** Under current DOE/OATS rules (`SRC-101`, `SRC-102`), direct connections (`≥69 kV`) exclude applicant connection assets from NGCP's regulated asset base (RAB), and `MO 47` (`2026 SIPP`, `SRC-089`/`090`) specifically targets data centers with embedded/independent power supply. However, **filed `HB 11758 §19`** (`DOC-008` p. 14) would permissively allow Congress-appropriated GAA funding of Zone-to-grid interconnection and AIDA retained-income defrayal of locator transmission charges (`DSP-009`).
4. **Dry-season hydrology in Tarlac is an unforgiving physical constraint.** PAGASA Clark Airport normals (`1997–2020`, `SRC-111`) show **`2,454.5 mm/year`** total rainfall — but only **`143.0 mm` (`5.83%`)** across the entire four-month **January–April** dry season (`Jan 13.6 mm`), compounded by **PAGASA El Niño Advisory No. 7** (`2026-12-07`, `SRC-112`) warning of a *"very strong El Niño"* through Q1 2027. Sustaining BCDA's **`65–90 MLD`** industrial estimate over 120 dry days requires **`7.80–10.80 million m³`** of usable storage under zero inflow (`6.64–9.64M m³` crediting `c=0.50` parcel rain capture; **`11.25–15.00M m³` gross** once illustrative `+10 MLD` evaporation/seepage and `20%` dead/lahar-sediment storage are included, `DSP-014`).
5. **Zero project-specific EIA, NGCP System Impact Study, or NWRB water permit has been filed.** DENR confirmed on August 26, 2026 that no Pax Silica EIA had been applied for or processed, while BCDA relied on New Clark City's June 24, 2019 general land-development ECC (`ECC-OL-R03-2019-0304`, `QST-006`, `QST-014`).

---

## 1. Luzon Grid Realities, Transmission Bottlenecks & Power Pricing

### Quantitative Stress Screen (`models/power_model.py`)
All 126 IT-load scenarios in [`models/power_model.py`](../../models/power_model.py) strictly separate **rated IT MW** from **facility MW** (`annual_facility_MWh = IT_MW × utilization × PUE × 8,760`, zero PUE double-counting) and treat BCDA's `3,000 MW` hub estimate as already facility-wide:

| Scenario / Baseline Metric | Value | Share / Stress Impact | Primary Source / Model |
| :--- | ---: | :--- | :--- |
| **Luzon Installed / Dependable Capacity (`2026-08-31`)** | `23,410 / 20,458 MW` | Flat `3,000 MW` = **`14.66%`** of dependable capacity | `SRC-104` / `power_model.py` |
| **Luzon May 2026 YTD Peak Demand** | `14,359 MW` | Flat `3,000 MW` = **`20.89%`** of peak (`21.68%` of 2025 `13,839 MW` peak) | `SRC-105` / `power_model.py` |
| **May 14, 2026 Luzon Grid Alert Snapshot** | `12,479` avail vs `12,595 MW` proj | Baseline **`−116 MW`** deficit; adding just `100 MW IT` (`0.75` util, `1.40` PUE, `0.85` coinc = `119 MW`) deepens deficit to **`−235 MW`** if grid-drawn without new supply | `SRC-106` / `power_model.py` |
| **Flat `3,000 MW` Hub vs. `500 MW` ACWA Solar** | `26.28 TWh/yr` vs `0.876 TWh/yr` (@ `20%` CF) | Solar averages **`90–110 MW`** (`18–22%` CF), leaving **`2,890–2,910 MW`** mean gap and **`3,000 MW`** night backup without storage | `SRC-031`, `SRC-110` / `power_model.py` |
| **NGCP Capas `230 kV` Substation (`2×300 MVA`)** | `~285 MW` N−1 firm | Slipped **68 months** (`Oct 2029 → June 2035`); cost `₱10.703B` | `SRC-103` (`TDP 2026–2050`) |
| **Philippine Coal Import Dependence (`2024`)** | `86.47%` gross / `69.59%` net | Luzon grid remains `56.91%` coal / `24.24%` gas (`2025` gross gen) — exposing grid-fed load to imported fuel & FX shocks | `INT-CHATGPT-006` / `power_model.py` |

### Why Power Cost & Billing Boundaries Matter
Cross-verified electricity prices explain both why investors seek Clark's lower franchise rates and why unguarded grid connection threatens household bills:
- **Meralco 2025 class averages (`SRC-107` p. 75):** Residential `₱13.42/kWh`, Commercial `₱11.48/kWh`, Industrial **`₱10.04/kWh`** (`~$0.175/kWh` at 2025 BSP `₱57.5051`).
- **Clark Electric (CEDC) 2025 class averages (`SRC-107` p. 75):** Industrial **`₱6.48/kWh`** (`~$0.113/kWh`).
- **Shin Clark Power Dec 2026 `69 kV` Tariff (`SRC-108`, visually verified `DSP-015`):** `₱6.6980/kWh` purchased power (`100%` CEDC resale), `₱0.6831/kWh` + `₱246.02/kW` distribution, **`₱19,485.62/mo`** fixed supply charge (correcting earlier `₱19,185.62` OCR error), `₱39,522.93/mo` metering — working out to **`₱8.7182/kWh`** ex-VAT at `1,000 kW` / `80%` load factor.
- **Ratepayer Pass-Through Mechanics (`power_model.py` `incidence()`):** Every `₱0.25 / ₱0.50 / ₱1.00/kWh` wholesale (WESM) or shared-network shock adds **`₱25 / ₱50 / ₱100 per month` per `100 kWh`** on a household bill. Under `MO 47` (`SRC-090` p. 12), data centers bringing **embedded/independent power supply** isolate ratepayers from both WESM spikes and shared transmission costs — whereas a grid-connected multi-GW load without new firm generation pushes marginal WESM prices higher even when applicant connection lines stay out of NGCP's RAB (`DOE DC2025-04-0008 §3.4`).

---

## 2. Water Balance, Cooling Physics & Dry-Season Impoundment

### On-Site Cooling Water vs. Off-Site Power-Plant Water (`models/water_model.py`)
A common error in public debate is conflating **data-center cooling water** with **power-plant cooling water**, or double-counting PUE. Our offline [`models/water_model.py`](../../models/water_model.py) enforces strict **PUE invariance** on IT-based cooling water (`water_m3_year = annual_IT_MWh × WUE`) and keeps off-site generation water strictly in its own `"off-site / grid-basin"` ledger:

- **Cooling-Architecture Choice Dominates On-Site Water:** At `100 MW IT` continuous load (`876 GWh/yr` IT energy), **AWS Singapore's 2025 withdrawal-basis WUE (`1.57 L/kWh IT`, `SRC-116`)** draws **`3.768 MLD`**, whereas **Microsoft APAC's FY2025 cooling/humidification WUE (`0.25 L/kWh IT`, `SRC-117`)** draws **`0.600 MLD`** — a **`6.3×` difference** before reclaimed-water reuse. Closed-loop dry or air-cooled chillers reduce on-site water toward `0–0.2 L/kWh IT` at the cost of higher peak electricity (`PUE` penalty in Clark's `27.2°C` mean / `23.2°C` wet-bulb / `75%` RH climate).
- **Off-Site Thermal Generation Water (Grid Basin, Not Capas):** Using NREL/Macknick inland cooling-tower medians (`coal: 687/1,005`, `gas CCGT: 205/255` US gal/MWh), `100 MW IT` at `80%` utilization and `PUE 1.25` (`2,400 MWh/day`) implies **`1.86 MLD` consumed / `2.32 MLD` withdrawn** at an inland CCGT plant (coastal Luzon thermal plants using seawater once-through cooling have different freshwater profiles, making inland tower figures an upper-bound freshwater proxy).

### Tarlac's January–April Dry-Season Storage Math (`DSP-014`)
New Clark City's 2018 Water IAESP (`SRC-113`) plans for `200 MLD` concession-end water demand (`150 MLD` wastewater) across the **Cutcut, O'Donnell, and Bangut** rivers, now operated under a **25-year Maynilad–K-Water OPS** disclosed September 1, 2026 (`SRC-114`). Yet reported NCC groundwater wells cap around **`20 MLD`** — less than one-third of BCDA's `65–90 MLD` Pax Silica estimate (`CAP-009` L85–87) and less than one-sixth of `SRN 547`'s `130 MLD` recital (`DOC-012`).

Because Clark receives only **`143.0 mm` (`5.83%`)** of its annual rainfall across January–April (`Jan 13.6`, `Feb 16.3`, `Mar 52.5`, `Apr 60.6 mm`, `SRC-111`), **all three mathematically reconciled 120-day dry-season storage bounds (`DSP-014`) require multi-million-cubic-meter impoundment** (and an `~216 ha` footprint at `5 m` average depth just for `10.8M m³`):

| Daily Industrial Demand | Parcel-Rain Net Lower Bound (`c=0.50`, `0` losses, `AST-W2`) | Zero-Inflow Usable Bound (`0` inflow, `0` losses, `water_model.py`) | Illustrative Gross Impoundment (`+10 MLD` evap/seepage + `20%` dead/lahar reserve) |
| :--- | ---: | ---: | ---: |
| **`65 MLD`** (BCDA low estimate) | `6.64 million m³` | **`7.80 million m³`** | **`11.25 million m³`** |
| **`90 MLD`** (BCDA high estimate) | `9.64 million m³` (`10.22M` at half-normal dry rain) | **`10.80 million m³`** | **`15.00 million m³`** |
| **`120 MLD`** (BCDA impounding design) | `13.24 million m³` | **`14.40 million m³`** | `19.50 million m³` |
| **`130 MLD`** (`SRN 547` recital) | `14.44 million m³` | **`15.60 million m³`** | `21.00 million m³` |

---

## 3. Environmental Permits, Pinatubo Hazards & Missing Engineering Studies

- **No Project EIA or Water Permit Exists (`QST-006`, `QST-014`):** BCDA's July 23 briefing (`CAP-009` L225) cited a 2017 master-plan / June 24, 2019 general NCC land-development ECC (`ECC-OL-R03-2019-0304`), whereas DENR confirmed on August 26, 2026 that **no EIA had been applied for or processed** for Pax Silica. Under `PD 1067` (Water Code, `SRC-115`), domestic and municipal use plus prior agricultural water rights (including NIA's Tarlac **TASMORIS** irrigation network in the Agno River Basin) cannot simply be overridden by an unpermitted industrial draw.
- **Lahar, Siltation & El Niño Compounding:** Capas sits in the post-1991 Mount Pinatubo watershed where seasonal lahar and heavy sediment loads shorten reservoir life unless dead-storage and dredging budgets are funded upfront — a hazard ignored when impounding concepts are floated without published hydrological engineering.

### Bottom-Line Engineering Conditions Before Construction
Any credible industrial or compute hub in New Clark City must be **staged and gated** on: (1) independent **additionality** of firm power (embedded generation + storage, zero residential ratepayer pass-through), (2) mandatory **closed-loop or non-potable reclaimed cooling** with hard WUE ceilings (eliminating potable evaporative draw during Jan–Apr), (3) a published **NWRB dry-season basin yield and irrigation-protection audit**, and (4) a full **project-specific DENR EIA** rather than reusing a 2019 land-clearing ECC or moving permitting inside AIDA.
