# Independent Runs & Intakes (`runs/`)

Layer 1 of the Pax Silica architecture: **blind, isolated research dossiers and raw web/social intakes** before adversarial cross-examination in [`clash/`](../clash/).

## Lanes

- `runs/astra/` — Codex Astra independent research waves (`AST-` ID prefix).
- `runs/neon/` — Gemini Neon independent research waves (`NEO-` ID prefix).
- `runs/pulse/` — X / Grok-on-X / Reddit / Facebook public sentiment & viral claim logs collected via authenticated Chrome (`PLS-` ID prefix).
- `runs/intake/` — External Deep Research exports and manual public captures (`INT-` ID prefix):
  - `runs/intake/gemini-web/` — Gemini Web Deep Research exports
  - `runs/intake/chatgpt-web/` — ChatGPT Web Deep Research exports
  - `runs/intake/grok-web/` — Grok web/X exports
  - `runs/intake/owner-captures/` — Manually saved public pages/PDFs blocked by CAPTCHA/Cloudflare (e.g., `pco.gov.ph`, `fsi.gov.ph`)

## Rules

1. During a blind wave, Astra and Neon **must not read each other's run folders**.
2. Every run file records: run date & cutoff (Asia/Manila), model/tool used, URLs actually inspected vs. snippets/leads, and unresolved contradictions.
3. External Deep Research exports in `runs/intake/` are treated as **leads until primary sources are verified** before promotion into `graph/`.
