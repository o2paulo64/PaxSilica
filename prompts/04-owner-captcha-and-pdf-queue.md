# Owner CAPTCHA & Blocked-Document Capture Queue

Programmatic fetchers and agents never bypass CAPTCHAs or Cloudflare human-verification gates. Whenever a high-value public official document is gated behind an interactive check, it is logged here so the repository owner can save a clean public copy (HTML/PDF/print-to-PDF or plain text) into `runs/intake/owner-captures/`.

---

## Active Queue (As of 2026-12-24, Asia/Manila)

| ID | Priority | Document / Page | Exact URL | Observed Blocker | Save Destination | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CAP-001` | High | Malacañang Press Briefing of PCO Usec. Claire Castro (Nov 4, 2026 — verbatim transcript on New Clark City "buildable zones" & Pax Silica) | `https://pco.gov.ph/press-briefing/20261104-malacanang-press-briefing-of-palace-press-officer-and-pco-undersecretary-claire-castro/` | Cloudflare `"Just a moment..."` interactive check (`403` on curl) | `runs/intake/owner-captures/CAP-001-pco-briefing-2026-11-04.txt` (or `.html`/`.pdf`) | `pending` |
| `CAP-002` | Medium | Foreign Service Institute (FSI Philippines) Pax Silica policy brief/commentary (if exact URL located in Wave 1) | `https://fsi.gov.ph/` | Cloudflare `403` bot challenge on shell curl | `runs/intake/owner-captures/CAP-002-fsi-brief.pdf` | `pending` |
| `CAP-003` | High | Missing **Annex A** parcel map referenced in the April 9, 2026 BCDA letter (`boi.gov.ph` PDF only embeds the 4 text pages) | *To be located in Wave 1 — check BOI/BCDA portals or Senate hearing packets* | Missing from public 4-page PDF | `documents/pdfs/` (once public official copy located) | `watching` |

---

## How to Fulfill a Queue Item
1. Open the URL in your normal browser and complete any Cloudflare/human check.
2. Save the page text or print-to-PDF into `runs/intake/owner-captures/` using the filename listed above.
3. Tell the Research Lead — it will extract text, hash/log provenance, update `graph/sources.csv` & `graph/documents.csv`, and flip status to `captured`.
