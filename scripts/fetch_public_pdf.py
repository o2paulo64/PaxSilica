#!/usr/bin/env python3
"""Fetch a public official PDF with provenance hashing and pdftotext extraction.

Refuses to save HTML/Cloudflare challenge responses as PDFs. Never bypasses CAPTCHAs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

MANILA_TZ = timezone(timedelta(hours=8))
DEFAULT_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)


def sanitize_slug(slug: str) -> str:
    cleaned = re.sub(r"[^a-z0-9-]+", "-", slug.lower()).strip("-")
    if not cleaned:
        raise ValueError("Slug must contain alphanumeric characters")
    return cleaned


def run_pdfinfo(pdf_path: Path) -> dict[str, str]:
    info: dict[str, str] = {}
    try:
        proc = subprocess.run(
            ["pdfinfo", str(pdf_path)],
            check=True,
            capture_output=True,
            text=True,
        )
        for line in proc.stdout.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                info[k.strip()] = v.strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        pass
    return info


def extract_text(pdf_path: Path, text_path: Path) -> int:
    proc = subprocess.run(
        ["pdftotext", "-layout", str(pdf_path), str(text_path)],
        check=True,
        capture_output=True,
        text=True,
    )
    _ = proc
    return len(text_path.read_text(encoding="utf-8", errors="replace"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Archive a public official PDF with provenance.")
    parser.add_argument("--doc-id", required=True, help="Document ID, e.g. DOC-001")
    parser.add_argument("--url", required=True, help="Direct canonical URL to the public PDF")
    parser.add_argument("--slug", required=True, help="Short kebab-case slug, e.g. bcda-letter")
    parser.add_argument("--date", default="", help="Document date YYYY-MM-DD (optional)")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory",
    )
    parser.add_argument("--timeout", type=int, default=30, help="HTTP timeout seconds")
    args = parser.parse_args()

    slug = sanitize_slug(args.slug)
    date_part = f"-{args.date}" if args.date else ""
    stem = f"{args.doc_id}{date_part}-{slug}"

    pdfs_dir = args.root / "documents" / "pdfs"
    text_dir = args.root / "documents" / "text"
    pdfs_dir.mkdir(parents=True, exist_ok=True)
    text_dir.mkdir(parents=True, exist_ok=True)

    req = urllib.request.Request(
        args.url,
        headers={
            "User-Agent": DEFAULT_UA,
            "Accept": "application/pdf,application/octet-stream;q=0.9,*/*;q=0.8",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=args.timeout) as resp:
            status = getattr(resp, "status", 200)
            final_url = resp.geturl()
            content_type = resp.headers.get("Content-Type", "")
            data = resp.read()
    except urllib.error.HTTPError as exc:
        print(
            json.dumps(
                {
                    "ok": False,
                    "http_status": exc.code,
                    "url": args.url,
                    "reason": str(exc.reason),
                    "hint": "If Cloudflare/CAPTCHA blocked, log in prompts/04-owner-captcha-and-pdf-queue.md",
                },
                indent=2,
            ),
            file=sys.stderr,
        )
        return 2
    except urllib.error.URLError as exc:
        print(json.dumps({"ok": False, "url": args.url, "reason": str(exc.reason)}, indent=2), file=sys.stderr)
        return 2

    if not data.startswith(b"%PDF"):
        snippet = data[:200].decode("utf-8", errors="replace")
        print(
            json.dumps(
                {
                    "ok": False,
                    "http_status": status,
                    "final_url": final_url,
                    "content_type": content_type,
                    "reason": "Response did not start with %PDF magic header (possible HTML/CAPTCHA gate)",
                    "preview": snippet,
                },
                indent=2,
            ),
            file=sys.stderr,
        )
        return 3

    sha256 = hashlib.sha256(data).hexdigest()
    pdf_path = pdfs_dir / f"{stem}.pdf"
    text_path = text_dir / f"{stem}.txt"
    pdf_path.write_bytes(data)

    pdfinfo = run_pdfinfo(pdf_path)
    chars_extracted = extract_text(pdf_path, text_path)

    result = {
        "ok": True,
        "doc_id": args.doc_id,
        "requested_url": args.url,
        "final_url": final_url,
        "http_status": status,
        "content_type": content_type,
        "accessed_at_manila": datetime.now(MANILA_TZ).strftime("%Y-%m-%d"),
        "bytes": len(data),
        "sha256": sha256,
        "pages": pdfinfo.get("Pages", ""),
        "pdf_version": pdfinfo.get("PDF version", ""),
        "chars_extracted": chars_extracted,
        "local_pdf_path": str(pdf_path.relative_to(args.root)),
        "local_text_path": str(text_path.relative_to(args.root)),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
