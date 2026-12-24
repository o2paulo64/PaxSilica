# Deep Research Prompt — Gemini Web Deep Research
## Track A: Primary Official Documents, Global/ASEAN Benchmarking & Late-2026 Status of Pax Silica

You are conducting a rigorous, primary-source-first investigation for a public research repository on **Pax Silica**, centered on this two-sided civic question:

> **If Filipinos contribute land, power, water, labor, public money, or strategic alignment to Pax Silica, what do they receive in return, who receives it, and could they get a better deal — and conversely, what do Filipinos gain or risk losing if the Philippines stays out or walks away?**

Write for an informed reader who is **simultaneously enthusiastic about AI and skeptical of both hype and blanket anti-AI/anti-US rhetoric**. Challenge assumptions in every direction. Do not fabricate citations. Clearly separate verified facts, official statements, proposals, legal commitments, estimates, and unknowns.

---

### MANDATORY CITATION & OUTPUT DISCIPLINE
We are building an auditable primary-source archive and knowledge graph.
1. **Direct URLs & Public PDFs:** Whenever an official government PDF, diplomatic note, declaration, congressional resolution, Senate/House transcript, executive order, budget justification, Federal Register notice, DFC/EXIM/USTDA board record, or partner-country ministry release exists, **return its exact direct URL (especially `.pdf` links)**. Never cite a news summary if the official document is publicly online.
2. **Exact Verifiable Fields:** For every key source, report: `accessed_at` (YYYY-MM-DD), `published_at` / `document_date`, exact direct URL, a **short verbatim quote (≤25 words)** with its **exact page/section/clause locator** (e.g., `p. 2, §4`).
3. **Explicit `NOT FOUND` Discipline:** If a document, annex, or figure cannot be verified in public records, write **`NOT FOUND`** explicitly and list **anything in the seed leads below that turned out to be wrong, outdated, or misstated**.

---

### UNVERIFIED SEED LEADS TO CONFIRM, REFUTE, OR CORRECT
*Treat every bullet below as an **unverified lead**, NOT an established fact. Confirm from primary records, refute if inaccurate, or report `NOT FOUND`:*
- Reports that Pax Silica launched in Dec 2025 under U.S. Under Secretary Jacob Helberg and that the Philippines joined in April 2026 as the 13th signatory.
- An April 2026 BCDA letter to U.S. Dept. of State (reportedly transmitted via PH Embassy Washington Note Verbale) proposing ~4,000 acres / 1,618 ha in New Clark City with a 2-year lease-free grace period, unspecified Year 3+ rent, and a missing Annex A map.
- Reports of a Nov 4, 2026 Malacañang/PCO briefing (Usec. Claire Castro), a Nov 18, 2026 President Marcos Jr. statement during President Trump's Manila visit ("no signing on this trip"), a Nov 2026 BCDA leadership change (Joshua Bingcang → Ariel Nepomuceno), and a Dec 8, 2026 BCDA statement ("no agreement discussed yet, no investor commitments").
- Reports of a Dec 3, 2026 U.S.–Philippines $126M+ 5-year DEPDev agreement (check whether it is legally linked to or separate from Pax Silica).
- Reports in mid-to-late Dec 2026 that Under Secretary Jacob Helberg resigned effective Jan 5, 2027.

---

### RESEARCH TASKS

#### 1. Official Architecture & Full Global Paper Trail (U.S. & Philippine Records)
- Verify the initiative's origin, architects, founding declaration text, legal form (political declaration vs. binding treaty/executive agreement), governance, funding, withdrawal/selective-participation rules, and exact status tiers (`founding_signatory`, `signatory`, `partner`, `observer`, `attendee`).
- Search **U.S.-side primary records**: U.S. State Department releases & Congressional Budget Justification, Congress.gov notifications & CRS reports, Federal Register notices, Commerce/BIS export-control linkages, and **DFC, EXIM, or USTDA board actions / project approvals** tied to Pax Silica or the Luzon Economic Corridor.
- Search **Philippine-side primary records**: Official Gazette, DFA, DTI, BOI, BCDA, PEZA, DEPDev/NEDA, Senate resolutions & BCDA budget hearings, House committee probes, and check whether **Annex A** (parcel map/coordinates for New Clark City) or any follow-up drafts exist anywhere in public records.
- What is genuinely new in Pax Silica relative to the CHIPS and Science Act, Mineral Security Partnership (MSP), IPEF, Fab 4, and the Luzon Economic Corridor?

#### 2. Normalized Country-by-Country & ASEAN Comparison (Include Non-Signatories!)
- Inventory **every confirmed signatory, partner, observer, attendee, AND key non-signatory ASEAN benchmarks** (Singapore, Philippines, Malaysia/Johor, Vietnam, Indonesia, Thailand, Japan, South Korea, Australia, UK, Israel, India, UAE/Qatar, EU states, plus any reported refusals or selective participations).
- **Critical normalization rules (avoid apples-to-oranges traps):**
  1. Explicitly tag **`counterparty_type`** (`gov_to_gov` foreign government office vs. `gov_to_company` private hyperscaler/chipmaker vs. `multilateral`) and level of government (e.g., Johor state vs. sovereign national government).
  2. Benchmark the proposed New Clark City terms **against BCDA's OWN existing commercial leases in New Clark City & Clark (e.g., Filinvest) and standard PEZA lease rates** — the most direct local yardstick.
  3. Run a **land-per-MW plausibility check**: hyperscale AI data-center campuses typically occupy tens of hectares — what documented uses explain ~1,618 hectares (4,000 acres) if that figure is verified?
  4. Record numeric land area (`ha`), committed vs. announced capital (`USD millions`, clearly separating binding disbursements from MOUs), lease/rent terms, tax holidays, safeguards, and domestic scrutiny/protests.
- Directly answer **both halves**: Is the Philippines offering more for less than comparable peers — AND what concrete supply-chain, export-control, investment, or geopolitical opportunities would the Philippines forfeit by declining or stalling?

#### 3. Supply-Chain Mapping & Philippines' Actual Role
- Map Pax Silica across 8 concrete links: (1) critical minerals/rare earths extraction, (2) refining/processing, (3) wafer fabrication, (4) advanced packaging/assembly/testing (OSAT/ATP), (5) electricity & grid generation, (6) hyperscale/AI data centers & sovereign cloud, (7) submarine cables/networks, (8) AI applications/defense/logistics.
- Tag the Philippines' documented role at each link strictly as `explicit`, `indirect`, or `conjectural` with primary citations.

#### 4. U.S. Objectives, China & Geopolitical Alternatives
- Separate Washington's stated objectives from documented strategic/commercial incentives (export controls, China refining/chip counter-strategy, First Island Chain logistics, hyperscaler expansion). What does Washington lose without the Philippines, and which realistic substitute hosts exist?
- Document Beijing's official responses, bilateral trade/investment/West Philippine Sea/Taiwan risks, and compare equivalent Japanese, South Korean, European, Chinese, and domestic Philippine offers on identical legal, fiscal, and environmental criteria.

---

### REQUIRED OUTPUT FORMAT
1. **Seed-Lead Audit Table** (`Seed Lead | Confirmed / Refuted / Corrected / NOT FOUND | Exact Verified Text/Numbers | Direct Source URL & Locator`)
2. **Master Primary Document & Public PDF Inventory** (`Title | Agency | Document Date | Accessed Date | Stage & Legal Force | Direct URL (PDF preferred) | Short Verbatim Quote & Locator | Missing Items`)
3. **Chronological Timeline Table** (`Event Date | Publication Date | Place | Actors | Action | Legal/Financial Effect | Direct URL`)
4. **Normalized Country & ASEAN Benchmark Matrix** (including `role`, `counterparty_type`, `land_ha`, `committed_capex_usd_m`, BCDA/PEZA local lease benchmark, safeguards, and non-signatories)
5. **Supply Chain Role Matrix (Philippines)** (`Stage | Explicit/Indirect/Conjectural | Documented Projects/Entities | Evidence & Gaps`)
6. **Contradictions, Single-Source Echo Chains & `NOT FOUND` Register**
