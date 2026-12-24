#!/usr/bin/env python3
"""Compile canonical PaxSilica CSV tables into graph/graph.json with echo-chain root counts."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any, Dict, List, Set

from validate_graph import (
    TABLE_SPECS,
    load_csv,
    resolve_upstream_root,
    split_refs,
    validate_graph,
)

MANILA_TZ = timezone(timedelta(hours=8))

NODE_LABEL_COLS: Dict[str, str] = {
    "sources.csv": "title",
    "entities.csv": "name",
    "documents.csv": "title",
    "projects.csv": "name",
    "investments.csv": "investment_id",
    "events.csv": "event",
    "claims.csv": "claim",
    "countries.csv": "country",
    "stakeholders.csv": "organization",
    "open_questions.csv": "question",
}


def build_graph(repo_root: Path, skip_validate: bool = False) -> Dict[str, Any]:
    if not skip_validate:
        errors, _ = validate_graph(repo_root)
        if errors:
            raise ValueError("Graph validation failed:\n" + "\n".join(f"- {e}" for e in errors))

    graph_dir = repo_root / "graph"
    nodes: List[Dict[str, Any]] = []
    edges: List[Dict[str, Any]] = []
    tables: Dict[str, List[Dict[str, Any]]] = {}
    counts: Dict[str, int] = {}

    _, raw_sources = load_csv(graph_dir / "sources.csv")
    sources_by_id = {row["source_id"]: row for row in raw_sources if row.get("source_id")}

    for filename, spec in TABLE_SPECS.items():
        _, rows = load_csv(graph_dir / filename)
        table_key = filename.removesuffix(".csv")
        counts[table_key] = len(rows)

        normalized_rows: List[Dict[str, Any]] = []
        for row in rows:
            item: Dict[str, Any] = dict(row)
            if "source_ids" in item:
                item["source_ids"] = split_refs(row["source_ids"])
            if "locators" in item:
                item["locators"] = split_refs(row["locators"])
            if "related_ids" in item:
                item["related_ids"] = split_refs(row["related_ids"])
            if filename == "sources.csv":
                root_id, _ = resolve_upstream_root(row["source_id"], sources_by_id)
                item["root_source_id"] = root_id or row["source_id"]
            if filename == "claims.csv":
                roots: Set[str] = set()
                for sid in item["source_ids"]:
                    root_id, _ = resolve_upstream_root(sid, sources_by_id)
                    if root_id:
                        roots.add(root_id)
                item["independent_root_sources"] = sorted(roots)
                item["independent_root_count"] = len(roots)
            normalized_rows.append(item)

        tables[table_key] = normalized_rows

        if filename == "edges.csv":
            for item in normalized_rows:
                edges.append(
                    {
                        "id": item["edge_id"],
                        "source": item["from_id"],
                        "target": item["to_id"],
                        "relation": item["relation"],
                        "certainty": item["certainty"],
                        "as_of": item["as_of"],
                        "source_ids": item["source_ids"],
                        "locator": item["locator"],
                        "run_ref": item["run_ref"],
                        "verified_by": item["verified_by"],
                        "last_verified": item["last_verified"],
                        "notes": item["notes"],
                    }
                )
        else:
            id_col = str(spec["id_col"])
            label_col = NODE_LABEL_COLS[filename]
            node_type = str(spec["node_type"])
            for item in normalized_rows:
                nodes.append(
                    {
                        "id": item[id_col],
                        "type": node_type,
                        "label": item[label_col],
                        "attributes": item,
                    }
                )

    verdict_counts = Counter(row["verdict"] for row in tables.get("claims", []))
    open_q_counts = Counter(row["status"] for row in tables.get("open_questions", []))

    now_manila = datetime.now(MANILA_TZ).isoformat(timespec="seconds")
    return {
        "schema_version": "1.1.0",
        "generated_at_manila": now_manila,
        "summary": {
            "total_nodes": len(nodes),
            "total_edges": len(edges),
            "table_counts": counts,
            "claim_verdicts": dict(sorted(verdict_counts.items())),
            "open_questions_status": dict(sorted(open_q_counts.items())),
        },
        "nodes": nodes,
        "edges": edges,
        "tables": tables,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile PaxSilica CSVs into graph/graph.json.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory",
    )
    parser.add_argument("--skip-validate", action="store_true", help="Skip schema validation")
    args = parser.parse_args()

    try:
        bundle = build_graph(args.root, skip_validate=args.skip_validate)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    out_path = args.root / "graph" / "graph.json"
    rendered = json.dumps(bundle, indent=2, ensure_ascii=False) + "\n"
    out_path.write_text(rendered, encoding="utf-8")
    site_dir = args.root / "site"
    if site_dir.is_dir():
        (site_dir / "graph.json").write_text(rendered, encoding="utf-8")
    print(
        f"Wrote {out_path} ({bundle['summary']['total_nodes']} nodes, "
        f"{bundle['summary']['total_edges']} edges)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
