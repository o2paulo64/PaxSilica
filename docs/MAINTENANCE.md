# Living Maintenance Plan & Periodic Update Protocol

**Last Verified:** `2026-12-24` (`Asia/Manila`, `UTC+8`) · **Update Skill:** [`skills/pax-silica-update/SKILL.md`](../skills/pax-silica-update/SKILL.md)

Because Pax Silica is a live, fast-moving policy file — with Under Secretary Jacob Helberg departing **January 5, 2027**, USTR Overcapacity Section 301 hearings starting **January 25, 2027**, `HB 11758` pending in the 20th Congress, and a strong El Niño peaking in **Q1 2027** — this repository is architected to stay accurate without eroding prior evidence.

---

## 1. Core Living-Repository Rules (Append, Never Erase)

1. **Preserve historical snapshots:** Never silently overwrite old claims, events, or errors. Use `superseded_by` (`claims.csv`), `supersedes_doc_id` (`documents.csv`), `superseding_event_id` (`events.csv`), and log every correction transparently in [`updates/CORRECTIONS.md`](../updates/CORRECTIONS.md).
2. **Maintain cross-family verification:** Any substantive update adding canonical rows to `graph/*.csv` must record `run_ref`, `verified_by`, and `last_verified` (cross-checked across model families or verified against archived primary PDFs).
3. **Never commit secrets, paywalled full-text PDFs, or private-citizen PII:** Archive only public-domain official government PDFs via `python3 scripts/fetch_public_pdf.py --doc-id DOC-XXX --url "<URL>" --slug "<slug>"`, which records SHA-256 checksums and extracted text automatically.
4. **Never bypass CAPTCHAs or WAF challenges:** Log gated `.gov.ph` URLs in [`prompts/04-owner-captcha-and-pdf-queue.md`](../prompts/04-owner-captcha-and-pdf-queue.md) for clean human browser capture into `runs/intake/owner-captures/`.

---

## 2. Recommended Monitoring Cadence

| Cadence | Scope | Trigger / Output |
| :--- | :--- | :--- |
| **Event-Driven (Immediate)** | Release of `Annex A`, executed lease/JV, `HB 11758` committee vote, Helberg successor naming, USTR final Overcapacity ruling, Capas court order, or NCIP CADT decision | Run `pax-silica-update` skill → append `updates/YYYY-MM-DD-update.md`, patch `graph/*.csv`, rebuild `graph/graph.json` + `site/graph.json`, refresh `docs/CURRENT_STATUS.md`. |
| **Weekly (Recommended Q1 2027)** | Official feeds (`bcda.gov.ph`, `boi.gov.ph`, `docs.congress.hrep.online`, `senate.gov.ph`, `doe.gov.ph`, `ngcp.ph`, `pagasa.dost.gov.ph`, `sws.org.ph`, `state.gov`, `ustr.gov`, `govinfo.gov`) + optional social pulse | Log pulse in `runs/pulse/YYYY-MM-DD-pulse.md`; if zero material developments occurred, report `"No material developments since <cutoff>"` and make **no** noise commit. |
| **Monthly / Quarterly** | Re-check `graph/open_questions.csv` (`QST-001`–`QST-016`), refresh BSP FX / Shin Clark / IEMOP tariffs in `models/`, and re-verify `site/` calculator parity | Update `models/` + `tests/test_wave2_models.py` + `site/app.js` if baseline inputs advance. |

---

## 3. Mandatory Pre-Commit Verification Gate

Every update touching `graph/`, `models/`, `scripts/`, or `site/` must pass all four checks before committing to `main`:

```bash
python3 scripts/validate_graph.py
python3 scripts/build_graph.py
python3 -m unittest discover -s tests -v
node --check site/app.js
```

Note that `scripts/build_graph.py` automatically compiles **both** `graph/graph.json` and `site/graph.json`, keeping the static GitHub Pages explorer permanently synchronized with the canonical CSV tables.
