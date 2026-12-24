# Chapter 4 — Public Finance, Lease Benchmarks, Jobs, Upgrading & Household Distribution

**Evidence cutoff:** `2026-12-24` (`Asia/Manila`, `UTC+8`) · **Cross-family verified:** `astra-high | neon-high` ([Fiscal & Jobs Model](../../models/fiscal_jobs_model.py) · [Households Model](../../models/households_model.py) · [Disputes `DSP-005`, `DSP-006`, `DSP-010`, `DSP-012`](../../clash/disputes.csv))

---

## Key Takeaways

1. **Zero binding capital or public budget allocation exists as of `2026-12-24`.** During the November 24–25 Senate budget debate (`SRC-119`, `SRC-120`, `DSP-012`), sponsor Sen. Bam Aquino confirmed **zero Pax Silica-specific funding** in the proposed FY2027 GAA and BCDA's 2026–2027 Corporate Operating Budgets (only a general `₱322M` assistance pool across *all* BCDA project areas, `INV-011`). On December 7, BCDA PCEO Ariel Nepomuceno confirmed **zero solid Letters of Intent or official investor commitments** (`DOC-018`). The `$40B–$70B` investment figure (`INV-007`) remains an unverified long-run ambition.
2. **Commercial BCDA benchmarks expose `DOC-001`'s structural asymmetry — without needing fabricated "foregone revenue" claims.** A 2-year rent-free grace period is **not** unprecedented (`CLM-011`): BCDA's own 2024 **100-ha Industrial Estate 1 (IE1)** tender (`SRC-047`, `SRC-048`) offered a **3-year** rent holiday. The real difference is contractual safeguards (`DSP-005`, `CLM-032`): IE1 collected **3 years of nonrefundable advance cash at signing** (`₱3.885B` incl. VAT / `₱3.469B` ex-VAT linearly scaled to 4,000 acres), locked in Year 4+ rent (`₱80/m²/yr` incl. VAT), `7.5%` 3-year escalation, `3%` sublease revenue share, a `₱2.7B/100 ha` (`₱43.71B` scaled) capex floor, and Year 2/3 automatic termination — whereas `DOC-001` leaves all six commercial parameters **unspecified** (`None`, never `₱0`). Separately, **Filinvest Land** disclosed on November 12, 2026 (`SRC-137`) a signed **99-year lease** at Filinvest Innovation Park in NCC yielding `~₱2.6B` expected Q4 company revenue (`QST-016`), proving commercial 99-year industrial leases in NCC do not require sovereign-to-sovereign giveaways.
3. **The July 23 Palace briefing's headline tax and export numbers break under verbatim transcript and TRAIN Law checks.** Capturing the verbatim PCO transcript ([`CAP-009`](../../runs/intake/owner-captures/CAP-009-pco-briefing-2026-07-23.txt), `DSP-006`) revealed two critical distortions:
   - Bingcang **never said `"per year"`** for the `₱68B–₱75B` worker withholding-tax figure (`L73`). Under `RA 10963` (TRAIN, `SRC-129`), hitting `₱68B–₱75B` **annually** across `130,000–190,000` direct workers requires implausible equal taxable pay of **`₱151,798–₱215,118/month`** for every worker (`₱357,895–₱576,923/yr` in tax each!). By contrast, interpreting `₱68B–₱75B` as **25-year cumulative** yields a realistic **`₱28,787–₱33,574/month`** (`CLM-027`).
   - Bingcang literally said **`"200 billion pesos"`** (`₱200B ≈ $3.12B`) in export potential (`L77`), which press reports printed as **`$200 billion`** (`₱12.81T` — 64× larger!).
4. **Data centers cannot deliver 130,000–190,000 permanent jobs.** Even Bingcang admitted on July 23 (`CAP-009` L221) that data centers generate few permanent jobs and estimated *"isa o dalawa"* (one or two) data centers. Applying KPMG Ireland's **`1.8` operating FTE/MW** proxy (`SRC-132`) across an all-data-center `3,000 comparable MW` hub yields just **`5,400` permanent FTEs** — leaving **`124,600–184,600` jobs** that would have to come from labor-intensive manufacturing/ATP (`80–117` jobs/gross ha!). Meanwhile, the Central Bank of Ireland (`SRC-133`) estimates only **~one-third** of data-center operator spend and profit stays inside the host economy.
5. **Distributional gains and losses diverge sharply across Filipino households.** National GDP gains can coexist with net household losses for displaced farmers, Ayta families, and Luzon ratepayers if electricity tariffs rise even `₱0.25–₱1.00/kWh` (`₱25–₱100/mo` per `100 kWh`) without guaranteed local hiring or revenue transfers.

---

## 1. Reconciled Financial, Lease & Tax Accounting (`models/fiscal_jobs_model.py`)

### Late-2026 Macroeconomic & Fiscal Backdrop (`DOC-030`, BSP SEFI `2026-12-23`, `CLM-058`)
Direct primary verification of BSP's December 23, 2026 *Selected Economic and Financial Indicators* ([`DOC-030`](../../documents/pdfs/DOC-030-2026-12-23-bsp-sefi.pdf), `SRC-210`) confirms both why Philippine officials are eager for high-value foreign investment **and** why the Treasury has tight fiscal headroom for unpriced land giveaways or transmission subsidies:
- **Slower growth, higher inflation & tighter rates:** Q1–Q3 2026 real GDP growth slowed to **`2.5%`** (vs `4.9%` in Q1–Q3 2025), Oct 2026 unemployment rose to **`5.7% p`** (vs `5.0%`), Jan–Nov headline inflation climbed to **`5.8%`** (`6.1%` outside NCR vs `1.4%` in 2025), and the Monetary Board hiked the Target RRP Rate `+25 bps` on Dec 17 to **`5.75%`** effective Dec 18, 2026.
- **External, FX & debt pressures:** The peso averaged **`₱64.057/US$`** (`1–22 Dec 2026`; end-Dec 22 **`₱64.206`**, up from `₱57.505` in 2025 and `₱61.093` Jan–Nov 2026), Jan–Sep Net FDI fell to **`US$5,399m p`** (vs `US$6,019m p`), end-Nov BSP gross reserves declined to **`US$100,517m`** (`6.2` months cover), end-Sep external debt reached **`US$157,815m`** (`32.3% p` of GDP), and end-Oct National Government debt stood at **`₱19,955B`** (`₱13,378B` domestic + `₱6,577B` external; `66.9%` of GDP at end-Sep). *(Note: SEFI prints annual FX to 3 decimals and omits standalone May 2026 and Dec 1–17 sub-windows; using Dec 1–22 `₱64.057` vs Dec 1–17 `₱64.029` leaves Shin Clark purchased power identical at `US$0.1046/kWh` at 4 decimals.)*

### Lease Comparison: `DOC-001` vs. BCDA IE1 (2024) & Filinvest NCC (2026)

| Parameter | `DOC-001` Pax Silica Offer (`1,618.74 ha`) | BCDA IE1 Benchmark (`100 ha` → scaled `1,618.74 ha`) | Filinvest Innovation Park (`SRC-137`, Nov 2026) |
| :--- | :--- | :--- | :--- |
| **Counterparty** | U.S. Department of State (`gov_to_gov`) | Private industrial developer (SPPI) | Commercial tenant (unnamed; `QST-016`) |
| **Rent-Free Grace** | `2` years | `3` years (with CUSA/utilities continuing) | Undisclosed |
| **Upfront Nonrefundable Cash** | **Unspecified** (`None`) | **`₱3.885B` incl. VAT** (`₱3.469B` ex-VAT) scaled 3-yr advance | `~₱2.6B` expected Q4 company revenue (company guidance) |
| **Fixed Base Rent** | Year 3+ **`"To be discussed"`** | `₱80/m²/yr` incl. VAT (`₱71.43` ex-VAT), `+7.5%` every 3 yrs | Undisclosed (99-year lease term) |
| **Minimum Capex & Termination** | **Unspecified** (`None`) | **`₱43.706B`** scaled (`₱2.7B/100 ha`); Yr 2 dev / Yr 3 ops deadlines | Undisclosed |
| **Public NPV** | **`insufficient_data`** (all 6 terms missing) | Calculable on executed schedule | Private commercial contract |

*(Note: The mechanically scaled `2`-year IE1 face rent of **`₱2.590B`** incl. VAT / `₱2.312B` ex-VAT is a scale comparator only — **not** measured "foregone revenue," `DSP-005`. Meanwhile, Bingcang's `₱60B` 25-year lease projection implies `₱148.26/m²/yr` over 25 paid years or `₱161.16/m²/yr` over 23 paid years — roughly double IE1's base rate.)*

### Corporate Tax Regimes & Capas Host-LGU Share (`RA 12066`, `RA 9400`, `HB 11758`)
Under **`RA 12066` (CREATE MORE, `SRC-087`)** and its IRR (`SRC-088`), ordinary corporate income tax is `25%`, while qualified exporters can elect `20%` Enhanced Deductions (`EDR`) or `5%` Special Corporate Income Tax (`SCIT`) on gross income earned, with presidential `§301` extraordinary packages up to **40 years total** (including up to **10 years ITH**, never `10+40`) for investments `≥₱50B` or `≥10,000` direct local jobs by Year 3 after FIRB cost-benefit evaluation.

For host municipality **Capas**, statutory local shares differ sharply across regimes (`models/fiscal_jobs_model.py`, `DSP-010`):
- **`RA 9400 §2` (Clark Freeport Zone proper, `≤4,400 ha`):** `5%` SCIT splits **`3%` National / `2%` host LGU** (`₱20,000` per `₱1M` qualifying gross earned).
- **`RA 12066` CREATE MORE (`§294` + IRR pp. 6, 11):** Preserves special-law splits; provides `3%+2%` default for covered exporters lacking one; during ITH/EDR, allows up to `2%` RBE local tax by ordinance (with provincial sharing/situs rules).
- **Proposed `HB 11758 §28` & `§27(f)` (`DOC-008` pp. 21–22, NOT enacted law):** Splits `5%` SCIT into **`2%` National / `1%` Tarlac Province / `1%` host municipality (`₱10,000` per `₱1M`) / `1%` AIDA** (and caps Capas ITH/EDR local tax at `1%`). That `1%` host share equals **half** of `RA 9400`'s `2%` rate *only if* the same parcel and activity would otherwise qualify for a `2%` host share (`CLM-022`).

---

## 2. Industrial Upgrading Reality Check: OSAT/ATP vs. Compute Enclaves

The Philippines already has a real electronics spine — **US$49.64 billion** in provisional 2025 electronics exports (`58.81%` of total goods exports, `+16.11%` YoY), including **`US$34.62 billion`** (`41.02%`) in semiconductor components (`SRC-130`, SEIPI Dec 2025) — concentrated heavily in lower-margin back-end Assembly, Testing, and Packaging (OSAT/ATP; historically ~6% of global semiconductor value added per BCG/SIA, `INT-GEMINI-013`).

Whether New Clark City moves Filipinos *up* the value chain depends entirely on **tenant mix and binding conditions**, not the "Pax Silica" label:
- **Why passive hosting drifts toward low-job compute enclaves:** High Philippine electricity tariffs (`₱6.48–₱10.04/kWh`), the `2035` Capas substation delay, zero domestic wafer-fab ecosystem, and `HB 11758 §24(c)`'s explicit inclusion of AI data centers without tenant-mix caps or local-content floors make capital-heavy, low-employment compute shells far easier to pitch than complex advanced packaging or IC design clusters.
- **What proven upgrading mechanisms look like:** Malaysia's **MIDA DESAC** (`SRC-140`, requiring `≥50%` full-time Malaysians paid `≥RM 5,000/mo` basic salary plus `≥2` domestic vendor-development programs), Taiwan's **ITRI** / Korea's **ETRI & NNFC** shared testbeds (`AST-W2`), Singapore's **A*STAR NSTIC** university-IP access (`SRC-139`), Vietnam's June 2026 state-backed prototyping center, and India's **Chips to Startup (C2S)** tape-outs show that domestic upgrading requires funded shared labs (scaling DOST's **ADMATEL**), binding supplier-development quotas, and domestic IP/compute-access clauses — none of which appear in `DOC-001` or `DOC-007`.

---

## 3. Who Wins and Who Pays? Nine Household & Enterprise Exposure Profiles (`models/households_model.py`)

Using **PIDS DP 2026-01 Table 9** (`SRC-127`, 2023 FIES monthly cutoffs for a family of five: `₱13,873` poor → `₱277,460` rich) and **NWPC Wage Order RTWPB-III-27** (`SRC-128`, Tarlac daily floors `₱600→₱645` non-agri, `₱570→₱615` agri, `₱590→₱635` retail taking effect `2026-12-30` — statutory and independent of Pax Silica), [`models/households_model.py`](../../models/households_model.py) evaluates **nine hypothetical profiles** per `100 kWh/month` and one extra workday without fabricating personal quotes or guessed salaries:

| Profile | Primary Upside Channel | Primary Downside / Risk Channel | Quantified Sensitivity (`households_model.py`) |
| :--- | :--- | :--- | :--- |
| **1. Tarlac minimum-wage family** | Construction or estate service shifts (`₱600` / `₱645` day) | Electricity hikes (`₱25–₱100/mo` per `100 kWh`), commute erosion (`4` lost workdays = `₱2,580` > `₱990` monthly raise on 22 days) | `+1` extra paid day covers `₱25–₱100` bill hike (`+₱500–₱620` partial net), **only if hired** |
| **2. Irrigated Tarlac farm household** | Local food demand if land & irrigation stay intact | Permanent farmland/irrigation loss; one-time `₱300,000/ha` offer (`SRC-123`) vs recurring multi-year crop income | `1 ha` one-time offer = `₱300,000` (outside recurring monthly cash); regional PSA 2024 Central Luzon palay net returns benchmark = **`₱58,932/ha`** (`SRC-211`, regional average only, not Capas parcel value); dry-season water risk |
| **3. Indigenous Ayta household** | Genuine FPIC-governed community equity, protected tenure, jobs | Ancestral-domain displacement, stream loss, unpaid revenue shares (`DSP-013`) | Land/collective rights **cannot** be priced via `₱300,000/ha` farm analogue (`actual_compensation = None`) |
| **4. Metro Manila middle-income family** | Macro tech growth & cheaper digital services if domestic compute expands | Grid-connected WESM/network tariff pass-through across Luzon | `₱100/mo` per `100 kWh` = `0.18%` of `₱55,492` lower-middle cut / `0.72%` of `₱13,873` poverty cut (2023 PHP) |
| **5. Software engineer (Rizal)** | Higher-tier AI/cloud engineering roles *if* R&D/local compute access is mandated | Pure remote-hosted hyperscale shell creates minimal local software demand | Depends on procurement & local compute access (no occupational wage assumed) |
| **6. Graduate electrical engineer** | Substation/commissioning/energy-systems roles | Temporary 3-yr construction boom vs tiny permanent operations headcount (`~300` on-site ops per 1 GW in NW Indiana) | Must separate temporary build job-years from permanent operating posts |
| **7. Clark small shop (retail)** | Higher construction/worker foot traffic | Higher utility bills + higher payroll (`₱590–₱635/day`) | Needs **`₱615–₱735/mo`** extra gross margin just to break even on `+100 kWh` shock + `1` extra worker day |
| **8. Filipino semiconductor supplier** | New OSAT/testing subcontracts *if* vendor-development quotas exist | Rising industrial power & skilled-labor poaching without guaranteed local orders | Requires enforceable supplier-development clauses (like MIDA DESAC) |
| **9. Industrial / real-estate developer** | Land appreciation, lease yields (e.g., Filinvest `₱2.6B` Q4 lease revenue) | Regulatory uncertainty, transmission delays to `2035`, political/community risk | Returns hinge on commercial lease execution and infrastructure timing |
