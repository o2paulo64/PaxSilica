---
name: pax-silica-update
description: Run a periodic additive research update on the PaxSilica knowledge graph and dossier. Checks official PH/US/ASEAN feeds, news, and X/Reddit pulse since the last cutoff, verifies primary sources, appends a dated update, patches graph CSVs cleanly, validates, and rebuilds graph.json.
---

# Pax Silica Living Update Skill

Use this skill for daily, weekly, or ad-hoc additive research updates on `/mnt/omarchy-data/PaxSilica`.

## Procedure

1. **Read current state & cutoff:**
   - Read `docs/CURRENT_STATUS.md` (or `updates/CHANGELOG.md` if Wave 1 is not yet published), `graph/open_questions.csv`, and `graph/claims.csv` (focusing on `revision_trigger` fields and `unverified` / `insufficient_evidence` rows).
   - Record today's cutoff date and time in `Asia/Manila` (`UTC+8`).

2. **Check for material developments since last cutoff:**
   - **Official primary feeds:** Philippine Official Gazette, PCO, DFA, DTI, BOI, BCDA, PEZA, DEPDev, DOE, ERC, NGCP, DENR/EMB, NCIP, Senate/House of Representatives, U.S. State Dept (`state.gov/pax-silica`), U.S. Embassy Manila, U.S. Mission to ASEAN, and partner-country ministries.
   - **Regional/ASEAN developments:** Singapore, Malaysia/Johor, Vietnam, Indonesia, Thailand, Japan, South Korea, Australia, UK, Israel, plus ISEAS / think-tank releases.
   - **Social pulse (if Chrome/browser enabled):** Check `@TheBCDAGroup`, official Philippine/US agency accounts, senators, activist coalitions, `r/Philippines`, and high-reach viral claims; log raw pulse to `runs/pulse/YYYY-MM-DD-pulse.md`.
   - **Owner CAPTCHA queue:** If a high-value public `.gov.ph` page returns a Cloudflare/CAPTCHA wall, do **not** bypass it — append it to `prompts/04-owner-captcha-and-pdf-queue.md`.

3. **Verify & archive primary public documents:**
   - Unwrap any search redirect URLs to canonical URLs before recording.
   - For newly discovered public official PDFs, run:
     `python3 scripts/fetch_public_pdf.py --doc-id DOC-XXX --url "<URL>" --slug "<short-slug>"`
   - Deduplicate syndicated echoes via `upstream_id` in `graph/sources.csv`.

4. **Append — never erase history:**
   - Create `updates/YYYY-MM-DD-update.md` summarizing: new events, primary sources inspected, which claims/verdicts changed (and why), any errors corrected (also log in `updates/CORRECTIONS.md`), and updated open questions.
   - Append verified rows to `graph/*.csv` (updating `as_of`, `supersedes_doc_id`, `superseding_event_id`, or claim verdicts where primary evidence warrants it).
   - Refresh `docs/CURRENT_STATUS.md` and `updates/CHANGELOG.md`.

5. **Validate, rebuild & commit cleanly:**
   - Run:
     ```bash
     python3 scripts/validate_graph.py
     python3 scripts/build_graph.py
     python3 -m unittest discover -s tests -v
     ```
   - Never commit secrets, paywalled full-text PDFs, or AI attribution lines.
   - If zero material developments occurred since the last cutoff, report "No material developments since <cutoff>" without fabricating noise commits.
