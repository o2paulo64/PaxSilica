# Owner CAPTCHA & Blocked-Document Capture Queue

Programmatic fetchers and agents never bypass CAPTCHAs or Cloudflare human-verification gates. Whenever a high-value public official document is gated behind an interactive check, it is logged here so the repository owner can capture a clean public copy into `runs/intake/owner-captures/`.

---

## Queue Status (As of 2026-12-24, Asia/Manila)

| ID | Priority | Document / Page | Exact URL | Observed Blocker | Save Destination | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CAP-001` | High | Malacañang Press Briefing of PCO Usec. Claire Castro (Nov 4, 2026 — NCC "buildable zones" & BCDA/DTI draft framework) | `https://pco.gov.ph/press-briefing/20261104-malacanang-press-briefing-of-palace-press-officer-and-pco-undersecretary-claire-castro/` | Cloudflare `403` on shell curl | `runs/intake/owner-captures/CAP-001-pco-briefing-2026-11-04.txt` | `captured` (`2026-12-24`, `24,345` chars) |
| `CAP-002` | Medium | Foreign Service Institute (FSI Philippines) Mabini Dialogue summary (*"Pax or Faux Silica?"*, Oct 14, 2026) | `https://fsi.gov.ph/2026/10/14/mabini-dialogue-weighs-opportunities-and-risks-of-pax-silica/` | Cloudflare `403` on shell curl | `runs/intake/owner-captures/CAP-002-fsi-mabini-dialogue-2026-10-14.txt` | `captured` (`2026-12-24`, `3,462` chars) |
| `CAP-003` | Critical | Missing **Annex A** parcel map referenced in the April 9, 2026 BCDA letter (`DOC-001` omits it; `DOC-007` `Pax-Silica-1.pdf` turned out to be Helberg's April 16 reply letter) | *Not found on any open government portal as of 2026-12-24* | Withheld / absent from public PDFs | `documents/pdfs/` (once public official copy located) | `watching` |
| `CAP-009` | High | Malacañang Press Briefing with PCO Usec. Claire Castro, DICT Usec. Leonido Pulido III & BCDA PCEO Joshua Bingcang (July 23, 2026 — verbatim origin of jobs/tax/lease/3 GW/65–90 MLD figures) | `https://pco.gov.ph/press-briefing/malacanang-press-briefing-of-palace-press-officer-and-pco-undersecretary-claire-castro-with-dict-undersecretary-leonido-pulido-iii-and-bcda-president-and-ceo-joshua-bingcang/` | Cloudflare `403` on shell curl | `runs/intake/owner-captures/CAP-009-pco-briefing-2026-07-23.txt` | `captured` (`2026-12-24`, `64,054` chars) |
| `CAP-010` | Medium | Reported BCDA eFOI map denial #1 (`462421872795`, June 2026 — held out of `graph/` as `UNVERIFIED` pending capture) | `https://www.foi.gov.ph/agencies/bcda/map-of-the-pax-silica-hub-in-new-clark-city/` | HTTP `403` on programmatic fetch; zero independent search hits | `runs/intake/owner-captures/CAP-010-foi-bcda-map-2026-06.txt` | `pending` |
| `CAP-011` | Medium | Reported BCDA eFOI map denial #2 (`705314438995`, Aug–Sept 2026 — held out of `graph/` as `UNVERIFIED` pending capture) | `https://www.foi.gov.ph/agencies/bcda/official-project-site-boundary-map-and-geospatial-data-pax-silica-hub-new-clark-city/` | HTTP `403` on programmatic fetch; zero independent search hits | `runs/intake/owner-captures/CAP-011-foi-bcda-boundary-2026-09.txt` | `pending` |
| `CAP-012` | Medium | NCIP Administrative Order No. 3, s. 2026 (2026 Revised FPIC Guidelines — needed for Wave 2 section verification) | `https://ncip.gov.ph/` | Portal `403` WAF | `runs/intake/owner-captures/CAP-012-ncip-ao-3-2026.pdf` | `pending` |
| `CAP-013` | Medium | BSP Selected Economic & Financial Indicators (`sefi.pdf` — primary verification of Dec 2026 PHP/USD FX `₱64.029` / `₱64.057`) | `https://www.bsp.gov.ph/statistics/keystat/sefi.pdf` | Portal `403` WAF | `runs/intake/owner-captures/CAP-013-bsp-sefi-2026-12.pdf` | `pending` |
| `CAP-014` | Low | PSA 2024 Costs and Returns of Palay Production (Central Luzon `₱58,932/ha` primary verification) & COA CDC 2022 Executive Summary | `https://psa.gov.ph/content/2024-costs-and-returns-palay-production` | Portal `403` WAF | `runs/intake/owner-captures/CAP-014-psa-palay-2024.txt` | `pending` |

---

## Resolved Automatically (Archived via `scripts/fetch_public_pdf.py`)
- `DOC-006` (`Pax-Silica-Declaration-PH-US-signed-04-16-26_.pdf`) — Archived `HTTP 200` (`documents/pdfs/DOC-006-2026-04-16-ph-us-pax-silica-declaration-signed.pdf`)
- `DOC-007` (`Pax-Silica-1.pdf` — Under Sec. Jacob Helberg's April 16 conditional U.S. acceptance letter) — Archived `HTTP 200` (`documents/pdfs/DOC-007-2026-05-boi-pax-silica-1.pdf`)
- `DOC-009` (`Implementing-Rules-and-Regulations-of-RA-No.-12252_sgd.pdf`) — Archived `HTTP 200` (`documents/pdfs/DOC-009-2025-12-boi-ra-12252-irr-investors-lease-act.pdf`)
- `DOC-010` (`Declaration-on-the-Signing-of-the-Joint-Statement-on-AI-Opportunity-Partnership-1-redacted.pdf`) — Archived `HTTP 200` (`documents/pdfs/DOC-010-2026-06-25-ph-ai-opportunity-partnership-signing-declaration.pdf`)
