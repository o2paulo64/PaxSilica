# Prompt Packs & Human Capture Queue (`prompts/`)

Self-contained, ready-to-attach research prompts tailored to each external AI platform's unique strengths, plus the small queue of CAPTCHA-gated public documents requiring human browser capture.

| File | Target Platform | Drop Output Into |
| :--- | :--- | :--- |
| [`01-gemini-deep-research-asean-and-official-docs.md`](01-gemini-deep-research-asean-and-official-docs.md) | **Gemini Web Deep Research** | `runs/intake/gemini-web/` |
| [`02-chatgpt-deep-research-ph-law-finance-and-cases.md`](02-chatgpt-deep-research-ph-law-finance-and-cases.md) | **ChatGPT Web Deep Research** | `runs/intake/chatgpt-web/` |
| [`03-grok-x-and-social-pulse.md`](03-grok-x-and-social-pulse.md) | **Grok on X** (or Astra Chrome via X) | `runs/pulse/` or `runs/intake/grok-web/` |
| [`04-owner-captcha-and-pdf-queue.md`](04-owner-captcha-and-pdf-queue.md) | **Human Owner** (Cloudflare/CAPTCHA pages only) | `runs/intake/owner-captures/` |

> **Important:** All outputs from web Deep Research tools are saved to `runs/intake/` first and audited against primary documents before promotion into `graph/`.
