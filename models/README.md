# Wave 2 quantitative models

Evidence cutoff **2026-12-24 in Asia/Manila (UTC+8)**. These offline Python 3.10+ screens test what the published claims would require. No project design, public valuation or household outcome is inferred. Code is [MIT licensed](../LICENSE-MIT).

## Run from the repository root

```sh
python3 models/power_model.py
python3 models/water_model.py
python3 models/fiscal_jobs_model.py
python3 models/households_model.py
python3 -m unittest discover -s tests -v
```

Append `--json` to any model command for deterministic full output on stdout. No package installation, network access or input files are required. For example, inspect the 100 MW IT cases with a chosen utilization and change one assumption at a time.

```python
from models.power_model import load, incidence
from models.water_model import cooling, storage_m3

print(load(100, .75, 1.40, .85))
print(cooling(100, .75, 1.40, 1.57, reclaimed_fraction=.5))
print(storage_m3(90, 120, inflow_mld=20, losses_mld=5))
print(incidence(.50, .5, 250_000, 1_000_000, 100))
```

## Reading the evidence

Source IDs in the code resolve through the [cross-family intake audit](../clash/intake-neon-audits-chatgpt.md), [Track B source register](../runs/intake/chatgpt-web/Pax-Silica-Track-B/sources.csv), [dated inputs](../runs/intake/chatgpt-web/Pax-Silica-Track-B/inputs.csv) and [canonical register](../graph/sources.csv). The [July 23 transcript](../runs/intake/owner-captures/CAP-009-pco-briefing-2026-07-23.txt), [lease audit](../clash/wave1-neon-audits-astra.md) and [DSP-005 and DSP-006 decisions](../clash/disputes.csv) govern disputed terms. The models port the audited Track B arithmetic without loading intake code or rows at runtime.

`null` means unknown or inapplicable. Explicit zeros represent stated scenario assumptions or a defined rule. The Wave 2 brief supplies the stress axes. Unit cases per 100 kWh, ₱100, ₱1 million, one hectare or one workday allow rescaling without guessing actual volumes. See [open questions](../graph/open_questions.csv) QST-001/002 for land and contract records, QST-005 for the BCDA slides, QST-006 for permits and grid studies, and QST-010 for local fiscal claims.

## Power

[Power model](power_model.py) crosses 50, 100, 250, 500, 1,000, 2,000 and 3,000 **rated IT MW** with 60%, 75% and 85% utilization, 1.25, 1.40 and 1.60 PUE, and 85% and 100% peak coincidence. Annual facility MWh equal rated IT MW × utilization × PUE × 8,760. Facility peak assumes full IT load at the same PUE. Only the coincidence factor scales that peak at system peak.

DOE August 2026 installed and dependable capacity, historical peaks and the IEMOP May peak have different dates and definitions. The May 14 alert stress subtracts extra coincident demand from the original −116 MW balance with fixed supply. It cannot establish present reserves or local deliverability. The Capas expansion remains a June 2035 plan in MVA. The 86.47% coal ratio uses Philippine imports divided by national coal supply across sectors.

For the separate **3 GW hub** held flat, demand is 26.28 TWh/year. At assumed capacity factors of 18–22%, 500 MW of solar averages 90–110 MW, leaving 2,890–2,910 MW on average and 3,000 MW after dark without storage. No hourly dispatch, battery sizing or firm supply commitment follows.

`incidence()` adds a WESM price change times exposed share to annual shared network charges divided by annual billed kWh. Multiply by the customer's monthly kWh. The independent embedded case assumes no spillover ([MO 47](https://lawphil.net/executive/mo/mo2026/mo_47_2026.html), note 8). G05 §§3.4 and 4.3 exclude applicant connection assets from the transmission provider's regulated asset base and specify a 69 kV minimum for new direct connections. Separately, filed bill **HB 11758 §19** ([DOC-008](../documents/pdfs/DOC-008-2026-11-ph-house-bill-11758-advanced-industries-zone.pdf), p. 14; not enacted law) would permissively allow Congress-appropriated National Government funding for Zone-to-grid interconnection and AIDA retained-income payment of Locator transmission charges treated as non-cross-subsidy under RA 9136—creating a taxpayer/public-revenue opportunity cost channel without an enacted GAA appropriation or general EPIRA repeal. Grid price exposure and separately approved wider reinforcements can remain. Pooled examples assume ₱250,000 shared cost per GWh billed, equivalent to ₱0.25/kWh. Actual exposure, cost allocation and pass-through remain unknown.

G24 class averages, G20 wholesale energy and G26 Shin Clark purchased power have different billing boundaries. Shin Clark's ₱6.6980/kWh excludes distribution, other charges and VAT. USD displays use corresponding BSP periods, including **Dec 1–17 only** for December. G25/G27 and the ₱65,806 pay sensitivity are preliminary under audit §§3.2–3.3 and INT-CHATGPT-020. Official primary captures remain pending. No spot FX rate is assigned to the July capital claim.

## Water

[Water model](water_model.py) uses IT MWh × L per IT kWh to obtain m³/year. Divide by 365,000 for million liters per day (MLD). PUE changes facility electricity and upstream water while leaving direct IT-based water unchanged. Microsoft APAC's FY2025 cooling and humidification metric and AWS Singapore's 2025 withdrawal metric have different boundaries. At 100 MW IT continuously they give 0.600 and 3.768 MLD respectively. The architecture cases use those magnitudes as **proxies** alongside a 0–0.2 dry range. Closed loops still need heat rejection. Fully reclaimed makeup assumes an external supply that replaces fresh makeup while keeping total demand unchanged.

`indirect_generation_water()` uses generated MWh × L/MWh. L38 Tables 2–3 provide US inland freshwater cooling-tower medians for coal and gas combined cycle, converted from US gallons; coastal Luzon plants using seawater once-through cooling have different freshwater profiles, making inland tower values an upper-bound freshwater proxy. Single-fuel runs assume zero line losses. Withdrawal includes consumption. Keep both separate from Capas/Bamban demand. The generator basin, dispatch mix and LNG supply chain remain unresolved.

BCDA's 200 MLD concession-end estimate describes NCC demand. The reported 20 MLD well ceiling says nothing about spare yield. The 65–90 MLD hub estimate, 120 MLD impounding design, possible 300 MLD expansion and SRN 547's 130 MLD recital are distinct. The Senate household analogy is quoted context only.

| Demand | 90 days | 120 days |
| ---: | ---: | ---: |
| 65 MLD | 5.85 million m³ | 7.80 million m³ |
| 90 MLD | 8.10 million m³ | 10.80 million m³ |
| 120 MLD | 10.80 million m³ | 14.40 million m³ |
| 130 MLD | 11.70 million m³ | 15.60 million m³ |

These January–April stress cases assume zero inflow and losses. Usable storage equals positive net daily draw × days × 1,000. `gross_storage_m3()` adds an illustrative sensitivity with `+10 MLD` evaporation/seepage losses and `20%` dead/lahar-sediment reserve, raising 120-day gross impounding requirements for 65–90 MLD from 7.80–10.80 million m³ usable to **11.25–15.00 million m³ gross**. Clark's 13.6 mm January normal versus 2,454.5 mm annually cannot establish dependable runoff. Catchment area, evaporation, sediment, competing irrigation demand, environmental flows and drought sequences are needed for reservoir design.

## Fiscal and jobs

[Fiscal model](fiscal_jobs_model.py) uses the [TRAIN schedule](https://lawphil.net/statutes/repacts/ra2017/ra_10963_2017.html) effective 2023. It inverts annual ordinary compensation tax after dividing the target by years and workers. It assumes equal **taxable** compensation and constant employment and brackets. Payroll deductions, exemptions, ramp-up and wage dispersion would change the result.

| Interpretation of ₱68–75 billion | Annual tax per worker | Monthly taxable pay |
| --- | ---: | ---: |
| Annual, 130k–190k workers | ₱357,895–576,923 | ₱151,798–215,118 |
| Cumulative over 25 years | ₱14,316–23,077 | ₱28,787–33,574 |

At ₱65,806/month treated entirely as taxable, 190,000 workers generate ₱19.083 billion/year. The transcript leaves the tax horizon open. It specifies pesos for the 200 billion export figure while press reporting used dollars. Neither enters public cash flow. INV-007's $40–70 billion ambition includes $10 billion initial infrastructure. Binding and disbursed capital remain unknown. The C25 one-third Irish retention sensitivity applies to operator spend and profit. Imported inputs can also account for outward payments.

**Lease.** The 2024 IE1 tender grants three years of fixed-rent grace while collecting three years of nonrefundable advance at signing. Its initial 3% variable share covers specified sublease receipts, with timing tied to Year 2 or operations/pre-selling. Utilities and estate charges continue during grace. Year 2 development and Year 3 operations deadlines carry termination consequences. The tender and draft disagree on advance credits (Years 3–5 versus 4–6). The model avoids constructing an executed schedule. Scaling the 100 ha floor linearly to 1,618.74 ha produces ₱3.885 billion signing cash including VAT and ₱43.706 billion minimum investment. The ₱2.590 billion two-year face amount cannot establish lost revenue. DOC-001 proposes two grace years and leaves the remaining commercial terms open.

**Taxes.** [CREATE MORE](https://lawphil.net/statutes/repacts/ra2024/ra_12066_2024.html) comparisons use 25% ordinary taxable income, 20% enhanced-deduction taxable income, and 5% of gross income earned for qualifying exporters. A local ordinance can impose up to 2% on the statutory local base during a holiday or enhanced deductions. SCIT excludes this additional levy. The separate [RA 9400 §2](https://lawphil.net/statutes/repacts/ra2007/ra_9400_2007.html) 3% national and 2% host split illustrates the Clark Freeport Zone (CFZ proper) regime. As a proposed-bill comparator (not enacted law), `hb_11758_split()` models filed **HB 11758 §28** ([DOC-008](../documents/pdfs/DOC-008-2026-11-ph-house-bill-11758-advanced-industries-zone.pdf), pp. 21–22), which sets a 2% National / 1% Tarlac Province / **1% host city or municipality** / 1% AIDA SCIT split (and §27(f) permits separate up-to-1% ordinances each for province and host during ITH/EDR only). That 1% host share is half of RA 9400's 2% CFZ rate only if the same parcel and activity would otherwise yield the host 2%; site coverage and Capas entitlement remain open.

Normalized cases vary taxable income at zero, the SCIT break-even point and full gross income, holding the two taxable bases equal for comparison. Positive ordinary CIT minus incentive-path collections indicates a potential shortfall on modeled items alone. Ordinary local taxes, duties, VAT, other costs and behavioral responses are omitted. Section 301's ₱50 billion or 10,000 direct local jobs within three years screen is only one condition. A sustainable development plan, FIRB evaluation and presidential discretion matter. A maximum ten holiday years count **within** the 40-year limit.

**Jobs.** An all-DC illustration at 3,000 comparable MW and KPMG Ireland's 1.8 operating FTE/MW yields 5,400 FTE. The BCDA target would require 80–117 permanent jobs per gross hectare if every projected job were permanent. Zero, half and full DC shares allocate the same fraction of land and capacity to DCs. The residual measures the intensity assembly, testing and packaging (ATP) or other tenants would need. No matched Johor/Singapore operating FTE per MW or Philippine ATP per hectare series was verified. Indiana's regional construction job-years and on-site operating headcount stay separate.

**Public NPV.** `public_npv()` requires all `TERMS` fields, an explicit discount rate and two complete annual net public PHP series from signing through expiry. Include advance credits, taxes, public costs, externalities and alternative uses once in those streams. Match nominal flows to nominal rates or real flows to real rates. The function checks completeness and discounts the differences. It does not derive or verify cash flows from the terms. Only complete hypothetical comparisons yield a number.

## Households and firms

[Household model](households_model.py) compares nine hypothetical profiles per 100 kWh and one extra workday. The three tariff shocks add ₱25, ₱50 or ₱100 per month per 100 kWh. PIDS DP 2026-01 Table 9 covers families of five at 2023 prices. Its burden sensitivities express both sides in those prices. The Tarlac non-agricultural floor remains ₱600/day at cutoff. The ₱645 rate applies from December 30. The statutory increase is independent of hiring.

For roles without verified wage evidence a Tarlac workday is a comparison unit only. `exposure()` screens non-negative tariff increases (`shock >= 0`). Firms face payroll expense and require additional margin. The November 16 HRW farmer account supplies a one-time ₱300,000/ha comparison only for the farm case. It cannot value Ayta collective rights or establish compensation, consent or parcel overlap. Both conditional municipal-share comparators (`RA 9400` 2% and proposed `HB 11758 §28` 1%) stay outside household income.
