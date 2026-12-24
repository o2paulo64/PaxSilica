# Primary Public Document Vault (`documents/`)

This folder archives **verifiable public official documents** (government letters, diplomatic notes, treaties/declarations, congressional resolutions, agency reports, regulatory records, and court filings) so claims can be audited offline against exact pages and clauses.

## Folders

- `documents/pdfs/` — Original unmodified public official PDFs named `<DOC-ID>-<YYYY-MM-DD>-<slug>.pdf` (e.g., `DOC-001-2026-04-09-bcda-letter-us-state.pdf`).
- `documents/text/` — Clean UTF-8 text extractions generated via `pdftotext` (or OCR when scanned, clearly tagged `[OCR]`) with matching basenames and page markers for grep/auditability.

## Rules

1. **Public official documents only.** Never commit paywalled articles, copyrighted commercial books/reports, or private leaks. Link paywalled sources in `graph/sources.csv` and summarize them in `runs/`.
2. **Use `scripts/fetch_public_pdf.py`** whenever programmatically fetching a public PDF so SHA-256 hash, page count, HTTP headers, access timestamp, and text extraction are logged reproducibly.
3. **Never alter archived PDFs.** If a revised version is issued, save it under a new `DOC-` ID and link it via `supersedes_doc_id` in `graph/documents.csv`.
