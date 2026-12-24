# Adversarial Clash & Reconciliation (`clash/`)

Layer 2 of the Pax Silica architecture: where independent runs from `runs/astra/`, `runs/neon/`, `runs/pulse/`, and `runs/intake/` collide.

## Protocol

1. **Cross-Examination (Astra ↔ Neon `high`):** After each blind wave completes, Astra audits Neon's claims, sources, units, and legal readings — and a Neon (`high`) adversarial reviewer audits Astra's. Every factual dispute must reopen the underlying primary document.
2. **Echo Check:** Flag any "consensus" where multiple engines simply repeated one press release, one politician's speech, or one syndicated article.
3. **Lead Reconciliation:** The Lead Collator reconciles verified resolutions into `graph/` and logs every substantive dispute in [`disputes.csv`](disputes.csv).
4. **Preserve Minority Views:** Never force artificial consensus. Record unresolved disagreements and dissenting reasoning in [`disputes.csv`](disputes.csv) (and, where appropriate, full perspective essays in [`opinions/`](../opinions/)).
