"""Unit tests for the PaxSilica canonical knowledge-graph validator and compiler."""

from __future__ import annotations

import csv
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from build_graph import build_graph  # noqa: E402
from validate_graph import TABLE_SPECS, validate_graph  # noqa: E402


def init_empty_graph(root: Path) -> None:
    graph_dir = root / "graph"
    graph_dir.mkdir(parents=True, exist_ok=True)
    for filename, spec in TABLE_SPECS.items():
        with (graph_dir / filename).open("w", encoding="utf-8", newline="") as fh:
            writer = csv.writer(fh)
            writer.writerow(spec["columns"])


def append_row(csv_path: Path, row: dict[str, str]) -> None:
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        header = next(csv.reader(fh))
    with csv_path.open("a", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=header)
        writer.writerow({col: row.get(col, "") for col in header})


class TestGraphPipeline(unittest.TestCase):
    def test_repo_graph_validates_and_compiles(self) -> None:
        errors, counts = validate_graph(REPO_ROOT)
        self.assertEqual(errors, [], f"Repository graph validation errors: {errors}")
        self.assertEqual(set(counts.keys()), set(TABLE_SPECS.keys()))
        bundle = build_graph(REPO_ROOT)
        self.assertEqual(bundle["schema_version"], "1.1.0")
        self.assertIn("nodes", bundle)
        self.assertIn("edges", bundle)

    def test_valid_populated_graph_compiles_with_root_counts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_empty_graph(root)

            append_row(
                root / "graph" / "sources.csv",
                {
                    "source_id": "SRC-001",
                    "title": "Sample BCDA Proposal Letter",
                    "author": "BCDA",
                    "publisher": "BOI",
                    "url": "https://boi.gov.ph/example.pdf",
                    "published_at": "2026-04-09",
                    "accessed_at": "2026-12-24",
                    "source_type": "official_document",
                    "verification_status": "primary",
                    "language": "en",
                },
            )
            append_row(
                root / "graph" / "sources.csv",
                {
                    "source_id": "SRC-002",
                    "title": "Secondary News Summary of BCDA Letter",
                    "publisher": "Example News",
                    "url": "https://example.com/article",
                    "published_at": "2026-05-01",
                    "accessed_at": "2026-12-24",
                    "source_type": "news_reporting",
                    "verification_status": "verified_secondary",
                    "language": "en",
                    "upstream_id": "SRC-001",
                },
            )
            append_row(
                root / "graph" / "entities.csv",
                {
                    "entity_id": "ENT-001",
                    "name": "Bases Conversion and Development Authority",
                    "entity_type": "government_agency",
                    "jurisdiction": "PH",
                    "as_of": "2026-12-24",
                    "run_ref": "NEO-W1-001",
                    "verified_by": "astra",
                    "last_verified": "2026-12-24",
                    "source_ids": "SRC-001",
                },
            )
            append_row(
                root / "graph" / "documents.csv",
                {
                    "document_id": "DOC-001",
                    "title": "BCDA Letter to US Dept of State",
                    "issuer_entity_id": "ENT-001",
                    "document_date": "2026-04-09",
                    "stage": "proposal",
                    "run_ref": "NEO-W1-001",
                    "verified_by": "astra",
                    "last_verified": "2026-12-24",
                    "source_ids": "SRC-001",
                },
            )
            append_row(
                root / "graph" / "claims.csv",
                {
                    "claim_id": "CLM-001",
                    "claim": "The April 2026 BCDA letter proposed a 2-year lease-free grace period.",
                    "topic": "land_and_lease",
                    "place": "New Clark City",
                    "as_of": "2026-12-24",
                    "evidence_type": "documented_proposal",
                    "verdict": "supported",
                    "confidence": "high",
                    "origin_source_id": "SRC-001",
                    "first_seen": "2026-04-09",
                    "source_ids": "SRC-001|SRC-002",
                    "locators": "DOC-001#p2",
                    "counterevidence": "Later Dec 2026 BCDA statement says no binding agreement discussed yet.",
                    "uncertainty": "Supplemental Agreement for Year 3+ rent does not exist.",
                    "revision_trigger": "Release of a signed lease or formal withdrawal notice.",
                    "run_ref": "NEO-W1-001",
                    "verified_by": "astra",
                    "last_verified": "2026-12-24",
                },
            )
            append_row(
                root / "graph" / "edges.csv",
                {
                    "edge_id": "EDG-001",
                    "from_id": "ENT-001",
                    "relation": "PROPOSED",
                    "to_id": "DOC-001",
                    "certainty": "verified",
                    "as_of": "2026-12-24",
                    "source_ids": "SRC-001",
                    "locator": "DOC-001#p1",
                    "run_ref": "NEO-W1-001",
                    "verified_by": "astra",
                    "last_verified": "2026-12-24",
                },
            )

            errors, _ = validate_graph(root)
            self.assertEqual(errors, [], f"Unexpected errors: {errors}")
            bundle = build_graph(root)
            self.assertEqual(bundle["summary"]["total_nodes"], 5)
            self.assertEqual(bundle["summary"]["total_edges"], 1)
            claim = bundle["tables"]["claims"][0]
            self.assertEqual(claim["independent_root_count"], 1)
            self.assertEqual(claim["independent_root_sources"], ["SRC-001"])

    def test_validator_enforces_epistemic_guards(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            init_empty_graph(root)

            # Circular upstream chain + invalid primary on news + bad calendar date + redirect URL
            append_row(
                root / "graph" / "sources.csv",
                {
                    "source_id": "SRC-001",
                    "title": "Echo A",
                    "url": "https://vertexaisearch.cloud.google.com/grounding-api-redirect/abc123",
                    "published_at": "2026-13-45",
                    "accessed_at": "2026-12-24",
                    "source_type": "news_reporting",
                    "verification_status": "primary",
                    "upstream_id": "SRC-002",
                },
            )
            append_row(
                root / "graph" / "sources.csv",
                {
                    "source_id": "SRC-002",
                    "title": "Echo B",
                    "url": "https://example.com/b",
                    "accessed_at": "2026-12-24",
                    "source_type": "social_post",
                    "verification_status": "unverified",
                    "upstream_id": "SRC-001",
                },
            )
            # Non-numeric investment + unknown=0 trap
            append_row(
                root / "graph" / "investments.csv",
                {
                    "investment_id": "INV-001",
                    "amount": "~126M",
                    "currency": "USD",
                    "amount_basis": "announced",
                    "stage": "proposal",
                    "as_of": "2026-12-24",
                    "source_ids": "SRC-002",
                },
            )
            # Unsupported high-confidence claim with weak evidence, unstructured locator, missing required fields
            append_row(
                root / "graph" / "claims.csv",
                {
                    "claim_id": "CLM-001",
                    "claim": "Unverified rumor",
                    "topic": "rumor",
                    "as_of": "2026-12-24",
                    "evidence_type": "speculation",
                    "verdict": "supported",
                    "confidence": "high",
                    "source_ids": "SRC-002",
                    "locators": "somewhere on web",
                    "counterevidence": "",
                    "uncertainty": "",
                    "revision_trigger": "",
                },
            )
            # Invalid domain edge: claim SIGNED source + ungrounded verified edge
            append_row(
                root / "graph" / "edges.csv",
                {
                    "edge_id": "EDG-001",
                    "from_id": "CLM-001",
                    "relation": "SIGNED",
                    "to_id": "SRC-002",
                    "certainty": "verified",
                    "as_of": "2026-12-24",
                    "source_ids": "SRC-002",
                    "locator": "bad-locator",
                },
            )

            errors, _ = validate_graph(root)
            joined = "\n".join(errors)
            self.assertIn("unresolved search redirect URL", joined)
            self.assertIn("invalid calendar ISO date", joined)
            self.assertIn("verification_status='primary' not allowed", joined)
            self.assertIn("circular upstream_id chain", joined)
            self.assertIn("non-numeric value '~126M'", joined)
            self.assertIn("required column 'counterevidence' is blank", joined)
            self.assertIn("must follow structured format", joined)
            self.assertIn("cannot have evidence_type='speculation'", joined)
            self.assertIn("relation 'SIGNED' cannot originate from node type 'claim'", joined)
            self.assertIn("certainty='verified' requires", joined)


if __name__ == "__main__":
    unittest.main()
